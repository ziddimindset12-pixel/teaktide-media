import sys, json; sys.path.insert(0, "/home/claude/tk")
from lang_prod import build
EN = "/textiles/"; OUT = []
D = [
("es", "/es/textiles-de-india/", "es-textiles", "Fabricantes de textiles y ropa en la India | Teak & Tide",
 "Cómo comprar textiles y ropa en la India: clústeres como Tiruppur y Panipat, certificaciones GOTS y OEKO-TEX, MOQ, control AQL y muestras.",
 "Textiles y ropa de la India: clústeres, certificaciones y MOQ", "Punto, tejido plano, textiles para el hogar y estampado a mano: cómo elegir fábrica en la India.", "Guía de producto · Textiles", "Textiles de la India",
 """<p>La India produce algodón, hilados, tejidos, ropa y textiles para el hogar a gran escala, y es fuerte en algodón orgánico y en estampados artesanales. La clave es elegir el clúster y la fábrica adecuados para su producto.</p>
    <h2>1. Principales clústeres</h2>
    <ul>
      <li><strong>Tiruppur (Tamil Nadu):</strong> prendas de punto: camisetas, polos, sudaderas, ropa infantil</li>
      <li><strong>Panipat (Haryana):</strong> textiles para el hogar, mantas, alfombras y algodón reciclado</li>
      <li><strong>Karur (Tamil Nadu):</strong> ropa de mesa y cocina, cortinas</li>
      <li><strong>Jaipur (Rajastán):</strong> estampado a mano con bloques y tintes naturales</li>
      <li><strong>Delhi NCR y Bangalore:</strong> ropa de tejido plano y moda para grandes marcas</li>
      <li><strong>Surat (Gujarat):</strong> tejidos sintéticos y de viscosa</li>
    </ul>
    <h2>2. Certificaciones</h2>
    <p>Según su mercado, pida GOTS para orgánico, OEKO-TEX Standard 100 para sustancias nocivas, y auditorías sociales como Sedex (SMETA), amfori BSCI o SA8000. Compruebe que el certificado esté vigente y que cubra la fábrica que realmente produce su pedido.</p>
    <h2>3. MOQ y precios</h2>
    <p>Muchas fábricas piden entre 300 y 1.000 piezas por modelo y color, según el tejido. Con tejido de stock el mínimo baja; con tejido teñido a medida sube. El precio depende del gramaje, la composición, los acabados y el embalaje.</p>
    <h2>4. Muestras y calidad</h2>
    <p>Apruebe primero la muestra de desarrollo, luego la de talla y la de preproducción. Durante la producción revisamos en línea y hacemos la inspección final con AQL 2,5 (o el nivel que usted indique), revisando medidas, costuras, color y etiquetas.</p>
    <h2>5. Etiquetado y normas</h2>
    <p>Las prendas deben llevar la composición y las instrucciones de cuidado del país de venta. En la UE se aplican los límites REACH para colorantes azoicos y otras sustancias. Envíe sus diseños de etiqueta a la fábrica antes de la producción.</p>
    <h2>6. Cómo le ayudamos</h2>
    <p>Buscamos y auditamos fábricas, comparamos ofertas, seguimos muestras y producción e inspeccionamos antes del envío. Vea también nuestra <a href="/textiles/">página de textiles</a> (en inglés).</p>""",
 [("¿Dónde se fabrica ropa de punto en la India?", "Sobre todo en Tiruppur (Tamil Nadu), el mayor clúster de prendas de punto del país."),
  ("¿Cuál es el pedido mínimo de ropa en la India?", "Normalmente entre 300 y 1.000 piezas por modelo y color, menos si se usa tejido de stock."),
  ("¿Qué certificaciones debo pedir?", "GOTS para algodón orgánico, OEKO-TEX Standard 100 para sustancias nocivas y una auditoría social como Sedex, amfori BSCI o SA8000.")],
 "Hola, quiero fabricar textiles en la India",
 '<p>Lea también: <a href="/es/especias-de-india/">Especias</a> · <a href="/es/articulos-de-cuero-india/">Cuero</a> · <a href="/es/importar-de-india-a-espana/">España</a></p>'),
("fr", "/fr/textile-d-inde/", "fr-textile", "Fabricants de textile et vêtements en Inde | Teak & Tide",
 "Acheter du textile et des vêtements en Inde : clusters comme Tiruppur et Panipat, certifications GOTS et OEKO-TEX, MOQ, contrôle AQL et échantillons.",
 "Textile et vêtements d'Inde : clusters, certifications et MOQ", "Maille, chaîne et trame, linge de maison et impression à la main : comment choisir son usine en Inde.", "Guide produit · Textile", "Textile d'Inde",
 """<p>L'Inde produit du coton, des fils, des tissus, des vêtements et du linge de maison à grande échelle, et elle est forte en coton biologique et en impressions artisanales. Tout dépend du bon cluster et de la bonne usine pour votre produit.</p>
    <h2>1. Principaux clusters</h2>
    <ul>
      <li><strong>Tiruppur (Tamil Nadu) :</strong> maille : t-shirts, polos, sweats, vêtements pour enfants</li>
      <li><strong>Panipat (Haryana) :</strong> linge de maison, plaids, tapis et coton recyclé</li>
      <li><strong>Karur (Tamil Nadu) :</strong> linge de table et de cuisine, rideaux</li>
      <li><strong>Jaipur (Rajasthan) :</strong> impression au bloc et teintures naturelles</li>
      <li><strong>Delhi NCR et Bangalore :</strong> vêtements chaîne et trame et mode pour grandes marques</li>
      <li><strong>Surat (Gujarat) :</strong> tissus synthétiques et viscose</li>
    </ul>
    <h2>2. Certifications</h2>
    <p>Selon votre marché, demandez GOTS pour le bio, OEKO-TEX Standard 100 pour les substances nocives et un audit social comme Sedex (SMETA), amfori BSCI ou SA8000. Vérifiez que le certificat est valide et couvre l'usine qui produit vraiment votre commande.</p>
    <h2>3. MOQ et prix</h2>
    <p>Beaucoup d'usines demandent 300 à 1 000 pièces par modèle et par couleur, selon le tissu. Avec un tissu en stock le minimum baisse ; avec un tissu teint sur mesure il augmente. Le prix dépend du grammage, de la composition, des finitions et de l'emballage.</p>
    <h2>4. Échantillons et qualité</h2>
    <p>Validez d'abord le prototype, puis l'échantillon de tailles et l'échantillon de pré-production. Pendant la production nous contrôlons en cours de fabrication et faisons l'inspection finale en AQL 2,5 (ou le niveau que vous fixez) : mesures, coutures, couleur et étiquettes.</p>
    <h2>5. Étiquetage et normes</h2>
    <p>Les vêtements doivent porter la composition et l'entretien exigés dans le pays de vente. Dans l'UE, les limites REACH s'appliquent aux colorants azoïques et à d'autres substances. Envoyez vos étiquettes à l'usine avant la production.</p>
    <h2>6. Comment nous aidons</h2>
    <p>Nous trouvons et auditons les usines, comparons les offres, suivons les échantillons et la production et inspectons avant l'expédition. Voir aussi notre <a href="/textiles/">page textile</a> (en anglais).</p>""",
 [("Où fabrique-t-on la maille en Inde ?", "Surtout à Tiruppur (Tamil Nadu), le plus grand cluster de maille du pays."),
  ("Quelle est la commande minimum de vêtements en Inde ?", "En général 300 à 1 000 pièces par modèle et par couleur, moins avec un tissu en stock."),
  ("Quelles certifications demander ?", "GOTS pour le coton bio, OEKO-TEX Standard 100 pour les substances nocives et un audit social comme Sedex, amfori BSCI ou SA8000.")],
 "Bonjour, je souhaite faire fabriquer du textile en Inde",
 '<p>À lire aussi : <a href="/fr/epices-d-inde/">Épices</a> · <a href="/fr/maroquinerie-inde/">Maroquinerie</a> · <a href="/fr/importer-d-inde-en-france/">Importer en France</a></p>'),
("de", "/de/textilien-aus-indien/", "de-textilien", "Textil- und Bekleidungshersteller in Indien | Teak & Tide",
 "Textilien und Bekleidung aus Indien einkaufen: Cluster wie Tiruppur und Panipat, GOTS und OEKO-TEX, Mindestmengen, AQL-Prüfung und Muster.",
 "Textilien und Bekleidung aus Indien: Cluster, Zertifikate und Mindestmengen", "Strick, Webware, Heimtextilien und Handdruck: So wählen Sie die richtige Fabrik in Indien.", "Produktleitfaden · Textilien", "Textilien aus Indien",
 """<p>Indien produziert Baumwolle, Garne, Stoffe, Bekleidung und Heimtextilien in großem Umfang und ist stark bei Bio-Baumwolle und handwerklichen Drucken. Entscheidend ist der passende Cluster und die passende Fabrik für Ihr Produkt.</p>
    <h2>1. Wichtige Cluster</h2>
    <ul>
      <li><strong>Tiruppur (Tamil Nadu):</strong> Strickwaren: T-Shirts, Polos, Sweatshirts, Kinderbekleidung</li>
      <li><strong>Panipat (Haryana):</strong> Heimtextilien, Decken, Teppiche und recycelte Baumwolle</li>
      <li><strong>Karur (Tamil Nadu):</strong> Tisch- und Küchenwäsche, Vorhänge</li>
      <li><strong>Jaipur (Rajasthan):</strong> Blockdruck und Naturfarben</li>
      <li><strong>Delhi NCR und Bangalore:</strong> Webware und Mode für große Marken</li>
      <li><strong>Surat (Gujarat):</strong> synthetische Stoffe und Viskose</li>
    </ul>
    <h2>2. Zertifikate</h2>
    <p>Je nach Markt verlangen Sie GOTS für Bio, OEKO-TEX Standard 100 für Schadstoffe und ein Sozialaudit wie Sedex (SMETA), amfori BSCI oder SA8000. Prüfen Sie, ob das Zertifikat gültig ist und die Fabrik abdeckt, die Ihren Auftrag tatsächlich fertigt.</p>
    <h2>3. Mindestmengen und Preise</h2>
    <p>Viele Fabriken verlangen 300 bis 1.000 Teile pro Modell und Farbe, je nach Stoff. Mit Lagerstoff sinkt die Mindestmenge, mit sondergefärbtem Stoff steigt sie. Der Preis hängt von Grammatur, Zusammensetzung, Ausrüstung und Verpackung ab.</p>
    <h2>4. Muster und Qualität</h2>
    <p>Geben Sie zuerst das Entwicklungsmuster frei, dann den Größensatz und das Vorproduktionsmuster. Während der Fertigung prüfen wir laufend und machen die Endkontrolle nach AQL 2,5 (oder Ihrem Niveau): Maße, Nähte, Farbe und Etiketten.</p>
    <h2>5. Kennzeichnung und Normen</h2>
    <p>Bekleidung braucht Faserangabe und Pflegehinweise nach den Regeln des Verkaufslandes. In der EU gelten die REACH-Grenzwerte für Azofarbstoffe und andere Stoffe. Schicken Sie Ihre Etikettenvorlagen vor der Produktion an die Fabrik.</p>
    <h2>6. Wie wir helfen</h2>
    <p>Wir finden und auditieren Fabriken, vergleichen Angebote, begleiten Muster und Produktion und inspizieren vor dem Versand. Siehe auch unsere <a href="/textiles/">Textilseite</a> (auf Englisch).</p>""",
 [("Wo werden in Indien Strickwaren hergestellt?", "Vor allem in Tiruppur (Tamil Nadu), dem größten Strickwaren-Cluster des Landes."),
  ("Wie hoch ist die Mindestmenge für Bekleidung in Indien?", "Meist 300 bis 1.000 Teile pro Modell und Farbe, weniger bei Lagerstoff."),
  ("Welche Zertifikate sollte ich verlangen?", "GOTS für Bio-Baumwolle, OEKO-TEX Standard 100 für Schadstoffe und ein Sozialaudit wie Sedex, amfori BSCI oder SA8000.")],
 "Hallo, ich möchte Textilien in Indien fertigen lassen",
 '<p>Lesen Sie auch: <a href="/de/gewuerze-aus-indien/">Gewürze</a> · <a href="/de/lederwaren-aus-indien/">Lederwaren</a> · <a href="/de/import-aus-indien-nach-deutschland/">Import nach Deutschland</a></p>'),
("it", "/it/tessuti-dall-india/", "it-tessuti", "Produttori di tessuti e abbigliamento in India | Teak & Tide",
 "Comprare tessuti e abbigliamento dall'India: distretti come Tiruppur e Panipat, certificazioni GOTS e OEKO-TEX, quantità minime, controllo AQL e campioni.",
 "Tessuti e abbigliamento dall'India: distretti, certificazioni e MOQ", "Maglieria, tessuto ortogonale, tessile casa e stampa a mano: come scegliere la fabbrica in India.", "Guida prodotto · Tessile", "Tessuti dall'India",
 """<p>L'India produce cotone, filati, tessuti, abbigliamento e tessile per la casa su larga scala, ed è forte nel cotone biologico e nelle stampe artigianali. La chiave è scegliere il distretto e la fabbrica giusti per il suo prodotto.</p>
    <h2>1. Principali distretti</h2>
    <ul>
      <li><strong>Tiruppur (Tamil Nadu):</strong> maglieria: t-shirt, polo, felpe, abbigliamento per bambini</li>
      <li><strong>Panipat (Haryana):</strong> tessile casa, coperte, tappeti e cotone riciclato</li>
      <li><strong>Karur (Tamil Nadu):</strong> tovagliato, biancheria da cucina, tende</li>
      <li><strong>Jaipur (Rajasthan):</strong> stampa a blocchi e tinture naturali</li>
      <li><strong>Delhi NCR e Bangalore:</strong> capi in tessuto e moda per grandi marchi</li>
      <li><strong>Surat (Gujarat):</strong> tessuti sintetici e viscosa</li>
    </ul>
    <h2>2. Certificazioni</h2>
    <p>A seconda del mercato chieda GOTS per il biologico, OEKO-TEX Standard 100 per le sostanze nocive e un audit sociale come Sedex (SMETA), amfori BSCI o SA8000. Verifichi che il certificato sia valido e copra la fabbrica che produce davvero il suo ordine.</p>
    <h2>3. Quantità minime e prezzi</h2>
    <p>Molte fabbriche chiedono da 300 a 1.000 pezzi per modello e colore, a seconda del tessuto. Con tessuto a magazzino il minimo scende; con tessuto tinto su misura sale. Il prezzo dipende da grammatura, composizione, finissaggi e imballo.</p>
    <h2>4. Campioni e qualità</h2>
    <p>Approvi prima il prototipo, poi il campione taglie e quello di pre-produzione. Durante la produzione controlliamo in linea e facciamo l'ispezione finale con AQL 2,5 (o il livello che indica lei): misure, cuciture, colore ed etichette.</p>
    <h2>5. Etichettatura e norme</h2>
    <p>I capi devono riportare composizione e manutenzione secondo le regole del paese di vendita. Nell'UE valgono i limiti REACH per coloranti azoici e altre sostanze. Invii le sue etichette alla fabbrica prima della produzione.</p>
    <h2>6. Come la aiutiamo</h2>
    <p>Troviamo e verifichiamo le fabbriche, confrontiamo le offerte, seguiamo campioni e produzione e ispezioniamo prima della spedizione. Vedi anche la nostra <a href="/textiles/">pagina tessile</a> (in inglese).</p>""",
 [("Dove si produce la maglieria in India?", "Soprattutto a Tiruppur (Tamil Nadu), il più grande distretto della maglieria del paese."),
  ("Qual è l'ordine minimo di abbigliamento in India?", "Di solito da 300 a 1.000 pezzi per modello e colore, meno con tessuto a magazzino."),
  ("Quali certificazioni chiedere?", "GOTS per il cotone biologico, OEKO-TEX Standard 100 per le sostanze nocive e un audit sociale come Sedex, amfori BSCI o SA8000.")],
 "Buongiorno, vorrei produrre tessuti in India",
 '<p>Leggi anche: <a href="/it/spezie-dall-india/">Spezie</a> · <a href="/it/pelletteria-india/">Pelletteria</a> · <a href="/it/importare-dall-india-in-italia/">Importare in Italia</a></p>'),
("pt", "/pt/texteis-da-india/", "pt-texteis", "Fabricantes de têxteis e vestuário na Índia | Teak & Tide",
 "Comprar têxteis e vestuário da Índia: polos como Tiruppur e Panipat, certificações GOTS e OEKO-TEX, quantidades mínimas, controlo AQL e amostras.",
 "Têxteis e vestuário da Índia: polos, certificações e MOQ", "Malha, tecido plano, têxteis-lar e estampagem à mão: como escolher a fábrica na Índia.", "Guia de produto · Têxteis", "Têxteis da Índia",
 """<p>A Índia produz algodão, fios, tecidos, vestuário e têxteis-lar em grande escala e é forte em algodão orgânico e estampados artesanais. O essencial é escolher o polo e a fábrica certos para o seu produto.</p>
    <h2>1. Principais polos</h2>
    <ul>
      <li><strong>Tiruppur (Tamil Nadu):</strong> malhas: t-shirts, polos, sweatshirts, roupa infantil</li>
      <li><strong>Panipat (Haryana):</strong> têxteis-lar, mantas, tapetes e algodão reciclado</li>
      <li><strong>Karur (Tamil Nadu):</strong> roupa de mesa e cozinha, cortinas</li>
      <li><strong>Jaipur (Rajastão):</strong> estampagem com blocos e tintas naturais</li>
      <li><strong>Delhi NCR e Bangalore:</strong> vestuário de tecido plano e moda para grandes marcas</li>
      <li><strong>Surat (Gujarat):</strong> tecidos sintéticos e viscose</li>
    </ul>
    <h2>2. Certificações</h2>
    <p>Conforme o seu mercado, peça GOTS para orgânico, OEKO-TEX Standard 100 para substâncias nocivas e uma auditoria social como Sedex (SMETA), amfori BSCI ou SA8000. Confirme que o certificado está válido e cobre a fábrica que realmente produz a sua encomenda.</p>
    <h2>3. Quantidades mínimas e preços</h2>
    <p>Muitas fábricas pedem 300 a 1.000 peças por modelo e cor, conforme o tecido. Com tecido em stock o mínimo desce; com tecido tingido à medida sobe. O preço depende da gramagem, composição, acabamentos e embalagem.</p>
    <h2>4. Amostras e qualidade</h2>
    <p>Aprove primeiro o protótipo, depois a amostra de tamanhos e a de pré-produção. Durante a produção controlamos em linha e fazemos a inspeção final com AQL 2,5 (ou o nível que indicar): medidas, costuras, cor e etiquetas.</p>
    <h2>5. Etiquetagem e normas</h2>
    <p>As peças devem indicar a composição e os cuidados exigidos no país de venda. Na UE aplicam-se os limites REACH para corantes azoicos e outras substâncias. Envie as suas etiquetas à fábrica antes da produção.</p>
    <h2>6. Como ajudamos</h2>
    <p>Encontramos e auditamos fábricas, comparamos propostas, acompanhamos amostras e produção e inspecionamos antes do embarque. Veja também a nossa <a href="/textiles/">página de têxteis</a> (em inglês).</p>""",
 [("Onde se fabrica malha na Índia?", "Sobretudo em Tiruppur (Tamil Nadu), o maior polo de malhas do país."),
  ("Qual é a encomenda mínima de vestuário na Índia?", "Normalmente 300 a 1.000 peças por modelo e cor, menos com tecido em stock."),
  ("Que certificações devo pedir?", "GOTS para algodão orgânico, OEKO-TEX Standard 100 para substâncias nocivas e uma auditoria social como Sedex, amfori BSCI ou SA8000.")],
 "Olá, quero produzir têxteis na Índia",
 '<p>Leia também: <a href="/pt/especiarias-da-india/">Especiarias</a> · <a href="/pt/artigos-de-couro-india/">Couro</a> · <a href="/pt/importar-da-india-para-o-brasil/">Brasil</a></p>'),
("nl", "/nl/textiel-uit-india/", "nl-textiel", "Textiel- en kledingfabrikanten in India | Teak & Tide",
 "Textiel en kleding uit India inkopen: clusters zoals Tiruppur en Panipat, GOTS en OEKO-TEX, minimale afname, AQL-controle en monsters.",
 "Textiel en kleding uit India: clusters, certificaten en MOQ", "Tricot, geweven stof, woontextiel en handdruk: zo kiest u de juiste fabriek in India.", "Productgids · Textiel", "Textiel uit India",
 """<p>India produceert katoen, garens, stoffen, kleding en woontextiel op grote schaal en is sterk in biologisch katoen en ambachtelijke prints. Het draait om het juiste cluster en de juiste fabriek voor uw product.</p>
    <h2>1. Belangrijkste clusters</h2>
    <ul>
      <li><strong>Tiruppur (Tamil Nadu):</strong> tricot: T-shirts, polo's, sweaters, kinderkleding</li>
      <li><strong>Panipat (Haryana):</strong> woontextiel, plaids, vloerkleden en gerecycled katoen</li>
      <li><strong>Karur (Tamil Nadu):</strong> tafel- en keukenlinnen, gordijnen</li>
      <li><strong>Jaipur (Rajasthan):</strong> blokdruk en natuurlijke verven</li>
      <li><strong>Delhi NCR en Bangalore:</strong> geweven kleding en mode voor grote merken</li>
      <li><strong>Surat (Gujarat):</strong> synthetische stoffen en viscose</li>
    </ul>
    <h2>2. Certificaten</h2>
    <p>Vraag afhankelijk van uw markt GOTS voor biologisch, OEKO-TEX Standard 100 voor schadelijke stoffen en een sociale audit zoals Sedex (SMETA), amfori BSCI of SA8000. Controleer of het certificaat geldig is en de fabriek dekt die uw order echt maakt.</p>
    <h2>3. Minimale afname en prijzen</h2>
    <p>Veel fabrieken vragen 300 tot 1.000 stuks per model en kleur, afhankelijk van de stof. Met voorraadstof daalt het minimum, met op maat geverfde stof stijgt het. De prijs hangt af van gewicht, samenstelling, afwerking en verpakking.</p>
    <h2>4. Monsters en kwaliteit</h2>
    <p>Keur eerst het prototype goed, dan de maatset en het pre-productiemonster. Tijdens de productie controleren wij tussentijds en doen we de eindinspectie volgens AQL 2,5 (of uw niveau): maten, naden, kleur en labels.</p>
    <h2>5. Etikettering en normen</h2>
    <p>Kleding moet de samenstelling en wasvoorschriften tonen volgens de regels van het verkoopland. In de EU gelden de REACH-grenzen voor azokleurstoffen en andere stoffen. Stuur uw labelontwerpen vóór de productie naar de fabriek.</p>
    <h2>6. Hoe wij helpen</h2>
    <p>Wij zoeken en auditen fabrieken, vergelijken offertes, volgen monsters en productie en inspecteren vóór verzending. Zie ook onze <a href="/textiles/">textielpagina</a> (in het Engels).</p>""",
 [("Waar wordt in India tricot gemaakt?", "Vooral in Tiruppur (Tamil Nadu), het grootste tricotcluster van het land."),
  ("Wat is de minimale afname voor kleding in India?", "Meestal 300 tot 1.000 stuks per model en kleur, minder met voorraadstof."),
  ("Welke certificaten moet ik vragen?", "GOTS voor biologisch katoen, OEKO-TEX Standard 100 voor schadelijke stoffen en een sociale audit zoals Sedex, amfori BSCI of SA8000.")],
 "Hallo, ik wil textiel laten maken in India",
 '<p>Lees ook: <a href="/nl/specerijen-uit-india/">Specerijen</a> · <a href="/nl/lederwaren-uit-india/">Lederwaren</a> · <a href="/nl/importeren-uit-india-naar-nederland/">Importeren naar Nederland</a></p>'),
("ja", "/ja/india-sen-i-seihin/", "ja-sen-i", "インドの繊維・衣料品の仕入れガイド | Teak & Tide",
 "インドで繊維製品と衣料品を仕入れる方法：ティルプールやパーニーパトなどの産地、GOTSとOEKO-TEX、最小ロット、AQL検品、サンプル。",
 "インドの繊維・衣料品：産地、認証、最小ロット", "ニット、布帛、ホームテキスタイル、ハンドブロックプリント。インドで工場を選ぶポイント。", "製品ガイド · 繊維", "インドの繊維製品",
 """<p>インドは綿、糸、生地、衣料品、ホームテキスタイルを大規模に生産しており、オーガニックコットンや手仕事のプリントにも強みがあります。製品に合った産地と工場を選ぶことが重要です。</p>
    <h2>1. 主な産地</h2>
    <ul>
      <li><strong>ティルプール（タミル・ナードゥ州）：</strong>ニット製品。Tシャツ、ポロシャツ、スウェット、子供服</li>
      <li><strong>パーニーパト（ハリヤーナー州）：</strong>ホームテキスタイル、ブランケット、ラグ、再生綿</li>
      <li><strong>カルール（タミル・ナードゥ州）：</strong>テーブル・キッチンリネン、カーテン</li>
      <li><strong>ジャイプール（ラージャスターン州）：</strong>ハンドブロックプリントと天然染料</li>
      <li><strong>デリー首都圏・バンガロール：</strong>布帛の衣料品と大手ブランド向けファッション</li>
      <li><strong>スーラト（グジャラート州）：</strong>合成繊維とレーヨンの生地</li>
    </ul>
    <h2>2. 認証</h2>
    <p>市場に応じて、オーガニックはGOTS、有害物質はOEKO-TEX Standard 100、社会監査はSedex（SMETA）、amfori BSCI、SA8000などを求めます。認証が有効で、実際に生産する工場をカバーしているか確認しましょう。</p>
    <h2>3. 最小ロットと価格</h2>
    <p>多くの工場は生地によって1型1色あたり300〜1,000枚を求めます。在庫生地を使えば少なくなり、別注染めでは多くなります。価格は目付、組成、加工、包装で決まります。</p>
    <h2>4. サンプルと品質</h2>
    <p>まず開発サンプル、次にサイズサンプル、量産前サンプルを承認します。生産中は中間検品を行い、最終検品はAQL 2.5（またはご指定の水準）で寸法、縫製、色、ラベルを確認します。日本向けは基準が厳しいため、発注書で明確にしましょう。</p>
    <h2>5. 表示</h2>
    <p>日本で販売する衣料品は家庭用品品質表示法に基づき、繊維の組成と取扱い表示（JIS L 0001）が必要です。表示のデザインは生産前に工場へ渡してください。</p>
    <h2>6. 私たちのサポート</h2>
    <p>工場を探して監査し、見積を比較し、サンプルと生産を管理し、出荷前に検品します。<a href="/textiles/">繊維のページ</a>（英語）もご覧ください。</p>""",
 [("インドのニット製品の産地は？", "主にタミル・ナードゥ州のティルプールで、国内最大のニット産地です。"),
  ("インドの衣料品の最小ロットは？", "通常1型1色あたり300〜1,000枚です。在庫生地なら少なくできます。"),
  ("どの認証を求めるべきですか？", "オーガニックコットンはGOTS、有害物質はOEKO-TEX Standard 100、社会監査はSedex、amfori BSCI、SA8000などです。")],
 "こんにちは、インドで繊維製品を生産したいです",
 '<p>あわせて読む：<a href="/ja/india-supaisu/">スパイス</a> · <a href="/ja/india-kawa-seihin/">革製品</a> · <a href="/ja/india-kara-nihon-e-yunyu/">インドから日本へ輸入する方法</a></p>'),
("ar", "/ar/textiles-from-india/", "ar-textiles", "مصانع المنسوجات والملابس في الهند | Teak & Tide",
 "شراء المنسوجات والملابس من الهند: مراكز مثل تيروبور وبانيبات، شهادات GOTS وOEKO-TEX، الحد الأدنى للطلب، فحص AQL والعينات.",
 "المنسوجات والملابس من الهند: المراكز والشهادات والحد الأدنى", "التريكو والأقمشة المنسوجة ومفروشات المنزل والطباعة اليدوية: كيف تختار المصنع المناسب في الهند.", "دليل المنتج · المنسوجات", "المنسوجات من الهند",
 """<p>تنتج الهند القطن والغزول والأقمشة والملابس والمفروشات المنزلية بكميات كبيرة، وهي قوية في القطن العضوي والطباعة اليدوية. المهم هو اختيار المركز والمصنع المناسبين لمنتجك.</p>
    <h2>1. أهم المراكز</h2>
    <ul>
      <li><strong>تيروبور (تاميل نادو):</strong> الملابس المحبوكة: التيشيرتات والبولو والسويت شيرت وملابس الأطفال</li>
      <li><strong>بانيبات (هاريانا):</strong> المفروشات المنزلية والبطانيات والسجاد والقطن المعاد تدويره</li>
      <li><strong>كارور (تاميل نادو):</strong> مفارش الطاولات وأقمشة المطبخ والستائر</li>
      <li><strong>جايبور (راجستان):</strong> الطباعة اليدوية بالقوالب والأصباغ الطبيعية</li>
      <li><strong>منطقة دلهي وبنغالور:</strong> الملابس من الأقمشة المنسوجة والأزياء للعلامات الكبرى</li>
      <li><strong>سورات (غوجارات):</strong> الأقمشة الصناعية والفسكوز</li>
    </ul>
    <h2>2. الشهادات</h2>
    <p>حسب سوقك اطلب GOTS للقطن العضوي، وOEKO-TEX Standard 100 للمواد الضارة، وتدقيقاً اجتماعياً مثل Sedex أو amfori BSCI أو SA8000. تأكّد أن الشهادة سارية وتغطي المصنع الذي ينتج طلبك فعلاً.</p>
    <h2>3. الحد الأدنى والأسعار</h2>
    <p>كثير من المصانع تطلب من 300 إلى 1,000 قطعة لكل موديل ولون حسب القماش. مع القماش الجاهز في المخزون ينخفض الحد الأدنى، ومع القماش المصبوغ حسب الطلب يرتفع. ويعتمد السعر على وزن القماش وتركيبه والتشطيبات والتعبئة.</p>
    <h2>4. العينات والجودة</h2>
    <p>وافق أولاً على عيّنة التطوير، ثم عيّنة المقاسات، ثم عيّنة ما قبل الإنتاج. أثناء الإنتاج نفحص على خط الإنتاج ونجري الفحص النهائي وفق AQL 2.5 (أو المستوى الذي تحدده): المقاسات والخياطة واللون والملصقات.</p>
    <h2>5. الملصقات</h2>
    <p>يجب أن تحمل الملابس تركيب الألياف وتعليمات العناية حسب قواعد بلد البيع، وغالباً بالعربية في دول الخليج. أرسل تصاميم الملصقات إلى المصنع قبل الإنتاج.</p>
    <h2>6. كيف نساعدك</h2>
    <p>نبحث عن المصانع وندققها، ونقارن العروض، ونتابع العينات والإنتاج، ونفحص البضاعة قبل الشحن.</p>""",
 [("أين تُصنع الملابس المحبوكة في الهند؟", "بشكل رئيسي في تيروبور بولاية تاميل نادو، أكبر مركز للملابس المحبوكة في البلاد."),
  ("ما الحد الأدنى لطلب الملابس في الهند؟", "عادة من 300 إلى 1,000 قطعة لكل موديل ولون، وأقل مع القماش الجاهز."),
  ("ما الشهادات التي يجب أن أطلبها؟", "GOTS للقطن العضوي، وOEKO-TEX Standard 100 للمواد الضارة، وتدقيقاً اجتماعياً مثل Sedex أو amfori BSCI أو SA8000.")],
 "", '<p>اقرأ أيضاً: <a href="/ar/indian-spices-suppliers/">التوابل</a> · <a href="/ar/leather-goods-india/">المنتجات الجلدية</a> · <a href="/ar/import-from-india-to-uae/">الإمارات</a></p>'),
]
for lang, path, view, title, desc, h1, lead, eye, crumb, sec, qs, msg, rel in D:
    OUT.append(build(lang, path, view, EN, title, desc, h1, lead, eye, crumb, sec, qs, msg, rel))
prev = json.load(open("/home/claude/tk/lang_pairs.json"))
json.dump(prev + [list(x) for x in OUT if list(x) not in prev], open("/home/claude/tk/lang_pairs.json", "w"))
print([x[2] for x in OUT])
