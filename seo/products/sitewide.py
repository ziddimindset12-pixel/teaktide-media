import os,re,html,sys
sys.path.insert(0,'/home/claude/build')
from i18n import K,T
SITE='/home/claude/site'
E=lambda s:html.escape(s,quote=False)
def tr(lang,s):
    if lang not in T: return s
    i=K.index(s); return T[lang][i]
stats={'nav':0,'mob':0,'foot':0,'copy':0,'trans':0}
for root,d,fs in os.walk(SITE):
    if '/.git' in root: continue
    for f in fs:
        if not f.endswith('.html'): continue
        p=os.path.join(root,f); t=open(p,encoding='utf-8').read(); o=t
        m=re.search(r'<html lang="([a-zA-Z-]+)"',t); lang=(m.group(1) if m else 'en')[:2]
        L=lambda s:E(tr(lang,s))
        # desktop nav
        def nav(m):
            on = bool(m.group(1)) or bool(m.group(2))
            stats['nav']+=1
            return f'<details class="nav-dd{" tk-on" if on else ""}"><summary>{L("Resources")}</summary><div class="nav-dd-menu"><a href="/blog/">{L("Buyer guides & blog")}</a><a href="/press/">{L("Press & media")}</a>'
        t=re.sub(r'<a href="/blog/"( aria-current="page")?>Guides</a>\s*<details class="nav-dd( tk-on)?"><summary>Buyer Toolkit</summary><div class="nav-dd-menu">',nav,t)
        def mob(m):
            stats['mob']+=1
            return f'<details class="m-dd"><summary>{L("Resources")}</summary><div class="m-dd-menu"><a href="/blog/">{L("Buyer guides & blog")}</a><a href="/press/">{L("Press & media")}</a>'
        t=re.sub(r'<a href="/blog/"( aria-current="page")?>Buyer guides &amp; blog</a>\s*<details class="m-dd"><summary>Buyer Toolkit</summary><div class="m-dd-menu">',mob,t)
        # footer company list
        if '<li><a href="/reviews/">Reviews &amp; ratings</a></li>' in t and 'href="/press/">Press' not in t.split('<footer')[-1]:
            t=t.replace('<li><a href="/reviews/">Reviews &amp; ratings</a></li>','<li><a href="/reviews/">Reviews &amp; ratings</a></li><li><a href="/press/">Press &amp; media</a></li><li><a href="/supplier-code-of-conduct/">Supplier code of conduct</a></li>',1); stats['foot']+=1
        if '© 2026 <span id="legal-name">' in t: t=t.replace('© 2026 <span id="legal-name">','© 2027 <span id="legal-name">'); stats['copy']+=1
        # translate header + footer for language pages
        if lang in T:
            def tx(seg):
                for k in sorted(K,key=len,reverse=True):
                    ek=E(k); seg=re.sub(r'>(\s*)'+re.escape(ek)+r'(\s*)<',lambda m:'>'+m.group(1)+L(k)+m.group(2)+'<',seg)
                return seg
            hs=t.find('<header'); he=t.find('</header>',hs)
            if hs>=0 and he>hs: t=t[:hs]+tx(t[hs:he])+t[he:]
            fs_=t.find('<footer'); fe=t.find('</footer>',fs_)
            if fs_>=0 and fe>fs_: t=t[:fs_]+tx(t[fs_:fe])+t[fe:]
            stats['trans']+=1
        if t!=o: open(p,'w',encoding='utf-8').write(t)
print(stats)
