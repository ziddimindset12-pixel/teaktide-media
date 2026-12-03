// Send every www. request to the main address (no www) with a permanent 301,
// keeping the path and query. All other requests continue as normal.
export async function onRequest(context) {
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
