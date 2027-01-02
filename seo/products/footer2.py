import os,re
H={'en':('RESOURCES','WORK WITH US','LANGUAGES'),'de':('RESSOURCEN','ZUSAMMENARBEIT','SPRACHEN'),'fr':('RESSOURCES','TRAVAILLER AVEC NOUS','LANGUES'),'es':('RECURSOS','TRABAJE CON NOSOTROS','IDIOMAS'),'it':('RISORSE','COLLABORA CON NOI','LINGUE'),'pt':('RECURSOS','TRABALHE CONNOSCO','IDIOMAS'),'nl':('BRONNEN','SAMENWERKEN','TALEN'),'pl':('ZASOBY','WSPÓŁPRACA','JĘZYKI'),'ja':('資料・ツール','パートナー・サプライヤー','言語'),'ko':('자료 · 도구','협업','언어'),'ar':('الموارد','اعمل معنا','اللغات')}
COMP=['/about/','/how-it-works/','/services/','/case-study/','/reviews/','/press/','/Teak-and-Tide-Company-Profile.pdf']
RES=['/blog/','/faq/','/buyer-toolkit/','/free-tools/','/glossary/','/supplier-verification-checklist/']
WORK=['/partner-program/','/supplier-registration/','/supplier-code-of-conduct/']
LEGAL=['/privacy-policy/','/terms/']
n=0;skip=[]
for root,d,fs in os.walk('.'):
    if '.git' in root: continue
    for f in fs:
        if not f.endswith('.html'): continue
        p=os.path.join(root,f); t=open(p,encoding='utf-8').read()
        fi=t.find('<footer'); fe=t.find('</footer>',fi)
        if fi<0 or 'ft2' in t[fi:fe]: continue
        ft=t[fi:fe]
        m=re.search(r'<div>\s*<h4>([^<]*)</h4>\s*<ul>(.*?)</ul>\s*</div>',ft,re.S)
        if not m: skip.append(p); continue
        L=(re.search(r'<html[^>]*lang="([a-z]{2})',t) or [None,'en'])[1]; L=L if L in H else 'en'
        items=re.findall(r'<li>(.*?)</li>',m.group(2),re.S)
        g={'c':[],'r':[],'w':[],'l':[],'lang':''}
        for it in items:
            h=(re.search(r'href="([^"]+)"',it) or [None,''])[1]
            if it.count('lang=')>=3: g['lang']=it; continue
            k='r' if h in RES else 'w' if h in WORK else 'l' if h in LEGAL else 'c'
            g[k].append(it)
        g['c'].sort(key=lambda it: COMP.index(re.search(r'href="([^"]+)"',it).group(1)) if re.search(r'href="([^"]+)"',it).group(1) in COMP else 99)
        g['r'].sort(key=lambda it: RES.index(re.search(r'href="([^"]+)"',it).group(1)))
        g['w'].sort(key=lambda it: WORK.index(re.search(r'href="([^"]+)"',it).group(1)))
        ul=lambda xs:'<ul>'+''.join('<li>%s</li>'%x for x in xs)+'</ul>'
        hr,hw,hl=H[L]
        new='<div>\n      <h4>%s</h4>\n      %s\n    </div>\n    <div>\n      <h4>%s</h4>\n      %s\n    </div>\n    <div>\n      <h4>%s</h4>\n      %s\n    </div>'%(m.group(1),ul(g['c']),hr,ul(g['r']),hw,ul(g['w']))
        ft2=ft[:m.start()]+new+ft[m.end():]
        # sourcing list -> full width
        ft2=re.sub(r'<div>(\s*<h4>[^<]*</h4>\s*<ul>(?:(?!</ul>).)*sourcing-agent-in-india)',r'<div class="ft-wide">\1',ft2,count=1,flags=re.S)
        # languages + legal row
        langrow='<div class="ft-lang"><h4>%s</h4><p>%s</p></div>\n    '%(hl,g['lang']) if g['lang'] else ''
        legal=' · '.join(re.sub(r'^\s*','',x) for x in g['l'])
        ft2=ft2.replace('<div class="legal">',langrow+'<div class="legal">',1)
        if legal: ft2=re.sub(r'(<div class="legal">.*?)(</div>)',lambda mm: mm.group(1)+'<span class="ft-legal">%s</span>'%legal+mm.group(2),ft2,count=1,flags=re.S)
        ft2=ft2.replace('<footer','<footer class="ft2"',1) if '<footer>' in ft2[:10] else ft2.replace('<footer ','<footer class="ft2" ',1)
        open(p,'w',encoding='utf-8').write(t[:fi]+ft2+t[fe:]); n+=1
print(n,'skipped',len(skip),skip[:5])
