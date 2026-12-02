import sys, json, urllib.parse; sys.path.insert(0, "/home/claude/tk")
from lang_common import *
def cta(lang, msg):
    T = {"fr": ("Vous voulez qu'on s'en occupe ?", "Envoyez-nous le produit, la quantité et la destination. Nous trouvons et vérifions des fournisseurs en Inde et vous envoyons une comparaison des offres.", "Demander un devis"),
         "de": ("Sollen wir das für Sie übernehmen?", "Schicken Sie uns Produkt, Menge und Zielland. Wir finden und prüfen Lieferanten in Indien und senden Ihnen einen Angebotsvergleich.", "Angebot anfragen"),
         "pt": ("Quer que façamos isso por si?", "Envie-nos o produto, a quantidade e o destino. Encontramos e verificamos fornecedores na Índia e enviamos uma comparação de propostas.", "Pedir orçamento")}[lang]
    return f'<div class="cta-inline"><strong>{T[0]}</strong><p>{T[1]}</p><div class="actions" style="margin-top:0"><a class="btn btn-green" href="/contact/">{T[2]}</a><a class="btn btn-ghost" href="{WA}{urllib.parse.quote(msg)}" target="_blank" rel="noopener">WhatsApp +91 70423 67845</a></div></div>'
def landing(lang, L):
    lis = "".join(f"<li><strong>{a}</strong> {b}</li>" for a, b in L["diff"])
    ol = "".join(f"<li>{x}</li>" for x in L["steps"])
    return f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">{L['home']}</a> / {L['crumb']}</div><span class="eyebrow">{L['eye']}</span><h1>{L['h1']}</h1><p>{L['lede']}</p></div></section>
  <section class="block"><div class="wrap article">
    <p>{L['intro']}</p>
    <h2>{L['h_diff']}</h2><ul>{lis}</ul>
    <h2>{L['h_what']}</h2><p>{L['what']}</p>
    <h2>{L['h_how']}</h2><ol>{ol}</ol>
    {L.get('extra','')}
    {cta(lang, L['wa'])}
    %FAQ%
  </div></section>"""
OUT = []
# ---------- French landing ----------
FR = dict(home="Accueil", crumb="Agent de sourcing en Inde", eye="Pour les acheteurs en France, Belgique, Suisse et Canada", h1="Un agent de sourcing en Inde qui travaille pour vous",
 lede="Un agent indépendant basé dans la région de Delhi pour les importateurs, marques et distributeurs qui veulent acheter en Inde en toute sécurité.",
 intro="Un agent de sourcing, c'est votre équipe sur place. Au lieu de chercher dans des annuaires, de relancer des fournisseurs et de voyager en Inde, vous nous dites ce dont vous avez besoin et nous faisons le travail : trouver les bons fabricants, comparer les offres, négocier, vérifier les échantillons, suivre la production et inspecter la marchandise avant l'expédition.",
 h_diff="Ce qui nous distingue", diff=[("Aucun lien avec un fournisseur.", "Nous cherchons de nouveaux fournisseurs pour chaque demande, au lieu de proposer toujours les mêmes usines."), ("Payé par vous, pas par les fournisseurs.", "Notre seul objectif : la bonne qualité au bon prix."), ("Vous connaissez chaque fournisseur.", "Nous partageons les noms et coordonnées, et vous payez le fournisseur directement."), ("Langue et terrain.", "Nous négocions en hindi et connaissons les pôles de fabrication indiens.")],
 h_what="Ce que nous sourçons", what="Épices, fruits secs, plantes ayurvédiques, riz, légumineuses et céréales, maroquinerie à votre marque, artisanat en laiton, bois, marbre et céramique, textiles et linge de maison.",
 h_how="Comment nous travaillons", steps=["Vous nous envoyez votre besoin : produit, quantité, spécification, destination et prix cible.", "Nous cherchons et vérifions des fournisseurs et vous envoyons une comparaison des offres, en général sous 7 à 10 jours.", "Nous contrôlons les échantillons et vous les envoyons pour validation.", "Nous suivons la production avec des photos régulières et inspectons avant l'expédition.", "Nous coordonnons les documents d'export et le fret en EXW, FOB, CIF ou DDP."],
 extra='<p>À lire aussi : <a href="/fr/importer-d-inde-en-france/">Comment importer d\'Inde en France</a></p>', wa="Bonjour, je souhaite acheter des produits en Inde")
qs = [("Êtes-vous liés à des fournisseurs ?", "Non. Nous sommes un agent indépendant : nous cherchons de nouveaux fournisseurs pour chaque demande et travaillons uniquement pour l'acheteur."), ("En combien de temps recevez-vous les offres ?", "En général 7 à 10 jours après réception de la spécification complète du produit."), ("Est-ce que je paie le fournisseur directement ?", "Oui. Nous vous donnons le nom et les coordonnées du fournisseur et vous le payez directement. Nous facturons uniquement nos honoraires.")]
OUT.append(page("/fr/", "fr-home", "fr", "Agent de sourcing en Inde | Teak & Tide", "Agent de sourcing indépendant en Inde : recherche et vérification de fournisseurs, négociation, contrôle des échantillons et inspection avant expédition.", "/sourcing-agent-in-india/", landing("fr", FR), qs, "Agent de sourcing en Inde"))
# ---------- French France guide ----------
qs = [("Existe-t-il un accord commercial entre l'UE et l'Inde ?", "Les négociations ont été conclues en janvier 2026 et la signature est prévue pour décembre 2026. Tant qu'il n'est pas en vigueur, le droit de douane normal de l'UE (TARIC) s'applique."), ("Faut-il payer la TVA à la douane ?", "Non, pas pour les entreprises assujetties : depuis 2022, la TVA à l'importation est autoliquidée sur la déclaration de TVA."), ("Par quel port arrive la marchandise d'Inde ?", "Surtout Le Havre pour Paris et le nord, et Marseille-Fos pour le sud. Certains importateurs passent aussi par Anvers ou Rotterdam.")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/fr/">Agent de sourcing en Inde</a> / Importer en France</div><span class="eyebrow">Guide acheteur · France</span><h1>Importer d'Inde en France : EORI, droits de douane, TVA et étiquetage</h1><p>Ce qu'une entreprise française doit enregistrer, ce qu'elle paiera, et comment fonctionne la TVA à l'importation.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">Par Ashu Kumar Dhakre</p>
    <p>La France achète à l'Inde des vêtements et du linge de maison, de la maroquinerie, des bijoux, des épices et du thé, de l'artisanat, des produits chimiques et des pièces mécaniques. Comme tous les pays de l'UE, la France applique les droits de douane et les règles produits de l'UE. Deux points sont propres à la France : le paiement de la TVA à l'importation et les règles de langue sur les étiquettes.</p>
    <h2>1. Obtenir un numéro EORI</h2>
    <p>Un numéro EORI est obligatoire pour toute importation dans l'UE. Les entreprises françaises le demandent à la douane, en général à partir de leur numéro SIRET. Votre représentant en douane ne peut pas dédouaner sans lui.</p>
    <h2>2. Trouver le droit de douane de l'UE</h2>
    <p>Les droits sont fixés par l'UE et publiés dans la base TARIC. Vérifiez le code exact de votre produit : les épices et de nombreuses matières premières sont faiblement taxées ou exonérées, tandis que les vêtements paient souvent 12 %. Certains produits indiens bénéficient du SPG, mais beaucoup de lignes textiles non.</p>
    <p>L'UE et l'Inde ont conclu en janvier 2026 les négociations d'un accord de libre-échange. La signature est prévue pour décembre 2026 et l'accord doit ensuite être ratifié avant toute baisse des droits. Pour l'instant, utilisez le taux TARIC en vigueur à la date d'importation. Une fois l'accord en vigueur, de nombreux produits indiens comme le textile, le cuir et la chaussure devraient entrer sans droits.</p>
    <h2>3. TVA et autoliquidation à l'importation</h2>
    <p>La France applique une TVA de 20 % sur la plupart des produits et de 5,5 % sur la plupart des denrées alimentaires. Depuis 2022, les entreprises assujetties déclarent la TVA à l'importation sur leur déclaration de TVA habituelle au lieu de la payer à la douane (autoliquidation de la TVA à l'importation). Concrètement, pas de sortie de trésorerie à l'arrivée du conteneur.</p>
    <p>Les départements d'outre-mer, comme La Réunion ou la Martinique, sont hors du territoire TVA de l'UE et appliquent l'octroi de mer : traitez-les comme des destinations à part.</p>
    <h2>4. Règles produits et étiquetage</h2>
    <ul>
      <li><strong>Langue française :</strong> informations, étiquettes et notices des produits de consommation vendus en France doivent être en français.</li>
      <li><strong>Alimentaire et épices :</strong> les limites de l'UE pour les pesticides, les aflatoxines et l'oxyde d'éthylène s'appliquent. Demandez un rapport de laboratoire sur votre lot avant l'expédition.</li>
      <li><strong>Textile et cuir :</strong> étiquette de composition, limites REACH sur les colorants restreints et le chrome VI. La France a aussi ses propres règles d'étiquetage environnemental et de tri (Triman) pour de nombreux produits.</li>
      <li><strong>Jouets, électrique, cosmétiques :</strong> marquage CE ou notification cosmétique UE avant la vente.</li>
    </ul>
    <h2>5. Transport de l'Inde vers la France</h2>
    <p>Le Havre est la principale porte d'entrée pour Paris et le nord de la France, et Marseille-Fos dessert le sud. Certains importateurs passent aussi par Anvers ou Rotterdam puis acheminent par camion. Le fret maritime part en général de Nhava Sheva ou Mundra. Le fret aérien vers Paris-Charles de Gaulle convient aux échantillons et aux envois urgents.</p>
    <h2>6. Vérifier le fournisseur</h2>
    <p>Vérifiez l'enregistrement GST et le code import-export (IEC), faites un appel vidéo en direct depuis l'usine, validez un échantillon de pré-production et inspectez avant de payer le solde.</p>
    <p style="font-size:14px;color:#56655e">Outils gratuits (en anglais) : <a href="/import-duty-checker/">vérificateur de droits de douane</a> · <a href="/hs-code-finder-india/">recherche de code SH</a> · <a href="/free-tools/">calculateur du coût rendu</a></p>
    {cta("fr", "Bonjour, je souhaite importer des produits d'Inde en France")}
    %FAQ%
  </div></section>"""
OUT.append(page("/fr/importer-d-inde-en-france/", "fr-france", "fr", "Importer d'Inde en France (2026) | Teak & Tide", "Guide pour importer d'Inde en France : EORI, droits TARIC, TVA de 20 % ou 5,5 % et autoliquidation, étiquetage en français, ports et contrôle fournisseur.", "/blog/import-from-india-to-france/", body, qs, "Importer d'Inde en France", "Importer d'Inde en France : EORI, droits de douane, TVA et étiquetage"))
# ---------- German landing ----------
DE = dict(home="Startseite", crumb="Einkaufsagent in Indien", eye="Für Einkäufer in Deutschland, Österreich und der Schweiz", h1="Ein Einkaufsagent in Indien, der für Sie arbeitet",
 lede="Ein unabhängiger Agent in der Region Delhi für Importeure, Marken und Händler, die sicher in Indien einkaufen wollen.",
 intro="Ein Einkaufsagent ist Ihr Team vor Ort. Statt Verzeichnisse zu durchsuchen, Antworten hinterherzulaufen und nach Indien zu reisen, sagen Sie uns, was Sie brauchen, und wir erledigen die Arbeit: passende Hersteller finden, Angebote vergleichen, verhandeln, Muster prüfen, die Produktion begleiten und die Ware vor dem Versand inspizieren.",
 h_diff="Was uns unterscheidet", diff=[("Keine Bindung an Lieferanten.", "Wir suchen für jede Anfrage neue Lieferanten, statt immer dieselben Fabriken zu empfehlen."), ("Von Ihnen bezahlt, nicht vom Lieferanten.", "Unser einziges Ziel: die richtige Qualität zum richtigen Preis."), ("Sie kennen jeden Lieferanten.", "Wir nennen Namen und Kontaktdaten, und Sie bezahlen den Lieferanten direkt."), ("Sprache und Ortskenntnis.", "Wir verhandeln auf Hindi und kennen Indiens Produktionszentren.")],
 h_what="Was wir beschaffen", what="Gewürze, Trockenfrüchte und Nüsse, ayurvedische Kräuter, Reis, Hülsenfrüchte und Getreide, Lederwaren unter Ihrer Marke, Kunsthandwerk aus Messing, Holz, Marmor und Keramik, Textilien und Heimtextilien.",
 h_how="So arbeiten wir", steps=["Sie senden uns Ihre Anfrage: Produkt, Menge, Spezifikation, Zielland und Zielpreis.", "Wir suchen und prüfen Lieferanten und senden Ihnen einen Angebotsvergleich, meist innerhalb von 7 bis 10 Tagen.", "Wir prüfen die Muster und schicken sie Ihnen zur Freigabe.", "Wir begleiten die Produktion mit regelmäßigen Fotos und inspizieren vor dem Versand.", "Wir koordinieren Exportdokumente und Fracht zu EXW, FOB, CIF oder DDP."],
 extra='<p>Lesen Sie auch: <a href="/de/import-aus-indien-nach-deutschland/">Import aus Indien nach Deutschland</a></p>', wa="Hallo, ich möchte Produkte aus Indien einkaufen")
qs = [("Sind Sie an bestimmte Lieferanten gebunden?", "Nein. Wir sind ein unabhängiger Agent, suchen für jede Anfrage neue Lieferanten und arbeiten nur für den Einkäufer."), ("Wie schnell erhalte ich Angebote?", "In der Regel 7 bis 10 Tage nach Erhalt der vollständigen Produktspezifikation."), ("Bezahle ich den Lieferanten direkt?", "Ja. Wir nennen Ihnen Namen und Daten des Lieferanten, und Sie bezahlen ihn direkt. Wir berechnen nur unser Honorar.")]
OUT.append(page("/de/", "de-home", "de", "Einkaufsagent in Indien | Teak & Tide", "Unabhängiger Einkaufsagent in Indien: Lieferanten finden und prüfen, verhandeln, Muster prüfen und Ware vor dem Versand inspizieren.", "/sourcing-agent-in-india/", landing("de", DE), qs, "Einkaufsagent in Indien"))
# ---------- German Germany guide ----------
qs = [("Gibt es ein Freihandelsabkommen zwischen der EU und Indien?", "Die Verhandlungen wurden Anfang 2026 abgeschlossen. Das Abkommen muss noch unterzeichnet und ratifiziert werden; bis dahin gilt der normale EU-Zollsatz (TARIC)."), ("Wie hoch ist die Einfuhrumsatzsteuer?", "19 % für die meisten Waren, 7 % für die meisten Lebensmittel. Vorsteuerabzugsberechtigte Unternehmen können sie in der Regel zurückholen."), ("In welchem Hafen kommt die Ware aus Indien an?", "Meist in Hamburg oder Bremerhaven. Die Seefracht dauert oft etwa vier bis sechs Wochen.")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/de/">Einkaufsagent in Indien</a> / Import nach Deutschland</div><span class="eyebrow">Leitfaden für Einkäufer · Deutschland</span><h1>Import aus Indien nach Deutschland: EORI, Zoll, Einfuhrumsatzsteuer und Produktregeln</h1><p>Was ein deutsches Unternehmen einrichten muss, was es zahlt und welche EU-Regeln für indische Produkte wichtig sind.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">Von Ashu Kumar Dhakre</p>
    <p>Deutschland ist einer der größten Handelspartner Indiens in Europa. Deutsche Unternehmen kaufen in Indien Textilien und Heimtextilien, Lederwaren, Gewürze und Tee, Autoteile, Maschinenteile, Chemikalien und Kunsthandwerk. Da Deutschland in der EU ist, gelten überwiegend EU-Regeln, mit einigen deutschen Ergänzungen.</p>
    <h2>1. EORI-Nummer beantragen</h2>
    <p>Jedes Unternehmen, das in die EU importiert, braucht eine EORI-Nummer. In Deutschland beantragen Sie sie beim Zoll. Sie ist kostenlos, und ohne sie kann Ihr Zollagent keine Einfuhranmeldung abgeben.</p>
    <h2>2. EU-Zollsatz ermitteln</h2>
    <p>Der Zoll wird auf EU-Ebene festgelegt und ist in allen Mitgliedstaaten gleich. Suchen Sie den Code Ihres Produkts in der TARIC-Datenbank. Viele Rohstoffe und einige Gewürze sind zollfrei oder niedrig verzollt; Bekleidung liegt oft bei 12 %, Schuhe können höher liegen.</p>
    <p>Indien erhält für einige Produkte ermäßigte APS-Zölle (GSP), aber mehrere indische Sektoren, darunter viele Textilien, sind „graduiert“ und zahlen den normalen Satz. Die EU und Indien haben Anfang 2026 die Verhandlungen über ein Freihandelsabkommen abgeschlossen, doch es muss noch unterzeichnet und ratifiziert werden. Kalkulieren Sie bis dahin mit dem heutigen TARIC-Satz.</p>
    <h2>3. Einfuhrumsatzsteuer</h2>
    <p>Deutschland erhebt Einfuhrumsatzsteuer von 19 %, für die meisten Lebensmittel 7 %. Sie wird auf den Zollwert plus Zoll und Fracht bis zur EU-Grenze berechnet. Vorsteuerabzugsberechtigte Unternehmen können sie normalerweise zurückholen.</p>
    <h2>4. Produktregeln prüfen</h2>
    <ul>
      <li><strong>Lebensmittel und Gewürze:</strong> EU-Grenzwerte für Pestizidrückstände, Aflatoxine und Kontaminanten gelten. Einige indische Gewürze und Kräuter stehen auf der EU-Liste für verstärkte Grenzkontrollen; verlangen Sie vor dem Versand Laborberichte eines akkreditierten Labors.</li>
      <li><strong>Textilien und Leder:</strong> REACH beschränkt bestimmte Azofarbstoffe, Chrom VI in Leder und andere Chemikalien. Für Textilien ist eine Faserkennzeichnung Pflicht.</li>
      <li><strong>Spielzeug, Elektrogeräte und Kosmetik:</strong> brauchen vor dem Verkauf eine CE-Kennzeichnung oder EU-Kosmetikregistrierung.</li>
      <li><strong>Sorgfaltspflichten in der Lieferkette:</strong> Größere deutsche Einkäufer müssen Menschenrechts- und Umweltrisiken in ihrer Lieferkette prüfen. Auch kleinere Einkäufer werden von ihren Handelskunden oft danach gefragt.</li>
    </ul>
    <h2>5. Versand von Indien nach Deutschland</h2>
    <p>Seefracht startet meist in Nhava Sheva (Mumbai) oder Mundra und kommt in Hamburg oder Bremerhaven an. Die Laufzeit hängt von der Route ab und liegt oft bei etwa vier bis sechs Wochen. Luftfracht von Delhi oder Mumbai nach Frankfurt ist viel schneller und eignet sich für Muster und eilige, hochwertige Aufträge.</p>
    <h2>6. Lieferanten prüfen</h2>
    <p>Prüfen Sie die GST-Registrierung und den Import-Export-Code (IEC) des Lieferanten, verlangen Sie einen Live-Videoanruf aus der Fabrik, geben Sie Produktionsmuster frei und zahlen Sie den Rest erst nach einer Inspektion vor dem Versand.</p>
    <p style="font-size:14px;color:#56655e">Kostenlose Tools (auf Englisch): <a href="/import-duty-checker/">Zoll-Checker</a> · <a href="/hs-code-finder-india/">HS-Code-Suche</a> · <a href="/aql-calculator/">AQL-Rechner</a></p>
    {cta("de", "Hallo, ich möchte Produkte aus Indien nach Deutschland importieren")}
    %FAQ%
  </div></section>"""
OUT.append(page("/de/import-aus-indien-nach-deutschland/", "de-germany", "de", "Import aus Indien nach Deutschland | Teak & Tide", "Leitfaden für den Import aus Indien nach Deutschland: EORI, TARIC-Zoll, Einfuhrumsatzsteuer 19 % oder 7 %, Produktregeln, Häfen und Lieferantenprüfung.", "/blog/import-from-india-to-germany/", body, qs, "Import aus Indien nach Deutschland", "Import aus Indien nach Deutschland: EORI, Zoll, Einfuhrumsatzsteuer und Produktregeln"))
# ---------- Portuguese landing ----------
PT = dict(home="Início", crumb="Agente de compras na Índia", eye="Para compradores no Brasil, em Portugal e nos países lusófonos", h1="Um agente de compras na Índia que trabalha para si",
 lede="Um agente independente na região de Deli para importadores, marcas e distribuidores que querem comprar na Índia com segurança.",
 intro="Um agente de compras é a sua equipa no terreno. Em vez de procurar em diretórios, insistir por respostas e viajar até à Índia, diz-nos o que precisa e nós fazemos o trabalho: encontrar os fabricantes certos, comparar propostas, negociar, verificar amostras, acompanhar a produção e inspecionar a mercadoria antes do envio.",
 h_diff="O que nos diferencia", diff=[("Sem ligação a fornecedores.", "Procuramos fornecedores novos para cada pedido, em vez de indicar sempre as mesmas fábricas."), ("Pago por si, não pelo fornecedor.", "O nosso único objetivo é a qualidade certa ao preço certo."), ("Conhece cada fornecedor.", "Partilhamos nomes e contactos, e paga ao fornecedor diretamente."), ("Língua e conhecimento local.", "Negociamos em hindi e conhecemos os polos de produção da Índia.")],
 h_what="O que compramos para si", what="Especiarias, frutos secos, ervas ayurvédicas, arroz, leguminosas e cereais, artigos de couro com a sua marca, artesanato em latão, madeira, mármore e cerâmica, têxteis e têxteis-lar.",
 h_how="Como trabalhamos", steps=["Envia-nos o pedido: produto, quantidade, especificação, destino e preço-alvo.", "Procuramos e verificamos fornecedores e enviamos uma comparação de propostas, normalmente em 7 a 10 dias.", "Verificamos as amostras e enviamo-las para a sua aprovação.", "Acompanhamos a produção com fotos regulares e inspecionamos antes do envio.", "Coordenamos os documentos de exportação e o frete em EXW, FOB, CIF ou DDP."],
 wa="Olá, quero comprar produtos da Índia")
qs = [("Estão ligados a algum fornecedor?", "Não. Somos um agente independente: procuramos fornecedores novos para cada pedido e trabalhamos apenas para o comprador."), ("Quanto tempo demoram as propostas?", "Normalmente 7 a 10 dias depois de recebermos a especificação completa do produto."), ("Pago diretamente ao fornecedor?", "Sim. Damos-lhe o nome e os dados do fornecedor e paga-lhe diretamente. Nós cobramos apenas os nossos honorários.")]
OUT.append(page("/pt/", "pt-home", "pt", "Agente de compras na Índia | Teak & Tide", "Agente de compras independente na Índia: procuramos e verificamos fornecedores, negociamos, verificamos amostras e inspecionamos antes do envio.", "/sourcing-agent-in-india/", landing("pt", PT), qs, "Agente de compras na Índia"))
# ---------- Arabic Qatar ----------
qs = [("هل توجد ضريبة قيمة مضافة في قطر؟", "لا. لم تطبّق قطر ضريبة القيمة المضافة حتى الآن، لذلك تدفع الواردات الرسوم الجمركية فقط."), ("كم الرسوم الجمركية على السلع الهندية في قطر؟", "5% على القيمة CIF لمعظم السلع، وكثير من الأغذية الأساسية معفاة."), ("هل تحتاج المستندات إلى تصديق؟", "نعم، الفاتورة التجارية وشهادة المنشأ للشحنات التجارية تحتاج عادةً إلى تصديق مع رسوم. تأكّد من الإجراء الحالي مع وكيل التخليص.")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/ar/">وكيل توريد في الهند</a> / قطر</div><span class="eyebrow">دليل المشتري · قطر</span><h1>الاستيراد من الهند إلى قطر: الرسوم الجمركية والتراخيص وتصديق المستندات</h1><p>من يحق له الاستيراد، وما الرسوم المطبّقة، وأي المستندات تحتاج إلى تصديق، وكيف تصل البضاعة إلى ميناء حمد.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">بقلم Ashu Kumar Dhakre</p>
    <p>الهند من أهم موردي الغذاء إلى قطر. يشتري المستوردون القطريون من الهند الأرز والتوابل والخضار والفواكه والشاي واللحوم ومنتجات الألبان، إلى جانب المنسوجات ومواد البناء والأثاث والحرف اليدوية. القواعد أبسط من أوروبا، لكن المستندات يجب أن تكون دقيقة.</p>
    <h2>1. من يحق له الاستيراد</h2>
    <p>الاستيراد التجاري إلى قطر يتم عبر شركة لديها سجل تجاري قطري ومقيّدة في سجل المستوردين. يعمل الموردون الأجانب عادةً عبر مستورد أو موزّع أو وكيل محلي يملك هذه التسجيلات. وتُقدَّم البيانات الجمركية إلكترونياً عبر نظام التخليص الجمركي في قطر، غالباً عن طريق وكيل تخليص مرخّص.</p>
    <h2>2. الرسوم الجمركية</h2>
    <p>قطر جزء من الاتحاد الجمركي الخليجي وتطبّق رسماً بنسبة 5% على القيمة CIF لمعظم السلع. وكثير من الأغذية الأساسية معفاة، ومنها الحبوب والتوابل والشاي والسكر والفواكه والخضار الطازجة. وبعض السلع تدفع أكثر بكثير: منتجات لحم الخنزير والتبغ والكحول 100%، وبعض منتجات الحديد 20%.</p>
    <p>قد تتغيّر الرسوم لمنتجات معيّنة. مثلاً أعلنت قطر رفع الرسوم على منتجات مختارة من الدجاج والمنتجات الزراعية اعتباراً من 15 نوفمبر 2026 لدعم الإنتاج المحلي، لذلك تحقّق من الرسم الحالي لرمز منتجك قبل أن تعطي سعراً لعميلك.</p>
    <h2>3. لا ضريبة قيمة مضافة حالياً</h2>
    <p>لم تطبّق قطر ضريبة القيمة المضافة، لذلك تدفع الواردات حالياً الرسوم الجمركية فقط. اتفقت دول الخليج على إطار موحّد للضريبة منذ سنوات وقد تطبّقها قطر لاحقاً، فتابع الإعلانات إذا كنت تخطط للأسعار على المدى الطويل.</p>
    <h2>4. المستندات والتصديق</h2>
    <ul>
      <li>فاتورة تجارية وقائمة تعبئة</li>
      <li>شهادة منشأ، تصدرها عادةً غرفة تجارة هندية أو مجلس تصدير</li>
      <li>بوليصة شحن أو بوليصة شحن جوي</li>
      <li>شهادات صحية أو شهادة صحة نباتية للأغذية والمنتجات النباتية</li>
    </ul>
    <p>الفاتورة التجارية وشهادة المنشأ للشحنات التجارية تحتاج عادةً إلى تصديق، مع رسوم. تأكّد من الإجراء الحالي مع وكيل التخليص قبل شحن البضاعة. الختم الناقص هو أكثر أسباب التأخير شيوعاً في ميناء حمد.</p>
    <h2>5. قواعد الغذاء</h2>
    <p>تفحص وزارة الصحة العامة في قطر الأغذية المستوردة. يجب أن تكون الملصقات بالعربية (ويمكن إضافة الإنجليزية)، مع تاريخ الإنتاج والانتهاء ومدة صلاحية متبقية كافية. اللحوم والدواجن يجب أن تأتي من مسالخ معتمدة مع شهادة حلال. اتفق على هذه التفاصيل مع المورد قبل الإنتاج.</p>
    <h2>6. الشحن من الهند إلى قطر</h2>
    <p>معظم الشحن البحري ينطلق من موندرا أو نافا شيفا إلى ميناء حمد جنوب الدوحة، عبر طريق قصير في بحر العرب. والشحن الجوي من دلهي أو مومباي أو كوتشي إلى مطار حمد الدولي شائع للمنتجات الطازجة والطلبات العاجلة.</p>
    <h2>7. تحقّق من المورد</h2>
    <p>تأكّد من تسجيل المورد في GST ومن رمز IEC، واطلب مكالمة فيديو من المصنع، ووافق على عيّنة، وافحص البضاعة قبل دفع الرصيد. وللأسواق الخليجية الأخرى اقرأ: <a href="/ar/import-from-india-to-saudi-arabia/">السعودية</a> · <a href="/ar/import-from-india-to-uae/">الإمارات</a></p>
    {cta_ar(MA)}
    %FAQ%
  </div></section>"""
OUT.append(page("/ar/import-from-india-to-qatar/", "ar-qatar", "ar", "الاستيراد من الهند إلى قطر | Teak & Tide", "دليل الاستيراد من الهند إلى قطر: سجل المستوردين، رسوم 5% على القيمة CIF، لا ضريبة قيمة مضافة، تصديق المستندات، قواعد الغذاء والشحن إلى ميناء حمد.", "/blog/import-from-india-to-qatar/", body, qs, "الاستيراد من الهند إلى قطر", "الاستيراد من الهند إلى قطر: الرسوم الجمركية والتراخيص وتصديق المستندات"))
prev = json.load(open("/home/claude/tk/lang_pairs.json"))
json.dump(prev + OUT, open("/home/claude/tk/lang_pairs.json", "w"))
print(OUT)
