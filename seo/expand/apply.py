import re, json, html, glob, sys, pathlib
sys.path.insert(0, '/home/claude/exp')
SITE = pathlib.Path('/home/claude/site3')
TODAY = '2026-12-01'
C = {}
for m in ('content_a', 'content_b', 'content_c'):
    C.update(__import__(m).C)

LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)

def strip_foreign_blogposting(h, own_url):
    def rep(m):
        try: d = json.loads(m.group(1))
        except Exception: return m.group(0)
        if d.get('@type') == 'BlogPosting' and d.get('mainEntityOfPage') != own_url:
            return ''
        return m.group(0)
    return LD.sub(rep, h)

GROUPS = {
 'spices': ['turmeric-suppliers-india','cumin-seed-suppliers-india','cardamom-suppliers-india','black-pepper-suppliers-india','red-chilli-suppliers-india','how-to-import-spices-from-india','indian-spices-wholesale-bulk'],
 'agri': ['basmati-rice-exporters-india','moringa-powder-suppliers-india','ashwagandha-supplier-india','psyllium-husk-suppliers-india','henna-powder-suppliers-india','cashew-grades-w180-w240-w320','best-products-to-import-from-india'],
 'leather': ['leather-wallet-belt-manufacturers-india','leather-shoe-manufacturers-india','leather-bag-manufacturers-india','private-label-leather-goods-india'],
 'crafts': ['wooden-handicraft-manufacturers-india','brass-handicrafts-moradabad','incense-stick-manufacturers-india','jute-bag-manufacturers-india','rug-dhurrie-manufacturers-india'],
 'eu': ['import-from-india-to-spain','import-from-india-to-france','import-from-india-to-italy','import-from-india-to-germany','import-from-india-to-netherlands','import-from-india-to-belgium','import-from-india-to-ireland'],
 'apac_me': ['import-from-india-to-malaysia','import-from-india-to-singapore','import-from-india-to-new-zealand','import-from-india-to-japan','import-from-india-to-qatar','import-from-india-to-saudi-arabia'],
}
# cross links: spice/agri pages also get the general guide; country pages get the supplier verification guide
EXTRA = {
 'spices': [('/spices/','Spices we source')],
 'agri': [('/agricultural-products/','Agricultural products we source'),('/herbs/','Herbs we source')],
 'leather': [('/leather-goods/','Leather goods we source')],
 'crafts': [('/handicrafts/','Handicrafts we source')],
 'eu': [('/sourcing-from-india-for-european-buyers/','Sourcing from India for European buyers')],
 'apac_me': [('/sourcing-from-india-for-uae-buyers/','Sourcing from India for UAE buyers')],
}

def crumb(slug):
    h = (SITE/f'blog/{slug}/index.html').read_text()
    m = re.search(r'<div class="crumb">.*?/ <a href="/blog/">Blog</a> / ([^<]+)</div>', h)
    return html.unescape(m.group(1)).strip() if m else slug

def related_block(slug, group):
    items = [s for s in GROUPS[group] if s != slug and (SITE/f'blog/{s}/index.html').exists()]
    links = ''.join(f'<li><a href="/blog/{s}/">{html.escape(crumb(s))}</a></li>' for s in items)
    links += ''.join(f'<li><a href="{u}">{html.escape(t)}</a></li>' for u,t in EXTRA[group])
    links += '<li><a href="/blog/how-to-find-suppliers-in-india/">How to find and verify suppliers in India</a></li>' if slug != 'how-to-find-suppliers-in-india' else ''
    return f'<!-- RELATED --><div class="related-guides" style="margin:26px 0;padding:18px 20px;border-radius:14px;border:1px solid rgba(196,146,74,.45);background:#fff"><strong style="display:block;color:#0c3326;margin-bottom:8px">Related buyer guides</strong><ul style="margin:0;padding-left:18px">{links}</ul></div><!-- /RELATED -->'

changed = []
for f in sorted(glob.glob(str(SITE/'blog/*/index.html'))):
    slug = f.split('/')[-2]
    if slug == 'index.html': continue
    p = pathlib.Path(f); h = p.read_text(); orig = h
    url = f'https://teakandtidesourcing.com/blog/{slug}/'
    if slug != 'how-to-import-makhana-from-india':
        h = strip_foreign_blogposting(h, url)
    group = next((g for g, v in GROUPS.items() if slug in v), None)
    if slug in C:
        c = C[slug]
        assert '<!-- TOOLS -->' in h, slug
        if '<!-- EXPANDED -->' not in h:
            h = h.replace('<!-- TOOLS -->', '<!-- EXPANDED -->' + c['html'] + '    <!-- /EXPANDED -->\n    <!-- TOOLS -->', 1)
            h = re.sub(r'<p class="post-meta">\d+ MIN READ', f'<p class="post-meta">{c["read"]} MIN READ', h, 1)
            add = ''.join(f'<details><summary>{html.escape(q)}</summary><div class="ans"><p>{html.escape(a)}</p></div></details>' for q, a in c['faq'])
            i = h.find('<div class="faq">'); j = h.find('</details></div>', i)
            assert i > 0 and j > 0, slug
            j += len('</details>')
            h = h[:j] + add + h[j:]
            def faqld(m):
                d = json.loads(m.group(1))
                if d.get('@type') == 'FAQPage':
                    for q, a in c['faq']:
                        d['mainEntity'].append({"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}})
                    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(',',':')) + '</script>'
                if d.get('@type') == 'BlogPosting':
                    d['dateModified'] = TODAY
                    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'
                return m.group(0)
            h = LD.sub(faqld, h)
    if group:
        blk = related_block(slug, group)
        if '<!-- RELATED -->' in h:
            h = re.sub(r'<!-- RELATED -->.*?<!-- /RELATED -->', blk, h, 1, flags=re.S)
        else:
            k = h.find('<h2>Frequently asked questions</h2>')
            if k < 0: k = h.find('<div class="cta-inline">')
            h = h[:k] + blk + h[k:]
    if h != orig:
        p.write_text(h); changed.append(slug)

# sitemap lastmod
sp = SITE/'sitemap.xml'; s = sp.read_text()
for slug in C:
    s = re.sub(rf'(<loc>https://teakandtidesourcing.com/blog/{slug}/</loc><lastmod>)[^<]+', rf'\g<1>{TODAY}', s)
sp.write_text(s)
print(len(changed), changed)
