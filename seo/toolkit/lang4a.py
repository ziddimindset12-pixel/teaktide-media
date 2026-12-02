import sys; sys.path.insert(0, "/home/claude/tk")
from lang_common import *
from lang_solo import solo, add_solo
OUT = []
ES = '<p>Lea también: <a href="/es/importar-de-india-a-mexico/">México</a> · <a href="/es/importar-de-india-a-chile/">Chile</a> · <a href="/es/importar-de-india-a-colombia/">Colombia</a> · <a href="/es/importar-de-india-a-peru/">Perú</a> · <a href="/es/importar-de-india-a-espana/">España</a></p>'
AR = '<p>اقرأ أيضاً: <a href="/ar/import-from-india-to-uae/">الإمارات</a> · <a href="/ar/import-from-india-to-saudi-arabia/">السعودية</a> · <a href="/ar/import-from-india-to-bahrain/">البحرين</a> · <a href="/ar/import-from-india-to-egypt/">مصر</a> · <a href="/ar/import-from-india-to-jordan/">الأردن</a></p>'
VER_ES = "<h2>7. Verifique al proveedor</h2><p>Confirme el registro GST y el código IEC del proveedor, haga una videollamada en vivo desde la fábrica, apruebe una muestra de preproducción y pague el saldo solo después de la inspección previa al embarque.</p>"
VER_AR = "<h2>7. تحقّق من المورّد</h2><p>تأكّد من تسجيل المورّد في GST ورمز IEC، واطلب مكالمة فيديو مباشرة من المصنع، ووافق على عيّنة قبل الإنتاج، وافحص البضاعة قبل دفع الرصيد.</p>"
def es_page(path, view, tag, title, desc, h1, lead, crumb, sections, qs, msg):
    body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/es/">Agente de compras en la India</a> / {crumb}</div><span class="eyebrow">Guía del importador · {crumb.split(" a ")[-1]}</span><h1>{h1}</h1><p>{lead}</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">Por Ashu Kumar Dhakre</p>
    {sections}
    {VER_ES}
    {ES}
    {cta_es(msg)}
    %FAQ%
  </div></section>"""
    solo(page(path, view, "es", title, desc, "/sourcing-agent-in-india/", body, qs, crumb, h1), tag, OUT)
def ar_page(path, view, title, desc, h1, lead, crumb, eyebrow, sections, qs):
    body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/ar/">وكيل توريد في الهند</a> / {crumb}</div><span class="eyebrow">دليل المستورد · {eyebrow}</span><h1>{h1}</h1><p>{lead}</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">بقلم Ashu Kumar Dhakre</p>
    {sections}
    {VER_AR}
    {AR}
    {cta_ar(MA)}
    %FAQ%
  </div></section>"""
    solo(page(path, view, "ar", title, desc, "/sourcing-agent-in-india/", body, qs, crumb, h1), "ar", OUT)

# ---------- Chile ----------
es_page("/es/importar-de-india-a-chile/", "es-chile", "es-CL",
 "Cómo importar de la India a Chile | Teak & Tide",
 "Guía para importar de la India a Chile: acuerdo de alcance parcial, arancel general de 6%, IVA de 19%, SAG y salud, puertos y verificación de proveedores.",
 "Cómo importar de la India a Chile: acuerdo, aranceles e IVA", "Lo que una empresa chilena necesita saber antes de comprar productos en la India.", "Importar a Chile",
 """<p>Chile compra en la India vehículos y repuestos, fármacos, químicos, textiles y ropa, artículos de cuero, especias y artículos de decoración. El comercio entre los dos países crece rápido y ya existe un acuerdo que reduce aranceles en muchos productos.</p>
    <h2>1. El acuerdo de alcance parcial Chile-India</h2>
    <p>Chile y la India comercian bajo un Acuerdo de Alcance Parcial (preferencial) vigente desde 2007. En 2016 se amplió de 474 a 2.829 líneas arancelarias y la ampliación rige desde 2017. Para usar la preferencia, el exportador indio debe emitir el certificado de origen del acuerdo para cada envío.</p>
    <p>Además, los dos países negocian un Acuerdo de Asociación Económica Integral (CEPA) y se han propuesto concluirlo en 2026. Todavía no está firmado ni vigente, así que hoy se aplican el acuerdo parcial o el arancel general.</p>
    <h2>2. Arancel e IVA</h2>
    <p>El arancel general chileno es de 6% sobre el valor CIF para casi todos los productos que no tienen preferencia. Sobre el valor CIF más el arancel se paga el IVA de 19%, que la empresa registrada puede recuperar como crédito fiscal. Algunos bienes pagan impuestos adicionales, como los de lujo o las bebidas alcohólicas.</p>
    <h2>3. Agente de aduanas y documentos</h2>
    <ul>
      <li>Para importaciones sobre el límite de pequeños envíos se necesita un agente de aduanas que presente la declaración de ingreso (DIN) ante el Servicio Nacional de Aduanas</li>
      <li>Factura comercial, lista de empaque y conocimiento de embarque o guía aérea</li>
      <li>Certificado de origen del acuerdo Chile-India para pagar menos arancel</li>
      <li>Certificado fitosanitario para especias, granos y productos vegetales</li>
    </ul>
    <h2>4. Reglas de producto</h2>
    <p>El SAG controla los productos agrícolas y los embalajes de madera (norma NIMF 15). Los alimentos, cosméticos y productos de salud pasan por la autoridad sanitaria (SEREMI de Salud o ISP según el producto). Las etiquetas deben estar en español. Pida al proveedor indio análisis de pesticidas y aflatoxinas para especias y frutos secos.</p>
    <h2>5. Flete de la India a Chile</h2>
    <p>Los contenedores salen de Nhava Sheva, Mundra o Chennai y llegan sobre todo a San Antonio o Valparaíso, normalmente con transbordo en Asia. Cuente con varias semanas de tránsito. El flete aéreo a Santiago sirve para muestras y pedidos urgentes.</p>
    <h2>6. Pago y términos</h2>
    <p>Lo habitual es un anticipo de 30% y el saldo contra copia de documentos o después de la inspección. Compare EXW, FOB y CIF en nuestro <a href="/incoterms-cost-comparison/">comparador de Incoterms</a> (en inglés).</p>""",
 [("¿Hay acuerdo comercial entre Chile y la India?", "Sí. Un Acuerdo de Alcance Parcial vigente desde 2007, ampliado a 2.829 líneas arancelarias desde 2017. Un acuerdo más amplio (CEPA) está en negociación y aún no está vigente."),
  ("¿Cuánto arancel paga un producto indio en Chile?", "Si el producto no tiene preferencia, el arancel general es de 6% sobre el valor CIF. Con certificado de origen del acuerdo, muchos productos pagan menos o nada."),
  ("¿Qué IVA se paga al importar en Chile?", "19% sobre el valor CIF más el arancel. Las empresas registradas lo recuperan como crédito fiscal.")],
 "Hola%2C%20quiero%20importar%20productos%20de%20la%20India%20a%20Chile")

# ---------- Colombia ----------
es_page("/es/importar-de-india-a-colombia/", "es-colombia", "es-CO",
 "Cómo importar de la India a Colombia | Teak & Tide",
 "Guía para importar de la India a Colombia: RUT, DIAN y VUCE, declaración anticipada, aranceles, IVA de 19%, INVIMA e ICA, puertos y proveedores.",
 "Cómo importar de la India a Colombia: DIAN, aranceles e IVA", "Registro, declaración anticipada, impuestos y permisos para empresas colombianas que compran en la India.", "Importar a Colombia",
 """<p>Colombia compra en la India fármacos, químicos, vehículos de dos ruedas, hilados y textiles, ropa, especias y artículos para el hogar. No existe un acuerdo comercial entre Colombia y la India, por eso se paga el arancel general.</p>
    <h2>1. Registro como importador</h2>
    <p>El primer paso es inscribirse en el RUT de la DIAN con la actividad de importador. Los trámites de permisos y licencias se hacen en la VUCE (Ventanilla Única de Comercio Exterior). Cerca del 97% de los productos se importan sin licencia previa, pero igual pagan arancel e IVA.</p>
    <h2>2. Declaración anticipada</h2>
    <p>Colombia exige para casi todos los envíos una declaración anticipada ante la DIAN, que debe presentarse al menos 48 horas antes de que la carga llegue al país. Si no se presenta a tiempo, la mercancía puede quedar retenida. Coordine las fechas con su agencia de aduanas antes del embarque en la India.</p>
    <h2>3. Arancel e IVA</h2>
    <p>El arancel depende de la subpartida NANDINA. La mayoría de los productos paga entre 0% y 20%; unos pocos pagan tasas más altas. El IVA general es de 19%, con tasas de 5% y 0% para algunos bienes, y se calcula sobre el valor CIF más el arancel. Consulte la subpartida en el arancel de la DIAN antes de cotizar a su cliente.</p>
    <h2>4. Permisos de producto</h2>
    <ul>
      <li><strong>INVIMA:</strong> alimentos, cosméticos, medicamentos y dispositivos médicos (registro o notificación sanitaria)</li>
      <li><strong>ICA:</strong> productos agrícolas, semillas y especias, con certificado fitosanitario de la India</li>
      <li><strong>Etiquetado:</strong> en español, con nombre e información del importador</li>
      <li><strong>Embalajes de madera:</strong> tratados según la norma NIMF 15</li>
    </ul>
    <h2>5. Flete de la India a Colombia</h2>
    <p>Los contenedores salen de Nhava Sheva, Mundra o Chennai y llegan a Cartagena o Buenaventura, normalmente con transbordo. El flete aéreo a Bogotá sirve para muestras y pedidos urgentes.</p>
    <h2>6. Pago y términos</h2>
    <p>Lo habitual es un anticipo de 30% y el saldo después de la inspección o contra documentos. Compare costos en nuestro <a href="/incoterms-cost-comparison/">comparador de Incoterms</a> (en inglés).</p>""",
 [("¿Colombia tiene tratado de libre comercio con la India?", "No. Los productos indios pagan el arancel general según su subpartida NANDINA, más el IVA."),
  ("¿Qué es la declaración anticipada en Colombia?", "Es una declaración que se presenta a la DIAN al menos 48 horas antes de que la carga llegue a Colombia. Es obligatoria para casi todas las importaciones."),
  ("¿Qué IVA se paga al importar en Colombia?", "La tarifa general es 19%, con tasas de 5% y 0% para algunos productos. Se calcula sobre el valor CIF más el arancel.")],
 "Hola%2C%20quiero%20importar%20productos%20de%20la%20India%20a%20Colombia")

# ---------- Peru ----------
es_page("/es/importar-de-india-a-peru/", "es-peru", "es-PE",
 "Cómo importar de la India a Perú | Teak & Tide",
 "Guía para importar de la India a Perú: arancel de 0%, 6% u 11%, IGV de 18%, SUNAT, DIGESA y SENASA, el futuro TLC Perú-India, puertos y proveedores.",
 "Cómo importar de la India a Perú: aranceles, IGV y SUNAT", "Impuestos, permisos y logística para empresas peruanas que compran en la India.", "Importar a Perú",
 """<p>Perú compra en la India vehículos y motos, fármacos, químicos, hilados, textiles, ropa y artículos para el hogar. El sistema arancelario peruano es simple, y muchos productos ya entran sin arancel.</p>
    <h2>1. Aranceles: 0%, 6% u 11%</h2>
    <p>Perú aplica solo tres tasas de arancel ad valorem: 0%, 6% y 11% sobre el valor CIF. Cerca del 70% de las partidas paga 0%. Revise la subpartida de su producto en el arancel de SUNAT antes de cotizar.</p>
    <h2>2. IGV y otros impuestos</h2>
    <p>Sobre el valor CIF más el arancel se paga 18% de IGV (16% de IGV más 2% de Impuesto de Promoción Municipal). Algunos productos pagan además el Impuesto Selectivo al Consumo (ISC), como bebidas alcohólicas o vehículos. La empresa registrada recupera el IGV como crédito fiscal.</p>
    <h2>3. ¿Hay TLC entre Perú y la India?</h2>
    <p>Todavía no. Las negociaciones de un tratado de libre comercio están en la fase final y el Gobierno peruano apunta a firmarlo en 2027. Hasta que entre en vigor, se aplican las tasas normales.</p>
    <h2>4. Trámites y permisos</h2>
    <ul>
      <li>RUC activo y un agente de aduanas para la declaración ante SUNAT</li>
      <li><strong>DIGESA:</strong> registro sanitario para alimentos y bebidas</li>
      <li><strong>SENASA:</strong> especias, granos y productos vegetales, con certificado fitosanitario de la India</li>
      <li><strong>DIGEMID:</strong> medicamentos, cosméticos y dispositivos médicos</li>
      <li>Etiquetas en español y embalajes de madera con tratamiento NIMF 15</li>
    </ul>
    <h2>5. Flete de la India a Perú</h2>
    <p>Casi toda la carga llega al Callao, el principal puerto del país, normalmente con transbordo. El nuevo puerto de Chancay también ofrece rutas desde Asia. El flete aéreo a Lima sirve para muestras y pedidos urgentes.</p>
    <h2>6. Pago y términos</h2>
    <p>Lo habitual es un anticipo de 30% y el saldo después de la inspección o contra documentos. Compare costos en nuestro <a href="/incoterms-cost-comparison/">comparador de Incoterms</a> (en inglés).</p>""",
 [("¿Cuánto arancel paga un producto indio en Perú?", "0%, 6% u 11% sobre el valor CIF, según la subpartida. Cerca del 70% de las partidas paga 0%."),
  ("¿Qué IGV se paga al importar en Perú?", "18% (16% de IGV más 2% de IPM) sobre el valor CIF más el arancel."),
  ("¿Existe un TLC entre Perú y la India?", "Aún no está vigente. Las negociaciones están en la fase final y Perú apunta a firmarlo en 2027.")],
 "Hola%2C%20quiero%20importar%20productos%20de%20la%20India%20a%20Per%C3%BA")

# ---------- Bahrain ----------
ar_page("/ar/import-from-india-to-bahrain/", "ar-bahrain",
 "الاستيراد من الهند إلى البحرين | Teak & Tide",
 "دليل الاستيراد من الهند إلى البحرين: السجل التجاري، رسوم 5% على القيمة CIF، ضريبة القيمة المضافة 10%، المستندات وقواعد الغذاء والشحن.",
 "الاستيراد من الهند إلى البحرين: السجل والرسوم والضريبة", "ما تحتاجه الشركات البحرينية قبل شراء البضائع من الهند.", "الاستيراد إلى البحرين", "البحرين",
 """<p>تستورد البحرين من الهند الأرز والتوابل والشاي واللحوم والخضار، إلى جانب الملابس والمنسوجات ومواد البناء والأثاث والحرف اليدوية. القواعد قريبة من بقية دول الخليج، لكن ضريبة القيمة المضافة أعلى.</p>
    <h2>1. السجل التجاري ورمز المستورد</h2>
    <p>يجب أن يملك المستورد سجلاً تجارياً (CR) ساري المفعول في البحرين، ورمز مستورد لدى شؤون الجمارك، ورقماً ضريبياً لدى الجهاز الوطني للإيرادات إذا كان مسجّلاً في ضريبة القيمة المضافة. ويقدّم وكيل التخليص البيانات الجمركية إلكترونياً.</p>
    <h2>2. الرسوم الجمركية</h2>
    <p>البحرين عضو في الاتحاد الجمركي الخليجي، والرسم العادي 5% على القيمة CIF لمعظم السلع. بعض الأغذية الأساسية والأدوية معفاة، وبعض السلع مثل الورق والألمنيوم تدفع 20%. لا توجد حالياً اتفاقية تجارة حرة بين الهند ودول الخليج، لذلك تُطبَّق الرسوم العادية.</p>
    <h2>3. ضريبة القيمة المضافة 10%</h2>
    <p>تطبّق البحرين ضريبة قيمة مضافة بنسبة 10%، تُحسب على القيمة CIF مع الرسوم الجمركية. وتُدفع الرسوم والضريبة في اليوم نفسه، ويمكن للشركة المسجّلة استرداد الضريبة في إقرارها. وتوجد ضرائب انتقائية على التبغ ومشروبات الطاقة والمشروبات المحلّاة.</p>
    <h2>4. المستندات</h2>
    <ul>
      <li>فاتورة تجارية وقائمة تعبئة</li>
      <li>شهادة منشأ من غرفة تجارة هندية</li>
      <li>بوليصة شحن أو بوليصة شحن جوي</li>
      <li>شهادة صحية أو شهادة صحة نباتية للأغذية، وشهادة حلال للحوم</li>
    </ul>
    <h2>5. الغذاء والملصقات</h2>
    <p>يجب أن تحمل الأغذية ملصقات بالعربية (ويمكن إضافة الإنجليزية) مع تاريخ الإنتاج والانتهاء. اطلب تقرير مختبر للمبيدات والأفلاتوكسين قبل الشحن، خاصة للتوابل والأرز.</p>
    <h2>6. الشحن من الهند إلى البحرين</h2>
    <p>تصل معظم الحاويات من موندرا أو نافا شيفا إلى ميناء خليفة بن سلمان، أحياناً عبر جبل علي. والشحن الجوي إلى مطار البحرين الدولي مناسب للعينات والطلبات العاجلة.</p>""",
 [("كم الرسوم الجمركية على البضائع الهندية في البحرين؟", "معظم السلع تدفع 5% على القيمة CIF، وبعض الأغذية الأساسية معفاة، وبعض السلع مثل الورق والألمنيوم تدفع 20%."),
  ("كم ضريبة القيمة المضافة في البحرين؟", "10% على القيمة CIF مع الرسوم الجمركية، ويمكن للشركات المسجّلة استردادها."),
  ("ماذا أحتاج لأستورد تجارياً إلى البحرين؟", "سجلاً تجارياً ساري المفعول ورمز مستورد لدى الجمارك، ورقماً ضريبياً إذا كانت الشركة مسجّلة في ضريبة القيمة المضافة.")])

# ---------- Egypt ----------
ar_page("/ar/import-from-india-to-egypt/", "ar-egypt",
 "الاستيراد من الهند إلى مصر | Teak & Tide",
 "دليل الاستيراد من الهند إلى مصر: سجل المستوردين، نظام ACI ومنصة نافذة ورقم ACID، ضريبة القيمة المضافة 14%، الرقابة على الصادرات والواردات والشحن.",
 "الاستيراد من الهند إلى مصر: نافذة وACI وسجل المستوردين", "الخطوات التي يجب أن يكملها المستورد المصري والمورّد الهندي قبل الشحن.", "الاستيراد إلى مصر", "مصر",
 """<p>تستورد مصر من الهند اللحوم والسكر والأرز والتوابل، والغزول والأقمشة، والكيماويات والأدوية وقطع السيارات. أهم ما يجب معرفته هو نظام التسجيل المسبق للشحنات: بدونه لا يتم الإفراج عن البضاعة.</p>
    <h2>1. سجل المستوردين</h2>
    <p>يجب أن تكون الشركة المصرية مقيّدة في سجل المستوردين لدى الهيئة العامة للرقابة على الصادرات والواردات (GOEIC). وفي يوليو 2026 صدرت لائحة تنفيذية جديدة للسجل (القرار الوزاري 271 لسنة 2026) تنقل التسجيل والتجديد إلى منصة إلكترونية.</p>
    <h2>2. نظام ACI ومنصة نافذة</h2>
    <p>نظام المعلومات المسبقة عن الشحنات (ACI) إلزامي للشحن البحري منذ أكتوبر 2021، وللشحن الجوي منذ 1 يناير 2026. يسجّل المستورد بيانات الشحنة على منصة نافذة باستخدام الفاتورة المبدئية، ويجب أن يسجّل المورّد الهندي نفسه على منصة CargoX. بعد المراجعة يصدر رقم ACID ويُرسل إلى الطرفين، ويجب أن يظهر هذا الرقم على الفاتورة وبوليصة الشحن وباقي المستندات.</p>
    <p>نصيحة: اطلب رقم ACID قبل أن يشحن المورّد، وتأكّد من أن المورّد أرسل الفاتورة الإلكترونية على CargoX. الشحنة بدون ACID قد تُرفض أو تتأخر كثيراً في الميناء.</p>
    <h2>3. الرسوم والضرائب</h2>
    <p>تختلف الرسوم الجمركية حسب البند الجمركي، ولا توجد اتفاقية تجارة حرة بين مصر والهند. وتُفرض ضريبة القيمة المضافة بنسبة 14% على القيمة مع الرسوم لمعظم السلع، مع إعفاءات لبعض الأغذية الأساسية. تحقّق من البند قبل التسعير.</p>
    <h2>4. منتجات تحتاج تسجيل المصنع</h2>
    <p>بعض فئات المنتجات، مثل الملابس والمنسوجات المنزلية والأثاث والأحذية ومستحضرات التجميل والأدوات المنزلية، تتطلب تسجيل المصنع الأجنبي أو العلامة لدى GOEIC قبل الاستيراد. وتخضع الأغذية للهيئة القومية لسلامة الغذاء، والمنتجات الزراعية لشهادة صحة نباتية. تأكّد من وضع منتجك قبل التعاقد.</p>
    <h2>5. المستندات</h2>
    <ul>
      <li>فاتورة تجارية وقائمة تعبئة تحمل رقم ACID</li>
      <li>شهادة منشأ وبوليصة شحن</li>
      <li>شهادة صحة نباتية أو شهادة صحية للأغذية، وشهادة حلال للحوم</li>
      <li>ملصقات بالعربية للمنتجات الاستهلاكية</li>
    </ul>
    <h2>6. الشحن من الهند إلى مصر</h2>
    <p>تصل الحاويات من موندرا أو نافا شيفا عبر قناة السويس إلى بورسعيد أو دمياط أو الإسكندرية، أو إلى ميناء السخنة على البحر الأحمر. والشحن الجوي إلى القاهرة مناسب للعينات.</p>""",
 [("ما هو رقم ACID؟", "رقم التسجيل المسبق للشحنة في نظام ACI، يصدر من منصة نافذة بعد أن يسجّل المستورد الشحنة ويسجّل المورّد الأجنبي على CargoX. ويجب أن يظهر على مستندات الشحن."),
  ("هل نظام ACI مطلوب للشحن الجوي إلى مصر؟", "نعم. أصبح إلزامياً للشحن الجوي منذ 1 يناير 2026، وكان إلزامياً للشحن البحري منذ أكتوبر 2021."),
  ("كم ضريبة القيمة المضافة على الواردات في مصر؟", "14% لمعظم السلع، تُحسب على القيمة مع الرسوم الجمركية، مع إعفاءات لبعض الأغذية الأساسية.")])

# ---------- Jordan ----------
ar_page("/ar/import-from-india-to-jordan/", "ar-jordan",
 "الاستيراد من الهند إلى الأردن | Teak & Tide",
 "دليل الاستيراد من الهند إلى الأردن: بطاقة المستورد، الرسوم الجمركية، ضريبة المبيعات العامة 16%، المؤسسة العامة للغذاء والدواء، المواصفات وميناء العقبة.",
 "الاستيراد من الهند إلى الأردن: بطاقة المستورد والرسوم والضريبة", "ما تحتاجه الشركات الأردنية قبل شراء البضائع من الهند.", "الاستيراد إلى الأردن", "الأردن",
 """<p>يستورد الأردن من الهند الأرز والتوابل والسكر واللحوم، والغزول والأقمشة والملابس، والكيماويات والأدوية والآلات. والهند أيضاً من أكبر مشتري الفوسفات والبوتاس الأردني.</p>
    <h2>1. بطاقة المستورد</h2>
    <p>يجب على الشركة أن تحصل على بطاقة مستورد من وزارة الصناعة والتجارة والتموين لأغراض التخليص، أو أن تدفع كفالة جمركية تعادل 5% من قيمة البضاعة. ويحتاج المستورد إلى رقم ضريبي من دائرة ضريبة الدخل والمبيعات، ويجب أن تتوافق البضاعة مع نشاط الشركة المرخّص.</p>
    <h2>2. الرسوم الجمركية</h2>
    <p>تُحسب الرسوم على القيمة CIF، وتتراوح عادة بين 0% و30% حسب البند الجمركي. لا توجد اتفاقية تجارة حرة بين الأردن والهند. ويمكن معرفة رسوم كل منتج وشروطه من نظام التعرفة المتكامل لدى الجمارك الأردنية. كما تُستوفى رسوم أخرى صغيرة مثل الطوابع ورسوم الخدمات.</p>
    <h2>3. ضريبة المبيعات العامة 16%</h2>
    <p>تُفرض ضريبة المبيعات العامة بنسبة 16% على القيمة CIF مع الرسوم الجمركية لمعظم السلع، مع نسب مخفّضة لبعض المنتجات وإعفاء لبعض الأغذية الأساسية. وتخضع بعض السلع لضريبة خاصة إضافية.</p>
    <h2>4. الغذاء والمواصفات</h2>
    <ul>
      <li><strong>المؤسسة العامة للغذاء والدواء (JFDA):</strong> تفحص الأغذية عند الحدود، ومعظم الأغذية المحضّرة تُفحص مخبرياً</li>
      <li><strong>مؤسسة المواصفات والمقاييس (JSMO):</strong> مطابقة المنتجات الاستهلاكية والصناعية للمواصفات الأردنية</li>
      <li>شهادة صحة نباتية للتوابل والحبوب، وشهادة حلال للحوم</li>
      <li>ملصقات بالعربية مع تاريخ الإنتاج والانتهاء</li>
    </ul>
    <h2>5. المستندات</h2>
    <p>فاتورة تجارية وقائمة تعبئة، وشهادة منشأ، وبوليصة شحن، والشهادات الصحية حسب المنتج. يقدّم وكيل التخليص البيان الجمركي إلكترونياً.</p>
    <h2>6. الشحن من الهند إلى الأردن</h2>
    <p>تصل الحاويات من موندرا أو نافا شيفا إلى ميناء العقبة، وهو الميناء البحري الوحيد في الأردن، ثم تُنقل براً إلى عمّان. والشحن الجوي إلى مطار الملكة علياء مناسب للعينات والطلبات العاجلة.</p>""",
 [("كم ضريبة المبيعات على الواردات في الأردن؟", "16% على القيمة CIF مع الرسوم الجمركية لمعظم السلع، مع نسب مخفّضة أو إعفاء لبعض المنتجات."),
  ("هل أحتاج بطاقة مستورد في الأردن؟", "نعم، من وزارة الصناعة والتجارة والتموين، أو تدفع بدلاً منها كفالة جمركية تعادل 5% من قيمة البضاعة."),
  ("ما الميناء الرئيسي للبضائع الهندية في الأردن؟", "ميناء العقبة على البحر الأحمر، ومنه تُنقل البضاعة براً إلى عمّان وباقي المدن.")])
print(OUT); add_solo(OUT)
