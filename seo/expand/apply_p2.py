import re,json,html,sys
sys.path.insert(0,'/home/claude/exp')
from content_p2 import P
LDQ=lambda faq: '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},ensure_ascii=False)+'</script>'
def faqhtml(faq): return '<h2>Frequently asked questions</h2><div class="faq">'+''.join(f'<details><summary>{html.escape(q)}</summary><div class="ans"><p>{html.escape(a)}</p></div></details>' for q,a in faq)+'</div>'
def relhtml(rel): return '<!-- RELATED --><div class="related-guides" style="margin:26px 0;padding:18px 20px;border-radius:14px;border:1px solid rgba(196,146,74,.45);background:#fff"><strong style="display:block;color:#0c3326;margin-bottom:8px">Related buyer guides</strong><ul style="margin:0;padding-left:18px">'+''.join(f'<li><a href="{u}">{html.escape(t)}</a></li>' for u,t in rel)+'</ul></div><!-- /RELATED -->'
app=open('assets/app.js').read().split('\n'); ti=next(k for k,l in enumerate(app) if l.startswith('var TITLES'))
for p,c in P.items():
    f=p+'/index.html'; s=open(f).read()
    t,d=c['title'],c['desc']; assert len(t)<=62 and len(d)<=158,(p,len(t),len(d))
    te,de=html.escape(t,quote=True),html.escape(d,quote=True)
    s=re.sub(r'<title>[^<]*</title>',f'<title>{te}</title>',s,count=1)
    s=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m.group(1)+de,s,count=1)
    for k in ('og:title','twitter:title'): s=re.sub(rf'(<meta (?:property|name)="{k}" content=")[^"]*',lambda m:m.group(1)+te,s)
    for k in ('og:description','twitter:description'): s=re.sub(rf'(<meta (?:property|name)="{k}" content=")[^"]*',lambda m:m.group(1)+de,s)
    if c['kind'] in ('cat','blog') and '<!-- P2 -->' not in s:
        body=c['html']
        if c['kind']=='cat':
            block='<!-- P2 --><section class="block"><div class="wrap article">'+body+(relhtml(c['related']) if c['related'] else '')+faqhtml(c['faq'])+'</div></section><!-- /P2 -->'
            k=s.find('<section class="cta-band"'); assert k>0; s=s[:k]+block+s[k:]
        else:
            assert '<!-- TOOLS -->' in s
            s=s.replace('<!-- TOOLS -->','<!-- P2 -->'+body+'<!-- /P2 -->\n    <!-- TOOLS -->',1)
            add=''
            if c['related'] and '<!-- RELATED -->' not in s: add+=relhtml(c['related'])
            add+=faqhtml(c['faq'])
            k=s.find('<div class="cta-inline">',s.find('<!-- TOOLS -->')); assert k>0
            s=s[:k]+add+s[k:]
        s=s.replace('</head>',LDQ(c['faq'])+'</head>',1)
    open(f,'w').write(s)
    v=re.search(r'window\.PAGE_VIEW\s*=\s*"([^"]+)"',s).group(1)
    L=app[ti]; L,n=re.subn(rf'((?:"{re.escape(v)}"|(?<![\w-]){re.escape(v)})\s*:\s*)"(?:[^"\\]|\\.)*"',lambda m:m.group(1)+json.dumps(t),L); app[ti]=L
    print(p,v,'js',n)
open('assets/app.js','w').write('\n'.join(app))
sp=open('sitemap.xml').read()
for p in P: sp=re.sub(rf'(<loc>https://teakandtidesourcing.com/{re.escape(p)}/</loc><lastmod>)[^<]+',r'\g<1>2026-12-02',sp)
open('sitemap.xml','w').write(sp)
