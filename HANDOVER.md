# Teak & Tide website: handover for a new Claude chat

The owner (Ashu Kumar Dhakre) speaks Hinglish only. Business decisions, goals and rules are in Claude memory: `/areas/sourcing-agency-business.md` (read it first).

## Where things are
- Live site: https://teakandtidesourcing.com (Cloudflare Pages).
- Site source: GitHub `ziddimindset12-pixel/teaktide-media`, branch **`website`** (static HTML; Cloudflare auto-deploys on push, ~2 min).
- Builder scripts: this branch (**`site-tools`**), folder `seo/`.
- Media for social posts: branch `main` of the same repo.

## Set up in a new session
```
git clone -b website https://github.com/ziddimindset12-pixel/teaktide-media /home/claude/site3
git clone -b site-tools https://github.com/ziddimindset12-pixel/teaktide-media /home/claude/tools && cp -r /home/claude/tools/seo /home/claude/seo
```
The scripts expect the site at `/home/claude/site3` and themselves at `/home/claude/seo`.

## How the site is built
- Every page is a static `index.html` with one `<div data-view="...">` block. `assets/app.js` registers views in `PATHS`, `VIEWS`, `NAV`, `TITLES` (and `POSTS` for blog cards). Product category pages are rendered by `renderProduct()` in app.js (the `GUIDES` map adds "Buyer guides" links).
- Blog posts: content in `seo/posts_v*.py`, built with `build_posts_v2.build()` (template = makhana blog). Latest batch script: `seo/build_v11.py` (posts in `seo/posts_v11.py`; earlier `build_v10.py`, `build_v9.py`, `build_v7.py`; after building run `seo/toolkit/toollinks.py`) (adds FAQ schema from `<details>`, author, cards, sitemap, app.js entries, cache-bust).
- Top-level pages (services, tools): `seo/pages_v6.py` / `pages_v8.py` with `build_v6.py` (template = quality-inspection-india).
- Cache-bust string in all HTML: `?v=YYYYMMDDx`. Bump it when CSS/JS changes.
- Forms POST to `/` and are handled by `functions/index.js` (Cloudflare Function) → Make webhook → Google Sheet "Website Leads". Allowed form names are listed in that file.
- Free checklist PDF: `seo/checklist/checklist.html` → rendered with Playwright to `/India-Supplier-Verification-Checklist.pdf`.

## Deploy
```
cd <clone of website branch> && git add -A && git commit -m "..." && git push origin HEAD:website
gh api repos/ziddimindset12-pixel/teaktide-media/commits/<sha>/check-runs   # wait for "Cloudflare Pages success"
```
Check on a phone width (390px) and desktop before pushing. Verify live pages with the OpenRush `audit_site` tool (WebFetch can't reach the domain).

## Rules that matter for the site
- Titles ≤ 60 chars, descriptions ≤ 155. No fake reviews, clients or claims. Data must be correct (check official sources).
- White theme for site and images; green theme only for videos. India maps show the full official boundary.
- No LinkedIn links. Rate card PDF is never public.
- Pace: 5–7 new pages a week, each with unique, real content (no copy-paste country pages).

## Added 1 Dec 2026
- **Supplier Registration** `/supplier-registration/` (noindex, not in sitemap; in desktop + mobile menu and footer). Builder `seo/toolkit/build_sr.py`. Form name `supplier` (allowed in `functions/index.js`); the Make scenario 8727537 has a router: `form = supplier` → Sheet tab "Supplier Registrations", everything else → "Website Leads".
- **www → non-www**: `functions/_middleware.js` (301).
- **Buyer Toolkit** `/buyer-toolkit/` + 16 tools. Builders in `seo/toolkit/` (they write into `/home/claude/site3`, copy them to `/home/claude/tk`):
  - `common.py` (page template = supplier-verification-checklist page), `tools_common.py` (tool page shell + CSS)
  - `build_hub.py`, `build_pf.py` (/product-finder/), `build_epc.py` (/export-promotion-councils-india/)
  - `t_duty.py`, `t_hs.py` (+ `build_hsdata.py`, `hs_extra.py`, `t_hs_list.py`; data `/assets/hs-codes.json` from `git clone https://github.com/datasets/harmonized-system` into `/home/claude/hsdata/hs`), `t_aql.py`, `t_crop.py`, `t_hol.py`, `t_time.py`, `t_docs.py`, `t_inco.py`, `t_quote.py`, `t_fair.py`
  - `menu2.py` rewrites the "Buyer Toolkit" dropdown (desktop) and expandable item (mobile) on every page — run it after rebuilding pages.
  - `toollinks.py` adds the "Free tools for this" block to guides/service pages (idempotent, marker `<!-- TOOLS -->`). Category pages get tools from `CTOOLS` in `assets/app.js`.
- Header: menu button below 1180 px; compact language icon from 1180 px up.
- Mobile menu order: … FAQ, Supplier Registration, Contact & quote (always last). Checklist is not in the mobile menu (footer + homepage banner only).
- Monthly scheduled task "Teak & Tide toolkit data check (monthly)" (3rd of each month) re-checks duty/FTA/EUDR/fair/holiday facts.

## 2 Dec 2026 — languages completed (11 languages, sitemap 164)
- New country guides: es Chile/Colombia/Peru (lang4a.py), ar Bahrain/Egypt/Jordan (lang4a.py), fr Belgium/Canada/Morocco + de Austria/Switzerland (lang4b.py).
- New languages ko + pl (lang5.py): landing paired with /sourcing-agent-in-india/, guides are solo pages.
- Product guides spices/textiles/leather in es fr de it pt nl ja ar (lang6_*.py using lang_prod.py), paired with /spices/, /textiles/, /leather-goods/.
- Pages with no English twin go through lang_solo.solo() (self hreflang only); list in solo_pages.json.
- After adding pairs to lang_pairs.json always run lang_cluster.py. Footer language list lives in every page (search for lang="pl">Polski).
- Korean pages get word-break:keep-all from lang_common.page().

## 8 Dec 2026 — batch 14 (competitor roadmap P1)
- New service pages (builder `seo/build_v14.py`, content `seo/posts_v14.py`, template = quality-inspection-india with Short answer box, Article + Service + FAQ schema): /buying-house-in-india/, /sourcing-company-in-india/, /factory-audit-india/. Linked from footer "SOURCING IN INDIA" list on every page, services page (#svc-pages) and quality-inspection Related line.
- /quality-inspection-india/ upgraded for pre-shipment inspection (H1, Short answer, #psi-steps section) instead of a duplicate PSI page.
- Guides: /blog/import-from-india-to-mexico/, /blog/fenugreek-seed-suppliers-india/, /blog/coriander-seed-suppliers-india/. Cache-bust ?v=20261208a.
- Roadmap next: P2 Alibaba alternative, China plus one, India vs China service page.

## 11 Dec 2026 — batch 15 (competitor roadmap P2)
- Service pages (builder `seo/build_v15.py`, content `seo/posts_v15.py`, same template as batch 14): /alibaba-alternative-india/, /china-plus-one-sourcing-india/ — footer list, services #svc-pages, sourcing/buying agent pages, and a link block in /blog/sourcing-from-india-vs-china/ (that blog stays the India-vs-China page; no separate service page).
- Guides: /blog/import-from-india-to-brazil/, /blog/import-from-india-to-poland/ (English, solo; pt/pl versions exist but are not hreflang-paired), /blog/raisin-suppliers-india/, /blog/cushion-cover-manufacturers-india/. Cache-bust ?v=20261211a.
- Tables in posts_v15 use a wrapper so the first column wraps on phones (long first-cell labels otherwise push columns off-screen).
- Roadmap next: P3 CBM / container load calculator and landed cost calculator.

## 15 Dec 2026 — batch 16 (list A1 items 1–5)
- New: /indiamart-supplier-verification/ (service template), /blog/moq-indian-suppliers-guide/ (with inline MOQ calculator), /blog/payment-terms-with-indian-suppliers/, /blog/india-vs-vietnam-home-textiles/. Run order: `build_v16.py` → `upgrade_v16.py` → `toolkit/toollinks.py` → `add_toc.py /home/claude/site3`. Cache-bust ?v=20261215a.
- Upgraded by `upgrade_v16.py`: /quality-inspection-india/ (third-party / PSI / QC company terms, AQL table), US tariffs guide (interim deal of 14 Dec 2026: announced, not in force), Malaysia guide (title, trade data, duty averages, worked cost).
- `qa/formtest.py` is now saved here: copy `qa/` to /home/claude/qa. Runs locally, POSTs are intercepted.
- Numbers animate in tool outputs, so wait ~2.5 s in Playwright before reading them.
- US facts to re-check next run: final India–US text and rate; EU–India signing (16 Dec).
- Next: A1 items 6 (India vs Bangladesh), 7 (India vs Turkey), 8 (separate calculator pages), 10 (Canada page).

## 15 Dec 2026 — embeddable duty checker
- Widget `/embed/import-duty-checker/` (noindex, framable by any site: `functions/_middleware.js` drops X-Frame-Options for `/embed/` only) and `/buyer-toolkit/embed/` (copy-paste code). Builder: `seo/toolkit/build_embed.py <site dir>`.
- Duty data now lives ONLY in `/assets/duty-checker.js` (main tool + widget). For fact updates edit that file, change `UPDATED`, bump its `?v=` in `import-duty-checker/` and `embed/import-duty-checker/`. Do not re-run `t_duty.py` (its data is older and it would put the script back inline).

## 18 Dec 2026 — batch 17 (A1 items 6, 7 and part of 8)
- New: /blog/india-vs-bangladesh-apparel/, /blog/india-vs-turkey-rugs-apparel/, /cbm-calculator/, /landed-cost-calculator/ (service template + forms reusing /assets/tools.js; `tool=True` in posts_v17 adds the script). /free-tools/ stays the hub (links to both). Buyer Toolkit menu (menu2.py) and hub cards now point to the new calculator pages. Run order: `build_v17.py` → `upgrade_v17.py` → `toolkit/menu2.py` → `toolkit/toollinks.py` → `add_toc.py`. Cache-bust ?v=20261218a.
- Upgrades: Canada CEPA concluded 12 Dec 2026 (not signed/in force) on /blog/products-to-import-from-india-to-canada-2027/ and /blog/import-from-india-to-canada/ (new titles, FAQ, sources); /blog/best-products-to-import-from-india/ title ≤60 + FAQ.
- Careful: when editing TITLES in app.js, limit the regex to the `var TITLES` line (the same key appears first in PATHS).
- Next: GSM calculator page (/gsm-calculator/), Canada buyer page (A1 item 10), then A2 list.

## 22 Dec 2026 — batch 18 (A1 items 8 + 10 done; A2 item 11 and 12 started)
- New (service template, `posts_v18.py` / `build_v18.py`, per-page Related line via `rel=`): /gsm-calculator/ (uses /assets/tools.js), /unit-price-converter/ (inline script), /rfq-template-indian-suppliers/ (copy button), /sourcing-from-india-for-canadian-buyers/, cluster pages /sourcing-from-jaipur/ and /sourcing-from-panipat/ (Moradabad is already covered by /blog/brass-handicrafts-moradabad/ — upgrade that instead of a new page).
- `upgrade_v18.py`: home page section C1 done (byline under H1, short answer after stats strip, #home-guide block with duty/roles/documents tables, 6 FAQ + FAQPage + WebPage author/dateModified; hero, forms, CTAs untouched); USA 2027 + South Africa CTR titles and depth (`retoc()` drops TOC/ids so add_toc.py rebuilds); crop calendar title; duty-checker.js EU signed 16 Dec / Canada CEPA concluded (UPDATED 22 Dec).
- Toolkit now 19 tools ("All 19 tools →"); menu2.py lists GSM, unit converter, RFQ. Run order: build_v18 → upgrade_v18 → toolkit/menu2.py → toolkit/toollinks.py → add_toc.py. Cache-bust ?v=20261222b.
- Next: section C2 /buying-agent-in-india/; A2 item 11 rest (shipping time estimator, sourcing cost estimator, inspection report template, QC checklists, supplier audit checklist); more cluster pages (Bhadohi, Tiruppur, Agra, Kanpur…).

## 25 Dec 2026 — batch 19 (A2 items 11 and 12)
- New (service template, `posts_v19.py` / `build_v19.py`): /inspection-report-template/ (copy button), /product-qc-checklists/, cluster pages /sourcing-from-bhadohi/, /sourcing-from-tiruppur/, /sourcing-from-agra/, /sourcing-from-kanpur/. Toolkit now 21 tools (menu2.py, toollinks.py, hub cards).
- `upgrade_v19.py`: section C2 /buying-agent-in-india/ DONE (byline + Updated 25 Dec, short answer, step/timeline, payments, regions and duty tables, official links, 6 FAQ + Article/Service schema). Careful: the view regex must end at `id="guides-links"...</section></div>` on that page, otherwise the CTA band and feedback widget get cut. US tariffs CTR title + GTRI 40/53/7% estimate; EU FTA duty cuts CTR title.
- Run order: build_v19 → upgrade_v19 → toolkit/menu2.py → toolkit/toollinks.py → add_toc.py. Cache-bust ?v=20261225b.
- Next: C3 /product-sourcing-india/; A2 item 11 rest (shipping time estimator needs sourced transit data, sourcing cost estimator, supplier audit checklist); more clusters (Saharanpur, Ludhiana, Surat, Kannauj, Kolkata, Moradabad upgrade).

## 29 Dec 2026 — batch 20 (A2 items 11 and 12; C3)
- New (service template, `posts_v20.py` / `build_v20.py`): /supplier-audit-checklist/ (copy button), cluster pages /sourcing-from-jodhpur/, /sourcing-from-saharanpur/, /sourcing-from-ludhiana/, /sourcing-from-surat/, /sourcing-from-kannauj/. "All Indian cluster guides" line on every cluster page. Toolkit now 22 tools; hub cards for inspection report template + QC checklists were missing on /buyer-toolkit/ and are back (card() now checks `tk-card" href=` not just href).
- `upgrade_v20.py`: section C3 /product-sourcing-india/ DONE (byline + Updated 29 Dec, short answer, stage/cost/region tables, rules, IP, official links, 6 FAQ + Article/Service schema; banner + video kept). Malaysia + Mexico guides: CTR titles.
- Run order: build_v20 → upgrade_v20 → toolkit/menu2.py → toolkit/toollinks.py → add_toc.py. Cache-bust ?v=20261229b.
- Next: C4 /quality-inspection-india/; A2 item 11 rest (shipping time estimator with sourced transit data, sourcing cost estimator); clusters Kolkata, Mumbai, Chennai, Bengaluru, Ahmedabad, then Karur, Erode, Unjha…

## 1 Jan 2027 — batch 21 (section D phase 1 starts; C4)
- New (`posts_v21.py` / `build_v21.py`): cluster pages /sourcing-from-khurja/, /sourcing-from-firozabad/ (D3), state page /sourcing-from-rajasthan/ (D2), blog /blog/chickpea-suppliers-india/, /blog/dry-ginger-suppliers-india/ (D1), /blog/import-from-india-to-denmark/ (D4). P.CLUSTERS = the shared "All Indian cluster guides" line (replaces the old one on every cluster page). GUIDES in app.js got chickpeas + dry ginger.
- `upgrade_v21.py`: C4 /quality-inspection-india/ DONE (byline + Updated 1 Jan 2027, short answer, 5-stage table, product-check table, lab vs inspection, EIC/NABL links, payment, mistakes, 6 FAQ + Article/Service; agency names removed). Ireland guide CTR title + FTA status fixed + FAQ; IndiaMART page CTR title.
- Blog list: NO flat cards. After adding posts run `node seo/regen_posts.js /home/claude/site3` (evaluates app.js and rewrites #post-list with renderPostGroups, &amp;-escaped). build_v21 no longer calls add_cards.
- TOC on non-blog pages: `python3 seo/add_toc_pages.py /home/claude/site3 <slug> <slug>…` (add_toc.py only does /blog/).
- Form test lives at site-tools `qa/formtest.py`. Run order: build_v21 → upgrade_v21 → regen_posts.js → toolkit/toollinks.py → add_toc.py → add_toc_pages.py. Cache-bust ?v=20270101a.
- Next: C5 /export-sourcing-agent-india/; D1–D5 phase 1 lists (task prompt), e.g. Varanasi, Mirzapur, Lucknow, Barmer, Bagru & Sanganer; Uttar Pradesh, Gujarat, Tamil Nadu; Norway, Finland; lentils, pigeon peas, millets.
