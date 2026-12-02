import sys, urllib.parse; sys.path.insert(0, "/home/claude/tk")
from lang_common import *
CTA = {"es": ("¿Quiere que lo hagamos por usted?", "Envíenos el producto, la cantidad y el destino. Buscamos y verificamos proveedores en la India y le enviamos una comparativa de ofertas.", "Pedir presupuesto"),
 "fr": ("Vous voulez qu'on s'en occupe ?", "Envoyez-nous le produit, la quantité et la destination. Nous trouvons et vérifions des fournisseurs en Inde et vous envoyons une comparaison des offres.", "Demander un devis"),
 "de": ("Sollen wir das für Sie übernehmen?", "Schicken Sie uns Produkt, Menge und Zielland. Wir finden und prüfen Lieferanten in Indien und senden Ihnen einen Angebotsvergleich.", "Angebot anfragen"),
 "it": ("Vuole che ce ne occupiamo noi?", "Ci invii prodotto, quantità e destinazione. Troviamo e verifichiamo fornitori in India e le inviamo un confronto delle offerte.", "Richiedi un preventivo"),
 "pt": ("Quer que façamos isso por si?", "Envie-nos o produto, a quantidade e o destino. Encontramos e verificamos fornecedores na Índia e enviamos uma comparação de propostas.", "Pedir orçamento"),
 "nl": ("Zullen wij het voor u regelen?", "Stuur ons het product, de hoeveelheid en de bestemming. Wij zoeken en controleren leveranciers in India en sturen u een vergelijking van offertes.", "Offerte aanvragen"),
 "ja": ("インドでの調達をお任せください", "製品、数量、仕向地をお知らせください。インドのサプライヤーを探して確認し、見積の比較をお送りします。", "見積を依頼する")}
HOME = {"es": ("/es/", "Agente de compras en la India", "Por"), "fr": ("/fr/", "Agent de sourcing en Inde", "Par"), "de": ("/de/", "Einkaufsagent in Indien", "Von"),
 "it": ("/it/", "Agente di sourcing in India", "Di"), "pt": ("/pt/", "Agente de compras na Índia", "Por"), "nl": ("/nl/", "Inkoopagent in India", "Door"),
 "ja": ("/ja/", "インドの調達代理店", "執筆："), "ar": ("/ar/", "وكيل توريد في الهند", "بقلم")}
def cta(lang, msg):
    if lang == "ar": return cta_ar(MA)
    c = CTA[lang]
    return f'<div class="cta-inline"><strong>{c[0]}</strong><p>{c[1]}</p><div class="actions" style="margin-top:0"><a class="btn btn-green" href="/contact/">{c[2]}</a><a class="btn btn-ghost" href="{WA}{urllib.parse.quote(msg)}" target="_blank" rel="noopener">WhatsApp +91 70423 67845</a></div></div>'
def build(lang, path, view, en, title, desc, h1, lead, eyebrow, crumb, sections, qs, msg, rel=""):
    h, hn, by = HOME[lang]
    body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="{h}">{hn}</a> / {crumb}</div><span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p>{lead}</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">{by} Ashu Kumar Dhakre</p>
    {sections}
    {rel}
    {cta(lang, msg)}
    %FAQ%
  </div></section>"""
    return page(path, view, lang, title, desc, en, body, qs, crumb, h1)
