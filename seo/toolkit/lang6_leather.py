import sys, json; sys.path.insert(0, "/home/claude/tk")
from lang_prod import build
EN = "/leather-goods/"; OUT = []
D = [
("es", "/es/articulos-de-cuero-india/", "es-cuero", "Fabricantes de artículos de cuero en la India | Teak & Tide",
 "Fabricar bolsos, carteras, cinturones y zapatos de cuero en la India: clústeres, tipos de cuero, curtido, cromo VI, MOQ de marca propia y control.",
 "Artículos de cuero de la India: clústeres, cuero y marca propia", "Bolsos, carteras, cinturones y calzado con su marca: cómo elegir taller y cuero en la India.", "Guía de producto · Cuero", "Cuero de la India",
 """<p>La India es uno de los grandes productores de cuero y artículos de cuero del mundo. Muchos talleres trabajan con marca propia y pedidos medianos, lo que la hace interesante para marcas pequeñas y medianas.</p>
    <h2>1. Principales clústeres</h2>
    <ul>
      <li><strong>Kanpur (Uttar Pradesh):</strong> cinturones, guarnicionería, calzado y curtidurías de búfalo</li>
      <li><strong>Agra (Uttar Pradesh):</strong> calzado de piel</li>
      <li><strong>Chennai, Ambur y Vaniyambadi (Tamil Nadu):</strong> calzado y cuero acabado para exportación</li>
      <li><strong>Kolkata (Bengala Occidental):</strong> bolsos, carteras y pequeña marroquinería</li>
      <li><strong>Delhi NCR:</strong> bolsos, chaquetas y accesorios de moda</li>
    </ul>
    <h2>2. Tipo de cuero y curtido</h2>
    <p>Los cueros más usados son vacuno, búfalo, cabra y oveja. Defina el acabado (flor entera, corregida, nobuk, ante), el grosor y el curtido: al cromo para más suavidad y colores, o vegetal para un aspecto natural que envejece bien. Pida que la curtiduría tenga certificación LWG (Leather Working Group) si su mercado lo valora.</p>
    <h2>3. Seguridad química</h2>
    <p>En la UE el cromo VI en artículos de cuero en contacto con la piel está limitado a 3 mg/kg por REACH, y también hay límites para colorantes azoicos. Pida informes de laboratorio de cada cuero y de cada lote de producción.</p>
    <h2>4. MOQ, muestras y plazos</h2>
    <p>Para bolsos y pequeña marroquinería, muchos talleres aceptan entre 100 y 300 piezas por diseño; en calzado el mínimo suele ser mayor por modelo. Las muestras tardan unas 2 a 4 semanas y la producción suele llevar de 6 a 10 semanas según el volumen.</p>
    <h2>5. Control de calidad</h2>
    <p>Revisamos costuras, cantos, herrajes, forros, olor y color, y hacemos la inspección final con AQL 2,5 o el nivel que usted indique. Una tabla de defectos acordada antes de producir evita discusiones.</p>
    <h2>6. Cómo le ayudamos</h2>
    <p>Buscamos y auditamos talleres y curtidurías, comparamos ofertas, seguimos muestras y producción e inspeccionamos antes del envío. Vea también nuestra <a href="/leather-goods/">página de cuero</a> (en inglés).</p>""",
 [("¿Dónde se fabrican bolsos de cuero en la India?", "Sobre todo en Kolkata y Delhi NCR; Kanpur es fuerte en cinturones y Chennai, Ambur y Agra en calzado."),
  ("¿Cuál es el pedido mínimo de artículos de cuero con marca propia?", "Para bolsos y carteras, muchos talleres aceptan entre 100 y 300 piezas por diseño."),
  ("¿Qué análisis necesita el cuero para la UE?", "Sobre todo cromo VI (límite de 3 mg/kg por REACH) y colorantes azoicos, con informes de laboratorio por lote.")],
 "Hola, quiero fabricar artículos de cuero en la India",
 '<p>Lea también: <a href="/es/especias-de-india/">Especias</a> · <a href="/es/textiles-de-india/">Textiles</a> · <a href="/es/importar-de-india-a-espana/">España</a></p>'),
("fr", "/fr/maroquinerie-inde/", "fr-maroquinerie", "Fabricants de maroquinerie en Inde | Teak & Tide",
 "Faire fabriquer sacs, portefeuilles, ceintures et chaussures en cuir en Inde : clusters, types de cuir, tannage, chrome VI, MOQ et contrôle qualité.",
 "Maroquinerie d'Inde : clusters, cuirs et marque propre", "Sacs, portefeuilles, ceintures et chaussures à votre marque : comment choisir atelier et cuir en Inde.", "Guide produit · Cuir", "Maroquinerie d'Inde",
 """<p>L'Inde est l'un des grands producteurs mondiaux de cuir et d'articles en cuir. Beaucoup d'ateliers travaillent en marque propre et sur des commandes moyennes, ce qui l'intéresse pour les petites et moyennes marques.</p>
    <h2>1. Principaux clusters</h2>
    <ul>
      <li><strong>Kanpur (Uttar Pradesh) :</strong> ceintures, sellerie, chaussures et tanneries de buffle</li>
      <li><strong>Agra (Uttar Pradesh) :</strong> chaussures en cuir</li>
      <li><strong>Chennai, Ambur et Vaniyambadi (Tamil Nadu) :</strong> chaussures et cuir fini pour l'export</li>
      <li><strong>Kolkata (Bengale-Occidental) :</strong> sacs, portefeuilles et petite maroquinerie</li>
      <li><strong>Delhi NCR :</strong> sacs, vestes et accessoires de mode</li>
    </ul>
    <h2>2. Type de cuir et tannage</h2>
    <p>Les cuirs les plus courants sont la vache, le buffle, la chèvre et le mouton. Définissez la finition (pleine fleur, fleur corrigée, nubuck, velours), l'épaisseur et le tannage : au chrome pour la souplesse et les couleurs, ou végétal pour un aspect naturel qui se patine. Demandez une tannerie certifiée LWG (Leather Working Group) si votre marché y tient.</p>
    <h2>3. Sécurité chimique</h2>
    <p>Dans l'UE, le chrome VI dans les articles en cuir au contact de la peau est limité à 3 mg/kg par REACH, et les colorants azoïques sont aussi limités. Demandez des rapports de laboratoire pour chaque cuir et chaque lot de production.</p>
    <h2>4. MOQ, échantillons et délais</h2>
    <p>Pour les sacs et la petite maroquinerie, beaucoup d'ateliers acceptent 100 à 300 pièces par modèle ; en chaussure le minimum est souvent plus élevé. Les échantillons prennent environ 2 à 4 semaines et la production 6 à 10 semaines selon le volume.</p>
    <h2>5. Contrôle qualité</h2>
    <p>Nous vérifions coutures, tranches, accessoires métalliques, doublures, odeur et couleur, puis faisons l'inspection finale en AQL 2,5 ou au niveau que vous fixez. Une grille de défauts convenue avant la production évite les litiges.</p>
    <h2>6. Comment nous aidons</h2>
    <p>Nous trouvons et auditons ateliers et tanneries, comparons les offres, suivons échantillons et production et inspectons avant l'expédition. Voir aussi notre <a href="/leather-goods/">page cuir</a> (en anglais).</p>""",
 [("Où fabrique-t-on des sacs en cuir en Inde ?", "Surtout à Kolkata et dans la région de Delhi ; Kanpur est fort en ceintures, et Chennai, Ambur et Agra en chaussures."),
  ("Quelle est la commande minimum en maroquinerie à votre marque ?", "Pour les sacs et portefeuilles, beaucoup d'ateliers acceptent 100 à 300 pièces par modèle."),
  ("Quelles analyses pour le cuir vendu dans l'UE ?", "Surtout le chrome VI (limite de 3 mg/kg selon REACH) et les colorants azoïques, avec des rapports de laboratoire par lot.")],
 "Bonjour, je souhaite faire fabriquer de la maroquinerie en Inde",
 '<p>À lire aussi : <a href="/fr/epices-d-inde/">Épices</a> · <a href="/fr/textile-d-inde/">Textile</a> · <a href="/fr/importer-d-inde-en-france/">Importer en France</a></p>'),
("de", "/de/lederwaren-aus-indien/", "de-lederwaren", "Lederwarenhersteller in Indien | Teak & Tide",
 "Taschen, Geldbörsen, Gürtel und Lederschuhe in Indien fertigen lassen: Cluster, Lederarten, Gerbung, Chrom VI, Mindestmengen und Qualitätskontrolle.",
 "Lederwaren aus Indien: Cluster, Leder und Eigenmarke", "Taschen, Geldbörsen, Gürtel und Schuhe unter Ihrer Marke: So wählen Sie Werkstatt und Leder in Indien.", "Produktleitfaden · Leder", "Lederwaren aus Indien",
 """<p>Indien gehört zu den großen Leder- und Lederwarenproduzenten der Welt. Viele Werkstätten fertigen unter Eigenmarke und auch mittlere Auftragsgrößen, was Indien für kleine und mittlere Marken interessant macht.</p>
    <h2>1. Wichtige Cluster</h2>
    <ul>
      <li><strong>Kanpur (Uttar Pradesh):</strong> Gürtel, Sattlerwaren, Schuhe und Büffelledergerbereien</li>
      <li><strong>Agra (Uttar Pradesh):</strong> Lederschuhe</li>
      <li><strong>Chennai, Ambur und Vaniyambadi (Tamil Nadu):</strong> Schuhe und Fertigleder für den Export</li>
      <li><strong>Kolkata (Westbengalen):</strong> Taschen, Geldbörsen und Kleinlederwaren</li>
      <li><strong>Delhi NCR:</strong> Taschen, Jacken und Modeaccessoires</li>
    </ul>
    <h2>2. Lederart und Gerbung</h2>
    <p>Am häufigsten sind Rind, Büffel, Ziege und Schaf. Legen Sie Zurichtung (Vollnarben, korrigierter Narben, Nubuk, Velours), Stärke und Gerbung fest: Chromgerbung für Weichheit und Farben, pflanzliche Gerbung für eine natürliche Optik mit Patina. Verlangen Sie eine LWG-zertifizierte Gerberei (Leather Working Group), wenn Ihr Markt das schätzt.</p>
    <h2>3. Chemische Sicherheit</h2>
    <p>In der EU ist Chrom VI in Lederartikeln mit Hautkontakt nach REACH auf 3 mg/kg begrenzt, auch Azofarbstoffe sind beschränkt. Verlangen Sie Laborberichte für jedes Leder und jede Produktionscharge.</p>
    <h2>4. Mindestmengen, Muster und Lieferzeit</h2>
    <p>Für Taschen und Kleinlederwaren akzeptieren viele Werkstätten 100 bis 300 Stück pro Modell; bei Schuhen liegt die Mindestmenge pro Modell meist höher. Muster dauern etwa 2 bis 4 Wochen, die Produktion je nach Menge 6 bis 10 Wochen.</p>
    <h2>5. Qualitätskontrolle</h2>
    <p>Wir prüfen Nähte, Kanten, Beschläge, Futter, Geruch und Farbe und machen die Endkontrolle nach AQL 2,5 oder Ihrem Niveau. Ein vor der Produktion vereinbarter Fehlerkatalog vermeidet Streit.</p>
    <h2>6. Wie wir helfen</h2>
    <p>Wir finden und auditieren Werkstätten und Gerbereien, vergleichen Angebote, begleiten Muster und Produktion und inspizieren vor dem Versand. Siehe auch unsere <a href="/leather-goods/">Lederseite</a> (auf Englisch).</p>""",
 [("Wo werden in Indien Ledertaschen hergestellt?", "Vor allem in Kolkata und im Raum Delhi; Kanpur ist stark bei Gürteln, Chennai, Ambur und Agra bei Schuhen."),
  ("Wie hoch ist die Mindestmenge bei Lederwaren unter Eigenmarke?", "Für Taschen und Geldbörsen akzeptieren viele Werkstätten 100 bis 300 Stück pro Modell."),
  ("Welche Prüfungen braucht Leder für die EU?", "Vor allem Chrom VI (Grenzwert 3 mg/kg nach REACH) und Azofarbstoffe, mit Laborberichten pro Charge.")],
 "Hallo, ich möchte Lederwaren in Indien fertigen lassen",
 '<p>Lesen Sie auch: <a href="/de/gewuerze-aus-indien/">Gewürze</a> · <a href="/de/textilien-aus-indien/">Textilien</a> · <a href="/de/import-aus-indien-nach-deutschland/">Import nach Deutschland</a></p>'),
("it", "/it/pelletteria-india/", "it-pelletteria", "Produttori di pelletteria in India | Teak & Tide",
 "Produrre borse, portafogli, cinture e scarpe in pelle in India: distretti, tipi di pelle, concia, cromo VI, quantità minime e controllo qualità.",
 "Pelletteria dall'India: distretti, pellami e marchio proprio", "Borse, portafogli, cinture e calzature con il suo marchio: come scegliere laboratorio e pellame in India.", "Guida prodotto · Pelle", "Pelletteria dall'India",
 """<p>L'India è uno dei grandi produttori mondiali di pelle e articoli in pelle. Molti laboratori lavorano in conto terzi con marchio proprio e ordini medi, il che la rende interessante per marchi piccoli e medi.</p>
    <h2>1. Principali distretti</h2>
    <ul>
      <li><strong>Kanpur (Uttar Pradesh):</strong> cinture, selleria, calzature e concerie di bufalo</li>
      <li><strong>Agra (Uttar Pradesh):</strong> calzature in pelle</li>
      <li><strong>Chennai, Ambur e Vaniyambadi (Tamil Nadu):</strong> calzature e pellame finito per l'export</li>
      <li><strong>Kolkata (Bengala Occidentale):</strong> borse, portafogli e piccola pelletteria</li>
      <li><strong>Delhi NCR:</strong> borse, giacche e accessori moda</li>
    </ul>
    <h2>2. Pellame e concia</h2>
    <p>I pellami più usati sono bovino, bufalo, capra e ovino. Definisca la finitura (pieno fiore, fiore corretto, nabuk, scamosciato), lo spessore e la concia: al cromo per morbidezza e colori, al vegetale per un aspetto naturale che invecchia bene. Chieda una conceria certificata LWG (Leather Working Group) se il suo mercato lo apprezza.</p>
    <h2>3. Sicurezza chimica</h2>
    <p>Nell'UE il cromo VI negli articoli in pelle a contatto con la pelle è limitato a 3 mg/kg dal REACH, e sono limitati anche i coloranti azoici. Chieda rapporti di laboratorio per ogni pellame e ogni lotto di produzione.</p>
    <h2>4. Quantità minime, campioni e tempi</h2>
    <p>Per borse e piccola pelletteria molti laboratori accettano da 100 a 300 pezzi per modello; per le calzature il minimo per modello è spesso più alto. I campioni richiedono circa 2–4 settimane e la produzione 6–10 settimane a seconda dei volumi.</p>
    <h2>5. Controllo qualità</h2>
    <p>Controlliamo cuciture, bordi, accessori metallici, fodere, odore e colore, e facciamo l'ispezione finale con AQL 2,5 o il livello che indica lei. Una tabella dei difetti concordata prima della produzione evita contestazioni.</p>
    <h2>6. Come la aiutiamo</h2>
    <p>Troviamo e verifichiamo laboratori e concerie, confrontiamo le offerte, seguiamo campioni e produzione e ispezioniamo prima della spedizione. Vedi anche la nostra <a href="/leather-goods/">pagina pelletteria</a> (in inglese).</p>""",
 [("Dove si producono borse in pelle in India?", "Soprattutto a Kolkata e nell'area di Delhi; Kanpur è forte nelle cinture, Chennai, Ambur e Agra nelle calzature."),
  ("Qual è l'ordine minimo di pelletteria con marchio proprio?", "Per borse e portafogli molti laboratori accettano da 100 a 300 pezzi per modello."),
  ("Quali analisi servono per la pelle venduta nell'UE?", "Soprattutto cromo VI (limite di 3 mg/kg secondo il REACH) e coloranti azoici, con rapporti di laboratorio per lotto.")],
 "Buongiorno, vorrei produrre pelletteria in India",
 '<p>Leggi anche: <a href="/it/spezie-dall-india/">Spezie</a> · <a href="/it/tessuti-dall-india/">Tessuti</a> · <a href="/it/importare-dall-india-in-italia/">Importare in Italia</a></p>'),
("pt", "/pt/artigos-de-couro-india/", "pt-couro", "Fabricantes de artigos de couro na Índia | Teak & Tide",
 "Produzir malas, carteiras, cintos e sapatos de couro na Índia: polos, tipos de couro, curtimenta, crómio VI, quantidades mínimas e controlo de qualidade.",
 "Artigos de couro da Índia: polos, couro e marca própria", "Malas, carteiras, cintos e calçado com a sua marca: como escolher oficina e couro na Índia.", "Guia de produto · Couro", "Couro da Índia",
 """<p>A Índia é um dos grandes produtores mundiais de couro e artigos de couro. Muitas oficinas trabalham com marca própria e encomendas médias, o que interessa a marcas pequenas e médias.</p>
    <h2>1. Principais polos</h2>
    <ul>
      <li><strong>Kanpur (Uttar Pradesh):</strong> cintos, selaria, calçado e curtumes de búfalo</li>
      <li><strong>Agra (Uttar Pradesh):</strong> calçado de couro</li>
      <li><strong>Chennai, Ambur e Vaniyambadi (Tamil Nadu):</strong> calçado e couro acabado para exportação</li>
      <li><strong>Kolkata (Bengala Ocidental):</strong> malas, carteiras e pequena marroquinaria</li>
      <li><strong>Delhi NCR:</strong> malas, casacos e acessórios de moda</li>
    </ul>
    <h2>2. Tipo de couro e curtimenta</h2>
    <p>Os couros mais comuns são bovino, búfalo, cabra e ovino. Defina o acabamento (flor integral, flor corrigida, nobuck, camurça), a espessura e a curtimenta: ao crómio para maciez e cores, ou vegetal para um aspeto natural que ganha pátina. Peça um curtume certificado LWG (Leather Working Group) se o seu mercado o valorizar.</p>
    <h2>3. Segurança química</h2>
    <p>Na UE, o crómio VI em artigos de couro em contacto com a pele está limitado a 3 mg/kg pelo REACH, e os corantes azoicos também têm limites. Peça relatórios de laboratório para cada couro e cada lote de produção.</p>
    <h2>4. Quantidades mínimas, amostras e prazos</h2>
    <p>Para malas e pequena marroquinaria, muitas oficinas aceitam 100 a 300 peças por modelo; no calçado o mínimo por modelo costuma ser maior. As amostras levam cerca de 2 a 4 semanas e a produção 6 a 10 semanas, conforme o volume.</p>
    <h2>5. Controlo de qualidade</h2>
    <p>Verificamos costuras, orlas, ferragens, forros, cheiro e cor, e fazemos a inspeção final com AQL 2,5 ou o nível que indicar. Uma tabela de defeitos acordada antes da produção evita disputas.</p>
    <h2>6. Como ajudamos</h2>
    <p>Encontramos e auditamos oficinas e curtumes, comparamos propostas, acompanhamos amostras e produção e inspecionamos antes do embarque. Veja também a nossa <a href="/leather-goods/">página de couro</a> (em inglês).</p>""",
 [("Onde se fabricam malas de couro na Índia?", "Sobretudo em Kolkata e na região de Delhi; Kanpur é forte em cintos, e Chennai, Ambur e Agra em calçado."),
  ("Qual é a encomenda mínima de artigos de couro com marca própria?", "Para malas e carteiras, muitas oficinas aceitam 100 a 300 peças por modelo."),
  ("Que análises precisa o couro para a UE?", "Sobretudo crómio VI (limite de 3 mg/kg pelo REACH) e corantes azoicos, com relatórios de laboratório por lote.")],
 "Olá, quero produzir artigos de couro na Índia",
 '<p>Leia também: <a href="/pt/especiarias-da-india/">Especiarias</a> · <a href="/pt/texteis-da-india/">Têxteis</a> · <a href="/pt/importar-da-india-para-portugal/">Portugal</a></p>'),
("nl", "/nl/lederwaren-uit-india/", "nl-lederwaren", "Fabrikanten van lederwaren in India | Teak & Tide",
 "Tassen, portemonnees, riemen en leren schoenen laten maken in India: clusters, leersoorten, looien, chroom VI, minimale afname en kwaliteitscontrole.",
 "Lederwaren uit India: clusters, leer en eigen merk", "Tassen, portemonnees, riemen en schoenen onder uw merk: zo kiest u atelier en leer in India.", "Productgids · Leer", "Lederwaren uit India",
 """<p>India is een van de grootste producenten van leer en lederwaren ter wereld. Veel ateliers werken onder eigen merk en met middelgrote orders, wat India interessant maakt voor kleine en middelgrote merken.</p>
    <h2>1. Belangrijkste clusters</h2>
    <ul>
      <li><strong>Kanpur (Uttar Pradesh):</strong> riemen, zadelmakerij, schoenen en buffelleerlooierijen</li>
      <li><strong>Agra (Uttar Pradesh):</strong> leren schoenen</li>
      <li><strong>Chennai, Ambur en Vaniyambadi (Tamil Nadu):</strong> schoenen en afgewerkt leer voor export</li>
      <li><strong>Kolkata (West-Bengalen):</strong> tassen, portemonnees en kleine lederwaren</li>
      <li><strong>Delhi NCR:</strong> tassen, jassen en mode-accessoires</li>
    </ul>
    <h2>2. Leersoort en looien</h2>
    <p>Het meest gebruikt zijn rund, buffel, geit en schaap. Leg de afwerking vast (volnerf, gecorrigeerde nerf, nubuck, suède), de dikte en de looiing: chroomlooiing voor soepelheid en kleuren, of plantaardig gelooid voor een natuurlijke uitstraling die mooi verweert. Vraag om een LWG-gecertificeerde looierij (Leather Working Group) als uw markt dat belangrijk vindt.</p>
    <h2>3. Chemische veiligheid</h2>
    <p>In de EU is chroom VI in leren artikelen die met de huid in contact komen onder REACH beperkt tot 3 mg/kg, en ook azokleurstoffen zijn beperkt. Vraag labrapporten voor elk leer en elke productiepartij.</p>
    <h2>4. Minimale afname, monsters en levertijd</h2>
    <p>Voor tassen en kleine lederwaren accepteren veel ateliers 100 tot 300 stuks per model; voor schoenen ligt het minimum per model meestal hoger. Monsters duren ongeveer 2 tot 4 weken, de productie 6 tot 10 weken afhankelijk van het volume.</p>
    <h2>5. Kwaliteitscontrole</h2>
    <p>Wij controleren naden, randen, beslag, voering, geur en kleur, en doen de eindinspectie volgens AQL 2,5 of uw niveau. Een foutenlijst die vóór de productie is afgesproken, voorkomt discussies.</p>
    <h2>6. Hoe wij helpen</h2>
    <p>Wij zoeken en auditen ateliers en looierijen, vergelijken offertes, volgen monsters en productie en inspecteren vóór verzending. Zie ook onze <a href="/leather-goods/">pagina over leer</a> (in het Engels).</p>""",
 [("Waar worden in India leren tassen gemaakt?", "Vooral in Kolkata en rond Delhi; Kanpur is sterk in riemen, en Chennai, Ambur en Agra in schoenen."),
  ("Wat is de minimale afname voor lederwaren onder eigen merk?", "Voor tassen en portemonnees accepteren veel ateliers 100 tot 300 stuks per model."),
  ("Welke tests heeft leer nodig voor de EU?", "Vooral chroom VI (grens 3 mg/kg onder REACH) en azokleurstoffen, met labrapporten per partij.")],
 "Hallo, ik wil lederwaren laten maken in India",
 '<p>Lees ook: <a href="/nl/specerijen-uit-india/">Specerijen</a> · <a href="/nl/textiel-uit-india/">Textiel</a> · <a href="/nl/importeren-uit-india-naar-nederland/">Importeren naar Nederland</a></p>'),
("ja", "/ja/india-kawa-seihin/", "ja-kawa", "インドの革製品の仕入れガイド | Teak & Tide",
 "インドで革のバッグ、財布、ベルト、靴をOEM生産する方法：主な産地、革の種類となめし、六価クロム、最小ロット、品質管理。",
 "インドの革製品：産地、革の選び方、OEM生産", "御社ブランドのバッグ、財布、ベルト、靴。インドで工房と革を選ぶポイント。", "製品ガイド · 革製品", "インドの革製品",
 """<p>インドは世界有数の皮革・革製品の生産国です。OEMや中規模ロットに対応する工房が多く、中小ブランドにも使いやすい調達先です。</p>
    <h2>1. 主な産地</h2>
    <ul>
      <li><strong>カーンプル（ウッタル・プラデーシュ州）：</strong>ベルト、馬具、靴、水牛革のタンナリー</li>
      <li><strong>アーグラ（ウッタル・プラデーシュ州）：</strong>革靴</li>
      <li><strong>チェンナイ、アンブール、ヴァニヤンバディ（タミル・ナードゥ州）：</strong>輸出向けの靴と仕上げ革</li>
      <li><strong>コルカタ（西ベンガル州）：</strong>バッグ、財布、小物</li>
      <li><strong>デリー首都圏：</strong>バッグ、ジャケット、ファッション小物</li>
    </ul>
    <h2>2. 革の種類となめし</h2>
    <p>主に牛革、水牛革、山羊革、羊革が使われます。仕上げ（フルグレイン、コレクテッドグレイン、ヌバック、スエード）、厚み、なめし方法を指定します。柔らかさと発色ならクロムなめし、経年変化を楽しむならタンニンなめしです。必要に応じてLWG（Leather Working Group）認証のタンナリーを指定しましょう。</p>
    <h2>3. 化学物質の安全性</h2>
    <p>革製品は残留クロムやアゾ染料に注意が必要です。日本でも有害物質を含有する家庭用品の規制法に基づき、特定アゾ化合物の基準があります。革ごと、生産ロットごとに検査報告書を求めましょう。</p>
    <h2>4. 最小ロット、サンプル、納期</h2>
    <p>バッグや小物は1型100〜300個から受ける工房が多く、靴は1型あたりの最小ロットがより大きいのが一般的です。サンプルは約2〜4週間、生産は数量により6〜10週間ほどです。</p>
    <h2>5. 品質管理</h2>
    <p>縫製、コバ、金具、裏地、におい、色を確認し、最終検品はAQL 2.5またはご指定の水準で行います。生産前に不良基準を合意しておくとトラブルを防げます。</p>
    <h2>6. 私たちのサポート</h2>
    <p>工房とタンナリーを探して監査し、見積を比較し、サンプルと生産を管理し、出荷前に検品します。<a href="/leather-goods/">革製品のページ</a>（英語）もご覧ください。</p>""",
 [("インドで革のバッグはどこで作られていますか？", "主にコルカタとデリー首都圏です。ベルトはカーンプル、靴はチェンナイ、アンブール、アーグラが強い産地です。"),
  ("OEMの革製品の最小ロットは？", "バッグや財布は1型100〜300個から受ける工房が多いです。"),
  ("革製品にはどんな検査が必要ですか？", "主に六価クロムとアゾ染料です。日本では特定アゾ化合物の基準があり、ロットごとの検査報告書を求めましょう。")],
 "こんにちは、インドで革製品を生産したいです",
 '<p>あわせて読む：<a href="/ja/india-supaisu/">スパイス</a> · <a href="/ja/india-sen-i-seihin/">繊維製品</a> · <a href="/ja/india-kara-nihon-e-yunyu/">インドから日本へ輸入する方法</a></p>'),
("ar", "/ar/leather-goods-india/", "ar-leather", "مصانع المنتجات الجلدية في الهند | Teak & Tide",
 "تصنيع الحقائب والمحافظ والأحزمة والأحذية الجلدية في الهند: المراكز، أنواع الجلد والدباغة، الكروم السداسي، الحد الأدنى للطلب وفحص الجودة.",
 "المنتجات الجلدية من الهند: المراكز والجلود والعلامة الخاصة", "حقائب ومحافظ وأحزمة وأحذية بعلامتك التجارية: كيف تختار الورشة والجلد في الهند.", "دليل المنتج · الجلود", "المنتجات الجلدية من الهند",
 """<p>الهند من أكبر منتجي الجلود والمنتجات الجلدية في العالم. كثير من الورش تعمل بالعلامة الخاصة وتقبل طلبات متوسطة الحجم، وهذا مناسب للعلامات الصغيرة والمتوسطة.</p>
    <h2>1. أهم المراكز</h2>
    <ul>
      <li><strong>كانبور (أتر براديش):</strong> الأحزمة ومستلزمات الفروسية والأحذية ومدابغ جلد الجاموس</li>
      <li><strong>أغرا (أتر براديش):</strong> الأحذية الجلدية</li>
      <li><strong>تشيناي وأمبور وفانيامبادي (تاميل نادو):</strong> الأحذية والجلد المشطّب للتصدير</li>
      <li><strong>كولكاتا (البنغال الغربية):</strong> الحقائب والمحافظ والإكسسوارات الصغيرة</li>
      <li><strong>منطقة دلهي:</strong> الحقائب والجاكيتات وإكسسوارات الأزياء</li>
    </ul>
    <h2>2. نوع الجلد والدباغة</h2>
    <p>أكثر الجلود استخداماً جلد البقر والجاموس والماعز والغنم. حدّد التشطيب (حبيبات كاملة، حبيبات مصحّحة، نوبوك، شمواه)، والسماكة، وطريقة الدباغة: بالكروم للنعومة والألوان، أو نباتية لمظهر طبيعي يكتسب لمعة مع الوقت. واطلب مدبغة حاصلة على شهادة LWG إذا كان سوقك يهتم بذلك.</p>
    <h2>3. السلامة الكيميائية</h2>
    <p>في الاتحاد الأوروبي يُحدَّد الكروم السداسي في المنتجات الجلدية الملامسة للجلد بـ 3 ملغ/كغ، وتوجد حدود للأصباغ الآزوية. اطلب تقارير مختبر لكل جلد ولكل دفعة إنتاج، خاصة إذا كنت تعيد التصدير إلى أوروبا.</p>
    <h2>4. الحد الأدنى والعينات والمدة</h2>
    <p>للحقائب والإكسسوارات الصغيرة تقبل كثير من الورش من 100 إلى 300 قطعة لكل تصميم، أما الأحذية فالحد الأدنى لكل موديل أعلى عادة. تستغرق العينات نحو 2 إلى 4 أسابيع، والإنتاج من 6 إلى 10 أسابيع حسب الكمية.</p>
    <h2>5. فحص الجودة</h2>
    <p>نفحص الخياطة والحواف والإكسسوارات المعدنية والبطانة والرائحة واللون، ونجري الفحص النهائي وفق AQL 2.5 أو المستوى الذي تحدده. جدول العيوب المتفق عليه قبل الإنتاج يمنع الخلافات.</p>
    <h2>6. كيف نساعدك</h2>
    <p>نبحث عن الورش والمدابغ وندققها، ونقارن العروض، ونتابع العينات والإنتاج، ونفحص البضاعة قبل الشحن.</p>""",
 [("أين تُصنع الحقائب الجلدية في الهند؟", "بشكل رئيسي في كولكاتا ومنطقة دلهي، وكانبور قوية في الأحزمة، وتشيناي وأمبور وأغرا في الأحذية."),
  ("ما الحد الأدنى لطلب المنتجات الجلدية بعلامة خاصة؟", "للحقائب والمحافظ تقبل كثير من الورش من 100 إلى 300 قطعة لكل تصميم."),
  ("ما الفحوصات المطلوبة للجلود؟", "أهمها الكروم السداسي والأصباغ الآزوية، مع تقارير مختبر لكل دفعة.")],
 "", '<p>اقرأ أيضاً: <a href="/ar/indian-spices-suppliers/">التوابل</a> · <a href="/ar/textiles-from-india/">المنسوجات</a> · <a href="/ar/import-from-india-to-uae/">الإمارات</a></p>'),
]
for lang, path, view, title, desc, h1, lead, eye, crumb, sec, qs, msg, rel in D:
    OUT.append(build(lang, path, view, EN, title, desc, h1, lead, eye, crumb, sec, qs, msg, rel))
prev = json.load(open("/home/claude/tk/lang_pairs.json"))
json.dump(prev + [list(x) for x in OUT if list(x) not in prev], open("/home/claude/tk/lang_pairs.json", "w"))
print([x[2] for x in OUT])
