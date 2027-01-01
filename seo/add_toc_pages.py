"""Add a 'Table of contents' box and heading ids to blog guides (idempotent)."""
import re,glob,sys,html
root=sys.argv[1]
_js=open(root+'/assets/app.js',encoding='utf-8').read()
RESERVED=set(re.findall(r'"([a-z0-9-]+)"',_js))
def slug(t):
    t=html.unescape(re.sub(r'<[^>]+>','',t)).lower()
    t=re.sub(r'[^a-z0-9]+','-',t).strip('-')
    return t[:60].rstrip('-') or 'section'
TOC_STYLE='margin:0 0 26px;padding:14px 18px;border:1px solid rgba(12,51,38,.14);border-radius:10px;background:#fff;line-height:1.7'
changed=0
for f in [root+"/"+p+"/index.html" for p in sys.argv[2:]]:
    s=open(f,encoding="utf-8").read()
    if 'class="toc-box"' in s: continue
    a=s.find('<div class="wrap article">')
    if a<0: continue
    b=s.find('</section>',a)
    body=s[a:b]
    heads=list(re.finditer(r'<h2>(.*?)</h2>',body))
    if len(heads)<3: continue
    used=set(); items=[]
    def rep(m):
        txt=m.group(1); sl=slug(txt)
        if sl in RESERVED: sl=sl+'-section'
        base=sl; i=2
        while sl in used: sl=f"{base}-{i}"; i+=1
        used.add(sl); items.append((sl,re.sub(r'<[^>]+>','',txt)))
        return f'<h2 id="{sl}">{txt}</h2>'
    body2=re.sub(r'<h2>(.*?)</h2>',rep,body)
    lis=''.join(f'<li><a href="#{sl}">{t}</a></li>' for sl,t in items)
    toc=f'<nav class="toc-box" aria-label="Table of contents" style="{TOC_STYLE}"><strong style="display:block;color:#0c3326;margin-bottom:4px">Table of contents</strong><ol style="margin:0;padding-left:20px">{lis}</ol></nav>'
    m=re.search(r'<div class="short-answer"[^>]*>.*?</div>',body2,re.S)
    if m: body2=body2[:m.end()]+"\n    "+toc+body2[m.end():]
    else:
        m=re.search(r'<p class="post-meta">.*?</p>',body2,re.S)
        if not m: continue
        body2=body2[:m.end()]+"\n    "+toc+body2[m.end():]
    s=s[:a]+body2+s[b:]
    open(f,"w",encoding="utf-8").write(s); changed+=1
print("pages updated:",changed)
