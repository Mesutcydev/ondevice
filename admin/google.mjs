// Sign in to Search Console with the owner's own Google account (OAuth),
// for when Search Console won't accept a service account as a user.
//
// /admin/google/connect sends the owner to Google's consent screen.
// /admin/google/callback turns Google's answer into a refresh token and shows
// it once, so the owner can save it as the GSC_OAUTH_REFRESH_TOKEN secret.
// The Worker never stores it itself. Both routes sit behind the Access check.

const SCOPE = "https://www.googleapis.com/auth/webmasters.readonly";
const STATE_COOKIE = "__Host-gsc_oauth_state";

export function oauthClient(env) {
  const clientId = (env.GSC_OAUTH_CLIENT_ID || "").trim();
  const clientSecret = (env.GSC_OAUTH_CLIENT_SECRET || "").trim();
  if (!clientId || !clientSecret) return null;
  return { clientId, clientSecret };
}

export function redirectUri(url) {
  return `${url.origin}/admin/google/callback`;
}

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
}

function randomState() {
  const bytes = crypto.getRandomValues(new Uint8Array(32));
  return [...bytes].map((b) => b.toString(16).padStart(2, "0")).join("");
}

function cookieValue(request, name) {
  for (const part of (request.headers.get("Cookie") || "").split(";")) {
    const [key, ...rest] = part.trim().split("=");
    if (key === name) return rest.join("=");
  }
  return "";
}

function timingSafeEqual(a, b) {
  if (!a || !b || a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i += 1) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}

export function page(title, bodyHtml) {
  return `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>${escapeHtml(title)} · OnDevice admin</title>
<link rel="stylesheet" href="/admin/admin.css?v=2">
</head>
<body>
<main class="wrap">
<section class="sheet sheet--first">
<header class="sheet__head"><h2>${escapeHtml(title)}</h2><p class="label"><a href="/admin/">Back to the panel</a></p></header>
<div class="sheet__body">${bodyHtml}</div>
</section>
</main>
</body>
</html>`;
}

export function connect(url, client) {
  const state = randomState();
  const target = new URL("https://accounts.google.com/o/oauth2/v2/auth");
  target.search = new URLSearchParams({
    client_id: client.clientId,
    redirect_uri: redirectUri(url),
    response_type: "code",
    scope: SCOPE,
    access_type: "offline",
    prompt: "consent",
    include_granted_scopes: "false",
    state,
  }).toString();
  return {
    location: target.href,
    cookie: `${STATE_COOKIE}=${state}; Path=/; Secure; HttpOnly; SameSite=Lax; Max-Age=600`,
  };
}

export const clearStateCookie = `${STATE_COOKIE}=; Path=/; Secure; HttpOnly; SameSite=Lax; Max-Age=0`;

// Returns { status, html } for the callback page.
export async function callback(request, url, client, fetchImpl = fetch) {
  const expected = cookieValue(request, STATE_COOKIE);
  const state = url.searchParams.get("state") || "";
  if (!timingSafeEqual(state, expected)) {
    return { status: 400, html: page("Google sign-in didn't finish", `<p class="note">This sign-in link expired or was opened from somewhere else. <a href="/admin/google/connect">Start again</a>.</p>`) };
  }
  const error = url.searchParams.get("error");
  if (error) {
    return { status: 400, html: page("Google sign-in didn't finish", `<p class="note">Google answered: ${escapeHtml(error)}. <a href="/admin/google/connect">Try again</a>.</p>`) };
  }
  const code = url.searchParams.get("code");
  if (!code) return { status: 400, html: page("Google sign-in didn't finish", `<p class="note">Google sent no code. <a href="/admin/google/connect">Try again</a>.</p>`) };

  const response = await fetchImpl("https://oauth2.googleapis.com/token", {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({
      code,
      client_id: client.clientId,
      client_secret: client.clientSecret,
      redirect_uri: redirectUri(url),
      grant_type: "authorization_code",
    }),
  });
  const body = await response.json().catch(() => ({}));
  if (!response.ok || !body.access_token) {
    const reason = body.error_description || body.error || `HTTP ${response.status}`;
    return { status: 502, html: page("Google sign-in didn't finish", `<p class="note">Google refused the sign-in: ${escapeHtml(reason)}. <a href="/admin/google/connect">Try again</a>.</p>`) };
  }
  if (!body.refresh_token) {
    return { status: 502, html: page("Google sign-in didn't finish", `<p class="note">Google didn't send a long-lived token. Remove this app under Third-party access in your Google account settings, then <a href="/admin/google/connect">connect again</a>.</p>`) };
  }

  // Show which Search Console properties this account can read, to set GSC_SITE_URL.
  let sites = [];
  try {
    const sitesResponse = await fetchImpl("https://searchconsole.googleapis.com/webmasters/v3/sites", {
      headers: { Authorization: `Bearer ${body.access_token}` },
    });
    const sitesBody = await sitesResponse.json().catch(() => ({}));
    sites = (sitesBody.siteEntry || []).map((s) => `<li><code>${escapeHtml(s.siteUrl)}</code> · ${escapeHtml(s.permissionLevel)}</li>`);
  } catch {
    sites = [];
  }

  return {
    status: 200,
    html: page("Google account connected", `
<p>Copy this token and add it to the <strong>ondevice</strong> Worker in the Cloudflare dashboard as a secret named <code>GSC_OAUTH_REFRESH_TOKEN</code>. It isn't saved anywhere else, and this page won't show it again.</p>
<p><textarea class="token" readonly rows="3" aria-label="Refresh token">${escapeHtml(body.refresh_token)}</textarea></p>
<p class="label">Search Console properties this account can read</p>
${sites.length ? `<ul>${sites.join("")}</ul>` : `<p class="empty">None found. Check that you signed in with the Google account that owns the ondevice.fun property.</p>`}
<p>If the property for ondevice.fun is listed differently from <code>https://ondevice.fun/</code>, set <code>GSC_SITE_URL</code> to that exact value. Then close this tab.</p>
`),
  };
}

export async function refreshAccessToken(env, client, fetchImpl = fetch) {
  const response = await fetchImpl("https://oauth2.googleapis.com/token", {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({
      client_id: client.clientId,
      client_secret: client.clientSecret,
      refresh_token: env.GSC_OAUTH_REFRESH_TOKEN.trim(),
      grant_type: "refresh_token",
    }),
  });
  const body = await response.json().catch(() => ({}));
  if (!response.ok || !body.access_token) {
    const reason = body.error === "invalid_grant"
      ? "your Google sign-in expired or was removed; connect your Google account again"
      : body.error_description || body.error || `HTTP ${response.status}`;
    const error = new Error(`Google sign-in: ${reason}`);
    error.reconnect = body.error === "invalid_grant";
    throw error;
  }
  return { value: body.access_token, expiresIn: body.expires_in || 3600 };
}
