// Visitor statistics for the admin panel, from two sources the site already has:
// - Cloudflare's own traffic analytics for the ondevice.fun zone (every visit
//   the Worker serves; no tracking script, so the privacy page stays true).
// - Google Search Console's Search Analytics API (searches that led to the site).
// Each source reports "not_configured" until its secrets are set.

import { oauthClient, refreshAccessToken } from "./google.mjs";

const DAY_MS = 24 * 60 * 60 * 1000;
const CACHE_MS = 5 * 60 * 1000;
const responseCache = new Map();
let googleToken = { value: "", expiresAt: 0, account: "" };

function isoDate(time) {
  return new Date(time).toISOString().slice(0, 10);
}

export function dateRange(days, now = Date.now()) {
  const until = isoDate(now);
  const since = isoDate(now - (days - 1) * DAY_MS);
  return { days, since, until };
}

function shortError(error) {
  const message = error instanceof Error ? error.message : String(error);
  return message.slice(0, 300);
}

// ---------- Cloudflare ----------

const CF_DAILY_QUERY = `query Daily($zone: String!, $since: Date!, $until: Date!) {
  viewer {
    zones(filter: { zoneTag: $zone }) {
      httpRequests1dGroups(limit: 400, filter: { date_geq: $since, date_leq: $until }, orderBy: [date_ASC]) {
        dimensions { date }
        sum { requests pageViews bytes countryMap { clientCountryName requests } }
        uniq { uniques }
      }
    }
  }
}`;

const CF_PAGES_QUERY = `query Pages($zone: String!, $since: Time!, $until: Time!) {
  viewer {
    zones(filter: { zoneTag: $zone }) {
      httpRequestsAdaptiveGroups(
        limit: 10
        filter: { datetime_geq: $since, datetime_lt: $until, requestSource: "eyeball", edgeResponseContentTypeName: "html" }
        orderBy: [count_DESC]
      ) {
        count
        dimensions { clientRequestPath }
      }
    }
  }
}`;

async function cloudflareGraphql(env, query, variables, fetchImpl) {
  const response = await fetchImpl("https://api.cloudflare.com/client/v4/graphql", {
    method: "POST",
    headers: { Authorization: `Bearer ${env.CF_API_TOKEN}`, "Content-Type": "application/json" },
    body: JSON.stringify({ query, variables }),
  });
  const body = await response.json().catch(() => ({}));
  if (!response.ok || (body.errors && body.errors.length)) {
    const detail = body.errors?.map((e) => e.message).join("; ") || `HTTP ${response.status}`;
    throw new Error(`Cloudflare analytics: ${detail}`);
  }
  const zone = body.data?.viewer?.zones?.[0];
  if (!zone) throw new Error("Cloudflare analytics: zone not found for this token");
  return zone;
}

export async function cloudflareStats(env, range, fetchImpl = fetch, now = Date.now()) {
  if (!env.CF_API_TOKEN || !env.CF_ZONE_ID) return { status: "not_configured" };
  try {
    const zone = await cloudflareGraphql(
      env,
      CF_DAILY_QUERY,
      { zone: env.CF_ZONE_ID, since: range.since, until: range.until },
      fetchImpl,
    );
    const groups = zone.httpRequests1dGroups || [];
    const totals = { requests: 0, pageViews: 0, uniques: 0, bytes: 0 };
    const countries = new Map();
    const daily = groups.map((group) => {
      const day = {
        date: group.dimensions.date,
        requests: group.sum.requests || 0,
        pageViews: group.sum.pageViews || 0,
        uniques: group.uniq.uniques || 0,
      };
      totals.requests += day.requests;
      totals.pageViews += day.pageViews;
      totals.uniques += day.uniques;
      totals.bytes += group.sum.bytes || 0;
      for (const entry of group.sum.countryMap || []) {
        countries.set(entry.clientCountryName, (countries.get(entry.clientCountryName) || 0) + entry.requests);
      }
      return day;
    });

    let topPages;
    try {
      const pagesZone = await cloudflareGraphql(
        env,
        CF_PAGES_QUERY,
        { zone: env.CF_ZONE_ID, since: new Date(now - DAY_MS).toISOString(), until: new Date(now).toISOString() },
        fetchImpl,
      );
      topPages = {
        status: "ok",
        rows: (pagesZone.httpRequestsAdaptiveGroups || []).map((row) => ({
          path: row.dimensions.clientRequestPath,
          views: row.count,
        })),
      };
    } catch (error) {
      topPages = { status: "error", message: shortError(error) };
    }

    return {
      status: "ok",
      totals,
      daily,
      countries: [...countries.entries()]
        .map(([code, requests]) => ({ code, requests }))
        .sort((a, b) => b.requests - a.requests)
        .slice(0, 10),
      topPages,
    };
  } catch (error) {
    return { status: "error", message: shortError(error) };
  }
}

// ---------- Google Search Console ----------

function base64Url(bytes) {
  let binary = "";
  for (const byte of bytes) binary += String.fromCharCode(byte);
  return btoa(binary).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

function textBase64Url(text) {
  return base64Url(new TextEncoder().encode(text));
}

function pemToDer(pem) {
  const body = pem.replace(/-----(BEGIN|END) PRIVATE KEY-----/g, "").replace(/\s+/g, "");
  const binary = atob(body);
  const bytes = new Uint8Array(binary.length);
  for (let i = 0; i < binary.length; i += 1) bytes[i] = binary.charCodeAt(i);
  return bytes.buffer;
}

function serviceAccount(env) {
  if (!env.GSC_SERVICE_ACCOUNT) return null;
  try {
    const account = JSON.parse(env.GSC_SERVICE_ACCOUNT);
    if (!account.client_email || !account.private_key) return null;
    return account;
  } catch {
    return null;
  }
}

async function googleAccessToken(account, fetchImpl) {
  const now = Math.floor(Date.now() / 1000);
  if (googleToken.account === account.client_email && googleToken.expiresAt - 60 > now) return googleToken.value;

  const header = textBase64Url(JSON.stringify({ alg: "RS256", typ: "JWT" }));
  const claims = textBase64Url(JSON.stringify({
    iss: account.client_email,
    scope: "https://www.googleapis.com/auth/webmasters.readonly",
    aud: "https://oauth2.googleapis.com/token",
    iat: now,
    exp: now + 3600,
  }));
  const key = await crypto.subtle.importKey(
    "pkcs8",
    pemToDer(account.private_key),
    { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" },
    false,
    ["sign"],
  );
  const signature = await crypto.subtle.sign("RSASSA-PKCS1-v1_5", key, new TextEncoder().encode(`${header}.${claims}`));
  const assertion = `${header}.${claims}.${base64Url(new Uint8Array(signature))}`;

  const response = await fetchImpl("https://oauth2.googleapis.com/token", {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ grant_type: "urn:ietf:params:oauth:grant-type:jwt-bearer", assertion }),
  });
  const body = await response.json().catch(() => ({}));
  if (!response.ok || !body.access_token) {
    throw new Error(`Google sign-in: ${body.error_description || body.error || `HTTP ${response.status}`}`);
  }
  googleToken = { value: body.access_token, expiresAt: now + (body.expires_in || 3600), account: account.client_email };
  return body.access_token;
}

async function searchAnalytics(siteUrl, token, range, dimensions, rowLimit, fetchImpl) {
  const response = await fetchImpl(
    `https://searchconsole.googleapis.com/webmasters/v3/sites/${encodeURIComponent(siteUrl)}/searchAnalytics/query`,
    {
      method: "POST",
      headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
      body: JSON.stringify({ startDate: range.since, endDate: range.until, dimensions, rowLimit, dataState: "all" }),
    },
  );
  const body = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(`Search Console: ${body.error?.message || `HTTP ${response.status}`}`);
  return body.rows || [];
}

function searchRow(row) {
  return {
    key: row.keys?.[0] ?? "",
    clicks: row.clicks || 0,
    impressions: row.impressions || 0,
    ctr: row.ctr || 0,
    position: row.position || 0,
  };
}

// The owner's own Google account (OAuth refresh token) wins over a service
// account when both are set.
async function searchConsoleToken(env, fetchImpl) {
  const client = oauthClient(env);
  const now = Math.floor(Date.now() / 1000);
  if (client && env.GSC_OAUTH_REFRESH_TOKEN) {
    const cacheKey = `oauth:${client.clientId}`;
    if (googleToken.account === cacheKey && googleToken.expiresAt - 60 > now) return googleToken.value;
    const token = await refreshAccessToken(env, client, fetchImpl);
    googleToken = { value: token.value, expiresAt: now + token.expiresIn, account: cacheKey };
    return token.value;
  }
  const account = serviceAccount(env);
  if (!account) return null;
  return googleAccessToken(account, fetchImpl);
}

export async function searchConsoleStats(env, range, fetchImpl = fetch) {
  const client = oauthClient(env);
  const usingOauth = Boolean(client && env.GSC_OAUTH_REFRESH_TOKEN);
  // canConnect lets the page offer the "Connect Google account" link.
  const canConnect = Boolean(client);
  if (!usingOauth && !env.GSC_SERVICE_ACCOUNT) return { status: "not_configured", canConnect };
  if (!usingOauth && !serviceAccount(env)) {
    return { status: "error", canConnect, message: "GSC_SERVICE_ACCOUNT is not a valid service account key" };
  }
  const siteUrl = (env.GSC_SITE_URL || "https://ondevice.fun/").trim();
  try {
    const token = await searchConsoleToken(env, fetchImpl);
    const [byDate, queries, pages, countries, devices] = await Promise.all([
      searchAnalytics(siteUrl, token, range, ["date"], 500, fetchImpl),
      searchAnalytics(siteUrl, token, range, ["query"], 10, fetchImpl),
      searchAnalytics(siteUrl, token, range, ["page"], 10, fetchImpl),
      searchAnalytics(siteUrl, token, range, ["country"], 10, fetchImpl),
      searchAnalytics(siteUrl, token, range, ["device"], 5, fetchImpl),
    ]);
    const daily = byDate.map(searchRow).map((row) => ({ date: row.key, clicks: row.clicks, impressions: row.impressions }));
    const clicks = daily.reduce((sum, row) => sum + row.clicks, 0);
    const impressions = daily.reduce((sum, row) => sum + row.impressions, 0);
    const weightedPosition = byDate.reduce((sum, row) => sum + (row.position || 0) * (row.impressions || 0), 0);
    return {
      status: "ok",
      siteUrl,
      auth: usingOauth ? "google_account" : "service_account",
      totals: {
        clicks,
        impressions,
        ctr: impressions ? clicks / impressions : 0,
        position: impressions ? weightedPosition / impressions : 0,
      },
      daily,
      queries: queries.map(searchRow),
      pages: pages.map(searchRow),
      countries: countries.map(searchRow),
      devices: devices.map(searchRow),
    };
  } catch (error) {
    return { status: "error", siteUrl, canConnect, message: shortError(error) };
  }
}

// ---------- both ----------

export async function collectStats(env, days, fetchImpl = fetch, now = Date.now()) {
  const cached = responseCache.get(days);
  if (cached && now - cached.at < CACHE_MS) return cached.value;
  const range = dateRange(days, now);
  const [cloudflare, searchConsole] = await Promise.all([
    cloudflareStats(env, range, fetchImpl, now),
    searchConsoleStats(env, range, fetchImpl),
  ]);
  const value = { range, generatedAt: new Date(now).toISOString(), cloudflare, searchConsole };
  if (cloudflare.status !== "error" && searchConsole.status !== "error") responseCache.set(days, { at: now, value });
  return value;
}

export function resetStatsCaches() {
  responseCache.clear();
  googleToken = { value: "", expiresAt: 0, account: "" };
}
