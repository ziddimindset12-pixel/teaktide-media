import sys, re, json, urllib.parse; sys.path.insert(0, "/home/claude/tk")
from lang_common import *
def cta_eu(lang, msg):
    T = {"pt": ("Quer que façamos isso por si?", "Envie-nos o produto, a quantidade e o destino. Encontramos e verificamos fornecedores na Índia e enviamos uma comparação de propostas.", "Pedir orçamento")}[lang]
    return f'<div class="cta-inline"><strong>{T[0]}</strong><p>{T[1]}</p><div class="actions" style="margin-top:0"><a class="btn btn-green" href="/contact/">{T[2]}</a><a class="btn btn-ghost" href="{WA}{urllib.parse.quote(msg)}" target="_blank" rel="noopener">WhatsApp +91 70423 67845</a></div></div>'
OUT = []; SOLO = []

def solo(res, lang_tag):
    """Page with no English twin: keep only a self hreflang."""
    en, lang, path = res
    f = ROOT / path.strip("/") / "index.html"; t = f.read_text()
    t = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">', '', t)
    t = t.replace(f'<link rel="canonical" href="{BASE}{path}">', f'<link rel="canonical" href="{BASE}{path}"><link rel="alternate" hreflang="{lang_tag}" href="{BASE}{path}">', 1)
    f.write_text(t); SOLO.append(path)

# ---------------- Kuwait (Arabic) ----------------
qs = [("كم الرسوم الجمركية على البضائع الهندية في الكويت؟", "معظم السلع تدفع 5% على القيمة CIF ضمن التعرفة الجمركية الخليجية الموحدة، وبعض الأغذية الأساسية والأدوية معفاة، وقد ترتفع الرسوم إلى 15–22% إذا كان منتج مماثل يُصنع في الكويت."),
      ("هل توجد ضريبة قيمة مضافة على الواردات في الكويت؟", "لا. لم تطبّق الكويت ضريبة القيمة المضافة حتى الآن، لذلك تكون الرسوم الجمركية هي التكلفة الرئيسية عند الاستيراد."),
      ("من يحق له الاستيراد التجاري إلى الكويت؟", "شركة لديها ترخيص استيراد من وزارة التجارة والصناعة ومسجّلة في غرفة تجارة وصناعة الكويت، ويجب أن يظهر اسم حامل الترخيص على بوليصة الشحن.")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/ar/">وكيل توريد في الهند</a> / الاستيراد إلى الكويت</div><span class="eyebrow">دليل المستورد · الكويت</span><h1>الاستيراد من الهند إلى الكويت: الترخيص والرسوم والمستندات</h1><p>ما تحتاجه الشركات الكويتية قبل شراء البضائع من الهند: الترخيص، الرسوم الجمركية، تصديق المستندات وقواعد الغذاء.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">بقلم Ashu Kumar Dhakre</p>
    <p>تستورد الكويت من الهند الأرز والتوابل والشاي والخضار والفواكه واللحوم، إلى جانب الملابس والمنسوجات المنزلية والأثاث ومواد البناء والحرف اليدوية. القواعد واضحة، لكن الترخيص والمستندات يجب أن تكون صحيحة قبل الشحن.</p>
    <h2>1. ترخيص الاستيراد</h2>
    <p>يحصل المستورد على ترخيص الاستيراد من وزارة التجارة والصناعة، ويجب أن تكون الشركة مسجّلة في غرفة تجارة وصناعة الكويت. ويجب أن يظهر اسم حامل الترخيص على بوليصة الشحن. لذلك يعمل كثير من المشترين عبر وكيل أو موزّع محلي يملك هذا الترخيص، ويقدّم وكيل تخليص مرخّص البيانات الجمركية.</p>
    <h2>2. الرسوم الجمركية</h2>
    <p>الكويت عضو في الاتحاد الجمركي الخليجي وتطبّق رسماً بنسبة 5% على القيمة CIF لمعظم السلع. بعض الأغذية الأساسية والأدوية معفاة. وإذا كان منتج مماثل يُصنع في الكويت فقد ترتفع الرسوم إلى 15–22% لحماية الصناعة المحلية. تحقّق من رمز منتجك قبل أن تعطي سعراً لعميلك.</p>
    <h2>3. لا ضريبة قيمة مضافة</h2>
    <p>لم تطبّق الكويت ضريبة القيمة المضافة حتى الآن، لذلك تكون الرسوم الجمركية هي التكلفة الضريبية الرئيسية. لكن هناك ضرائب انتقائية على بعض السلع مثل التبغ والمشروبات المحلّاة، ويُمنع استيراد لحم الخنزير والكحول.</p>
    <h2>4. المستندات والتصديق</h2>
    <ul>
      <li>فاتورة تجارية وقائمة تعبئة</li>
      <li>شهادة منشأ، تُصدَّق عادةً عبر غرفة التجارة وسفارة الكويت أو قنصليتها في الهند</li>
      <li>بوليصة شحن باسم حامل ترخيص الاستيراد</li>
      <li>شهادة صحية أو شهادة صحة نباتية للأغذية والمنتجات الزراعية، وشهادة حلال للحوم</li>
    </ul>
    <p>بلد المنشأ يجب أن يكون واضحاً على المنتج أو العبوة. الختم الناقص على المستندات هو أكثر أسباب التأخير في ميناء الشويخ.</p>
    <h2>5. قواعد الغذاء والملصقات</h2>
    <p>يجب أن تحمل الأغذية ملصقات بالعربية (ويمكن إضافة الإنجليزية) مع تاريخ الإنتاج والانتهاء، وأن تبقى لها مدة صلاحية كافية عند الوصول. اطلب من المورّد تقرير مختبر للمبيدات والأفلاتوكسين قبل الشحن، خاصة للتوابل والأرز.</p>
    <h2>6. الشحن من الهند إلى الكويت</h2>
    <p>تنطلق معظم الحاويات من موندرا أو نافا شيفا إلى ميناء الشويخ أو ميناء الشعيبة، وأحياناً عبر جبل علي في دبي. والشحن الجوي من دلهي أو مومباي أو كوتشي إلى مطار الكويت الدولي مناسب للعينات والطلبات العاجلة.</p>
    <h2>7. تحقّق من المورّد</h2>
    <p>تأكّد من تسجيل المورّد في GST ورمز IEC، واطلب مكالمة فيديو من المصنع، ووافق على عيّنة، وافحص البضاعة قبل دفع الرصيد. اقرأ أيضاً: <a href="/ar/import-from-india-to-saudi-arabia/">السعودية</a> · <a href="/ar/import-from-india-to-uae/">الإمارات</a> · <a href="/ar/import-from-india-to-qatar/">قطر</a> · <a href="/ar/import-from-india-to-oman/">عُمان</a></p>
    {cta_ar(MA)}
    %FAQ%
  </div></section>"""
solo(page("/ar/import-from-india-to-kuwait/", "ar-kuwait", "ar", "الاستيراد من الهند إلى الكويت | Teak & Tide", "دليل الاستيراد من الهند إلى الكويت: ترخيص الاستيراد، رسوم 5% على القيمة CIF، لا ضريبة قيمة مضافة، تصديق المستندات، قواعد الغذاء والشحن.", "/sourcing-agent-in-india/", body, qs, "الاستيراد من الهند إلى الكويت", "الاستيراد من الهند إلى الكويت: الترخيص والرسوم والمستندات"), "ar")

# ---------------- Oman (Arabic) ----------------
qs = [("هل البضائع الهندية معفاة من الرسوم في عُمان؟", "منذ دخول اتفاقية الشراكة الاقتصادية الشاملة بين الهند وعُمان حيز التنفيذ في 1 يونيو 2026، تدخل معظم السلع الهندية التي تستوفي قواعد المنشأ عُمان بدون رسوم أو برسوم مخفّضة، بشرط تقديم شهادة منشأ صحيحة."),
      ("كم ضريبة القيمة المضافة على الواردات في عُمان؟", "تطبّق عُمان ضريبة قيمة مضافة بنسبة 5% منذ 2021، وتُحسب على قيمة البضاعة مع الرسوم، ويمكن للشركات المسجّلة استردادها."),
      ("ما الموانئ الرئيسية في عُمان للبضائع الهندية؟", "صحار وصلالة وميناء السلطان قابوس في مسقط، والرحلة البحرية من غرب الهند قصيرة عادةً.")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/ar/">وكيل توريد في الهند</a> / الاستيراد إلى عُمان</div><span class="eyebrow">دليل المستورد · عُمان</span><h1>الاستيراد من الهند إلى عُمان: الاتفاقية الجديدة والرسوم والضريبة</h1><p>كيف تستفيد الشركات العُمانية من اتفاقية الشراكة مع الهند، وما المستندات والقواعد المطلوبة.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">بقلم Ashu Kumar Dhakre</p>
    <p>الهند من أكبر الشركاء التجاريين لعُمان. يشتري المستوردون العُمانيون من الهند الأرز والتوابل والشاي والخضار والفواكه والسكر، والملابس والمنسوجات، ومواد البناء والأثاث والحرف اليدوية. ومنذ يونيو 2026 أصبح الاستيراد من الهند أرخص لمعظم السلع.</p>
    <h2>1. اتفاقية الشراكة الاقتصادية الشاملة (CEPA)</h2>
    <p>دخلت الاتفاقية بين الهند وعُمان حيز التنفيذ في 1 يونيو 2026. وتمنح الصادرات الهندية دخولاً بدون رسوم لنحو 98% من بنود التعرفة العُمانية، تمثّل أكثر من 99% من قيمة الصادرات الهندية. بعض البنود تُلغى رسومها تدريجياً على سنوات، وبعضها يُخفَّض فقط.</p>
    <p>للاستفادة من الإعفاء يجب أن تستوفي البضاعة قواعد المنشأ في الاتفاقية، وأن يقدّم المورّد الهندي شهادة منشأ خاصة بالاتفاقية لكل شحنة. بدونها تُطبَّق الرسوم العادية.</p>
    <h2>2. الرسوم العادية</h2>
    <p>عُمان عضو في الاتحاد الجمركي الخليجي، والرسم العادي 5% على القيمة CIF لمعظم السلع، مع إعفاء كثير من الأغذية الأساسية. تحقّق من رمز منتجك ومن جدول الاتفاقية قبل التسعير.</p>
    <h2>3. ضريبة القيمة المضافة</h2>
    <p>تطبّق عُمان ضريبة قيمة مضافة بنسبة 5% منذ أبريل 2021. تُحسب على قيمة البضاعة مع الرسوم الجمركية، ويمكن للشركات المسجّلة استردادها في إقرارها الضريبي. وبعض الأغذية الأساسية بنسبة صفر.</p>
    <h2>4. المستندات</h2>
    <ul>
      <li>فاتورة تجارية وقائمة تعبئة</li>
      <li>شهادة منشأ الاتفاقية (CEPA) للحصول على الإعفاء</li>
      <li>بوليصة شحن أو بوليصة شحن جوي</li>
      <li>شهادة صحة نباتية للمنتجات الزراعية، وشهادة صحية وشهادة حلال للحوم والأغذية</li>
    </ul>
    <p>يحتاج الاستيراد التجاري إلى سجل تجاري عُماني وتسجيل لدى الجمارك، ويقدّم وكيل التخليص البيانات إلكترونياً.</p>
    <h2>5. الغذاء والملصقات</h2>
    <p>يجب أن تكون ملصقات الأغذية بالعربية (ويمكن إضافة الإنجليزية) مع تاريخ الإنتاج والانتهاء. اطلب تقرير مختبر للمبيدات والأفلاتوكسين قبل الشحن، وتأكّد من شهادة الحلال للحوم.</p>
    <h2>6. الشحن من الهند إلى عُمان</h2>
    <p>الرحلة البحرية من موندرا أو نافا شيفا إلى صحار أو مسقط قصيرة، وكثيراً ما تكون من أسرع المسارات في الخليج. وتخدم صلالة الجنوب وخطوط الشحن الكبرى. والشحن الجوي إلى مطار مسقط مناسب للمنتجات الطازجة والعينات.</p>
    <h2>7. تحقّق من المورّد</h2>
    <p>تأكّد من GST ورمز IEC، واطلب مكالمة فيديو من المصنع، ووافق على عيّنة، وافحص البضاعة قبل دفع الرصيد. اقرأ أيضاً: <a href="/ar/import-from-india-to-uae/">الإمارات</a> · <a href="/ar/import-from-india-to-saudi-arabia/">السعودية</a> · <a href="/ar/import-from-india-to-qatar/">قطر</a> · <a href="/ar/import-from-india-to-kuwait/">الكويت</a></p>
    {cta_ar(MA)}
    %FAQ%
  </div></section>"""
solo(page("/ar/import-from-india-to-oman/", "ar-oman", "ar", "الاستيراد من الهند إلى عُمان | Teak & Tide", "دليل الاستيراد من الهند إلى عُمان: اتفاقية CEPA منذ يونيو 2026 وإعفاء معظم السلع، ضريبة القيمة المضافة 5%، المستندات والشحن.", "/sourcing-agent-in-india/", body, qs, "الاستيراد من الهند إلى عُمان", "الاستيراد من الهند إلى عُمان: الاتفاقية والرسوم والضريبة"), "ar")

# ---------------- Brazil (Portuguese) ----------------
qs = [("Existe acordo comercial entre o Brasil e a Índia?", "Sim, mas limitado. O acordo de preferências tarifárias Mercosul-Índia dá desconto no imposto de importação para uma lista restrita de produtos. Para o resto, aplica-se a Tarifa Externa Comum do Mercosul."),
      ("Quais impostos pago ao importar da Índia para o Brasil?", "Em geral Imposto de Importação (II), IPI, PIS e COFINS e o ICMS do estado, além de taxas como Siscomex e AFRMM no frete marítimo. Os impostos incidem em cascata, por isso calcule o custo total antes de fechar o pedido."),
      ("Preciso de habilitação no RADAR?", "Sim. Para importar como empresa, o CNPJ precisa estar habilitado no RADAR da Receita Federal, que dá acesso ao Siscomex e ao Portal Único.")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/pt/">Agente de compras na Índia</a> / Importar para o Brasil</div><span class="eyebrow">Guia do importador · Brasil</span><h1>Como importar da Índia para o Brasil: RADAR, impostos e regras</h1><p>Habilitação, impostos em cascata, órgãos anuentes e frete para empresas brasileiras que compram da Índia.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">Por Ashu Kumar Dhakre</p>
    <p>O Brasil compra da Índia fios e tecidos de algodão, roupas, químicos, especiarias, couro e artigos de decoração e artesanato. A Índia é forte em preço e variedade, mas o sistema tributário brasileiro é complexo, então o custo final precisa ser calculado com cuidado.</p>
    <h2>1. Habilitação no RADAR</h2>
    <p>Para importar como empresa, o CNPJ precisa estar habilitado no RADAR da Receita Federal. É ele que dá acesso ao Siscomex. Em 2026 a maioria das importações já é registrada na Duimp, no Portal Único de Comércio Exterior. A modalidade do RADAR (expressa, limitada ou ilimitada) depende da capacidade financeira da empresa e define quanto ela pode importar.</p>
    <h2>2. O acordo Mercosul-Índia</h2>
    <p>O acordo de preferências tarifárias entre o Mercosul e a Índia está em vigor desde 2009, mas cobre uma lista limitada de produtos, com desconto sobre o imposto de importação. Para usá-lo, o exportador indiano precisa emitir o certificado de origem do acordo. A maior parte dos produtos paga a Tarifa Externa Comum (TEC) do Mercosul.</p>
    <h2>3. Os impostos na importação</h2>
    <ul>
      <li><strong>Imposto de Importação (II):</strong> pela classificação NCM, sobre o valor aduaneiro (CIF)</li>
      <li><strong>IPI:</strong> para produtos industrializados, sobre o valor aduaneiro mais o II</li>
      <li><strong>PIS e COFINS-Importação:</strong> em geral 2,1% e 9,65% sobre o valor aduaneiro</li>
      <li><strong>ICMS:</strong> imposto estadual, normalmente entre 17% e 19%, calculado "por dentro"</li>
      <li><strong>Taxas:</strong> taxa Siscomex, AFRMM sobre o frete marítimo, armazenagem e despachante</li>
    </ul>
    <p>A reforma tributária começou em 2026 com alíquotas de teste da CBS e do IBS, que vão substituir aos poucos PIS, COFINS e ICMS até 2033. Confirme as regras do ano da sua importação com o seu despachante.</p>
    <h2>4. Órgãos anuentes</h2>
    <ul>
      <li><strong>MAPA:</strong> especiarias, grãos e produtos de origem vegetal ou animal, com certificado fitossanitário da Índia</li>
      <li><strong>ANVISA:</strong> alimentos, cosméticos e produtos de saúde</li>
      <li><strong>INMETRO:</strong> alguns produtos de consumo, como brinquedos e eletrônicos</li>
      <li><strong>Embalagens de madeira:</strong> tratadas e carimbadas conforme a norma ISPM 15</li>
    </ul>
    <p>Rótulos em português são obrigatórios para produtos vendidos ao consumidor.</p>
    <h2>5. Frete da Índia para o Brasil</h2>
    <p>Os contêineres saem de Nhava Sheva, Mundra ou Chennai e chegam sobretudo a Santos, Paranaguá e Itajaí, normalmente com transbordo. Conte com várias semanas de trânsito. O frete aéreo para Guarulhos ou Viracopos serve para amostras e pedidos urgentes. Compare cenários na nossa <a href="/free-tools/">calculadora de custo total</a> (em inglês).</p>
    <h2>6. Verifique o fornecedor</h2>
    <p>Confirme o registro GST e o código IEC do fornecedor, faça uma videochamada ao vivo na fábrica, aprove uma amostra de pré-produção e pague o saldo só depois da inspeção antes do embarque.</p>
    {cta_eu("pt", "Olá, quero importar produtos da Índia para o Brasil")}
    %FAQ%
  </div></section>"""
solo(page("/pt/importar-da-india-para-o-brasil/", "pt-brasil", "pt", "Como importar da Índia para o Brasil | Teak & Tide", "Guia para importar da Índia para o Brasil: RADAR e Siscomex, acordo Mercosul-Índia, II, IPI, PIS/COFINS e ICMS, MAPA e ANVISA, portos e fornecedores.", "/sourcing-agent-in-india/", body, qs, "Importar da Índia para o Brasil", "Como importar da Índia para o Brasil: RADAR, impostos e regras"), "pt-BR")

# ---------------- Portugal (Portuguese) ----------------
qs = [("Que IVA se paga ao importar da Índia para Portugal?", "A taxa normal de IVA no continente é 23%, com taxas reduzidas de 13% e 6% para muitos alimentos. Os Açores e a Madeira têm taxas próprias. As empresas registadas recuperam o IVA na declaração periódica."),
      ("Existe acordo de comércio livre entre a UE e a Índia?", "As negociações terminaram em janeiro de 2026 e a assinatura está prevista para dezembro de 2026. O acordo ainda tem de entrar em vigor, por isso use a taxa da pauta TARIC aplicável na data da importação."),
      ("Preciso de número EORI para importar?", "Sim. Todas as empresas que importam para a UE precisam de um número EORI, pedido à Autoridade Tributária e Aduaneira.")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/pt/">Agente de compras na Índia</a> / Importar para Portugal</div><span class="eyebrow">Guia do importador · Portugal</span><h1>Como importar da Índia para Portugal: EORI, direitos e IVA</h1><p>Registos, impostos, regras de produto e portos para empresas portuguesas que compram na Índia.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">Por Ashu Kumar Dhakre</p>
    <p>As empresas portuguesas compram na Índia têxteis e fio de algodão, roupa, artigos de couro, especiarias, arroz, caju e artigos de decoração. As regras aduaneiras são as da UE; as taxas de IVA e alguns procedimentos são portugueses.</p>
    <h2>1. Número EORI</h2>
    <p>Qualquer empresa que importe para a UE precisa de um número EORI, pedido à Autoridade Tributária e Aduaneira (AT). O seu despachante oficial vai pedi-lo antes de tudo.</p>
    <h2>2. Direitos aduaneiros</h2>
    <p>Consulte o código do produto na pauta TARIC; a taxa é igual em toda a UE. Especiarias e muitas matérias-primas pagam pouco ou nada, a roupa paga muitas vezes 12% e o calçado de couro tem taxas próprias. Vários setores indianos já não beneficiam do SPG, por isso confirme sempre.</p>
    <p>A UE e a Índia concluíram as negociações de um acordo de comércio livre em janeiro de 2026 e a assinatura está prevista para dezembro de 2026. Até o acordo entrar em vigor, aplica-se a taxa TARIC normal. Depois, muitos produtos indianos como têxteis, couro e calçado deverão entrar sem direitos.</p>
    <h2>3. IVA na importação</h2>
    <p>No continente, a taxa normal de IVA é 23%, com taxas reduzidas de 13% e 6% para muitos alimentos. Os Açores e a Madeira têm taxas mais baixas. O IVA incide sobre o valor aduaneiro mais os direitos e o transporte até à fronteira da UE, e as empresas registadas recuperam-no. Em certos casos, as empresas com direito à dedução total podem optar pela autoliquidação, declarando o IVA na própria declaração periódica em vez de o pagar na alfândega.</p>
    <h2>4. Regras de produto</h2>
    <ul>
      <li><strong>Rotulagem em português</strong> para alimentos e bens de consumo</li>
      <li><strong>Alimentos e especiarias:</strong> limites da UE para resíduos de pesticidas, óxido de etileno e aflatoxinas; algumas especiarias indianas têm controlos reforçados na fronteira</li>
      <li><strong>Couro e têxteis:</strong> limites REACH para crómio VI e corantes azoicos</li>
      <li><strong>Brinquedos, eletrónica, cosméticos:</strong> marcação CE ou notificação de cosméticos</li>
    </ul>
    <h2>5. Transporte da Índia para Portugal</h2>
    <p>Os contentores saem de Nhava Sheva, Mundra ou Chennai e chegam sobretudo a Sines, Lisboa ou Leixões, muitas vezes com transbordo. O frete aéreo para Lisboa ou Porto serve para amostras e encomendas urgentes. Compare termos no nosso <a href="/incoterms-cost-comparison/">comparador de Incoterms</a> (em inglês).</p>
    <h2>6. Verifique o fornecedor</h2>
    <p>Confirme o GST e o código IEC, faça uma videochamada na fábrica, aprove amostras e pague o saldo só depois da inspeção antes do embarque. Leia também: <a href="/pt/importar-da-india-para-o-brasil/">importar da Índia para o Brasil</a> · <a href="/es/importar-de-india-a-espana/">importar de la India a España</a></p>
    {cta_eu("pt", "Olá, quero importar produtos da Índia para Portugal")}
    %FAQ%
  </div></section>"""
solo(page("/pt/importar-da-india-para-portugal/", "pt-portugal", "pt", "Como importar da Índia para Portugal | Teak & Tide", "Guia para importar da Índia para Portugal: EORI, direitos TARIC, acordo UE-Índia, IVA de 23%, 13% ou 6%, rotulagem, portos e verificação de fornecedores.", "/sourcing-agent-in-india/", body, qs, "Importar da Índia para Portugal", "Como importar da Índia para Portugal: EORI, direitos e IVA"), "pt-PT")
print(SOLO)
json.dump(SOLO, open("/home/claude/tk/solo_pages.json", "w"))
