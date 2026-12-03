import re, json
from lang_common import ROOT, BASE
def solo(res, lang_tag, acc):
    en, lang, path = res
    f = ROOT / path.strip("/") / "index.html"; t = f.read_text()
    t = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">', '', t)
    t = t.replace(f'<link rel="canonical" href="{BASE}{path}">', f'<link rel="canonical" href="{BASE}{path}"><link rel="alternate" hreflang="{lang_tag}" href="{BASE}{path}"><link rel="alternate" hreflang="x-default" href="{BASE}{path}">', 1)
    f.write_text(t); acc.append(path)
def add_solo(paths):
    p = "/home/claude/tk/solo_pages.json"
    cur = json.load(open(p)); cur += [x for x in paths if x not in cur]; json.dump(cur, open(p, "w"))
