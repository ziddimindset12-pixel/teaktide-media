import sys, json; sys.path.insert(0, "/home/claude/tk")
from lang_prod import build
EN = "/spices/"; OUT = []
R = lambda *a: "".join(a)

OUT.append(build("es", "/es/especias-de-india/", "es-especias", EN,
 "Proveedores de especias en la India | Teak & Tide",
 "Cómo comprar especias en la India al por mayor: zonas de origen, grados, análisis de pesticidas y óxido de etileno, documentos, MOQ y muestras.",
 "Comprar especias en la India al por mayor: origen, calidad y análisis", "Comino, cúrcuma, pimienta, cardamomo, chile y más: lo que debe saber antes de pedir especias a un proveedor indio.", "Guía de producto · Especias", "Especias de la India",
 """<p>La India es el mayor productor y exportador de especias del mundo. Bien compradas, son de excelente calidad y buen precio; mal compradas, pueden ser rechazadas en destino por residuos o contaminación. Esta guía resume lo que revisamos para nuestros clientes.</p>
    <h2>1. Zonas de origen</h2>
    <ul>
      <li><strong>Kerala y Karnataka:</strong> pimienta negra, cardamomo verde, clavo, nuez moscada</li>
      <li><strong>Unjha (Gujarat):</strong> el mayor mercado de semillas: comino, hinojo, cilantro, ajwain</li>
      <li><strong>Guntur (Andhra Pradesh):</strong> chiles secos y en polvo</li>
      <li><strong>Erode, Nizamabad y Sangli:</strong> cúrcuma</li>
    </ul>
    <h2>2. Qué especificar</h2>
    <p>Indique la forma (entera, molida o triturada), el grado, la humedad máxima, el aceite volátil y, según la especia, la curcumina (cúrcuma), el color ASTA y el picor (chile) o la densidad (pimienta). Pida especias esterilizadas al vapor si su mercado lo exige. Una especificación clara evita discusiones después.</p>
    <h2>3. Seguridad alimentaria</h2>
    <p>Los riesgos principales son los residuos de pesticidas, el óxido de etileno, las aflatoxinas y la salmonela. En la UE varias especias indianas tienen controles reforzados en frontera, y en América Latina las autoridades sanitarias también analizan los lotes. Exija un informe de un laboratorio acreditado (NABL) de cada lote antes del embarque, no solo de la muestra.</p>
    <h2>4. Documentos</h2>
    <ul>
      <li>Exportador registrado en el Spices Board of India</li>
      <li>Certificado fitosanitario y certificado de origen</li>
      <li>Certificado de análisis (COA) del lote</li>
      <li>Factura comercial, lista de empaque y conocimiento de embarque</li>
    </ul>
    <h2>5. MOQ, envase y muestras</h2>
    <p>Las especias a granel suelen ir en sacos de 25 o 50 kg; también se pueden pedir envases de consumo con su marca. Muchos exportadores piden al menos un palé o un contenedor de 20 pies, aunque algunos aceptan pedidos mixtos. Pida muestras de 100 a 500 g y compárelas con la especificación antes de confirmar.</p>
    <h2>6. Cómo le ayudamos</h2>
    <p>Buscamos exportadores registrados, comparamos ofertas, revisamos los informes de laboratorio e inspeccionamos antes del envío. Vea también nuestra <a href="/spices/">página de especias</a> (en inglés).</p>""",
 [("¿Dónde se producen las mejores especias de la India?", "Depende de la especia: pimienta y cardamomo en Kerala, comino e hinojo en Gujarat (Unjha), chile en Guntur y cúrcuma en Erode, Nizamabad y Sangli."),
  ("¿Qué análisis debo pedir para especias indias?", "Residuos de pesticidas, óxido de etileno, aflatoxinas y microbiología (salmonela), de un laboratorio acreditado y para cada lote."),
  ("¿Cuál es el pedido mínimo de especias?", "Para granel, muchos exportadores piden un palé o un contenedor de 20 pies, pero algunos aceptan pedidos mixtos más pequeños.")],
 "Hola, quiero comprar especias de la India",
 '<p>Lea también: <a href="/es/importar-de-india-a-espana/">España</a> · <a href="/es/importar-de-india-a-mexico/">México</a> · <a href="/es/textiles-de-india/">Textiles</a> · <a href="/es/articulos-de-cuero-india/">Cuero</a></p>'))

OUT.append(build("fr", "/fr/epices-d-inde/", "fr-epices", EN,
 "Fournisseurs d'épices en Inde | Teak & Tide",
 "Acheter des épices en Inde en gros : zones d'origine, qualités, analyses pesticides et oxyde d'éthylène, documents, MOQ et échantillons.",
 "Acheter des épices en Inde en gros : origine, qualité et analyses", "Cumin, curcuma, poivre, cardamome, piment : ce qu'il faut savoir avant de commander des épices à un fournisseur indien.", "Guide produit · Épices", "Épices d'Inde",
 """<p>L'Inde est le premier producteur et exportateur d'épices au monde. Bien achetées, elles sont d'excellente qualité à bon prix ; mal achetées, elles peuvent être refusées à destination pour résidus ou contamination. Voici ce que nous vérifions pour nos clients.</p>
    <h2>1. Zones d'origine</h2>
    <ul>
      <li><strong>Kerala et Karnataka :</strong> poivre noir, cardamome verte, girofle, muscade</li>
      <li><strong>Unjha (Gujarat) :</strong> le plus grand marché de graines : cumin, fenouil, coriandre, ajowan</li>
      <li><strong>Guntur (Andhra Pradesh) :</strong> piments secs et en poudre</li>
      <li><strong>Erode, Nizamabad et Sangli :</strong> curcuma</li>
    </ul>
    <h2>2. Ce qu'il faut préciser</h2>
    <p>Indiquez la forme (entière, moulue ou concassée), la qualité, l'humidité maximale, l'huile volatile et, selon l'épice, la curcumine (curcuma), la couleur ASTA et le piquant (piment) ou la densité (poivre). Demandez des épices stérilisées à la vapeur si votre marché l'exige.</p>
    <h2>3. Sécurité alimentaire</h2>
    <p>Les principaux risques sont les résidus de pesticides, l'oxyde d'éthylène, les aflatoxines et les salmonelles. Dans l'UE, plusieurs épices indiennes font l'objet de contrôles renforcés à la frontière. Exigez un rapport d'un laboratoire accrédité (NABL) pour chaque lot avant l'expédition, pas seulement pour l'échantillon.</p>
    <h2>4. Documents</h2>
    <ul>
      <li>Exportateur enregistré auprès du Spices Board of India</li>
      <li>Certificat phytosanitaire et certificat d'origine</li>
      <li>Certificat d'analyse (COA) du lot</li>
      <li>Facture commerciale, liste de colisage et connaissement</li>
    </ul>
    <h2>5. MOQ, emballage et échantillons</h2>
    <p>Les épices en vrac partent souvent en sacs de 25 ou 50 kg ; on peut aussi commander des emballages consommateur à votre marque. Beaucoup d'exportateurs demandent au moins une palette ou un conteneur de 20 pieds, certains acceptent des commandes mixtes. Demandez des échantillons de 100 à 500 g.</p>
    <h2>6. Comment nous aidons</h2>
    <p>Nous trouvons des exportateurs enregistrés, comparons les offres, vérifions les rapports de laboratoire et inspectons avant l'expédition. Voir aussi notre <a href="/spices/">page épices</a> (en anglais).</p>""",
 [("Où sont produites les meilleures épices d'Inde ?", "Cela dépend de l'épice : poivre et cardamome au Kerala, cumin et fenouil au Gujarat (Unjha), piment à Guntur et curcuma à Erode, Nizamabad et Sangli."),
  ("Quelles analyses demander pour des épices indiennes ?", "Résidus de pesticides, oxyde d'éthylène, aflatoxines et microbiologie (salmonelles), par un laboratoire accrédité et pour chaque lot."),
  ("Quelle est la commande minimum d'épices ?", "En vrac, beaucoup d'exportateurs demandent une palette ou un conteneur de 20 pieds, mais certains acceptent des commandes mixtes plus petites.")],
 "Bonjour, je souhaite acheter des épices en Inde",
 '<p>À lire aussi : <a href="/fr/importer-d-inde-en-france/">Importer en France</a> · <a href="/fr/textile-d-inde/">Textile</a> · <a href="/fr/maroquinerie-inde/">Maroquinerie</a></p>'))

OUT.append(build("de", "/de/gewuerze-aus-indien/", "de-gewuerze", EN,
 "Gewürzlieferanten in Indien | Teak & Tide",
 "Gewürze aus Indien im Großhandel einkaufen: Anbaugebiete, Qualitäten, Tests auf Pestizide und Ethylenoxid, Dokumente, Mindestmengen und Muster.",
 "Gewürze aus Indien im Großhandel: Herkunft, Qualität und Laborprüfung", "Kreuzkümmel, Kurkuma, Pfeffer, Kardamom, Chili: Was Sie wissen sollten, bevor Sie bei einem indischen Lieferanten bestellen.", "Produktleitfaden · Gewürze", "Gewürze aus Indien",
 """<p>Indien ist der größte Gewürzproduzent und -exporteur der Welt. Gut eingekauft sind indische Gewürze hochwertig und preiswert; schlecht eingekauft können sie im Zielland wegen Rückständen oder Verunreinigungen abgelehnt werden. Das prüfen wir für unsere Kunden.</p>
    <h2>1. Anbaugebiete</h2>
    <ul>
      <li><strong>Kerala und Karnataka:</strong> schwarzer Pfeffer, grüner Kardamom, Nelken, Muskat</li>
      <li><strong>Unjha (Gujarat):</strong> größter Saatgewürzmarkt: Kreuzkümmel, Fenchel, Koriander, Ajowan</li>
      <li><strong>Guntur (Andhra Pradesh):</strong> getrocknete Chilis und Chilipulver</li>
      <li><strong>Erode, Nizamabad und Sangli:</strong> Kurkuma</li>
    </ul>
    <h2>2. Was Sie spezifizieren sollten</h2>
    <p>Geben Sie Form (ganz, gemahlen oder geschrotet), Qualität, maximale Feuchte und ätherisches Öl an, je nach Gewürz auch Curcumin (Kurkuma), ASTA-Farbwert und Schärfe (Chili) oder Schüttdichte (Pfeffer). Verlangen Sie dampfsterilisierte Ware, wenn Ihr Markt das erfordert.</p>
    <h2>3. Lebensmittelsicherheit</h2>
    <p>Die Hauptrisiken sind Pestizidrückstände, Ethylenoxid, Aflatoxine und Salmonellen. Mehrere indische Gewürze werden an der EU-Grenze verstärkt kontrolliert. Verlangen Sie für jede Charge vor dem Versand einen Bericht eines akkreditierten Labors (NABL), nicht nur für das Muster.</p>
    <h2>4. Dokumente</h2>
    <ul>
      <li>Beim Spices Board of India registrierter Exporteur</li>
      <li>Pflanzengesundheitszeugnis und Ursprungszeugnis</li>
      <li>Analysenzertifikat (COA) der Charge</li>
      <li>Handelsrechnung, Packliste und Konnossement</li>
    </ul>
    <h2>5. Mindestmenge, Verpackung und Muster</h2>
    <p>Lose Ware wird meist in Säcken zu 25 oder 50 kg verschickt; Verbraucherverpackungen mit Ihrer Marke sind ebenfalls möglich. Viele Exporteure verlangen mindestens eine Palette oder einen 20-Fuß-Container, manche akzeptieren gemischte Aufträge. Bestellen Sie Muster von 100 bis 500 g.</p>
    <h2>6. Wie wir helfen</h2>
    <p>Wir finden registrierte Exporteure, vergleichen Angebote, prüfen Laborberichte und inspizieren vor dem Versand. Siehe auch unsere <a href="/spices/">Gewürzseite</a> (auf Englisch).</p>""",
 [("Wo werden die besten indischen Gewürze angebaut?", "Das hängt vom Gewürz ab: Pfeffer und Kardamom in Kerala, Kreuzkümmel und Fenchel in Gujarat (Unjha), Chili in Guntur und Kurkuma in Erode, Nizamabad und Sangli."),
  ("Welche Laborprüfungen brauche ich für indische Gewürze?", "Pestizidrückstände, Ethylenoxid, Aflatoxine und Mikrobiologie (Salmonellen), von einem akkreditierten Labor und für jede Charge."),
  ("Wie hoch ist die Mindestmenge bei Gewürzen?", "Bei loser Ware verlangen viele Exporteure eine Palette oder einen 20-Fuß-Container; manche akzeptieren kleinere gemischte Aufträge.")],
 "Hallo, ich möchte Gewürze aus Indien einkaufen",
 '<p>Lesen Sie auch: <a href="/de/import-aus-indien-nach-deutschland/">Import nach Deutschland</a> · <a href="/de/textilien-aus-indien/">Textilien</a> · <a href="/de/lederwaren-aus-indien/">Lederwaren</a></p>'))

OUT.append(build("it", "/it/spezie-dall-india/", "it-spezie", EN,
 "Fornitori di spezie in India | Teak & Tide",
 "Comprare spezie dall'India all'ingrosso: zone di origine, qualità, analisi di pesticidi e ossido di etilene, documenti, quantità minime e campioni.",
 "Spezie dall'India all'ingrosso: origine, qualità e analisi", "Cumino, curcuma, pepe, cardamomo, peperoncino: cosa sapere prima di ordinare spezie da un fornitore indiano.", "Guida prodotto · Spezie", "Spezie dall'India",
 """<p>L'India è il primo produttore ed esportatore di spezie al mondo. Comprate bene, sono di ottima qualità a buon prezzo; comprate male, possono essere respinte a destinazione per residui o contaminazioni. Ecco cosa controlliamo per i nostri clienti.</p>
    <h2>1. Zone di origine</h2>
    <ul>
      <li><strong>Kerala e Karnataka:</strong> pepe nero, cardamomo verde, chiodi di garofano, noce moscata</li>
      <li><strong>Unjha (Gujarat):</strong> il più grande mercato di semi: cumino, finocchio, coriandolo, ajwain</li>
      <li><strong>Guntur (Andhra Pradesh):</strong> peperoncini secchi e in polvere</li>
      <li><strong>Erode, Nizamabad e Sangli:</strong> curcuma</li>
    </ul>
    <h2>2. Cosa specificare</h2>
    <p>Indichi la forma (intera, macinata o frantumata), la qualità, l'umidità massima, l'olio volatile e, a seconda della spezia, la curcumina (curcuma), il colore ASTA e la piccantezza (peperoncino) o la densità (pepe). Chieda spezie sterilizzate a vapore se il suo mercato lo richiede.</p>
    <h2>3. Sicurezza alimentare</h2>
    <p>I rischi principali sono residui di pesticidi, ossido di etilene, aflatossine e salmonella. Nell'UE diverse spezie indiane sono soggette a controlli rafforzati alla frontiera. Pretenda un rapporto di un laboratorio accreditato (NABL) per ogni lotto prima della spedizione, non solo per il campione.</p>
    <h2>4. Documenti</h2>
    <ul>
      <li>Esportatore registrato presso lo Spices Board of India</li>
      <li>Certificato fitosanitario e certificato di origine</li>
      <li>Certificato di analisi (COA) del lotto</li>
      <li>Fattura commerciale, packing list e polizza di carico</li>
    </ul>
    <h2>5. Quantità minime, imballo e campioni</h2>
    <p>Le spezie sfuse viaggiano di solito in sacchi da 25 o 50 kg; si possono ordinare anche confezioni per il consumatore con il suo marchio. Molti esportatori chiedono almeno un pallet o un container da 20 piedi, alcuni accettano ordini misti. Chieda campioni da 100 a 500 g.</p>
    <h2>6. Come la aiutiamo</h2>
    <p>Troviamo esportatori registrati, confrontiamo le offerte, verifichiamo i rapporti di laboratorio e ispezioniamo prima della spedizione. Vedi anche la nostra <a href="/spices/">pagina spezie</a> (in inglese).</p>""",
 [("Dove si producono le migliori spezie indiane?", "Dipende dalla spezia: pepe e cardamomo in Kerala, cumino e finocchio in Gujarat (Unjha), peperoncino a Guntur e curcuma a Erode, Nizamabad e Sangli."),
  ("Quali analisi chiedere per le spezie indiane?", "Residui di pesticidi, ossido di etilene, aflatossine e microbiologia (salmonella), da un laboratorio accreditato e per ogni lotto."),
  ("Qual è l'ordine minimo di spezie?", "Per lo sfuso molti esportatori chiedono un pallet o un container da 20 piedi, ma alcuni accettano ordini misti più piccoli.")],
 "Buongiorno, vorrei acquistare spezie dall'India",
 '<p>Leggi anche: <a href="/it/importare-dall-india-in-italia/">Importare in Italia</a> · <a href="/it/tessuti-dall-india/">Tessuti</a> · <a href="/it/pelletteria-india/">Pelletteria</a></p>'))

OUT.append(build("pt", "/pt/especiarias-da-india/", "pt-especiarias", EN,
 "Fornecedores de especiarias na Índia | Teak & Tide",
 "Comprar especiarias da Índia por atacado: regiões de origem, qualidades, análises de pesticidas e óxido de etileno, documentos, MOQ e amostras.",
 "Especiarias da Índia por atacado: origem, qualidade e análises", "Cominho, cúrcuma, pimenta, cardamomo, malagueta: o que saber antes de encomendar especiarias a um fornecedor indiano.", "Guia de produto · Especiarias", "Especiarias da Índia",
 """<p>A Índia é o maior produtor e exportador de especiarias do mundo. Bem compradas, têm ótima qualidade e bom preço; mal compradas, podem ser recusadas no destino por resíduos ou contaminação. Veja o que verificamos para os nossos clientes.</p>
    <h2>1. Regiões de origem</h2>
    <ul>
      <li><strong>Kerala e Karnataka:</strong> pimenta-preta, cardamomo verde, cravinho, noz-moscada</li>
      <li><strong>Unjha (Gujarat):</strong> o maior mercado de sementes: cominho, funcho, coentro, ajowan</li>
      <li><strong>Guntur (Andhra Pradesh):</strong> malaguetas secas e em pó</li>
      <li><strong>Erode, Nizamabad e Sangli:</strong> cúrcuma</li>
    </ul>
    <h2>2. O que especificar</h2>
    <p>Indique a forma (inteira, moída ou triturada), a qualidade, a humidade máxima, o óleo volátil e, conforme a especiaria, a curcumina (cúrcuma), a cor ASTA e a pungência (malagueta) ou a densidade (pimenta). Peça especiarias esterilizadas a vapor se o seu mercado o exigir.</p>
    <h2>3. Segurança alimentar</h2>
    <p>Os principais riscos são resíduos de pesticidas, óxido de etileno, aflatoxinas e salmonela. Na UE, várias especiarias indianas têm controlos reforçados na fronteira, e no Brasil o MAPA e a ANVISA também fiscalizam. Exija um relatório de um laboratório acreditado (NABL) de cada lote antes do embarque.</p>
    <h2>4. Documentos</h2>
    <ul>
      <li>Exportador registado no Spices Board of India</li>
      <li>Certificado fitossanitário e certificado de origem</li>
      <li>Certificado de análise (COA) do lote</li>
      <li>Fatura comercial, lista de embalagem e conhecimento de embarque</li>
    </ul>
    <h2>5. MOQ, embalagem e amostras</h2>
    <p>As especiarias a granel seguem normalmente em sacos de 25 ou 50 kg; também é possível encomendar embalagens de consumo com a sua marca. Muitos exportadores pedem pelo menos uma palete ou um contentor de 20 pés, alguns aceitam encomendas mistas. Peça amostras de 100 a 500 g.</p>
    <h2>6. Como ajudamos</h2>
    <p>Encontramos exportadores registados, comparamos propostas, verificamos os relatórios de laboratório e inspecionamos antes do embarque. Veja também a nossa <a href="/spices/">página de especiarias</a> (em inglês).</p>""",
 [("Onde são produzidas as melhores especiarias da Índia?", "Depende da especiaria: pimenta e cardamomo em Kerala, cominho e funcho em Gujarat (Unjha), malagueta em Guntur e cúrcuma em Erode, Nizamabad e Sangli."),
  ("Que análises devo pedir para especiarias indianas?", "Resíduos de pesticidas, óxido de etileno, aflatoxinas e microbiologia (salmonela), de um laboratório acreditado e para cada lote."),
  ("Qual é a encomenda mínima de especiarias?", "A granel, muitos exportadores pedem uma palete ou um contentor de 20 pés, mas alguns aceitam encomendas mistas menores.")],
 "Olá, quero comprar especiarias da Índia",
 '<p>Leia também: <a href="/pt/importar-da-india-para-o-brasil/">Brasil</a> · <a href="/pt/importar-da-india-para-portugal/">Portugal</a> · <a href="/pt/texteis-da-india/">Têxteis</a> · <a href="/pt/artigos-de-couro-india/">Couro</a></p>'))

OUT.append(build("nl", "/nl/specerijen-uit-india/", "nl-specerijen", EN,
 "Leveranciers van specerijen in India | Teak & Tide",
 "Specerijen uit India in bulk inkopen: herkomstgebieden, kwaliteiten, tests op pesticiden en ethyleenoxide, documenten, minimale afname en monsters.",
 "Specerijen uit India in bulk: herkomst, kwaliteit en labtests", "Komijn, kurkuma, peper, kardemom, chili: wat u moet weten voordat u specerijen bestelt bij een Indiase leverancier.", "Productgids · Specerijen", "Specerijen uit India",
 """<p>India is de grootste producent en exporteur van specerijen ter wereld. Goed ingekocht zijn ze van hoge kwaliteit en scherp geprijsd; slecht ingekocht kunnen ze op de bestemming worden geweigerd wegens residuen of besmetting. Dit controleren wij voor onze klanten.</p>
    <h2>1. Herkomstgebieden</h2>
    <ul>
      <li><strong>Kerala en Karnataka:</strong> zwarte peper, groene kardemom, kruidnagel, nootmuskaat</li>
      <li><strong>Unjha (Gujarat):</strong> de grootste zadenmarkt: komijn, venkel, koriander, ajowan</li>
      <li><strong>Guntur (Andhra Pradesh):</strong> gedroogde chilipepers en chilipoeder</li>
      <li><strong>Erode, Nizamabad en Sangli:</strong> kurkuma</li>
    </ul>
    <h2>2. Wat u moet specificeren</h2>
    <p>Geef de vorm (heel, gemalen of gebroken), kwaliteit, maximaal vocht en vluchtige olie op, en per specerij ook curcumine (kurkuma), ASTA-kleur en scherpte (chili) of dichtheid (peper). Vraag om stoomgesteriliseerde specerijen als uw markt dat eist.</p>
    <h2>3. Voedselveiligheid</h2>
    <p>De grootste risico's zijn pesticidenresiduen, ethyleenoxide, aflatoxinen en salmonella. Verschillende Indiase specerijen worden aan de EU-grens extra gecontroleerd. Eis voor elke partij vóór verzending een rapport van een geaccrediteerd lab (NABL), niet alleen voor het monster.</p>
    <h2>4. Documenten</h2>
    <ul>
      <li>Exporteur geregistreerd bij de Spices Board of India</li>
      <li>Fytosanitair certificaat en certificaat van oorsprong</li>
      <li>Analysecertificaat (COA) van de partij</li>
      <li>Handelsfactuur, paklijst en cognossement</li>
    </ul>
    <h2>5. Minimale afname, verpakking en monsters</h2>
    <p>Bulk gaat meestal in zakken van 25 of 50 kg; consumentenverpakkingen met uw merk zijn ook mogelijk. Veel exporteurs vragen minimaal een pallet of een 20-voetscontainer, sommige accepteren gemengde orders. Vraag monsters van 100 tot 500 g.</p>
    <h2>6. Hoe wij helpen</h2>
    <p>Wij zoeken geregistreerde exporteurs, vergelijken offertes, controleren labrapporten en inspecteren vóór verzending. Zie ook onze <a href="/spices/">pagina over specerijen</a> (in het Engels).</p>""",
 [("Waar komen de beste Indiase specerijen vandaan?", "Dat hangt af van de specerij: peper en kardemom uit Kerala, komijn en venkel uit Gujarat (Unjha), chili uit Guntur en kurkuma uit Erode, Nizamabad en Sangli."),
  ("Welke labtests heb ik nodig voor Indiase specerijen?", "Pesticidenresiduen, ethyleenoxide, aflatoxinen en microbiologie (salmonella), door een geaccrediteerd lab en voor elke partij."),
  ("Wat is de minimale afname voor specerijen?", "Voor bulk vragen veel exporteurs een pallet of een 20-voetscontainer, maar sommige accepteren kleinere gemengde orders.")],
 "Hallo, ik wil specerijen uit India inkopen",
 '<p>Lees ook: <a href="/nl/importeren-uit-india-naar-nederland/">Importeren naar Nederland</a> · <a href="/nl/textiel-uit-india/">Textiel</a> · <a href="/nl/lederwaren-uit-india/">Lederwaren</a></p>'))

OUT.append(build("ja", "/ja/india-supaisu/", "ja-supaisu", EN,
 "インドのスパイス仕入れガイド | Teak & Tide",
 "インドからスパイスを大量に仕入れる方法：主な産地、規格、残留農薬・エチレンオキシド検査、必要書類、最小発注量とサンプル。",
 "インドからスパイスを仕入れる：産地、品質、検査", "クミン、ターメリック、胡椒、カルダモン、唐辛子。インドのサプライヤーに発注する前に知っておきたいこと。", "製品ガイド · スパイス", "インドのスパイス",
 """<p>インドは世界最大のスパイス生産国・輸出国です。正しく仕入れれば高品質で手頃な価格ですが、管理が甘いと残留農薬や汚染で輸入時に不合格になることがあります。私たちがお客様のために確認していることをまとめました。</p>
    <h2>1. 主な産地</h2>
    <ul>
      <li><strong>ケララ州・カルナータカ州：</strong>黒胡椒、グリーンカルダモン、クローブ、ナツメグ</li>
      <li><strong>ウンジャ（グジャラート州）：</strong>シード系スパイス最大の市場。クミン、フェンネル、コリアンダー、アジョワン</li>
      <li><strong>グントゥール（アーンドラ・プラデーシュ州）：</strong>乾燥唐辛子とチリパウダー</li>
      <li><strong>イロード、ニザマバード、サングリ：</strong>ターメリック</li>
    </ul>
    <h2>2. 指定すべき規格</h2>
    <p>形状（ホール、パウダー、クラッシュ）、グレード、最大水分、精油分を指定し、スパイスに応じてクルクミン（ターメリック）、ASTAカラーと辛さ（唐辛子）、かさ密度（胡椒）も決めます。必要なら蒸気殺菌品を指定してください。</p>
    <h2>3. 食品安全</h2>
    <p>主なリスクは残留農薬、エチレンオキシド、アフラトキシン、サルモネラです。日本では検疫所への食品等輸入届出が必要で、検査の対象になることもあります。サンプルだけでなく、ロットごとに出荷前の認定検査機関（NABL）の検査報告書を求めましょう。</p>
    <h2>4. 必要書類</h2>
    <ul>
      <li>インド・スパイスボードに登録された輸出業者</li>
      <li>植物検疫証明書と原産地証明書（CEPA税率を使う場合）</li>
      <li>ロットの分析証明書（COA）</li>
      <li>インボイス、パッキングリスト、船荷証券</li>
    </ul>
    <h2>5. 最小発注量、包装、サンプル</h2>
    <p>バルクは通常25kgまたは50kg袋で出荷し、御社ブランドの小売パックも可能です。多くの輸出業者はパレット1枚または20フィートコンテナ1本以上を求めますが、混載を受ける業者もあります。100〜500gのサンプルで規格を確認してから発注しましょう。</p>
    <h2>6. 私たちのサポート</h2>
    <p>登録輸出業者を探し、見積を比較し、検査報告書を確認し、出荷前に検品します。<a href="/spices/">スパイスのページ</a>（英語）もご覧ください。</p>""",
 [("インドのスパイスの主な産地は？", "スパイスによって異なります。胡椒とカルダモンはケララ州、クミンとフェンネルはグジャラート州ウンジャ、唐辛子はグントゥール、ターメリックはイロード、ニザマバード、サングリです。"),
  ("インドのスパイスにはどんな検査が必要ですか？", "残留農薬、エチレンオキシド、アフラトキシン、微生物（サルモネラ）を、認定検査機関でロットごとに検査します。"),
  ("スパイスの最小発注量は？", "バルクではパレット1枚または20フィートコンテナ1本以上が多いですが、小口の混載を受ける業者もあります。")],
 "こんにちは、インドからスパイスを仕入れたいです",
 '<p>あわせて読む：<a href="/ja/india-kara-nihon-e-yunyu/">インドから日本へ輸入する方法</a> · <a href="/ja/india-sen-i-seihin/">繊維製品</a> · <a href="/ja/india-kawa-seihin/">革製品</a></p>'))

OUT.append(build("ar", "/ar/indian-spices-suppliers/", "ar-spices", EN,
 "موردو التوابل في الهند | Teak & Tide",
 "شراء التوابل من الهند بالجملة: مناطق الإنتاج، الدرجات، فحص المبيدات وأكسيد الإيثيلين، المستندات، الحد الأدنى للطلب والعينات.",
 "شراء التوابل من الهند بالجملة: المنشأ والجودة والفحوصات", "الكمون والكركم والفلفل والهيل والفلفل الأحمر: ما يجب معرفته قبل الطلب من مورّد هندي.", "دليل المنتج · التوابل", "التوابل من الهند",
 """<p>الهند أكبر منتج ومصدّر للتوابل في العالم. عند الشراء الصحيح تحصل على جودة ممتازة وسعر جيد، أما الشراء دون فحص فقد يؤدي إلى رفض الشحنة بسبب بقايا المبيدات أو التلوث. هذا ما نتحقق منه لعملائنا.</p>
    <h2>1. مناطق الإنتاج</h2>
    <ul>
      <li><strong>كيرالا وكارناتاكا:</strong> الفلفل الأسود والهيل الأخضر والقرنفل وجوزة الطيب</li>
      <li><strong>أونجا (غوجارات):</strong> أكبر سوق للبذور: الكمون والشمر والكزبرة والكمون الهندي (الأجوين)</li>
      <li><strong>غونتور (أندرا براديش):</strong> الفلفل الأحمر المجفف والمطحون</li>
      <li><strong>إيرود ونظام آباد وسانغلي:</strong> الكركم</li>
    </ul>
    <h2>2. ماذا تحدد في الطلب</h2>
    <p>حدّد الشكل (حب كامل أو مطحون أو مجروش)، والدرجة، والحد الأقصى للرطوبة، ونسبة الزيت الطيار، وحسب النوع: نسبة الكركمين للكركم، ولون ASTA والحرارة للفلفل الأحمر، والكثافة للفلفل الأسود. واطلب توابل معقّمة بالبخار إذا كان سوقك يشترط ذلك.</p>
    <h2>3. سلامة الغذاء</h2>
    <p>أهم المخاطر بقايا المبيدات وأكسيد الإيثيلين والأفلاتوكسين والسالمونيلا. وتفحص سلطات الغذاء في دول الخليج الشحنات وقد ترفض غير المطابقة. اطلب تقرير مختبر معتمد (NABL) لكل دفعة قبل الشحن، وليس للعيّنة فقط، وتأكّد أن الملصقات بالعربية مع تاريخ الإنتاج والانتهاء.</p>
    <h2>4. المستندات</h2>
    <ul>
      <li>مصدّر مسجّل لدى مجلس التوابل الهندي (Spices Board)</li>
      <li>شهادة صحة نباتية وشهادة منشأ</li>
      <li>شهادة تحليل (COA) للدفعة</li>
      <li>فاتورة تجارية وقائمة تعبئة وبوليصة شحن</li>
    </ul>
    <h2>5. الحد الأدنى والتعبئة والعينات</h2>
    <p>تُشحن التوابل السائبة عادة في أكياس 25 أو 50 كغ، ويمكن طلب عبوات للمستهلك بعلامتك التجارية. كثير من المصدّرين يطلبون منصة واحدة أو حاوية 20 قدماً على الأقل، وبعضهم يقبل طلبات مختلطة. اطلب عينات من 100 إلى 500 غرام.</p>
    <h2>6. كيف نساعدك</h2>
    <p>نبحث عن مصدّرين مسجّلين، ونقارن العروض، ونراجع تقارير المختبر، ونفحص البضاعة قبل الشحن.</p>""",
 [("أين تُنتج أفضل التوابل الهندية؟", "حسب النوع: الفلفل الأسود والهيل في كيرالا، والكمون والشمر في غوجارات (أونجا)، والفلفل الأحمر في غونتور، والكركم في إيرود ونظام آباد وسانغلي."),
  ("ما الفحوصات المطلوبة للتوابل الهندية؟", "بقايا المبيدات وأكسيد الإيثيلين والأفلاتوكسين والفحص الميكروبي (السالمونيلا)، من مختبر معتمد ولكل دفعة."),
  ("ما الحد الأدنى لطلب التوابل؟", "للتوابل السائبة يطلب كثير من المصدّرين منصة أو حاوية 20 قدماً، وبعضهم يقبل طلبات مختلطة أصغر.")],
 "", '<p>اقرأ أيضاً: <a href="/ar/import-from-india-to-uae/">الإمارات</a> · <a href="/ar/import-from-india-to-saudi-arabia/">السعودية</a> · <a href="/ar/textiles-from-india/">المنسوجات</a> · <a href="/ar/leather-goods-india/">المنتجات الجلدية</a></p>'))
prev = json.load(open("/home/claude/tk/lang_pairs.json"))
json.dump(prev + [list(x) for x in OUT if list(x) not in prev], open("/home/claude/tk/lang_pairs.json", "w"))
print([x[2] for x in OUT])
