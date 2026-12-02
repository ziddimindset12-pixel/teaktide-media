import sys, json, urllib.parse; sys.path.insert(0, "/home/claude/tk")
from lang_common import *
def cta(lang, msg):
    T = {"ja": ("インドでの調達をお任せください", "製品、数量、仕向地をお知らせください。インドのサプライヤーを探して確認し、見積の比較をお送りします。", "見積を依頼する"),
         "it": ("Vuole che ce ne occupiamo noi?", "Ci invii prodotto, quantità e destinazione. Troviamo e verifichiamo fornitori in India e le inviamo un confronto delle offerte.", "Richiedi un preventivo"),
         "nl": ("Zullen wij het voor u regelen?", "Stuur ons het product, de hoeveelheid en de bestemming. Wij zoeken en controleren leveranciers in India en sturen u een vergelijking van offertes.", "Offerte aanvragen")}[lang]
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

# ================= Japanese =================
JA = dict(home="ホーム", crumb="インドの調達代理店", eye="日本の輸入企業・ブランドの皆様へ", h1="インドでの仕入れを、買い手側で支える調達代理店",
 lede="デリー首都圏を拠点に、日本の輸入企業やブランドがインドから安心して仕入れられるようお手伝いする独立系の調達代理店です。",
 intro="調達代理店は、インドにおける御社の現地チームです。ディレクトリでメーカーを探したり、何度も連絡したり、インドへ出張したりする代わりに、必要なものをお知らせいただければ、私たちが適切なメーカー探し、見積の比較、価格交渉、サンプル確認、生産の進捗管理、出荷前検品までを行います。",
 h_diff="私たちの特長", diff=[("特定のサプライヤーと提携していません。", "ご依頼ごとに新しくサプライヤーを探し、いつも同じ工場を勧めることはしません。"), ("報酬は買い手からのみ。", "サプライヤーから手数料は受け取りません。目的は適正な価格と品質だけです。"), ("サプライヤー名を開示します。", "社名と連絡先をお伝えし、代金はサプライヤーへ直接お支払いいただけます。"), ("現地の言葉と産地を知っています。", "ヒンディー語で交渉し、インド各地の産地や工業集積地を把握しています。")],
 h_what="取り扱い分野", what="スパイス、ナッツ・ドライフルーツ、アーユルヴェーダハーブ、米・豆類・穀物、御社ブランドの革製品、真鍮・木・大理石・陶器の雑貨、テキスタイル、ホームリネン。",
 h_how="進め方", steps=["製品、数量、仕様、仕向地、目標価格をお知らせください。", "サプライヤーを探して確認し、通常7〜10日で見積の比較をお送りします。", "サンプルを確認し、ご承認のためにお送りします。", "写真で生産の進捗をご報告し、出荷前に検品します。", "EXW、FOB、CIF、DDPに応じて輸出書類と輸送を手配します。"],
 extra='<p>あわせて読む：<a href="/ja/india-kara-nihon-e-yunyu/">インドから日本へ輸入する方法</a></p>', wa="こんにちは、インドから製品を仕入れたいです")
qs = [("特定のサプライヤーと提携していますか？", "いいえ。私たちは独立系の代理店で、ご依頼ごとに新しくサプライヤーを探し、買い手のためだけに動きます。"), ("見積はどれくらいで届きますか？", "製品の仕様をすべていただいてから、通常7〜10日です。"), ("代金はサプライヤーに直接支払いますか？", "はい。サプライヤーの社名と連絡先をお伝えし、代金は直接お支払いいただきます。私たちの報酬は別途です。")]
OUT.append(page("/ja/", "ja-home", "ja", "インドの調達代理店 | Teak & Tide", "インドの独立系調達代理店。サプライヤーの探索と確認、価格交渉、サンプル確認、出荷前検品まで、日本の輸入企業を買い手側でサポートします。", "/sourcing-agent-in-india/", landing("ja", JA), qs, "インドの調達代理店"))

qs = [("インドから日本へ輸入すると関税はかかりますか？", "日印包括的経済連携協定（CEPA）により、多くのインド製品は無税または低い税率で輸入できます。協定税率を使うには、出荷ごとに原産地証明書が必要です。"),
      ("消費税はいくらですか？", "多くの商品は10%、食品と酒類を除く飲料は軽減税率の8%です。課税事業者は仕入税額控除を受けられます。"),
      ("食品の輸入に必要な手続きは？", "食品衛生法に基づき、輸入港の検疫所へ食品等輸入届出を行います。スパイスや穀物などは植物検疫と、インドの植物検疫証明書も必要です。")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/ja/">インドの調達代理店</a> / インドから日本へ輸入</div><span class="eyebrow">輸入ガイド · 日本</span><h1>インドから日本へ輸入する方法：CEPA関税、消費税、食品の手続き</h1><p>日印経済連携協定で関税を下げる方法と、消費税、検疫、表示のポイント。</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">執筆：Ashu Kumar Dhakre</p>
    <p>日本企業はインドから水産物、スパイス、ごま、米、綿糸や生地、衣料品、革製品、化学品、機械部品などを輸入しています。日本の買い手は仕様と検品が厳しいことで知られており、管理のしっかりしたインドのサプライヤーを選ぶことが大切です。コスト面では、日印間に経済連携協定があるのが大きな利点です。</p>
    <h2>1. 日印CEPAを活用する</h2>
    <p>日印包括的経済連携協定（CEPA）は2011年8月1日に発効しました。日本はインドからの輸入の約97%（貿易額ベース）について10年かけて関税を撤廃することを約束しており、多くのインド製品が無税または低い税率で輸入できます。協定税率を使うには、出荷ごとに原産地証明書が必要です。インドでは輸出検査評議会（EIC）などが発行するため、出荷前にサプライヤーが申請します。証明書がなければ通常の税率になります。</p>
    <p>農産物の一部には関税割当や高い税率が残っています。価格を決める前に、品目番号ごとの税率を税関や通関業者に確認してください。</p>
    <h2>2. 消費税</h2>
    <p>輸入品には消費税がかかり、多くの商品は10%（国7.8%・地方2.2%）、食品と酒類を除く飲料は軽減税率8%です。課税事業者は、輸入時に支払った消費税を仕入税額控除できます。</p>
    <h2>3. 食品：輸入届出と検疫</h2>
    <ul>
      <li><strong>食品等輸入届出：</strong>食品衛生法第27条に基づき、輸入港の厚生労働省検疫所へ届け出ます。検査対象になることもあるため、残留農薬やアフラトキシンの出荷前検査報告書があると安心です。</li>
      <li><strong>植物検疫：</strong>穀物、豆類、スパイス、ハーブ原料は農林水産省の植物防疫所で検査され、インドの植物検疫証明書が必要です。</li>
      <li><strong>表示：</strong>日本で販売する食品は、食品表示法に基づく日本語表示が必要です。</li>
    </ul>
    <h2>4. 繊維製品と雑貨</h2>
    <p>衣料品やホームテキスタイルは家庭用品品質表示法の対象で、繊維の組成と取扱い表示が必要です。洗濯表示はJIS L 0001に従います。表示のデザインをインドの工場に渡せば、多くの工場が指定どおりに印刷します。日本の買い手は欧州よりも厳しいAQL水準を求めることが多いため、発注書で検査水準を決めておきましょう。<a href="/aql-calculator/">AQL計算ツール</a>（英語）も使えます。</p>
    <h2>5. インドから日本への輸送</h2>
    <p>海上輸送は主に東京、横浜、名古屋、神戸、大阪に着き、多くの場合シンガポールやコロンボで積み替えます。積み出し港はチェンナイ、ナバシェバ、北部・西部の貨物はムンドラが一般的です。サンプルや少量の急ぎの貨物は、成田、羽田、関西への航空便が便利です。</p>
    <h2>6. サプライヤーを確認する</h2>
    <p>GST登録と輸出入業者コード（IEC）を確認し、工場とライブのビデオ通話を行い、量産前サンプルを承認し、出荷前検品のあとに残金を支払いましょう。</p>
    {cta("ja", "こんにちは、インドから日本へ製品を輸入したいです")}
    %FAQ%
  </div></section>"""
OUT.append(page("/ja/india-kara-nihon-e-yunyu/", "ja-japan", "ja", "インドから日本へ輸入する方法 | Teak & Tide", "インドから日本へ輸入するためのガイド。日印CEPAの関税、原産地証明書、消費税10%・8%、食品等輸入届出、植物検疫、表示、輸送。", "/blog/import-from-india-to-japan/", body, qs, "インドから日本へ輸入", "インドから日本へ輸入する方法：CEPA関税、消費税、食品の手続き"))

# ================= Italian =================
IT = dict(home="Home", crumb="Agente di sourcing in India", eye="Per importatori, brand e distributori in Italia", h1="Un agente di sourcing in India che lavora per lei",
 lede="Un agente indipendente con base nell'area di Delhi per importatori, brand e distributori italiani che vogliono comprare in India con meno rischi.",
 intro="Un agente di sourcing è il suo team sul posto. Invece di cercare nelle directory, sollecitare fornitori e viaggiare in India, ci dice di cosa ha bisogno e facciamo noi il lavoro: trovare i produttori giusti, confrontare le offerte, negoziare, controllare i campioni, seguire la produzione e ispezionare la merce prima della spedizione.",
 h_diff="Cosa ci distingue", diff=[("Nessun legame con i fornitori.", "Per ogni richiesta cerchiamo nuovi fornitori, invece di proporre sempre le stesse fabbriche."), ("Pagati da lei, non dai fornitori.", "Il nostro unico obiettivo è la qualità giusta al prezzo giusto."), ("Conosce ogni fornitore.", "Le diamo nome e contatti, e lei paga il fornitore direttamente."), ("Lingua e territorio.", "Negoziamo in hindi e conosciamo i distretti produttivi indiani.")],
 h_what="Cosa cerchiamo per lei", what="Spezie, frutta secca, erbe ayurvediche, riso, legumi e cereali, pelletteria e calzature con il suo marchio, articoli in ottone, legno, marmo e ceramica, tessili e biancheria per la casa.",
 h_how="Come lavoriamo", steps=["Ci invia la sua richiesta: prodotto, quantità, specifiche, destinazione e prezzo obiettivo.", "Cerchiamo e verifichiamo i fornitori e le inviamo un confronto delle offerte, di solito in 7–10 giorni.", "Controlliamo i campioni e glieli inviamo per l'approvazione.", "Seguiamo la produzione con foto regolari e ispezioniamo prima della spedizione.", "Coordiniamo documenti di esportazione e trasporto in EXW, FOB, CIF o DDP."],
 extra='<p>Leggi anche: <a href="/it/importare-dall-india-in-italia/">Come importare dall\'India in Italia</a></p>', wa="Buongiorno, vorrei acquistare prodotti in India")
qs = [("Siete legati a dei fornitori?", "No. Siamo un agente indipendente: per ogni richiesta cerchiamo nuovi fornitori e lavoriamo solo per l'acquirente."), ("In quanto tempo ricevo le offerte?", "Di solito 7–10 giorni dopo aver ricevuto le specifiche complete del prodotto."), ("Pago il fornitore direttamente?", "Sì. Le diamo nome e contatti del fornitore e lei lo paga direttamente. Noi fatturiamo solo il nostro compenso.")]
OUT.append(page("/it/", "it-home", "it", "Agente di sourcing in India | Teak & Tide", "Agente di sourcing indipendente in India: ricerca e verifica fornitori, negoziazione, controllo campioni e ispezione prima della spedizione.", "/sourcing-agent-in-india/", landing("it", IT), qs, "Agente di sourcing in India"))

qs = [("Quanto si paga di IVA importando dall'India in Italia?", "L'aliquota ordinaria è il 22%, con aliquote ridotte del 10% e del 4% per molti alimenti. Si calcola sul valore in dogana più dazio e trasporto fino alla frontiera UE, e le imprese registrate la recuperano."),
      ("C'è un accordo di libero scambio tra UE e India?", "I negoziati si sono conclusi a gennaio 2026 e la firma è prevista per dicembre 2026. Finché l'accordo non entra in vigore si applica il dazio TARIC normale."),
      ("Serve il numero EORI per importare?", "Sì. Ogni impresa che importa nell'UE deve avere un numero EORI, collegato in Italia alla partita IVA.")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/it/">Agente di sourcing in India</a> / Importare in Italia</div><span class="eyebrow">Guida per importatori · Italia</span><h1>Come importare dall'India in Italia: EORI, dazi, IVA e porti</h1><p>Registrazioni, imposte, regole di prodotto e porti per le aziende italiane che comprano in India.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">Di Ashu Kumar Dhakre</p>
    <p>L'Italia ha un lungo rapporto commerciale con l'India. Le aziende italiane comprano tessili e filati, pelle e componenti per calzature, prodotti chimici, acciaio, spezie, riso e artigianato. Molti brand italiani producono parte della collezione in India. Le regole doganali sono europee; aliquote IVA e alcune pratiche sono italiane.</p>
    <h2>1. Numero EORI</h2>
    <p>Ogni importatore nell'UE deve avere un numero EORI. In Italia è collegato alla partita IVA e gestito con l'Agenzia delle Dogane e dei Monopoli (ADM). Il suo spedizioniere doganale glielo chiederà per primo.</p>
    <h2>2. Il dazio UE</h2>
    <p>Cerchi il codice del prodotto nella banca dati TARIC: l'aliquota è la stessa in tutta l'UE. Spezie e molte materie prime pagano poco o nulla, l'abbigliamento spesso il 12%, le calzature in pelle hanno aliquote proprie. Diversi settori indiani non hanno più le preferenze SPG, quindi verifichi sempre.</p>
    <p>UE e India hanno concluso i negoziati per un accordo di libero scambio a gennaio 2026 e la firma è prevista per dicembre 2026. Finché non entra in vigore vale il dazio TARIC normale; dopo, molti prodotti indiani come tessili, pelle e calzature dovrebbero entrare senza dazio.</p>
    <h2>3. IVA all'importazione</h2>
    <p>L'aliquota ordinaria è il 22%, con aliquote ridotte del 10% e del 4% per molti alimenti. Si calcola sul valore in dogana più dazio e trasporto fino alla frontiera UE, e le imprese registrate la recuperano nella dichiarazione IVA.</p>
    <h2>4. Regole di prodotto</h2>
    <ul>
      <li><strong>Etichette in italiano</strong> per alimenti e beni di consumo</li>
      <li><strong>Alimenti e spezie:</strong> limiti UE su residui di pesticidi, ossido di etilene e aflatossine; alcune spezie indiane hanno controlli rafforzati alla frontiera</li>
      <li><strong>Pelle e tessili:</strong> limiti REACH su cromo VI e coloranti azoici</li>
      <li><strong>"Made in Italy":</strong> le merci prodotte in India non possono essere etichettate come italiane</li>
    </ul>
    <h2>5. Trasporto dall'India all'Italia</h2>
    <p>I container partono da Nhava Sheva, Mundra o Chennai e arrivano di solito a Genova o La Spezia per il Nord Italia; Trieste e Venezia servono il Nord-Est, Napoli e Salerno il Sud. Il trasporto aereo su Milano Malpensa è adatto per campioni e ordini urgenti.</p>
    <h2>6. Verifichi il fornitore</h2>
    <p>Controlli GST e codice IEC, veda la fabbrica in videochiamata, approvi i campioni e paghi il saldo solo dopo l'ispezione prima della spedizione. Per pelle e tessili chieda i rapporti di prova chimici di un laboratorio accreditato.</p>
    {cta("it", "Buongiorno, vorrei importare prodotti dall'India in Italia")}
    %FAQ%
  </div></section>"""
OUT.append(page("/it/importare-dall-india-in-italia/", "it-italia", "it", "Importare dall'India in Italia (2026) | Teak & Tide", "Guida per importare dall'India in Italia: EORI, dazi TARIC, accordo UE-India, IVA al 22%, 10% o 4%, etichette, porti e verifica dei fornitori.", "/blog/import-from-india-to-italy/", body, qs, "Importare dall'India in Italia", "Come importare dall'India in Italia: EORI, dazi, IVA e porti"))

# ================= Dutch =================
NL = dict(home="Home", crumb="Inkoopagent in India", eye="Voor importeurs, merken en groothandels in Nederland en België", h1="Een inkoopagent in India die voor u werkt",
 lede="Een onafhankelijke agent in de regio Delhi voor importeurs, merken en groothandels die met minder risico in India willen inkopen.",
 intro="Een inkoopagent is uw team ter plaatse. In plaats van zelf in gidsen te zoeken, leveranciers na te bellen en naar India te reizen, vertelt u ons wat u nodig hebt en doen wij het werk: de juiste fabrikanten vinden, offertes vergelijken, onderhandelen, monsters controleren, de productie volgen en de goederen voor verzending inspecteren.",
 h_diff="Wat ons anders maakt", diff=[("Niet gebonden aan leveranciers.", "Voor elke aanvraag zoeken we nieuwe leveranciers, in plaats van steeds dezelfde fabrieken aan te bevelen."), ("Betaald door u, niet door leveranciers.", "Ons enige doel is de juiste kwaliteit voor de juiste prijs."), ("U kent elke leverancier.", "U krijgt naam en contactgegevens en betaalt de leverancier rechtstreeks."), ("Taal en terrein.", "We onderhandelen in het Hindi en kennen de Indiase productiecentra.")],
 h_what="Wat we voor u inkopen", what="Specerijen, noten en gedroogd fruit, ayurvedische kruiden, rijst, peulvruchten en granen, lederwaren onder uw merk, artikelen van messing, hout, marmer en keramiek, textiel en huishoudtextiel.",
 h_how="Hoe we werken", steps=["U stuurt uw aanvraag: product, hoeveelheid, specificatie, bestemming en doelprijs.", "We zoeken en controleren leveranciers en sturen u meestal binnen 7–10 dagen een vergelijking van offertes.", "We controleren de monsters en sturen ze ter goedkeuring naar u.", "We volgen de productie met regelmatige foto's en inspecteren voor verzending.", "We regelen exportdocumenten en transport op basis van EXW, FOB, CIF of DDP."],
 extra='<p>Lees ook: <a href="/nl/importeren-uit-india-naar-nederland/">Importeren uit India naar Nederland</a></p>', wa="Hallo, ik wil producten uit India inkopen")
qs = [("Bent u gebonden aan leveranciers?", "Nee. We zijn een onafhankelijke agent: voor elke aanvraag zoeken we nieuwe leveranciers en we werken alleen voor de koper."), ("Hoe snel krijg ik offertes?", "Meestal 7–10 dagen nadat we de volledige productspecificatie hebben ontvangen."), ("Betaal ik de leverancier rechtstreeks?", "Ja. U krijgt naam en contactgegevens van de leverancier en betaalt hem rechtstreeks. Wij factureren alleen onze vergoeding.")]
OUT.append(page("/nl/", "nl-home", "nl", "Inkoopagent in India | Teak & Tide", "Onafhankelijke inkoopagent in India: leveranciers zoeken en controleren, onderhandelen, monsters controleren en inspectie voor verzending.", "/sourcing-agent-in-india/", landing("nl", NL), qs, "Inkoopagent in India"))

qs = [("Hoeveel btw betaal ik bij import uit India?", "Het algemene tarief is 21% en voor de meeste voedingsmiddelen 9%. Met een artikel 23-vergunning betaalt u de invoer-btw niet aan de grens maar verrekent u die in uw btw-aangifte."),
      ("Is er een vrijhandelsakkoord tussen de EU en India?", "De onderhandelingen zijn in januari 2026 afgerond en de ondertekening is gepland voor december 2026. Tot het akkoord in werking treedt, geldt het normale TARIC-tarief."),
      ("Heb ik een EORI-nummer nodig?", "Ja. Elk bedrijf dat in de EU importeert heeft een EORI-nummer nodig. U vraagt het gratis aan bij de Douane.")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/nl/">Inkoopagent in India</a> / Importeren naar Nederland</div><span class="eyebrow">Gids voor importeurs · Nederland</span><h1>Importeren uit India naar Nederland: Rotterdam, invoerrechten en btw-verlegging</h1><p>Waarom veel EU-importeurs Indiase goederen via Rotterdam inklaren, en hoe de artikel 23-vergunning uw cashflow helpt.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">Door Ashu Kumar Dhakre</p>
    <p>Nederland importeert veel meer uit India dan je op basis van zijn grootte zou verwachten, omdat Rotterdam de grootste haven van Europa is en de toegangspoort voor goederen naar Duitsland, België en de rest van de EU. Nederlandse bedrijven kopen Indiase specerijen, noten, rijst, textiel, woondecoratie, lederwaren en chemicaliën, vaak voor distributie in heel Europa.</p>
    <h2>1. EORI-nummer</h2>
    <p>Vraag een EORI-nummer aan bij de Douane. Het is gratis en verplicht voor elke invoeraangifte in de EU. Buitenlandse bedrijven die in Nederland importeren, stellen vaak een fiscaal vertegenwoordiger aan.</p>
    <h2>2. Invoerrechten: het EU-tarief</h2>
    <p>De rechten zijn in de hele EU gelijk; zoek uw product op in de TARIC-database. Sommige Indiase producten krijgen SAP-voordelen, maar veel sectoren zijn uitgesloten. De EU en India hebben in januari 2026 een vrijhandelsakkoord afgerond en de ondertekening is gepland voor december 2026. Tot het in werking treedt, rekent u met de huidige tarieven. Daarna zouden veel Indiase producten zoals textiel, leer en schoenen zonder invoerrechten binnenkomen.</p>
    <h2>3. Invoer-btw en de artikel 23-vergunning</h2>
    <p>De invoer-btw is 21%, of 9% voor de meeste voedingsmiddelen. Het grote voordeel van import via Nederland is de artikel 23-vergunning (verlegging). Daarmee betaalt u de btw niet aan de grens, maar geeft u die aan en trekt u die af in dezelfde btw-aangifte, zodat er geen geld vastzit. Vraag uw douane-expediteur of fiscaal vertegenwoordiger ernaar.</p>
    <h2>4. Voedsel- en productregels</h2>
    <ul>
      <li><strong>Voedsel:</strong> de NVWA voert de EU-grenscontroles uit. Indiase specerijen, kruiden en sommige noten kunnen strengere controles krijgen op pesticiden, aflatoxinen en ethyleenoxide, dus laat vooraf testen.</li>
      <li><strong>Biologisch:</strong> biologische voeding vereist een elektronisch controlecertificaat (COI) via TRACES.</li>
      <li><strong>Non-food:</strong> REACH-limieten, CE-markering voor gereguleerde producten en etikettering van textielvezels.</li>
      <li><strong>Etiketten:</strong> in het Nederlands voor producten die aan consumenten worden verkocht.</li>
    </ul>
    <h2>5. Transport</h2>
    <p>De meeste zeevracht gaat van Nhava Sheva of Mundra naar Rotterdam, meestal in vier tot zes weken, afhankelijk van de route. Vanuit Rotterdam kunnen goederen onder douanevervoer naar magazijnen in heel Europa, of in een douane-entrepot blijven tot u ze verkoopt. Luchtvracht gaat naar Schiphol.</p>
    <h2>6. Controleer de leverancier</h2>
    <p>Controleer GST en IEC, vraag een live videogesprek in de fabriek, keur monsters goed en betaal het restbedrag pas na inspectie voor verzending.</p>
    {cta("nl", "Hallo, ik wil producten uit India naar Nederland importeren")}
    %FAQ%
  </div></section>"""
OUT.append(page("/nl/importeren-uit-india-naar-nederland/", "nl-nederland", "nl", "Importeren uit India naar Nederland | Teak & Tide", "Gids voor import uit India naar Nederland: EORI, EU-invoerrechten, EU-India-akkoord, btw 21% of 9%, artikel 23-verlegging, NVWA en Rotterdam.", "/blog/import-from-india-to-netherlands/", body, qs, "Importeren uit India naar Nederland", "Importeren uit India naar Nederland: Rotterdam, invoerrechten en btw-verlegging"))

prev = json.load(open("/home/claude/tk/lang_pairs.json"))
json.dump(prev + OUT, open("/home/claude/tk/lang_pairs.json", "w"))
print(OUT)
