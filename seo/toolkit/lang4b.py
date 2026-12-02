import sys, urllib.parse; sys.path.insert(0, "/home/claude/tk")
from lang_common import *
from lang_solo import solo, add_solo
OUT = []
T = {"fr": dict(home="/fr/", homen="Agent de sourcing en Inde", guide="Guide de l'importateur", by="Par", ver="<h2>7. Vérifiez le fournisseur</h2><p>Contrôlez l'enregistrement GST et le code IEC du fournisseur, demandez un appel vidéo en direct depuis l'usine, validez un échantillon de pré-production et payez le solde seulement après l'inspection avant expédition.</p>",
  rel='<p>À lire aussi : <a href="/fr/importer-d-inde-en-france/">France</a> · <a href="/fr/importer-d-inde-en-belgique/">Belgique</a> · <a href="/fr/importer-d-inde-au-canada/">Canada</a> · <a href="/fr/importer-d-inde-au-maroc/">Maroc</a></p>',
  cta=("Vous voulez qu'on s'en occupe ?", "Envoyez-nous le produit, la quantité et la destination. Nous trouvons et vérifions des fournisseurs en Inde et vous envoyons une comparaison des offres.", "Demander un devis")),
 "de": dict(home="/de/", homen="Einkaufsagent in Indien", guide="Leitfaden für Importeure", by="Von", ver="<h2>7. Lieferanten prüfen</h2><p>Prüfen Sie GST-Registrierung und IEC-Code des Lieferanten, verlangen Sie einen Live-Videoanruf aus der Fabrik, geben Sie ein Vorproduktionsmuster frei und zahlen Sie den Rest erst nach der Inspektion vor dem Versand.</p>",
  rel='<p>Lesen Sie auch: <a href="/de/import-aus-indien-nach-deutschland/">Deutschland</a> · <a href="/de/import-aus-indien-nach-oesterreich/">Österreich</a> · <a href="/de/import-aus-indien-in-die-schweiz/">Schweiz</a></p>',
  cta=("Sollen wir das für Sie übernehmen?", "Schicken Sie uns Produkt, Menge und Zielland. Wir finden und prüfen Lieferanten in Indien und senden Ihnen einen Angebotsvergleich.", "Angebot anfragen"))}
def cta(lang, msg):
    c = T[lang]["cta"]
    return f'<div class="cta-inline"><strong>{c[0]}</strong><p>{c[1]}</p><div class="actions" style="margin-top:0"><a class="btn btn-green" href="/contact/">{c[2]}</a><a class="btn btn-ghost" href="{WA}{urllib.parse.quote(msg)}" target="_blank" rel="noopener">WhatsApp +91 70423 67845</a></div></div>'
def mk(lang, tag, path, view, title, desc, h1, lead, crumb, country, sections, qs, msg):
    L = T[lang]
    body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="{L['home']}">{L['homen']}</a> / {crumb}</div><span class="eyebrow">{L['guide']} · {country}</span><h1>{h1}</h1><p>{lead}</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">{L['by']} Ashu Kumar Dhakre</p>
    {sections}
    {L['ver']}
    {L['rel']}
    {cta(lang, msg)}
    %FAQ%
  </div></section>"""
    solo(page(path, view, lang, title, desc, "/sourcing-agent-in-india/", body, qs, crumb, h1), tag, OUT)

EU_FR = "L'UE et l'Inde ont conclu les négociations d'un accord de libre-échange en janvier 2026 et la signature est prévue pour décembre 2026. Tant qu'il n'est pas en vigueur, le taux TARIC normal s'applique. Ensuite, beaucoup de produits indiens comme le textile, le cuir et les chaussures devraient entrer sans droits."
EU_DE = "Die EU und Indien haben die Verhandlungen über ein Freihandelsabkommen im Januar 2026 abgeschlossen; die Unterzeichnung ist für Dezember 2026 geplant. Bis es in Kraft tritt, gilt der normale TARIC-Zollsatz. Danach sollen viele indische Waren wie Textilien, Leder und Schuhe zollfrei eingeführt werden können."

# ---------- Belgique ----------
mk("fr", "fr-BE", "/fr/importer-d-inde-en-belgique/", "fr-belgique",
 "Comment importer d'Inde en Belgique | Teak & Tide",
 "Guide pour importer d'Inde en Belgique : numéro EORI, droits TARIC, accord UE-Inde, TVA de 21 %, 12 % ou 6 %, règles produit et port d'Anvers.",
 "Comment importer d'Inde en Belgique : EORI, droits et TVA", "Enregistrement, taxes, règles produit et transport pour les entreprises belges qui achètent en Inde.", "Importer en Belgique", "Belgique",
 f"""<p>Les entreprises belges achètent en Inde des diamants, du textile et des vêtements, des produits chimiques, des articles en cuir, des épices et des articles de décoration. Les règles douanières sont celles de l'UE ; la TVA et certaines démarches sont belges.</p>
    <h2>1. Numéro EORI</h2>
    <p>Toute entreprise qui importe dans l'UE a besoin d'un numéro EORI, demandé à l'Administration générale des douanes et accises (SPF Finances). Votre déclarant en douane vous le demandera en premier.</p>
    <h2>2. Droits de douane</h2>
    <p>Cherchez le code de votre produit dans le tarif TARIC ; le taux est le même dans toute l'UE. Les épices et beaucoup de matières premières paient peu ou rien, les vêtements paient souvent 12 % et les chaussures en cuir ont leurs propres taux. Plusieurs secteurs indiens ne bénéficient plus du SPG, vérifiez donc toujours.</p>
    <p>{EU_FR}</p>
    <h2>3. TVA à l'importation</h2>
    <p>Le taux normal de TVA en Belgique est de 21 %, avec des taux réduits de 12 % et 6 % (par exemple pour beaucoup d'aliments). La TVA se calcule sur la valeur en douane plus les droits. Les entreprises assujetties peuvent demander un report de perception (licence ET 14.000) et déclarer la TVA dans leur déclaration périodique au lieu de la payer à la frontière.</p>
    <h2>4. Règles produit</h2>
    <ul>
      <li><strong>Étiquetage</strong> dans la ou les langues de la région de vente (français, néerlandais ou allemand)</li>
      <li><strong>Aliments et épices :</strong> limites UE pour les résidus de pesticides, l'oxyde d'éthylène et les aflatoxines ; contrôles de l'AFSCA</li>
      <li><strong>Cuir et textile :</strong> limites REACH pour le chrome VI et les colorants azoïques</li>
      <li><strong>Jouets, électronique, cosmétiques :</strong> marquage CE ou notification des cosmétiques</li>
    </ul>
    <h2>5. Transport de l'Inde vers la Belgique</h2>
    <p>Anvers-Bruges est l'un des plus grands ports d'Europe et reçoit des services directs depuis Nhava Sheva et Mundra. Le fret aérien vers Bruxelles ou Liège convient aux échantillons et aux commandes urgentes. Comparez les Incoterms avec notre <a href="/incoterms-cost-comparison/">comparateur</a> (en anglais).</p>
    <h2>6. Paiement</h2>
    <p>L'usage courant est un acompte de 30 % et le solde après inspection ou contre documents.</p>""",
 [("Quelle TVA paie-t-on en important d'Inde en Belgique ?", "Le taux normal est de 21 %, avec des taux réduits de 12 % et 6 %. Les entreprises assujetties peuvent reporter la TVA à l'importation dans leur déclaration périodique avec la licence ET 14.000."),
  ("Existe-t-il un accord de libre-échange UE-Inde ?", "Les négociations se sont terminées en janvier 2026 et la signature est prévue pour décembre 2026. Il doit encore entrer en vigueur ; utilisez le taux TARIC applicable à la date d'importation."),
  ("Ai-je besoin d'un numéro EORI ?", "Oui. Toute entreprise qui importe dans l'UE a besoin d'un numéro EORI, demandé à l'administration des douanes.")],
 "Bonjour, je souhaite importer des produits d'Inde en Belgique")

# ---------- Canada ----------
mk("fr", "fr-CA", "/fr/importer-d-inde-au-canada/", "fr-canada",
 "Comment importer d'Inde au Canada | Teak & Tide",
 "Guide pour importer d'Inde au Canada et au Québec : numéro d'entreprise et compte RM, CARM, droits, TPS de 5 % et TVQ, étiquetage bilingue, ACIA et ports.",
 "Comment importer d'Inde au Canada : CARM, droits et taxes", "Inscriptions, taxes et règles pour les entreprises canadiennes et québécoises qui achètent en Inde.", "Importer au Canada", "Canada",
 """<p>Le Canada achète en Inde des produits pharmaceutiques, des vêtements et du textile, des pierres et bijoux, des épices, du riz, des produits de la mer et des articles pour la maison. Il n'existe pas encore d'accord de libre-échange entre le Canada et l'Inde : les produits indiens paient donc le tarif normal.</p>
    <h2>1. Numéro d'entreprise et compte RM</h2>
    <p>Pour importer des marchandises commerciales, il faut un numéro d'entreprise (NE) de l'ARC et un compte de programme d'importation-exportation (RM). Il faut aussi un compte sur le portail client de la GCRA (CARM) de l'ASFC, qui est obligatoire. Depuis le 1er janvier 2026, le NE d'un courtier en douane ne peut plus servir à dédouaner les marchandises au nom de l'importateur : chaque importateur doit avoir le sien.</p>
    <h2>2. Droits de douane</h2>
    <p>Le droit dépend du classement tarifaire à 10 chiffres et du traitement tarifaire dans le Tarif des douanes 2026. Beaucoup de matières premières entrent sans droit, mais les vêtements et les chaussures paient souvent des taux élevés. Vérifiez le classement avec votre courtier avant de fixer votre prix de vente.</p>
    <h2>3. TPS et TVQ</h2>
    <p>La TPS de 5 % s'applique à la plupart des importations, calculée sur la valeur en douane plus les droits. Au Québec, l'entrée de biens est généralement soumise à la TVQ de 9,975 %. Les entreprises inscrites récupèrent ces taxes par des crédits de taxe sur les intrants.</p>
    <h2>4. Règles produit</h2>
    <ul>
      <li><strong>Étiquetage bilingue</strong> (anglais et français) pour les produits de consommation ; au Québec, la Charte de la langue française impose des règles strictes</li>
      <li><strong>Aliments et épices :</strong> licence pour la salubrité des aliments au Canada (ACIA) pour importer des aliments</li>
      <li><strong>Textiles :</strong> étiquette de composition et numéro CA ou nom et adresse du fournisseur</li>
      <li><strong>Emballages en bois :</strong> traités selon la norme NIMF 15</li>
    </ul>
    <h2>5. Transport de l'Inde vers le Canada</h2>
    <p>Les conteneurs pour l'Est arrivent surtout à Montréal ou Halifax, souvent via l'Europe ; ceux pour l'Ouest arrivent à Vancouver ou Prince Rupert via l'Asie. Le fret aérien vers Toronto, Montréal ou Vancouver convient aux échantillons.</p>
    <h2>6. Paiement</h2>
    <p>L'usage courant est un acompte de 30 % et le solde après inspection ou contre documents. Comparez les Incoterms avec notre <a href="/incoterms-cost-comparison/">comparateur</a> (en anglais).</p>""",
 [("Y a-t-il un accord de libre-échange entre le Canada et l'Inde ?", "Non. Le Canada et l'Inde négocient un accord, mais il n'est pas en vigueur. Les produits indiens paient le tarif normal selon leur classement."),
  ("Quelles taxes paie-t-on en important au Québec ?", "En général la TPS de 5 % et la TVQ de 9,975 %, en plus des droits de douane éventuels. Les entreprises inscrites les récupèrent."),
  ("Qu'est-ce que CARM ?", "C'est le système de l'ASFC pour déclarer et payer les droits et taxes. Tout importateur commercial doit avoir un compte sur le portail client CARM, un numéro d'entreprise et un compte RM.")],
 "Bonjour, je souhaite importer des produits d'Inde au Canada")

# ---------- Maroc ----------
mk("fr", "fr-MA", "/fr/importer-d-inde-au-maroc/", "fr-maroc",
 "Comment importer d'Inde au Maroc | Teak & Tide",
 "Guide pour importer d'Inde au Maroc : statut d'importateur, système BADR, droits de douane, TVA de 20 %, ONSSA, ports de Tanger Med et Casablanca.",
 "Comment importer d'Inde au Maroc : douane, droits et TVA", "Démarches, taxes et règles produit pour les entreprises marocaines qui achètent en Inde.", "Importer au Maroc", "Maroc",
 """<p>Le Maroc achète en Inde des fils et tissus de coton, des vêtements, des produits chimiques, des médicaments, des pièces automobiles, du riz et des épices. L'Inde est aussi un grand acheteur de phosphates marocains. Il n'y a pas d'accord de libre-échange entre le Maroc et l'Inde.</p>
    <h2>1. Statut d'importateur</h2>
    <p>L'importateur doit être une société inscrite au registre du commerce, avec un identifiant fiscal et un code importateur auprès de l'Administration des douanes et impôts indirects (ADII). La déclaration se fait par un transitaire agréé dans le système électronique BADR, qui permet aussi de connaître les droits et taxes.</p>
    <h2>2. Droits de douane</h2>
    <p>Les droits d'importation se calculent sur la valeur CIF et dépendent du code SH, avec des taux qui vont en général de 2,5 % à 40 %. Le Maroc modifie parfois les droits de certains produits agricoles par décret. Vérifiez le taux de votre produit dans BADR avant de fixer votre prix.</p>
    <h2>3. TVA à l'importation</h2>
    <p>Les importations sont soumises à la TVA de 20 %, avec un taux réduit de 10 % pour certains produits désignés et des exonérations pour d'autres. La TVA se calcule sur la valeur CIF plus les droits.</p>
    <h2>4. Règles produit</h2>
    <ul>
      <li><strong>ONSSA :</strong> contrôle sanitaire des aliments, épices et produits agricoles, avec certificat phytosanitaire de l'Inde</li>
      <li><strong>Normes :</strong> certains produits industriels et de consommation doivent être conformes aux normes marocaines</li>
      <li><strong>Étiquetage :</strong> en arabe (le français peut être ajouté) pour les produits vendus au consommateur</li>
      <li><strong>Certificat halal</strong> pour la viande et beaucoup d'aliments transformés</li>
    </ul>
    <h2>5. Transport de l'Inde vers le Maroc</h2>
    <p>Les conteneurs partent de Nhava Sheva ou Mundra et arrivent à Tanger Med, grand port de transbordement, ou à Casablanca. Le fret aérien vers Casablanca convient aux échantillons et commandes urgentes.</p>
    <h2>6. Paiement</h2>
    <p>L'usage courant est un acompte de 30 % et le solde après inspection ou contre documents, souvent par crédit documentaire pour les premières commandes.</p>""",
 [("Combien de droits de douane paie un produit indien au Maroc ?", "Cela dépend du code SH ; les taux vont en général de 2,5 % à 40 % sur la valeur CIF. Il n'y a pas d'accord de libre-échange entre le Maroc et l'Inde."),
  ("Quelle TVA paie-t-on à l'importation au Maroc ?", "20 % en règle générale, avec un taux réduit de 10 % pour certains produits. Elle se calcule sur la valeur CIF plus les droits."),
  ("Qui contrôle les aliments importés au Maroc ?", "L'ONSSA (Office national de sécurité sanitaire des produits alimentaires), qui demande notamment un certificat phytosanitaire pour les épices et produits végétaux.")],
 "Bonjour, je souhaite importer des produits d'Inde au Maroc")

# ---------- Österreich ----------
mk("de", "de-AT", "/de/import-aus-indien-nach-oesterreich/", "de-oesterreich",
 "Import aus Indien nach Österreich | Teak & Tide",
 "Import aus Indien nach Österreich: EORI, TARIC-Zölle, EU-Indien-Abkommen, Einfuhrumsatzsteuer 20 %, 10 % oder 13 %, Produktregeln und Transport.",
 "Import aus Indien nach Österreich: EORI, Zoll und Einfuhrumsatzsteuer", "Registrierung, Abgaben, Produktregeln und Transport für österreichische Unternehmen, die in Indien einkaufen.", "Import nach Österreich", "Österreich",
 f"""<p>Österreichische Unternehmen kaufen in Indien Textilien und Bekleidung, Lederwaren, Chemikalien, Maschinenteile, Gewürze und Wohnaccessoires. Zollrecht und Zollsätze sind EU-weit gleich; die Umsatzsteuer und einige Abläufe sind österreichisch.</p>
    <h2>1. EORI-Nummer</h2>
    <p>Jedes Unternehmen, das in die EU importiert, braucht eine EORI-Nummer. In Österreich beantragen Sie sie über das Unternehmensserviceportal (USP) beim Zollamt Österreich.</p>
    <h2>2. Zölle</h2>
    <p>Den Zollsatz finden Sie im TARIC (in Österreich im Österreichischen Gebrauchszolltarif). Gewürze und viele Rohstoffe sind niedrig verzollt oder zollfrei, Bekleidung oft mit 12 %, Lederschuhe haben eigene Sätze. Mehrere indische Branchen sind aus dem APS herausgefallen, prüfen Sie also immer den aktuellen Satz.</p>
    <p>{EU_DE}</p>
    <h2>3. Einfuhrumsatzsteuer</h2>
    <p>Der Normalsatz in Österreich beträgt 20 %, ermäßigte Sätze sind 10 % (etwa für viele Lebensmittel) und 13 %. Die Einfuhrumsatzsteuer wird auf den Zollwert plus Zoll berechnet. Vorsteuerabzugsberechtigte Unternehmen können sie unter bestimmten Voraussetzungen über das Finanzamtskonto abrechnen, statt sie an der Grenze zu zahlen.</p>
    <h2>4. Produktregeln</h2>
    <ul>
      <li><strong>Kennzeichnung auf Deutsch</strong> für Lebensmittel und Verbraucherprodukte</li>
      <li><strong>Lebensmittel und Gewürze:</strong> EU-Grenzwerte für Pestizidrückstände, Ethylenoxid und Aflatoxine; manche indische Gewürze werden an der EU-Grenze verstärkt kontrolliert</li>
      <li><strong>Leder und Textilien:</strong> REACH-Grenzwerte für Chrom VI und Azofarbstoffe</li>
      <li><strong>Spielzeug, Elektronik, Kosmetik:</strong> CE-Kennzeichnung bzw. Kosmetik-Notifizierung</li>
      <li><strong>Holz und Möbel:</strong> EUDR-Pflichten für Holzprodukte beachten</li>
    </ul>
    <h2>5. Transport von Indien nach Österreich</h2>
    <p>Container aus Nhava Sheva oder Mundra kommen meist über Koper, Triest oder Hamburg und gehen dann per Bahn oder Lkw nach Wien, Linz oder Graz. Luftfracht nach Wien eignet sich für Muster und Eilaufträge. Vergleichen Sie Lieferbedingungen mit unserem <a href="/incoterms-cost-comparison/">Incoterms-Vergleich</a> (auf Englisch).</p>
    <h2>6. Zahlung</h2>
    <p>Üblich sind 30 % Anzahlung und der Rest nach der Inspektion oder gegen Dokumente.</p>""",
 [("Wie hoch ist die Einfuhrumsatzsteuer in Österreich?", "Der Normalsatz beträgt 20 %, ermäßigte Sätze sind 10 % und 13 %. Sie wird auf den Zollwert plus Zoll berechnet und ist für vorsteuerabzugsberechtigte Unternehmen abziehbar."),
  ("Gibt es ein Freihandelsabkommen zwischen der EU und Indien?", "Die Verhandlungen wurden im Januar 2026 abgeschlossen, die Unterzeichnung ist für Dezember 2026 geplant. Bis zum Inkrafttreten gilt der normale TARIC-Satz."),
  ("Brauche ich eine EORI-Nummer?", "Ja. Jedes Unternehmen, das in die EU importiert, braucht eine EORI-Nummer; in Österreich beantragen Sie sie über das Unternehmensserviceportal.")],
 "Hallo, ich möchte Produkte aus Indien nach Österreich importieren")

# ---------- Schweiz ----------
mk("de", "de-CH", "/de/import-aus-indien-in-die-schweiz/", "de-schweiz",
 "Import aus Indien in die Schweiz | Teak & Tide",
 "Import aus Indien in die Schweiz: Freihandel EFTA-Indien seit 2025, keine Industriezölle, MWST 8,1 % oder 2,6 %, Ursprungsnachweis und Transport.",
 "Import aus Indien in die Schweiz: Freihandel, Zoll und MWST", "Was Schweizer Unternehmen beim Einkauf in Indien zu Zoll, Mehrwertsteuer und Ursprungsnachweis wissen müssen.", "Import in die Schweiz", "Schweiz",
 """<p>Schweizer Unternehmen kaufen in Indien Textilien und Bekleidung, Edelsteine und Schmuck, Chemikalien, Pharmaprodukte, Gewürze, Tee und Wohnaccessoires. Die Schweiz ist nicht in der EU und hat eigene Regeln, die für Käufe in Indien heute sehr günstig sind.</p>
    <h2>1. Keine Zölle auf Industriegüter</h2>
    <p>Seit dem 1. Januar 2024 erhebt die Schweiz keine Zölle mehr auf Industrieprodukte, unabhängig vom Herkunftsland. Textilien, Bekleidung, Schuhe, Lederwaren und Möbel aus Indien sind daher zollfrei. Für Agrarprodukte und Lebensmittel gelten weiter Zölle.</p>
    <h2>2. Freihandelsabkommen EFTA-Indien (TEPA)</h2>
    <p>Das Handels- und Wirtschaftspartnerschaftsabkommen zwischen den EFTA-Staaten und Indien ist am 1. Oktober 2025 in Kraft getreten. Für Importe in die Schweiz bringt es vor allem bei verarbeiteten Lebensmitteln und manchen Agrarprodukten Vorteile. Für den Präferenzzoll braucht es einen gültigen Ursprungsnachweis des indischen Lieferanten.</p>
    <h2>3. Mehrwertsteuer</h2>
    <p>Auf Importe wird die Schweizer MWST erhoben: Normalsatz 8,1 %, reduzierter Satz 2,6 % (zum Beispiel für Lebensmittel). Sie wird vom Bundesamt für Zoll und Grenzsicherheit (BAZG) auf den Warenwert inklusive Transport bis zur Grenze erhoben und ist für MWST-pflichtige Unternehmen als Vorsteuer abziehbar.</p>
    <h2>4. Anmeldung und Produktregeln</h2>
    <ul>
      <li>Zollanmeldung über das System Passar des BAZG, meist durch einen Spediteur</li>
      <li><strong>Lebensmittel:</strong> Schweizer Lebensmittelrecht mit Grenzwerten für Pestizide und Aflatoxine; Kennzeichnung in einer Amtssprache</li>
      <li><strong>Chemikalien und Leder:</strong> Schweizer Chemikalienrecht, weitgehend wie REACH</li>
      <li><strong>Holzverpackungen:</strong> nach ISPM 15 behandelt</li>
    </ul>
    <h2>5. Transport von Indien in die Schweiz</h2>
    <p>Container aus Nhava Sheva oder Mundra kommen meist über Genua, Rotterdam oder Hamburg und gehen dann per Bahn oder auf dem Rhein bis Basel. Luftfracht nach Zürich oder Genf eignet sich für Muster und Eilaufträge.</p>
    <h2>6. Zahlung</h2>
    <p>Üblich sind 30 % Anzahlung und der Rest nach der Inspektion oder gegen Dokumente. Vergleichen Sie Lieferbedingungen mit unserem <a href="/incoterms-cost-comparison/">Incoterms-Vergleich</a> (auf Englisch).</p>""",
 [("Zahlt man in der Schweiz Zoll auf Textilien aus Indien?", "Nein. Seit dem 1. Januar 2024 erhebt die Schweiz keine Zölle auf Industrieprodukte, auch nicht auf Textilien und Bekleidung. Es fällt aber die MWST an."),
  ("Seit wann gilt das Freihandelsabkommen EFTA-Indien?", "Seit dem 1. Oktober 2025. Für Importe in die Schweiz ist es vor allem bei Lebensmitteln und Agrarprodukten wichtig."),
  ("Wie hoch ist die MWST auf Importe in die Schweiz?", "8,1 % als Normalsatz und 2,6 % als reduzierter Satz, etwa für Lebensmittel. MWST-pflichtige Unternehmen können sie als Vorsteuer abziehen.")],
 "Hallo, ich möchte Produkte aus Indien in die Schweiz importieren")
print(OUT); add_solo(OUT)
