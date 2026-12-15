// Send every www. request to the main address (no www) with a permanent 301,
// keeping the path and query. All other requests continue as normal.
// Basic security headers added to every response (set here because the
// _headers file does not cover responses that pass through Functions).
const SECURITY_HEADERS = {
  "X-Content-Type-Options": "nosniff",
  "X-Frame-Options": "SAMEORIGIN",
  "Referrer-Policy": "strict-origin-when-cross-origin",
  "Strict-Transport-Security": "max-age=31536000",
  "Permissions-Policy": "camera=(), microphone=(), geolocation=(), payment=()",
};

function withSecurityHeaders(res, embeddable) {
  try {
    const out = new Response(res.body, res);
    for (const [k, v] of Object.entries(SECURITY_HEADERS)) out.headers.set(k, v);
    // /embed/ pages are widgets that other websites show in an iframe.
    if (embeddable) out.headers.delete("X-Frame-Options");
    return out;
  } catch (e) {
    return res;
  }
}

export async function onRequest(context) {
  const embeddable = new URL(context.request.url).pathname.startsWith("/embed/");
  return withSecurityHeaders(await handle(context), embeddable);
}

async function handle(context) {
  const url = new URL(context.request.url);
  if (url.hostname === "www.teakandtidesourcing.com") {
    url.hostname = "teakandtidesourcing.com";
    url.protocol = "https:";
    return Response.redirect(url.toString(), 301);
  }
  // Keep repo-only files (GitHub workflows) off the public site.
  if (url.pathname.startsWith("/.github")) {
    return new Response("Not found", { status: 404 });
  }
  // Naver Search Advisor verification file: serve it directly at the .html path,
  // because Cloudflare Pages would otherwise redirect *.html to the extensionless URL.
  if (url.pathname === "/naver40c5574c6aae2ab4a0b50b41074f5161.html") {
    return new Response("naver-site-verification: naver40c5574c6aae2ab4a0b50b41074f5161.html", {
      headers: { "content-type": "text/html; charset=utf-8" },
    });
  }
  if (url.pathname.startsWith("/assets/") && url.pathname.endsWith(".json")) {
    const res = await context.next();
    const out = new Response(res.body, res);
    out.headers.set("X-Robots-Tag", "noindex");
    return out;
  }
  return context.next();
}
