// Send every www. request to the main address (no www) with a permanent 301,
// keeping the path and query. All other requests continue as normal.
export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (url.hostname === "www.teakandtidesourcing.com") {
    url.hostname = "teakandtidesourcing.com";
    url.protocol = "https:";
    return Response.redirect(url.toString(), 301);
  }
  return context.next();
}
