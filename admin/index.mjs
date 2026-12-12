import { accessConfig, verifyAccess } from "./auth.mjs";
import { collectStats } from "./stats.mjs";
import { adminCss, adminHtml, adminJs } from "./page.mjs";
import { callback, clearStateCookie, connect, oauthClient, page } from "./google.mjs";

const ALLOWED_DAYS = new Set([7, 28, 90]);

const baseHeaders = {
  "Cache-Control": "no-store",
  "X-Robots-Tag": "noindex, nofollow",
  "X-Frame-Options": "DENY",
  "X-Content-Type-Options": "nosniff",
  "Referrer-Policy": "no-referrer",
  "Content-Security-Policy":
    "default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'",
};

function respond(body, status, contentType, extra = {}) {
  return new Response(body, { status, headers: { ...baseHeaders, "Content-Type": contentType, ...extra } });
}

const notFound = () => respond("Not found", 404, "text/plain; charset=utf-8");

export function isAdminPath(pathname) {
  return pathname === "/admin" || pathname.startsWith("/admin/");
}

export async function handleAdmin(request, env, fetchImpl = fetch) {
  const url = new URL(request.url);

  // Closed unless Access is configured; answer like any missing page.
  const config = accessConfig(env);
  if (!config) return notFound();

  const viewer = await verifyAccess(request, config, fetchImpl);
  if (!viewer) return respond("Sign-in required", 403, "text/plain; charset=utf-8");

  if (request.method !== "GET" && request.method !== "HEAD") {
    return respond("Method not allowed", 405, "text/plain; charset=utf-8", { Allow: "GET, HEAD" });
  }

  switch (url.pathname) {
    case "/admin":
      return new Response(null, { status: 308, headers: { ...baseHeaders, Location: "/admin/" } });
    case "/admin/":
      return respond(adminHtml, 200, "text/html; charset=utf-8");
    case "/admin/admin.css":
      return respond(adminCss, 200, "text/css; charset=utf-8");
    case "/admin/admin.js":
      return respond(adminJs, 200, "text/javascript; charset=utf-8");
    case "/admin/google/connect": {
      const client = oauthClient(env);
      if (!client) return respond(page("Google sign-in isn't set up", `<p class="note">Add the GSC_OAUTH_CLIENT_ID and GSC_OAUTH_CLIENT_SECRET secrets to the ondevice Worker first.</p>`), 404, "text/html; charset=utf-8");
      const { location, cookie } = connect(url, client);
      return new Response(null, { status: 302, headers: { ...baseHeaders, Location: location, "Set-Cookie": cookie } });
    }
    case "/admin/google/callback": {
      const client = oauthClient(env);
      if (!client) return notFound();
      const result = await callback(request, url, client, fetchImpl);
      return respond(result.html, result.status, "text/html; charset=utf-8", { "Set-Cookie": clearStateCookie });
    }
    case "/admin/api/stats": {
      const days = Number(url.searchParams.get("days") || 28);
      if (!ALLOWED_DAYS.has(days)) return respond(JSON.stringify({ error: "days must be 7, 28 or 90" }), 400, "application/json");
      const stats = await collectStats(env, days, fetchImpl);
      return respond(JSON.stringify({ viewer, ...stats }), 200, "application/json");
    }
    default:
      return notFound();
  }
}
