import sys, json, re, pathlib; sys.path.insert(0, "/home/claude/tk")
from common import make_page, esc, BASE, AUTHOR, faq_ld, ROOT
WA = "https://wa.me/917042367845?text="
def page(path, view, lang, title, desc, en_path, body, qs, crumb_name, article=None):
    assert len(title) <= 60, (path, len(title)); assert len(desc) <= 155, (path, len(desc))
    rtl = lang == "ar"
    ld = [faq_ld(qs), {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Teak & Tide", "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": crumb_name, "item": BASE + path}]}]
    if article:
        ld.append({"@context": "https://schema.org", "@type": "Article", "headline": article, "inLanguage": lang, "datePublished": "2026-12-01", "dateModified": "2026-12-01", "mainEntityOfPage": BASE + path, "author": AUTHOR, "publisher": {"@type": "Organization", "name": "Teak & Tide Sourcing", "logo": {"@type": "ImageObject", "url": BASE + "/logo.webp"}}})
    faq = '<h2>' + {"ar":"الأسئلة الشائعة","es":"Preguntas frecuentes","fr":"Questions fréquentes","de":"Häufige Fragen","pt":"Perguntas frequentes","ja":"よくある質問","it":"Domande frequenti","nl":"Veelgestelde vragen","ko":"자주 묻는 질문","pl":"Najczęściej zadawane pytania"}[lang] + '</h2><div class="faq">' + "".join(f'<details><summary>{esc(q)}</summary><div class="ans"><p>{esc(a)}</p></div></details>' for q, a in qs) + '</div>'
    wrap = ('<style>[dir=rtl] .eyebrow{letter-spacing:0;text-transform:none;font-size:15px}[dir=rtl] ul,[dir=rtl] ol{padding-right:22px;padding-left:0}</style>' if rtl else '') + ('<style>[lang=ko]{word-break:keep-all;overflow-wrap:anywhere}</style>' if lang == 'ko' else '') + f'<div lang="{lang}" dir="{"rtl" if rtl else "ltr"}" style="{"text-align:right;font-family:Tahoma,\'Segoe UI\',\'Noto Naskh Arabic\',\'DejaVu Sans\',sans-serif" if rtl else ""}">' + body.replace("%FAQ%", faq) + '</div>'
    f = make_page(path, view, title, desc, wrap, ld)
    t = f.read_text()
    t = t.replace('<html lang="en">', f'<html lang="{lang}">', 1)
    alt = f'<link rel="alternate" hreflang="en" href="{BASE}{en_path}"><link rel="alternate" hreflang="{lang}" href="{BASE}{path}"><link rel="alternate" hreflang="x-default" href="{BASE}{en_path}">'
    t = t.replace(f'<link rel="canonical" href="{BASE}{path}">', f'<link rel="canonical" href="{BASE}{path}">' + alt, 1)
    f.write_text(t)
    return en_path, lang, path

def cta_ar(msg): return f'<div class="cta-inline"><strong>هل تريد أن نتولى ذلك عنك؟</strong><p>أرسل لنا اسم المنتج والكمية ووجهة الشحن، وسنبحث عن الموردين المناسبين في الهند ونتحقق منهم ونرسل لك مقارنة بالعروض.</p><div class="actions" style="margin-top:0"><a class="btn btn-green" href="{WA}{msg}" target="_blank" rel="noopener">واتساب +91 70423 67845</a><a class="btn btn-ghost" href="/contact/">اطلب عرض سعر</a></div></div>'
def cta_es(msg): return f'<div class="cta-inline"><strong>¿Quiere que lo hagamos por usted?</strong><p>Envíenos el producto, la cantidad y el destino. Buscamos y verificamos proveedores en la India y le enviamos una comparativa de ofertas.</p><div class="actions" style="margin-top:0"><a class="btn btn-green" href="/contact/">Pedir presupuesto</a><a class="btn btn-ghost" href="{WA}{msg}" target="_blank" rel="noopener">WhatsApp +91 70423 67845</a></div></div>'
MA = "%D9%85%D8%B1%D8%AD%D8%A8%D8%A7%D8%8C%20%D8%A3%D8%B1%D9%8A%D8%AF%20%D8%A7%D9%84%D8%AA%D9%88%D8%B1%D9%8A%D8%AF%20%D9%85%D9%86%20%D8%A7%D9%84%D9%87%D9%86%D8%AF"  # مرحبا، أريد التوريد من الهند
ME = "Hola%2C%20quiero%20comprar%20productos%20de%20la%20India"
