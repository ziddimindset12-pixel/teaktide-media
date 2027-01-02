import re, json, html
P='/home/claude/site/de/import-aus-indien-nach-oesterreich/index.html'
s=open(P).read()
TITLE='Import aus Indien nach Österreich 2027: Zoll, EUSt & Freihandelsabkommen'
DESC='Import aus Indien nach Österreich: EORI, TARIC-Zollsätze, EU-Indien-Freihandelsabkommen (unterzeichnet 16.12.2026), Einfuhrumsatzsteuer 20/10/13 %, Rechenbeispiel, Produktregeln und Transport.'
faq=[
("Wie hoch ist die Einfuhrumsatzsteuer in Österreich?","Der Normalsatz beträgt 20 %, ermäßigte Sätze sind 10 % (etwa für viele Lebensmittel) und 13 %. Sie wird auf den Zollwert plus Zoll berechnet und ist für vorsteuerabzugsberechtigte Unternehmen als Vorsteuer abziehbar."),
("Gilt das Freihandelsabkommen EU–Indien schon?","Nein. Es wurde am 16. Dezember 2026 unterzeichnet, ist aber noch nicht in Kraft. Das Europäische Parlament muss noch zustimmen, ein Starttermin steht nicht fest. Bis dahin gilt der normale TARIC-Satz."),
("Welche Waren aus Indien werden durch das Abkommen zollfrei?","Laut dem veröffentlichten EU-Zollplan unter anderem Lederhandtaschen und Geldbörsen (heute 3 %), Lederschuhe (8 %), Bettwäsche und Handtücher (12 %), Bekleidung (12 %) und Teppiche (3–8 %) ab dem ersten Tag. Viele ganze Gewürze und Schwarztee sind schon heute zollfrei. Reis ist ausgenommen."),
("Brauche ich eine EORI-Nummer?","Ja. Jedes Unternehmen, das Waren in die EU einführt, braucht eine EORI-Nummer. In Österreich beantragen Sie sie beim Zollamt Österreich, in der Regel über das Unternehmensserviceportal (USP)."),
("Wie lange dauert der Transport von Indien nach Österreich?","Seefracht von Westindien bis zu einem Adriahafen wie Koper oder Triest dauert grob drei bis vier Wochen, dazu kommen ein paar Tage Bahn oder Lkw bis Wien, Linz oder Graz. Rechnen Sie mit Puffern, besonders vor Feiertagen in Indien."),
]
rows=[("Lederhandtaschen","4202 21 00","3 %","A","0 % ab Inkrafttreten"),
("Geldbörsen aus Leder","4202 31 00","3 %","A","0 % ab Inkrafttreten"),
("Ledergürtel","4203 30 00","5 %","A","0 % ab Inkrafttreten"),
("Lederschuhe (z. B. 6403 51)","6403","8 %","A","0 % ab Inkrafttreten"),
("Bett-, Tisch- und Frottierwäsche","6302","12 %","A","0 % ab Inkrafttreten"),
("Kissenbezüge, Dekostoffe","6304","12 %","A","0 % ab Inkrafttreten"),
("Handgeknüpfte Teppiche","5701","8 %","A","0 % ab Inkrafttreten"),
("Gewebte Teppiche, Dhurries","5702","3–8 %","A","0 % ab Inkrafttreten"),
("T-Shirts (gewirkt)","6109","12 %","A","0 % ab Inkrafttreten"),
("Damenbekleidung (gewebt)","6204","12 %","A","0 % ab Inkrafttreten"),
("Holzwaren, Schatullen","4420","0–4 %","A","0 % ab Inkrafttreten"),
("Pfeffer, ganz / gemahlen","0904 11 / 12","0 % / 4 %","A","0 %"),
("Kurkuma, Kreuzkümmel, Kardamom","0910 30 / 0909 / 0908","0 %","A","bereits zollfrei"),
("Gewürzmischungen, gemahlen","0910 91 90","12,5 %","GSP-B7","in 8 Jahresstufen auf 0 %"),
("Schwarztee","0902 30 / 40","0 %","A","bereits zollfrei"),
("Cashewkerne","0801 32 00","0 %","A","bereits zollfrei"),
("Reis (auch Basmati)","1006","fester Betrag je Tonne","X","ausgenommen"),
]
tbl='<div class="table-scroll"><table class="ledger" style="min-width:640px"><thead><tr><th>Ware</th><th>KN-Code</th><th>EU-Basissatz</th><th>Stufe</th><th>Mit Abkommen</th></tr></thead><tbody>'+''.join(f'<tr><td style="white-space:normal">{html.escape(a)}</td><td style="white-space:nowrap">{html.escape(b)}</td><td style="white-space:normal">{html.escape(c)}</td><td>{html.escape(d)}</td><td style="white-space:normal">{html.escape(e)}</td></tr>' for a,b,c,d,e in rows)+'</tbody></table></div>'
toc=[("kurz","Kurz gesagt"),("eori","1. EORI-Nummer"),("zoll","2. Zollsätze heute"),("abkommen","3. Freihandelsabkommen EU–Indien"),("eust","4. Einfuhrumsatzsteuer"),("beispiel","5. Rechenbeispiel"),("regeln","6. Produktregeln"),("transport","7. Transport"),("lieferanten","8. Lieferanten prüfen und bezahlen"),("faq","Häufige Fragen"),("quellen","Quellen")]
B=lambda t:'style="display:inline-block;margin:4px 6px 4px 0;padding:7px 12px;border:1px solid #c4924a;border-radius:999px;text-decoration:none;font-size:14px;color:#0c3326;background:#fff"'
body=f'''<div data-view="de-oesterreich" class="on">
<div lang="de" dir="ltr" style="">
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/de/">Einkaufsagent in Indien</a> / Import nach Österreich</div><span class="eyebrow">Leitfaden für Importeure · Österreich</span><h1>Import aus Indien nach Österreich: Zoll, Einfuhrumsatzsteuer und das neue Freihandelsabkommen</h1><p>Was österreichische Unternehmen 2027 wissen müssen: Registrierung, aktuelle Zollsätze, was das EU-Indien-Abkommen ändert, ein Rechenbeispiel und praktische Schritte.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">Von Ashu Kumar Dhakre · Aktualisiert am 17. Dezember 2026</p>
    <div class="short-answer" id="kurz" style="margin:18px 0 26px;padding:16px 18px;border-left:4px solid #a8742c;background:#fff;border-radius:8px;line-height:1.6"><strong>Kurz gesagt:</strong> Für Waren aus Indien brauchen Sie eine EORI-Nummer, zahlen den EU-Zoll laut TARIC und darauf die österreichische Einfuhrumsatzsteuer (20 %, 10 % oder 13 %). Das Freihandelsabkommen EU–Indien wurde am 16. Dezember 2026 unterzeichnet. Sobald es in Kraft ist, fallen die Zölle auf Lederwaren, Schuhe, Heimtextilien, Bekleidung und Teppiche ab dem ersten Tag auf 0 %. Bis dahin gilt der normale Satz.</div>
    <nav class="toc-box" aria-label="Inhalt" style="margin:0 0 26px;padding:14px 18px;border:1px solid rgba(12,51,38,.14);border-radius:10px;background:#fff;line-height:1.7"><strong style="display:block;color:#0c3326;margin-bottom:4px">Inhalt</strong><ol style="margin:0;padding-left:20px">{''.join(f'<li><a href="#{a}">{t}</a></li>' for a,t in toc[1:])}</ol></nav>
    <p>Österreichische Unternehmen kaufen in Indien vor allem Textilien und Bekleidung, Lederwaren, Teppiche, Gewürze, Wohnaccessoires und technische Teile. Zollrecht und Zollsätze sind in der ganzen EU gleich. Österreichisch sind die Einfuhrumsatzsteuer, die Behörden und oft der Transportweg über die Adria.</p>

    <h2 id="eori">1. EORI-Nummer</h2>
    <p>Jedes Unternehmen, das Waren in die EU einführt, braucht eine EORI-Nummer. In Österreich vergibt sie das Zollamt Österreich; beantragt wird sie in der Regel über das Unternehmensserviceportal (USP). Ohne EORI kann Ihr Spediteur die Zollanmeldung nicht abgeben. Beantragen Sie die Nummer, bevor die erste Sendung in Indien verladen wird.</p>

    <h2 id="zoll">2. Zollsätze heute</h2>
    <p>Den genauen Satz finden Sie im EU-Zolltarif TARIC, in Österreich auch im Österreichischen Gebrauchszolltarif. Entscheidend ist der zehnstellige Warencode: Schon kleine Unterschiede (ganz oder gemahlen, Leder oder Kunststoff) ändern den Satz. Grob gilt heute: viele ganze Gewürze und Schwarztee 0 %, Lederwaren 3–5 %, Lederschuhe 8 %, Heimtextilien und Bekleidung meist 12 %. Für einige indische Warengruppen gilt keine APS-Präferenz mehr, prüfen Sie den Satz also immer für Ihren Code.</p>

    <h2 id="abkommen">3. Freihandelsabkommen EU–Indien: was sich ändert</h2>
    <p>Die EU und Indien haben ihr Freihandelsabkommen am 16. Dezember 2026 in Brüssel unterzeichnet. In Kraft ist es noch nicht: Das Europäische Parlament muss zustimmen, und ein Starttermin wurde noch nicht veröffentlicht. Erst ab dann gelten die neuen Sätze.</p>
    <p>Die folgende Tabelle stammt aus dem veröffentlichten Zollplan der EU (Anhang 2-A-1). „A“ bedeutet zollfrei ab Inkrafttreten, „GSP-B7“ eine Senkung in acht Jahresstufen, „X“ ausgenommen.</p>
    {tbl}
    <p>Wichtig: Den Nullsatz gibt es nur für Waren mit indischem Ursprung nach den Ursprungsregeln des Abkommens und mit gültigem Ursprungsnachweis des Exporteurs. Bei Bekleidung und Heimtextilien hängt das oft davon ab, woher Garn und Stoff stammen. Die vollständige Übersicht finden Sie auf unserer englischen Seite <a href="/blog/eu-india-fta-duty-cuts/">EU–India FTA duty cuts by product</a>.</p>

    <h2 id="eust">4. Einfuhrumsatzsteuer in Österreich</h2>
    <p>Auf jede Einfuhr fällt österreichische Einfuhrumsatzsteuer (EUSt) an: Normalsatz 20 %, ermäßigt 10 % (etwa für viele Lebensmittel) und 13 % für bestimmte Waren. Bemessungsgrundlage ist der Zollwert plus Zoll und bestimmte Nebenkosten bis zum Bestimmungsort. Vorsteuerabzugsberechtigte Unternehmen können die EUSt als Vorsteuer abziehen; unter bestimmten Voraussetzungen kann sie auf dem Abgabenkonto beim Finanzamt verbucht werden, statt an der Grenze bezahlt zu werden. Klären Sie das mit Ihrem Steuerberater oder Spediteur.</p>

    <h2 id="beispiel">5. Rechenbeispiel: Bettwäsche aus Indien</h2>
    <p>Ein vereinfachtes Beispiel (nur zur Veranschaulichung, ohne Nebenkosten):</p>
    <div class="table-scroll"><table class="ledger" style="min-width:520px"><thead><tr><th>Posten</th><th>Heute (12 % Zoll)</th><th>Mit Abkommen (0 %)</th></tr></thead><tbody>
      <tr><td>Warenwert FOB Indien</td><td>10.000 €</td><td>10.000 €</td></tr>
      <tr><td>Fracht und Versicherung bis EU-Grenze</td><td>800 €</td><td>800 €</td></tr>
      <tr><td><strong>Zollwert</strong></td><td>10.800 €</td><td>10.800 €</td></tr>
      <tr><td>Zoll</td><td>1.296 €</td><td>0 €</td></tr>
      <tr><td>Einfuhrumsatzsteuer 20 %</td><td>2.419,20 €</td><td>2.160 €</td></tr>
    </tbody></table></div>
    <p>Der Zoll ist echter Kostenfaktor. Die EUSt ist für vorsteuerabzugsberechtigte Unternehmen meist nur eine Vorfinanzierung. Mit unserem <a href="/free-tools/">Einstandskosten-Rechner</a> (auf Englisch) können Sie Ihre eigenen Zahlen einsetzen.</p>

    <h2 id="regeln">6. Produktregeln</h2>
    <ul>
      <li><strong>Lebensmittel und Gewürze:</strong> EU-Rückstandshöchstgehalte für Pestizide, Grenzwerte für Aflatoxine, Ethylenoxid-Verbot. Einige indische Gewürze werden an der EU-Grenze verstärkt kontrolliert. Lassen Sie jede Partie vor dem Versand in einem akkreditierten Labor prüfen.</li>
      <li><strong>Leder und Textilien:</strong> REACH-Grenzwerte für Chrom VI und verbotene Azofarbstoffe.</li>
      <li><strong>Kennzeichnung:</strong> deutschsprachige Angaben für Lebensmittel und Verbraucherprodukte; Textilkennzeichnung der Faserzusammensetzung.</li>
      <li><strong>Spielzeug, Elektronik, Kosmetik:</strong> CE-Kennzeichnung bzw. Kosmetik-Notifizierung.</li>
      <li><strong>Holz, Möbel, Leder:</strong> Pflichten aus der EU-Entwaldungsverordnung (EUDR) beachten; verlangen Sie Rückverfolgbarkeitsdaten vom Lieferanten.</li>
    </ul>

    <h2 id="transport">7. Transport von Indien nach Österreich</h2>
    <p>Container aus Nhava Sheva, Mundra oder Chennai laufen meist über Koper oder Triest an der Adria, teils über Hamburg, und gehen dann per Bahn oder Lkw nach Wien, Linz oder Graz. Der Weg über die Adria ist für Österreich oft kürzer. Luftfracht nach Wien lohnt sich für Muster und Eilaufträge. Planen Sie Puffer ein, besonders rund um indische Feiertage wie Diwali; unser <a href="/india-holiday-calendar/">Feiertagskalender 2027</a> (auf Englisch) hilft dabei.</p>

    <h2 id="lieferanten">8. Lieferanten prüfen und bezahlen</h2>
    <ol>
      <li>GST-Registrierung und IEC-Code des Lieferanten prüfen.</li>
      <li>Live-Videoanruf aus der Produktion verlangen, nicht nur Fotos.</li>
      <li>Spezifikation schriftlich festhalten und ein versiegeltes Muster freigeben.</li>
      <li>Üblich sind 30 % Anzahlung und 70 % nach der Inspektion vor dem Versand oder gegen Dokumente.</li>
      <li>Ursprungsnachweis für das Freihandelsabkommen frühzeitig mit dem Lieferanten klären.</li>
    </ol>
    <p>Mehr zu einzelnen Produkten: <a href="/de/gewuerze-aus-indien/">Gewürze aus Indien</a> · <a href="/de/lederwaren-aus-indien/">Lederwaren aus Indien</a> · <a href="/de/textilien-aus-indien/">Textilien aus Indien</a> · <a href="/de/import-aus-indien-nach-deutschland/">Import nach Deutschland</a> · <a href="/de/import-aus-indien-in-die-schweiz/">Import in die Schweiz</a></p>

    <div class="cta-inline"><strong>Sollen wir das für Sie übernehmen?</strong><p>Schicken Sie uns Produkt, Menge und Zielort. Wir suchen und prüfen Lieferanten in Indien, vergleichen Angebote auf derselben Lieferbedingung und kontrollieren die Ware vor dem Versand. Wir arbeiten für Sie als Käufer, nicht für den Lieferanten.</p><div class="actions" style="margin-top:0"><a class="btn btn-green" href="/contact/">Angebot anfragen</a><a class="btn btn-ghost" href="https://wa.me/917042367845?text=Hallo%20Teak%20%26%20Tide%2C%20ich%20m%C3%B6chte%20aus%20Indien%20nach%20%C3%96sterreich%20importieren." target="_blank" rel="noopener">WhatsApp +91 70423 67845</a></div></div>

    <h2 id="faq">Häufige Fragen</h2>
    <div class="faq">{''.join(f'<details><summary>{html.escape(q)}</summary><div class="ans"><p>{html.escape(a)}</p></div></details>' for q,a in faq)}</div>

    <h2 id="quellen">Quellen</h2>
    <ul class="sources">
      <li><a href="https://ec.europa.eu/commission/presscorner/detail/en/ip_26_2838" target="_blank" rel="noopener">Europäische Kommission: Unterzeichnung des Abkommens (16.12.2026)</a></li>
      <li><a href="https://www.commerce.gov.in/files/2026-09/Appendix%202A-1%20(Tariff%20Schedule%20of%20EU)_0.pdf" target="_blank" rel="noopener">Anhang 2-A-1: Zollplan der EU (PDF)</a></li>
      <li><a href="https://ec.europa.eu/taxation_customs/dds2/taric/taric_consultation.jsp" target="_blank" rel="noopener">EU TARIC: aktueller Zollsatz je Warencode</a></li>
      <li><a href="https://www.bmf.gv.at/themen/zoll.html" target="_blank" rel="noopener">BMF Österreich: Zoll</a></li>
      <li><a href="https://www.usp.gv.at/" target="_blank" rel="noopener">Unternehmensserviceportal (USP)</a></li>
    </ul>
    <p><em>Stand: 17. Dezember 2026. Keine Rechts- oder Steuerberatung; prüfen Sie Ihren Warencode mit Ihrem Spediteur.</em></p>
  </div></section></div>
</div>
'''
i=s.find('<div data-view="de-oesterreich"'); j=s.find('<section class="cta-band"',i)
s=s[:i]+body+'\n'+s[j:]
old_t=re.search(r'<title>(.*?)</title>',s).group(1)
s=s.replace(f'<title>{old_t}</title>',f'<title>{html.escape(TITLE)}</title>')
s=re.sub(r'(<meta name="description" content=")[^"]*(")',lambda m:m.group(1)+html.escape(DESC)+m.group(2),s)
s=re.sub(r'(<meta property="og:title" content=")[^"]*(")',lambda m:m.group(1)+html.escape(TITLE)+m.group(2),s)
s=re.sub(r'(<meta property="og:description" content=")[^"]*(")',lambda m:m.group(1)+html.escape(DESC)+m.group(2),s)
fq=re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "FAQPage".*?)</script>',s,re.S).group(1)
s=s.replace(fq,json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},ensure_ascii=False))
art=re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "Article".*?)</script>',s,re.S).group(1)
d=json.loads(art); d['headline']='Import aus Indien nach Österreich: Zoll, Einfuhrumsatzsteuer und das neue Freihandelsabkommen'; d['dateModified']='2026-12-17'
s=s.replace(art,json.dumps(d,ensure_ascii=False))
open(P,'w').write(s); print('ok')
