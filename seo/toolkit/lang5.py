import sys, json, urllib.parse; sys.path.insert(0, "/home/claude/tk")
from lang_common import *
from lang_solo import solo, add_solo
C = {"ko": ("인도 소싱을 맡겨 주세요", "제품, 수량, 목적지를 알려 주세요. 인도에서 공급업체를 찾아 확인하고 견적 비교를 보내 드립니다.", "견적 요청"),
     "pl": ("Chcesz, żebyśmy zajęli się tym za Ciebie?", "Wyślij nam produkt, ilość i miejsce dostawy. Znajdziemy i sprawdzimy dostawców w Indiach i prześlemy porównanie ofert.", "Poproś o wycenę")}
def cta(lang, msg):
    T = C[lang]
    return f'<div class="cta-inline"><strong>{T[0]}</strong><p>{T[1]}</p><div class="actions" style="margin-top:0"><a class="btn btn-green" href="/contact/">{T[2]}</a><a class="btn btn-ghost" href="{WA}{urllib.parse.quote(msg)}" target="_blank" rel="noopener">WhatsApp +91 70423 67845</a></div></div>'
KO_CSS = '<style>[lang=ko]{word-break:keep-all;overflow-wrap:anywhere}</style>'
def landing(lang, L):
    lis = "".join(f"<li><strong>{a}</strong> {b}</li>" for a, b in L["diff"]); ol = "".join(f"<li>{x}</li>" for x in L["steps"])
    return f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">{L['home']}</a> / {L['crumb']}</div><span class="eyebrow">{L['eye']}</span><h1>{L['h1']}</h1><p>{L['lede']}</p></div></section>
  <section class="block"><div class="wrap article">
    <p>{L['intro']}</p>
    <h2>{L['h_diff']}</h2><ul>{lis}</ul>
    <h2>{L['h_what']}</h2><p>{L['what']}</p>
    <h2>{L['h_how']}</h2><ol>{ol}</ol>
    {L['extra']}
    {cta(lang, L['wa'])}
    %FAQ%
  </div></section>"""
PAIRS = []; SOLO = []

# ================= Korean =================
KO = dict(home="홈", crumb="인도 소싱 에이전트", eye="한국 수입기업과 브랜드를 위한 안내", h1="구매자 편에서 일하는 인도 소싱 에이전트",
 lede="델리 수도권에 기반을 둔 독립 소싱 에이전트로, 한국 수입기업과 브랜드가 인도에서 안전하게 구매할 수 있도록 돕습니다.",
 intro="소싱 에이전트는 인도에 있는 귀사의 현지 팀입니다. 디렉터리를 뒤지고, 여러 업체에 연락하고, 인도로 출장을 가는 대신 필요한 제품을 알려 주시면 저희가 적합한 제조사를 찾고, 견적을 비교하고, 가격을 협상하고, 샘플을 확인하고, 생산을 관리하고, 선적 전 검품까지 진행합니다.",
 h_diff="저희의 차별점", diff=[("특정 공급업체와 제휴하지 않습니다.", "의뢰마다 새로 공급업체를 찾으며 늘 같은 공장을 추천하지 않습니다."), ("보수는 구매자에게서만 받습니다.", "공급업체로부터 수수료를 받지 않습니다. 목표는 적정한 가격과 품질뿐입니다."), ("공급업체 정보를 공개합니다.", "회사명과 연락처를 알려 드리며, 대금은 공급업체에 직접 지불하실 수 있습니다."), ("현지 언어와 산지를 압니다.", "힌디어로 협상하며 인도 각지의 산지와 산업 클러스터를 잘 알고 있습니다.")],
 h_what="취급 분야", what="향신료, 견과류와 건과일, 아유르베다 허브, 쌀·콩·곡물, 귀사 브랜드의 가죽 제품, 황동·목재·대리석·도자기 소품, 섬유, 홈 리넨.",
 h_how="진행 방식", steps=["제품, 수량, 사양, 목적지, 목표 가격을 알려 주세요.", "공급업체를 찾아 확인하고, 보통 7~10일 안에 견적 비교를 보내 드립니다.", "샘플을 확인한 뒤 승인용으로 보내 드립니다.", "사진으로 생산 진행 상황을 보고하고 선적 전에 검품합니다.", "EXW, FOB, CIF, DDP 조건에 맞춰 수출 서류와 운송을 준비합니다."],
 extra='<p>함께 읽기: <a href="/ko/indo-suip-gaideu/">인도에서 한국으로 수입하는 방법</a></p>', wa="안녕하세요, 인도에서 제품을 구매하고 싶습니다")
qs = [("특정 공급업체와 제휴하고 있나요?", "아닙니다. 저희는 독립 에이전트로, 의뢰마다 새로 공급업체를 찾고 구매자를 위해서만 일합니다."), ("견적은 얼마나 걸리나요?", "제품 사양을 모두 받은 뒤 보통 7~10일입니다."), ("대금은 공급업체에 직접 지불하나요?", "네. 공급업체의 회사명과 연락처를 알려 드리며 대금은 직접 지불하십니다. 저희 보수는 별도입니다.")]
PAIRS.append(page("/ko/", "ko-home", "ko", "인도 소싱 에이전트 | Teak & Tide", "인도의 독립 소싱 에이전트. 공급업체 발굴과 확인, 가격 협상, 샘플 확인, 선적 전 검품까지 한국 수입기업을 구매자 편에서 지원합니다.", "/sourcing-agent-in-india/", landing("ko", KO), qs, "인도 소싱 에이전트"))

qs = [("인도산 제품은 한국에서 관세가 면제되나요?", "한-인도 포괄적경제동반자협정(CEPA)에 따라 많은 인도산 제품이 무관세 또는 낮은 세율로 수입됩니다. 협정 세율을 적용받으려면 선적마다 원산지증명서가 필요합니다."),
      ("수입 부가가치세는 얼마인가요?", "10%입니다. 과세가격에 관세를 더한 금액에 부과되며, 과세사업자는 매입세액으로 공제받을 수 있습니다."),
      ("식품을 수입할 때 무엇이 필요한가요?", "수입식품안전관리 특별법에 따라 식품의약품안전처에 수입신고를 해야 하며, 향신료와 곡물은 식물검역도 받습니다.")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/ko/">인도 소싱 에이전트</a> / 인도에서 한국으로 수입</div><span class="eyebrow">수입 가이드 · 대한민국</span><h1>인도에서 한국으로 수입하는 방법: CEPA 관세, 부가세, 식품 신고</h1><p>한-인도 CEPA로 관세를 낮추는 방법과 부가가치세, 검역, 인증, 운송의 핵심을 정리했습니다.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">글: Ashu Kumar Dhakre</p>
    <p>한국 기업은 인도에서 나프타 같은 석유화학 원료, 철강, 면사와 원단, 의류, 가죽 제품, 향신료, 수산물, 화학제품 등을 수입합니다. 두 나라 사이에는 2010년부터 경제동반자협정이 있어, 서류만 제대로 갖추면 많은 제품의 관세를 줄일 수 있습니다.</p>
    <h2>1. 한-인도 CEPA 활용하기</h2>
    <p>한-인도 포괄적경제동반자협정(CEPA)은 2009년 8월 서명되어 2010년 1월 1일 발효되었습니다. 협정에 따라 많은 인도산 제품이 무관세 또는 낮은 세율로 수입됩니다. 협정 세율을 적용받으려면 인도 공급업체가 선적마다 CEPA 원산지증명서를 발급받아야 합니다. 증명서가 없으면 일반 세율이 적용됩니다.</p>
    <p>두 나라는 2026년 4월 정상회담에서 CEPA 개선 협상을 재개하고 2027년 상반기 타결을 목표로 하기로 했습니다. 개정 협정이 발효되기 전까지는 현재 협정 세율이 적용됩니다.</p>
    <h2>2. 관세와 부가가치세</h2>
    <p>관세는 HSK 품목번호에 따라 다르며, 과세가격(CIF)을 기준으로 계산합니다. 농산물 일부에는 높은 관세나 할당관세가 남아 있습니다. 수입 부가가치세는 10%로, 과세가격에 관세를 더한 금액에 부과되며 과세사업자는 매입세액으로 공제받을 수 있습니다. 통관은 관세청 UNI-PASS를 통해 관세사가 신고하는 경우가 일반적입니다.</p>
    <h2>3. 식품: 수입신고와 검역</h2>
    <ul>
      <li><strong>수입식품 신고:</strong> 수입식품안전관리 특별법에 따라 식품의약품안전처에 신고하며, 처음 수입하는 제품은 정밀검사 대상이 될 수 있습니다. 해외제조업소 등록도 확인하세요.</li>
      <li><strong>식물검역:</strong> 향신료, 곡물, 콩류는 농림축산검역본부의 검역을 받으며 인도의 식물위생증명서가 필요합니다.</li>
      <li><strong>표시:</strong> 한국에서 판매하는 식품은 한글 표시사항이 필요합니다.</li>
      <li>잔류농약과 아플라톡신 선적 전 검사 성적서를 받아 두면 통관이 수월합니다.</li>
    </ul>
    <h2>4. 공산품과 인증</h2>
    <p>전기용품, 생활용품, 어린이 제품은 KC 인증 대상인지 먼저 확인하세요. 의류와 섬유 제품은 섬유 조성과 취급 표시가 필요하며, 가죽 제품은 유해물질 기준을 지켜야 합니다. 라벨 디자인을 인도 공장에 전달하면 대부분 지정대로 인쇄해 줍니다.</p>
    <h2>5. 인도에서 한국으로 운송</h2>
    <p>컨테이너는 나바셰바, 문드라, 첸나이에서 출발해 주로 부산항에 도착하며, 싱가포르나 콜롬보에서 환적하는 경우가 많습니다. 샘플과 급한 소량 화물은 인천공항으로 항공 운송하는 것이 편리합니다.</p>
    <h2>6. 결제 조건</h2>
    <p>보통 30% 선금, 잔금은 검품 후 또는 서류와 상환으로 지불합니다. 첫 거래에서는 신용장(L/C)을 쓰는 경우도 많습니다.</p>
    <h2>7. 공급업체 확인</h2>
    <p>GST 등록과 수출입업자 코드(IEC)를 확인하고, 공장과 실시간 영상 통화를 하고, 양산 전 샘플을 승인하고, 선적 전 검품 후에 잔금을 지불하세요.</p>
    {cta("ko", "안녕하세요, 인도에서 한국으로 제품을 수입하고 싶습니다")}
    %FAQ%
  </div></section>"""
solo(page("/ko/indo-suip-gaideu/", "ko-korea", "ko", "인도에서 한국으로 수입하는 방법 | Teak & Tide", "인도에서 한국으로 수입하는 방법: 한-인도 CEPA 관세 혜택과 원산지증명서, 부가세 10%, 식약처 수입신고, KC 인증, 부산항 운송.", "/sourcing-agent-in-india/", body, qs, "인도에서 한국으로 수입", "인도에서 한국으로 수입하는 방법"), "ko", SOLO)

# ================= Polish =================
PL = dict(home="Strona główna", crumb="Agent zakupowy w Indiach", eye="Dla polskich importerów i marek", h1="Agent zakupowy w Indiach, który pracuje dla kupującego",
 lede="Niezależny agent z regionu Delhi. Pomagamy polskim importerom i markom bezpiecznie kupować w Indiach.",
 intro="Agent zakupowy to Twój zespół na miejscu w Indiach. Zamiast przeszukiwać katalogi, pisać do dziesiątek firm i jeździć do Indii, wystarczy powiedzieć nam, czego potrzebujesz. My znajdujemy właściwych producentów, porównujemy oferty, negocjujemy ceny, sprawdzamy próbki, pilnujemy produkcji i kontrolujemy towar przed wysyłką.",
 h_diff="Czym się wyróżniamy", diff=[("Nie jesteśmy związani z żadnym dostawcą.", "Dla każdego zlecenia szukamy dostawców od nowa i nie polecamy zawsze tej samej fabryki."), ("Płaci nam tylko kupujący.", "Nie bierzemy prowizji od dostawców. Liczy się tylko dobra cena i jakość."), ("Podajemy nazwy dostawców.", "Dostajesz nazwę i kontakt dostawcy i płacisz mu bezpośrednio."), ("Znamy język i regiony produkcji.", "Negocjujemy po hindi i znamy indyjskie zagłębia produkcyjne.")],
 h_what="Co kupujemy", what="Przyprawy, orzechy i suszone owoce, zioła ajurwedyjskie, ryż, rośliny strączkowe i zboża, wyroby skórzane pod Twoją marką, dekoracje z mosiądzu, drewna, marmuru i ceramiki, tekstylia i tekstylia domowe.",
 h_how="Jak pracujemy", steps=["Podajesz produkt, ilość, specyfikację, miejsce dostawy i cenę docelową.", "Szukamy i sprawdzamy dostawców, a zwykle w 7–10 dni wysyłamy porównanie ofert.", "Sprawdzamy próbki i wysyłamy je do Twojej akceptacji.", "Raportujemy postęp produkcji na zdjęciach i kontrolujemy towar przed wysyłką.", "Przygotowujemy dokumenty eksportowe i transport na warunkach EXW, FOB, CIF lub DDP."],
 extra='<p>Przeczytaj też: <a href="/pl/import-z-indii-do-polski/">Jak importować z Indii do Polski</a></p>', wa="Dzień dobry, chcę kupić produkty w Indiach")
qs = [("Czy współpracujecie z konkretnymi dostawcami?", "Nie. Jesteśmy niezależnym agentem, dla każdego zlecenia szukamy dostawców od nowa i pracujemy tylko dla kupującego."), ("Ile trwa przygotowanie ofert?", "Zwykle 7–10 dni od otrzymania pełnej specyfikacji produktu."), ("Czy płacę bezpośrednio dostawcy?", "Tak. Podajemy nazwę i kontakt dostawcy, a płatność idzie bezpośrednio do niego. Nasze wynagrodzenie jest osobno.")]
PAIRS.append(page("/pl/", "pl-home", "pl", "Agent zakupowy w Indiach | Teak & Tide", "Niezależny agent zakupowy w Indiach: wyszukiwanie i weryfikacja dostawców, negocjacje, próbki i kontrola przed wysyłką dla polskich firm.", "/sourcing-agent-in-india/", landing("pl", PL), qs, "Agent zakupowy w Indiach"))

qs = [("Jaki VAT płaci się przy imporcie z Indii do Polski?", "Stawka podstawowa wynosi 23%, a obniżone 8% i 5%, na przykład dla wielu produktów spożywczych. VAT liczy się od wartości celnej powiększonej o cło."),
      ("Czy istnieje umowa o wolnym handlu UE-Indie?", "Negocjacje zakończono w styczniu 2026, a podpisanie zaplanowano na grudzień 2026. Umowa musi jeszcze wejść w życie, więc stosuj stawkę TARIC obowiązującą w dniu importu."),
      ("Czy potrzebuję numeru EORI?", "Tak. Każda firma importująca do UE potrzebuje numeru EORI, który w Polsce nadaje Krajowa Administracja Skarbowa przez platformę PUESC.")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/pl/">Agent zakupowy w Indiach</a> / Import do Polski</div><span class="eyebrow">Poradnik importera · Polska</span><h1>Jak importować z Indii do Polski: EORI, cło i VAT</h1><p>Rejestracja, opłaty, wymagania dla produktów i transport dla polskich firm kupujących w Indiach.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">Autor: Ashu Kumar Dhakre</p>
    <p>Polskie firmy kupują w Indiach tekstylia i odzież, przędzę bawełnianą, wyroby skórzane, chemikalia, leki, części samochodowe, przyprawy, kawę i herbatę oraz dekoracje do domu. Przepisy celne są wspólne dla całej UE, a stawki VAT i część procedur są polskie.</p>
    <h2>1. Numer EORI</h2>
    <p>Każda firma, która importuje do UE, potrzebuje numeru EORI. W Polsce nadaje go Krajowa Administracja Skarbowa, a wniosek składa się przez platformę PUESC. Bez numeru EORI agencja celna nie zgłosi towaru.</p>
    <h2>2. Cło</h2>
    <p>Stawkę znajdziesz w taryfie TARIC; jest taka sama w całej UE. Przyprawy i wiele surowców mają niskie cło lub zerowe, odzież często 12%, a obuwie skórzane ma własne stawki. Kilka indyjskich branż straciło preferencje GSP, więc zawsze sprawdzaj aktualną stawkę.</p>
    <p>UE i Indie zakończyły negocjacje umowy o wolnym handlu w styczniu 2026, a jej podpisanie zaplanowano na grudzień 2026. Do czasu wejścia w życie obowiązuje zwykła stawka TARIC. Potem wiele indyjskich towarów, takich jak tekstylia, skóra i obuwie, ma wchodzić bez cła.</p>
    <h2>3. VAT z tytułu importu</h2>
    <p>Podstawowa stawka VAT w Polsce wynosi 23%, a obniżone 8% i 5%. VAT liczy się od wartości celnej powiększonej o cło i ewentualną akcyzę. Firmy spełniające warunki mogą rozliczyć VAT importowy w deklaracji VAT (procedura uproszczona), zamiast płacić go przy odprawie.</p>
    <h2>4. Wymagania dla produktów</h2>
    <ul>
      <li><strong>Oznakowanie po polsku</strong> dla żywności i produktów konsumenckich</li>
      <li><strong>Żywność i przyprawy:</strong> unijne limity pozostałości pestycydów, tlenku etylenu i aflatoksyn; kontrola Państwowej Inspekcji Sanitarnej; niektóre indyjskie przyprawy mają wzmocnione kontrole na granicy UE</li>
      <li><strong>Skóra i tekstylia:</strong> limity REACH dla chromu VI i barwników azowych</li>
      <li><strong>Zabawki, elektronika, kosmetyki:</strong> oznakowanie CE lub notyfikacja kosmetyków</li>
    </ul>
    <h2>5. Transport z Indii do Polski</h2>
    <p>Kontenery z Nhava Sheva, Mundry lub Chennai docierają głównie do Gdańska lub Gdyni, często z przeładunkiem w Rotterdamie lub Hamburgu. Fracht lotniczy do Warszawy sprawdza się przy próbkach i pilnych zamówieniach. Porównaj warunki dostawy w naszym <a href="/incoterms-cost-comparison/">kalkulatorze Incoterms</a> (po angielsku).</p>
    <h2>6. Płatność</h2>
    <p>Zwykle 30% zaliczki, a reszta po inspekcji lub za dokumenty.</p>
    <h2>7. Sprawdź dostawcę</h2>
    <p>Zweryfikuj rejestrację GST i kod IEC dostawcy, poproś o rozmowę wideo na żywo z fabryki, zatwierdź próbkę przedprodukcyjną i zapłać resztę dopiero po inspekcji przed wysyłką.</p>
    {cta("pl", "Dzień dobry, chcę importować produkty z Indii do Polski")}
    %FAQ%
  </div></section>"""
solo(page("/pl/import-z-indii-do-polski/", "pl-polska", "pl", "Jak importować z Indii do Polski | Teak & Tide", "Poradnik importu z Indii do Polski: EORI przez PUESC, cło TARIC, umowa UE-Indie, VAT 23%, 8% lub 5%, wymagania dla produktów, Gdańsk i Gdynia.", "/sourcing-agent-in-india/", body, qs, "Import z Indii do Polski", "Jak importować z Indii do Polski"), "pl", SOLO)

prev = json.load(open("/home/claude/tk/lang_pairs.json"))
extra = PAIRS + [("/blog/import-from-india-to-canada/", "fr-CA", "/fr/importer-d-inde-au-canada/")]
json.dump(prev + [list(x) for x in extra if list(x) not in prev], open("/home/claude/tk/lang_pairs.json", "w"))
add_solo(SOLO)
s = json.load(open("/home/claude/tk/solo_pages.json")); s = [x for x in s if x != "/fr/importer-d-inde-au-canada/"]; json.dump(s, open("/home/claude/tk/solo_pages.json", "w"))
print(PAIRS, SOLO)
