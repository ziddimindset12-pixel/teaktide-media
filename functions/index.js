// Cloudflare Pages Function: receives the site's form POSTs (quote, feedback,
// product-search-miss, checklist, supplier, partner) that used to go to Netlify Forms, and forwards them to
// the Make webhook. GET requests to "/" are not handled here and fall through
// to the static homepage.
// The Make webhook address is kept in the Cloudflare secret MAKE_HOOK
// (Pages project settings > Variables and secrets), never in this file.
const FORMS = new Set(["quote", "feedback", "product-search-miss", "checklist", "supplier", "partner"]);

export async function onRequestPost({ request, env }) {
  const HOOK = env && env.MAKE_HOOK;
  if (!HOOK) return new Response("Form service not configured", { status: 500 });
  try {
    const raw = await request.text();
    if (raw.length > 20000) return new Response("Too large", { status: 413 });
    const params = new URLSearchParams(raw);
    const data = {};
    for (const [k, v] of params) data[k] = String(v).slice(0, 4000);
    const form = data["form-name"];
    if (!FORMS.has(form)) return new Response("Unknown form", { status: 400 });
    if (data["bot-field"]) return new Response("OK", { status: 200 });
    const payload = {
      form,
      fields: data,
      received_at: new Date().toISOString(),
      visitor_country: request.headers.get("cf-ipcountry") || "",
      referer: request.headers.get("referer") || "",
      user_agent: (request.headers.get("user-agent") || "").slice(0, 300),
    };
    const r = await fetch(HOOK, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    return new Response(r.ok ? "OK" : "Queued", { status: 200 });
  } catch (e) {
    return new Response("Error", { status: 500 });
  }
}
