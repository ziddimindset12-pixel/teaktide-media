import re, json, html as H
SITE='/home/claude/site'
def make(slug, view, title, desc, crumb, eyebrow, h1, lead, body_html, faqs, img=None, img_alt='', date='2026-12-31', article_type='Article', extra_ld=None):
    t=open(f'{SITE}/ethical-sourcing-india/index.html',encoding='utf-8').read()
    url=f'https://teakandtidesourcing.com/{slug}/'
    esc=lambda s:H.escape(s,quote=True)
    t=re.sub(r'<title>.*?</title>',f'<title>{esc(title)}</title>',t,1)
    t=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{esc(desc)}">',t,1)
    t=re.sub(r'<meta property="og:title" content="[^"]*">',f'<meta property="og:title" content="{esc(title)}">',t,1)
    t=re.sub(r'<meta property="og:description" content="[^"]*">',f'<meta property="og:description" content="{esc(desc)}">',t,1)
    t=t.replace('https://teakandtidesourcing.com/ethical-sourcing-india/',url)
    t=t.replace('window.PAGE_VIEW="lp-ethical"',f'window.PAGE_VIEW="{view}"')
    if img:
        t=re.sub(r'(twitter:image" content=")[^"]*',lambda m:m.group(1)+img,t,1)
        t=re.sub(r'(og:image" content=")[^"]*',lambda m:m.group(1)+img,t,1)
    # ld+json: keep Organization, replace others
    blocks=re.findall(r'(?s)<script type="application/ld\+json">.*?</script>',t)
    for b in blocks:
        if '"@type":"Organization"' in b or '"@type": "Organization"' in b: continue
        t=t.replace(b,'',1)
    lds=[]
    if faqs: lds.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a)}} for q,a in faqs]})
    lds.append({"@context":"https://schema.org","@type":article_type,"headline":h1,"description":desc,"datePublished":date,"dateModified":date,"mainEntityOfPage":url,
      "author":{"@type":"Person","name":"Ashu Kumar Dhakre","alternateName":["Ashu Dhakre","Ashu Kumar"],"jobTitle":"Founder, Teak & Tide Sourcing","url":"https://about.me/ashudhakre"},
      "publisher":{"@type":"Organization","name":"Teak & Tide Sourcing","url":"https://teakandtidesourcing.com/","logo":{"@type":"ImageObject","url":"https://teakandtidesourcing.com/logo.webp"}}})
    lds.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://teakandtidesourcing.com/"},{"@type":"ListItem","position":2,"name":crumb,"item":url}]})
    if extra_ld: lds+=extra_ld
    ldhtml=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in lds)
    t=t.replace('</head>',ldhtml+'</head>',1)
    # view block
    i=t.find('<div data-view="lp-ethical"'); j=t.find('</div>\n<section class="cta-band"',i)
    if j<0:
        j=t.find('<section class="cta-band"',i); j=t.rfind('</div>',i,j)
    banner=''
    if img:
        banner=f'<section class="block" data-ph-banner style="padding-block:28px 0"><div class="wrap"><figure class="tt-photo" style="margin:0"><img src="{img}" alt="{esc(img_alt)}" loading="lazy" decoding="async" width="1600" height="600" onerror="this.closest(\'section\').remove()"></figure></div></section>'
    faqhtml=''
    if faqs:
        faqhtml='<h2>Frequently asked questions</h2>'+''.join(f'<details><summary>{esc(q)}</summary><div class="ans"><p>{a}</p></div></details>' for q,a in faqs)
    view_html=f'''<div data-view="{view}" class="on">
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">Home</a> / {esc(crumb)}</div><span class="eyebrow">{esc(eyebrow)}</span><h1>{esc(h1)}</h1><p>{lead}</p></div></section>
  {banner}
  <section class="block"><div class="wrap article">
{body_html}
{faqhtml}
    <div class="cta-inline"><strong>Sourcing from India?</strong><p>Tell us the product, quantity and destination. We reply within one working day.</p><div class="actions" style="margin-top:0"><a class="btn btn-green" href="/contact/">Get a quote</a><a class="btn btn-ghost" href="https://wa.me/917042367845?text=Hello%20Teak%20%26%20Tide%2C%20I%20would%20like%20to%20source%20a%20product%20from%20India." target="_blank" rel="noopener">WhatsApp us</a></div></div>
  </div></section>
'''
    t=t[:i]+view_html+t[j:]
    import os; os.makedirs(f'{SITE}/{slug}',exist_ok=True)
    open(f'{SITE}/{slug}/index.html','w',encoding='utf-8').write(t)
    return t
def register(view, path, title, nav=''):
    p=f'{SITE}/assets/app.js'; s=open(p,encoding='utf-8').read()
    if f'"{view}":' in s.split('var VIEWS')[0]: return
    s=s.replace('var PATHS = {',f'var PATHS = {{"{view}": "{path}", ',1)
    s=s.replace('var VIEWS = [',f'var VIEWS = ["{view}", ',1)
    s=s.replace('var NAV = {',f'var NAV = {{ "{view}": "{nav}", ',1)
    s=s.replace('var TITLES = {',f'var TITLES = {{ "{view}": {json.dumps(title)}, ',1)
    open(p,'w',encoding='utf-8').write(s)
def sitemap(path, date='2026-12-31'):
    p=f'{SITE}/sitemap.xml'; s=open(p,encoding='utf-8').read()
    loc=f'https://teakandtidesourcing.com{path}'
    if loc+'<' in s: return
    s=s.replace('</urlset>',f'<url><loc>{loc}</loc><lastmod>{date}</lastmod></url>\n</urlset>')
    open(p,'w',encoding='utf-8').write(s)
