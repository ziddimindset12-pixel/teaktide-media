import json,re,pathlib
from collections import defaultdict
ROOT=pathlib.Path('/home/claude/site3'); BASE='https://teakandtidesourcing.com'
pairs=json.load(open('/home/claude/tk/lang_pairs.json'))
G=defaultdict(dict)
for en,lang,path in pairs: G[en][lang]=path
for en,langs in G.items():
    alt=f'<link rel="alternate" hreflang="en" href="{BASE}{en}">'+''.join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{p}">' for l,p in sorted(langs.items()))+f'<link rel="alternate" hreflang="x-default" href="{BASE}{en}">'
    for p in [en]+list(langs.values()):
        f=ROOT/p.strip('/')/'index.html'; t=f.read_text()
        t=re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">','',t)
        can=f'<link rel="canonical" href="{BASE}{p}">'; assert can in t,p
        t=t.replace(can,can+alt,1); f.write_text(t)
    print(en,sorted(langs))
