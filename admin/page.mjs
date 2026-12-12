// The admin page, stylesheet and script. They live outside public/ so the
// static asset binding can never serve them; only the Worker does, after the
// Access check in admin/index.mjs.

export const adminHtml = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Admin · OnDevice</title>
<link rel="stylesheet" href="/admin/admin.css?v=2">
<script src="/admin/admin.js?v=2" defer></script>
</head>
<body>
<header class="bar">
  <div class="wrap bar__row">
    <p class="brand"><span class="dot" aria-hidden="true"></span>OnDevice <span class="label">/ admin</span></p>
    <nav class="range" aria-label="Date range">
      <button type="button" data-days="7">7 days</button>
      <button type="button" data-days="28" aria-pressed="true">28 days</button>
      <button type="button" data-days="90">90 days</button>
    </nav>
    <p class="who"><span class="label" id="who"></span> <a href="/cdn-cgi/access/logout">Sign out</a></p>
  </div>
</header>
<main class="wrap">
  <p class="label status" id="status" role="status">Loading…</p>

  <section class="sheet" id="cf" aria-labelledby="cf-title">
    <header class="sheet__head">
      <h2 id="cf-title">Visitors</h2>
      <p class="label">Cloudflare · every visit the site served</p>
    </header>
    <div class="sheet__body" data-slot="body"></div>
  </section>

  <section class="sheet" id="gsc" aria-labelledby="gsc-title">
    <header class="sheet__head">
      <h2 id="gsc-title">Google Search</h2>
      <p class="label">Search Console · searches that led to the site, 2–3 days behind</p>
    </header>
    <div class="sheet__body" data-slot="body"></div>
  </section>
</main>
</body>
</html>
`;

export const adminCss = `@font-face { font-family: "Inter"; font-weight: 400 700; font-display: swap; src: url("/assets/fonts/inter-latin.woff2") format("woff2"); }
:root {
  --black: #0a0a0a; --black-2: #141414; --black-3: #1d1d1d; --line-d: #2b2b2b; --muted-d: #a3a3a3;
  --paper: #ecebe6; --paper-2: #e2e1db; --line-l: #cdccc5; --ink: #111; --muted-l: #57564f;
  --accent: #ff4a1c; --c-las: #4a86ff; --c-core: #22c07a;
  --sans: "Inter", ui-sans-serif, system-ui, -apple-system, sans-serif;
  --mono: ui-monospace, "SF Mono", SFMono-Regular, Menlo, Consolas, monospace;
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--black); color: #fff; font: 400 16px/1.5 var(--sans); }
a { color: inherit; }
.wrap { width: min(1180px, 100% - 40px); margin-inline: auto; }
.label { font: 500 12px/1.4 var(--mono); letter-spacing: .06em; text-transform: uppercase; color: var(--muted-d); margin: 0; }
.bar { border-bottom: 1px solid var(--line-d); position: sticky; top: 0; background: rgba(10,10,10,.92); backdrop-filter: blur(8px); z-index: 2; }
.bar__row { display: flex; flex-wrap: wrap; gap: 12px 24px; align-items: center; justify-content: space-between; padding: 14px 0; }
.brand { margin: 0; font-weight: 600; display: flex; align-items: center; gap: 10px; }
.dot { width: 9px; height: 9px; border-radius: 50%; background: var(--accent); box-shadow: 0 0 0 4px rgba(255,74,28,.18); }
.range { display: flex; gap: 6px; }
.range button { font: 500 13px var(--mono); color: var(--muted-d); background: var(--black-2); border: 1px solid var(--line-d); border-radius: 999px; padding: 6px 12px; cursor: pointer; }
.range button[aria-pressed="true"] { color: #fff; border-color: var(--accent); }
.who { margin: 0; font-size: 14px; display: flex; gap: 12px; align-items: center; }
.status { margin: 28px 0 16px; }
.sheet { background: var(--paper); color: var(--ink); border-radius: 22px; margin: 0 0 28px; overflow: hidden; }
.sheet .label { color: var(--muted-l); }
.sheet__head { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 8px 20px; padding: 22px 26px 0; }
.sheet__head h2 { margin: 0; font-size: 26px; letter-spacing: -.02em; }
.sheet__body { padding: 18px 26px 26px; }
.kpis { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 1px; background: var(--line-l); border: 1px solid var(--line-l); border-radius: 14px; overflow: hidden; }
.kpi { background: var(--paper); padding: 14px 16px; }
.kpi__value { font-size: 30px; font-weight: 650; letter-spacing: -.03em; margin: 4px 0 0; font-variant-numeric: tabular-nums; }
.chart { margin: 22px 0 6px; }
.chart svg { width: 100%; height: 180px; display: block; }
.chart .axis { font: 11px var(--mono); fill: var(--muted-l); }
.legend { display: flex; gap: 16px; margin: 6px 0 0; }
.legend span::before { content: ""; display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 6px; background: var(--c); vertical-align: -1px; }
.tables { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 22px; margin-top: 22px; }
table { width: 100%; border-collapse: collapse; font-size: 14px; }
caption { text-align: left; padding-bottom: 8px; }
th, td { text-align: left; padding: 7px 0; border-bottom: 1px solid var(--line-l); vertical-align: top; }
th { font: 500 11px var(--mono); text-transform: uppercase; letter-spacing: .06em; color: var(--muted-l); }
td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; padding-left: 12px; white-space: nowrap; }
td.key { word-break: break-word; }
.note { background: var(--paper-2); border-radius: 12px; padding: 14px 16px; margin: 0; font-size: 15px; }
.note code { font: 13px var(--mono); }
.empty { color: var(--muted-l); font-size: 14px; margin: 0; }
.note a, .sheet__body a { color: var(--ink); font-weight: 600; }
.sheet--first { margin-top: 28px; }
.token { width: 100%; font: 13px var(--mono); padding: 10px; border: 1px solid var(--line-l); border-radius: 10px; background: #fff; color: var(--ink); resize: none; }
@media (prefers-reduced-motion: no-preference) { .sheet { animation: rise .5s cubic-bezier(.22,1,.36,1) both; } @keyframes rise { from { opacity: 0; transform: translateY(8px); } } }
`;

export const adminJs = `"use strict";
(function () {
  const statusEl = document.getElementById("status");
  const whoEl = document.getElementById("who");
  const buttons = Array.from(document.querySelectorAll(".range button"));
  const SVG = "http://www.w3.org/2000/svg";
  const number = new Intl.NumberFormat("en");
  const compact = new Intl.NumberFormat("en", { notation: "compact", maximumFractionDigits: 1 });
  const percent = new Intl.NumberFormat("en", { style: "percent", maximumFractionDigits: 1 });
  const regionNames = typeof Intl.DisplayNames === "function" ? new Intl.DisplayNames(["en"], { type: "region" }) : null;
  const alpha3 = { usa: "US", tur: "TR", chn: "CN", deu: "DE", gbr: "GB", ind: "IN", fra: "FR", jpn: "JP", can: "CA", bra: "BR", rus: "RU", kor: "KR", nld: "NL", esp: "ES", ita: "IT", aus: "AU", twn: "TW", hkg: "HK", sgp: "SG", pol: "PL", swe: "SE", che: "CH", idn: "ID", vnm: "VN", mex: "MX", ukr: "UA", aut: "AT", bel: "BE", isr: "IL", are: "AE", sau: "SA", irn: "IR", pak: "PK", egy: "EG", nga: "NG", zaf: "ZA", arg: "AR", phl: "PH", tha: "TH", mys: "MY", nor: "NO", dnk: "DK", fin: "FI", prt: "PT", grc: "GR", cze: "CZ", rou: "RO", hun: "HU", irl: "IE", nzl: "NZ" };

  function el(tag, attrs, children) {
    const node = document.createElement(tag);
    // The page's CSP blocks style attributes, so custom properties go through CSSOM.
    for (const [key, value] of Object.entries(attrs || {})) {
      if (key === "style") value.split(";").filter(Boolean).forEach((rule) => { const [p, v] = rule.split(":"); node.style.setProperty(p.trim(), v.trim()); });
      else node.setAttribute(key, value);
    }
    for (const child of [].concat(children || [])) node.append(child instanceof Node ? child : document.createTextNode(String(child)));
    return node;
  }

  function country(code) {
    if (!code) return "Unknown";
    const two = code.length === 3 ? alpha3[code.toLowerCase()] : code.toUpperCase();
    if (regionNames && two && /^[A-Z]{2}$/.test(two)) { try { return regionNames.of(two); } catch (e) {} }
    return code.toUpperCase();
  }

  function kpis(items) {
    return el("div", { class: "kpis" }, items.map(([label, value]) =>
      el("div", { class: "kpi" }, [el("p", { class: "label" }, label), el("p", { class: "kpi__value" }, value)])));
  }

  function table(caption, columns, rows) {
    const head = el("tr", {}, columns.map((c) => el("th", { class: c.num ? "num" : "", scope: "col" }, c.label)));
    const body = rows.length
      ? rows.map((row) => el("tr", {}, columns.map((c) => el("td", { class: c.num ? "num" : "key" }, c.value(row)))))
      : [el("tr", {}, el("td", { colspan: String(columns.length), class: "key" }, "No data yet"))];
    return el("table", {}, [el("caption", { class: "label" }, caption), el("thead", {}, head), el("tbody", {}, body)]);
  }

  // Two series on one chart: bars for the first, a line for the second, each on its own scale.
  function chart(daily, bar, line) {
    const width = 1000, height = 180, pad = 22;
    const svg = document.createElementNS(SVG, "svg");
    svg.setAttribute("viewBox", "0 0 " + width + " " + height);
    svg.setAttribute("preserveAspectRatio", "none");
    svg.setAttribute("role", "img");
    svg.setAttribute("aria-label", bar.label + " and " + line.label + " per day");
    if (!daily.length) return el("div", { class: "chart" }, el("p", { class: "empty" }, "No daily data yet"));
    const maxBar = Math.max(1, ...daily.map((d) => d[bar.key]));
    const maxLine = Math.max(1, ...daily.map((d) => d[line.key]));
    const step = (width - pad * 2) / daily.length;
    const y = (value, max) => height - pad - (value / max) * (height - pad * 2);
    daily.forEach((d, i) => {
      const rect = document.createElementNS(SVG, "rect");
      rect.setAttribute("x", String(pad + i * step + step * 0.15));
      rect.setAttribute("width", String(Math.max(1, step * 0.7)));
      rect.setAttribute("y", String(y(d[bar.key], maxBar)));
      rect.setAttribute("height", String(height - pad - y(d[bar.key], maxBar)));
      rect.setAttribute("rx", "2");
      rect.setAttribute("fill", bar.color);
      const title = document.createElementNS(SVG, "title");
      title.textContent = d.date + ": " + number.format(d[bar.key]) + " " + bar.label.toLowerCase() + ", " + number.format(d[line.key]) + " " + line.label.toLowerCase();
      rect.append(title);
      svg.append(rect);
    });
    const path = document.createElementNS(SVG, "polyline");
    path.setAttribute("points", daily.map((d, i) => (pad + i * step + step / 2) + "," + y(d[line.key], maxLine)).join(" "));
    path.setAttribute("fill", "none");
    path.setAttribute("stroke", line.color);
    path.setAttribute("stroke-width", "2.5");
    path.setAttribute("vector-effect", "non-scaling-stroke");
    svg.append(path);
    [[0, daily[0].date], [daily.length - 1, daily[daily.length - 1].date]].forEach(([i, label], n) => {
      const text = document.createElementNS(SVG, "text");
      text.setAttribute("class", "axis");
      text.setAttribute("x", String(n ? width - pad : pad));
      text.setAttribute("y", String(height - 4));
      text.setAttribute("text-anchor", n ? "end" : "start");
      text.textContent = label;
      svg.append(text);
    });
    const legend = el("p", { class: "legend label" }, [
      el("span", { style: "--c:" + bar.color }, bar.label),
      el("span", { style: "--c:" + line.color }, line.label),
    ]);
    return el("div", { class: "chart" }, [svg, legend]);
  }

  function note(source, data) {
    const connectLink = source === "gsc" && data.canConnect
      ? [" ", el("a", { href: "/admin/google/connect" }, "Connect your Google account")]
      : [];
    if (data.status === "not_configured") {
      const text = source === "cf"
        ? ["Not connected yet. Add the ", el("code", {}, "CF_ZONE_ID"), " and ", el("code", {}, "CF_API_TOKEN"), " secrets to the ondevice Worker."]
        : data.canConnect
          ? ["Not connected yet."].concat(connectLink)
          : ["Not connected yet. Add the ", el("code", {}, "GSC_OAUTH_CLIENT_ID"), " and ", el("code", {}, "GSC_OAUTH_CLIENT_SECRET"), " secrets to the ondevice Worker, then connect your Google account here."];
      return el("p", { class: "note" }, text);
    }
    return el("p", { class: "note" }, ["Couldn't load this data: ", data.message || "unknown error", "."].concat(connectLink));
  }

  function renderCloudflare(data) {
    const body = document.querySelector("#cf [data-slot=body]");
    body.replaceChildren();
    if (data.status !== "ok") { body.append(note("cf", data)); return; }
    const t = data.totals;
    body.append(kpis([
      ["Unique visitors", compact.format(t.uniques)],
      ["Page views", compact.format(t.pageViews)],
      ["Requests", compact.format(t.requests)],
      ["Data served", compact.format(t.bytes / 1e9) + " GB"],
    ]));
    body.append(chart(data.daily, { key: "pageViews", label: "Page views", color: "#ff4a1c" }, { key: "uniques", label: "Visitors", color: "#111111" }));
    const pages = data.topPages.status === "ok"
      ? table("Top pages · last 24 hours", [
          { label: "Page", value: (r) => r.path },
          { label: "Views", num: true, value: (r) => number.format(r.views) },
        ], data.topPages.rows)
      : el("p", { class: "empty" }, "Top pages aren't available: " + (data.topPages.message || ""));
    body.append(el("div", { class: "tables" }, [
      table("Countries · requests", [
        { label: "Country", value: (r) => country(r.code) },
        { label: "Requests", num: true, value: (r) => number.format(r.requests) },
      ], data.countries),
      pages,
    ]));
  }

  function renderSearch(data) {
    const body = document.querySelector("#gsc [data-slot=body]");
    body.replaceChildren();
    if (data.status !== "ok") { body.append(note("gsc", data)); return; }
    const t = data.totals;
    body.append(kpis([
      ["Clicks", compact.format(t.clicks)],
      ["Impressions", compact.format(t.impressions)],
      ["Click rate", percent.format(t.ctr)],
      ["Avg. position", t.position ? t.position.toFixed(1) : "–"],
    ]));
    body.append(chart(data.daily, { key: "impressions", label: "Impressions", color: "#4a86ff" }, { key: "clicks", label: "Clicks", color: "#111111" }));
    const searchColumns = (keyLabel, format) => [
      { label: keyLabel, value: (r) => format ? format(r.key) : r.key },
      { label: "Clicks", num: true, value: (r) => number.format(r.clicks) },
      { label: "Impr.", num: true, value: (r) => number.format(r.impressions) },
      { label: "Pos.", num: true, value: (r) => r.position.toFixed(1) },
    ];
    const pagePath = (value) => { try { const u = new URL(value); return u.pathname + u.search; } catch (e) { return value; } };
    body.append(el("div", { class: "tables" }, [
      table("Top searches", searchColumns("Search"), data.queries),
      table("Top pages", searchColumns("Page", pagePath), data.pages),
      table("Countries", searchColumns("Country", country), data.countries),
      table("Devices", searchColumns("Device", (v) => v.charAt(0) + v.slice(1).toLowerCase()), data.devices),
    ]));
  }

  let current = 0;
  async function load(days) {
    const request = ++current;
    buttons.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.days === String(days))));
    statusEl.textContent = "Loading the last " + days + " days…";
    try {
      const response = await fetch("/admin/api/stats?days=" + days, { credentials: "same-origin", headers: { Accept: "application/json" } });
      if (!response.ok) throw new Error("HTTP " + response.status);
      const data = await response.json();
      if (request !== current) return;
      whoEl.textContent = data.viewer || "";
      renderCloudflare(data.cloudflare);
      renderSearch(data.searchConsole);
      statusEl.textContent = data.range.since + " to " + data.range.until + " · updated " + new Date(data.generatedAt).toLocaleTimeString();
    } catch (error) {
      if (request !== current) return;
      statusEl.textContent = "Couldn't load the statistics (" + error.message + "). Reload the page to sign in again.";
    }
  }

  buttons.forEach((b) => b.addEventListener("click", () => load(Number(b.dataset.days))));
  load(28);
})();
`;
