// Cloudflare Access sits in front of /admin and signs every request it lets
// through. The Worker checks that signature itself, so the panel stays closed
// if Access is ever switched off, misconfigured, or bypassed through a
// workers.dev or preview URL. Missing settings close the panel too.

const KEY_TTL_MS = 60 * 60 * 1000;
let keyCache = { teamDomain: "", fetchedAt: 0, keys: new Map() };

export function accessConfig(env) {
  const teamDomain = normalizeTeamDomain(env.ACCESS_TEAM_DOMAIN);
  const audience = (env.ACCESS_AUD || "").trim();
  const emails = (env.ADMIN_EMAILS || "")
    .split(",")
    .map((value) => value.trim().toLowerCase())
    .filter(Boolean);
  if (!teamDomain || !audience || emails.length === 0) return null;
  return { teamDomain, audience, emails };
}

function normalizeTeamDomain(value) {
  const raw = (value || "").trim().replace(/\/+$/, "");
  if (!raw) return "";
  const withScheme = raw.startsWith("https://") ? raw : `https://${raw}`;
  try {
    const url = new URL(withScheme);
    if (url.protocol !== "https:" || !url.hostname.endsWith(".cloudflareaccess.com")) return "";
    return `https://${url.hostname}`;
  } catch {
    return "";
  }
}

function base64UrlToBytes(value) {
  const base64 = value.replace(/-/g, "+").replace(/_/g, "/");
  const padded = base64 + "=".repeat((4 - (base64.length % 4)) % 4);
  const binary = atob(padded);
  const bytes = new Uint8Array(binary.length);
  for (let i = 0; i < binary.length; i += 1) bytes[i] = binary.charCodeAt(i);
  return bytes;
}

function decodeJsonPart(value) {
  return JSON.parse(new TextDecoder().decode(base64UrlToBytes(value)));
}

async function signingKey(teamDomain, kid, fetchImpl) {
  const fresh = keyCache.teamDomain === teamDomain && Date.now() - keyCache.fetchedAt < KEY_TTL_MS;
  if (fresh && keyCache.keys.has(kid)) return keyCache.keys.get(kid);

  const response = await fetchImpl(`${teamDomain}/cdn-cgi/access/certs`);
  if (!response.ok) throw new Error(`Access certs returned ${response.status}`);
  const { keys = [] } = await response.json();
  const imported = new Map();
  for (const jwk of keys) {
    if (jwk.kty !== "RSA" || !jwk.kid) continue;
    const key = await crypto.subtle.importKey(
      "jwk",
      { kty: jwk.kty, n: jwk.n, e: jwk.e, alg: "RS256", ext: true },
      { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" },
      false,
      ["verify"],
    );
    imported.set(jwk.kid, key);
  }
  keyCache = { teamDomain, fetchedAt: Date.now(), keys: imported };
  return imported.get(kid) || null;
}

// Returns the signed-in email, or null when the request is not allowed.
export async function verifyAccess(request, config, fetchImpl = fetch) {
  const token = request.headers.get("Cf-Access-Jwt-Assertion");
  if (!token) return null;
  const parts = token.split(".");
  if (parts.length !== 3) return null;

  let header;
  let payload;
  try {
    header = decodeJsonPart(parts[0]);
    payload = decodeJsonPart(parts[1]);
  } catch {
    return null;
  }
  if (header.alg !== "RS256" || typeof header.kid !== "string") return null;

  const key = await signingKey(config.teamDomain, header.kid, fetchImpl).catch(() => null);
  if (!key) return null;

  const valid = await crypto.subtle.verify(
    "RSASSA-PKCS1-v1_5",
    key,
    base64UrlToBytes(parts[2]),
    new TextEncoder().encode(`${parts[0]}.${parts[1]}`),
  );
  if (!valid) return null;

  const now = Math.floor(Date.now() / 1000);
  const audiences = Array.isArray(payload.aud) ? payload.aud : [payload.aud];
  if (!audiences.includes(config.audience)) return null;
  if (payload.iss !== config.teamDomain) return null;
  if (typeof payload.exp !== "number" || payload.exp <= now) return null;
  if (typeof payload.nbf === "number" && payload.nbf > now + 60) return null;

  const email = typeof payload.email === "string" ? payload.email.toLowerCase() : "";
  if (!email || !config.emails.includes(email)) return null;
  return email;
}

export function resetAccessKeyCache() {
  keyCache = { teamDomain: "", fetchedAt: 0, keys: new Map() };
}
