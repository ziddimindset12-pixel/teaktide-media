import sys, json, re, pathlib; sys.path.insert(0, "/home/claude/tk")
from common import make_page, esc, BASE, AUTHOR, faq_ld, ROOT
WA = "https://wa.me/917042367845?text="
def page(path, view, lang, title, desc, en_path, body, qs, crumb_name, article=None):
    assert len(title) <= 60, (path, len(title)); assert len(desc) <= 155, (path, len(desc))
    rtl = lang == "ar"
    ld = [faq_ld(qs), {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Teak & Tide", "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": crumb_name, "item": BASE + path}]}]
    if article:
        ld.append({"@context": "https://schema.org", "@type": "Article", "headline": article, "inLanguage": lang, "datePublished": "2026-12-01", "dateModified": "2026-12-01", "mainEntityOfPage": BASE + path, "author": AUTHOR, "publisher": {"@type": "Organization", "name": "Teak & Tide Sourcing", "logo": {"@type": "ImageObject", "url": BASE + "/logo.webp"}}})
    faq = '<h2>' + ("الأسئلة الشائعة" if rtl else "Preguntas frecuentes") + '</h2><div class="faq">' + "".join(f'<details><summary>{esc(q)}</summary><div class="ans"><p>{esc(a)}</p></div></details>' for q, a in qs) + '</div>'
    wrap = ('<style>[dir=rtl] .eyebrow{letter-spacing:0;text-transform:none;font-size:15px}[dir=rtl] ul,[dir=rtl] ol{padding-right:22px;padding-left:0}</style>' if rtl else '') + f'<div lang="{lang}" dir="{"rtl" if rtl else "ltr"}" style="{"text-align:right;font-family:Tahoma,\'Segoe UI\',\'Noto Naskh Arabic\',\'DejaVu Sans\',sans-serif" if rtl else ""}">' + body.replace("%FAQ%", faq) + '</div>'
    f = make_page(path, view, title, desc, wrap, ld)
    t = f.read_text()
    t = t.replace('<html lang="en">', f'<html lang="{lang}">', 1)
    alt = f'<link rel="alternate" hreflang="en" href="{BASE}{en_path}"><link rel="alternate" hreflang="{lang}" href="{BASE}{path}"><link rel="alternate" hreflang="x-default" href="{BASE}{en_path}">'
    t = t.replace(f'<link rel="canonical" href="{BASE}{path}">', f'<link rel="canonical" href="{BASE}{path}">' + alt, 1)
    f.write_text(t)
    return en_path, lang, path

def cta_ar(msg): return f'<div class="cta-inline"><strong>هل تريد أن نتولى ذلك عنك؟</strong><p>أرسل لنا اسم المنتج والكمية ووجهة الشحن، وسنبحث عن الموردين المناسبين في الهند ونتحقق منهم ونرسل لك مقارنة بالعروض.</p><div class="actions" style="margin-top:0"><a class="btn btn-green" href="{WA}{msg}" target="_blank" rel="noopener">واتساب +91 70423 67845</a><a class="btn btn-ghost" href="/contact/">اطلب عرض سعر</a></div></div>'
def cta_es(msg): return f'<div class="cta-inline"><strong>¿Quiere que lo hagamos por usted?</strong><p>Envíenos el producto, la cantidad y el destino. Buscamos y verificamos proveedores en la India y le enviamos una comparativa de ofertas.</p><div class="actions" style="margin-top:0"><a class="btn btn-green" href="/contact/">Pedir presupuesto</a><a class="btn btn-ghost" href="{WA}{msg}" target="_blank" rel="noopener">WhatsApp +91 70423 67845</a></div></div>'
MA = "%D9%85%D8%B1%D8%AD%D8%A8%D8%A7%D8%8C%20%D8%A3%D8%B1%D9%8A%D8%AF%20%D8%A7%D9%84%D8%AA%D9%88%D8%B1%D9%8A%D8%AF%20%D9%85%D9%86%20%D8%A7%D9%84%D9%87%D9%86%D8%AF"  # مرحبا، أريد التوريد من الهند
ME = "Hola%2C%20quiero%20comprar%20productos%20de%20la%20India"
OUT = []

# ---------- Arabic landing ----------
qs = [("هل أنتم مرتبطون بموردين معيّنين؟", "لا. نحن وكيل مستقل ونبحث عن موردين جدد لكل طلب، ونعمل لصالح المشتري وحده."),
      ("كم يستغرق الحصول على عروض الأسعار؟", "عادةً من 7 إلى 10 أيام من استلام مواصفات المنتج كاملة."),
      ("هل أدفع للمورد مباشرة؟", "نعم. نشارك معك اسم المورد وتفاصيله، وتدفع له مباشرة. نحن نتقاضى أتعاب الخدمة فقط.")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">الرئيسية</a> / وكيل توريد في الهند</div><span class="eyebrow">للمشترين في الإمارات والسعودية والخليج</span><h1>وكيل توريد في الهند يعمل لصالحك</h1><p>وكيل مستقل في منطقة دلهي يساعد المستوردين وتجار الجملة والعلامات التجارية في الخليج على الشراء من الهند بأمان.</p></div></section>
  <section class="block"><div class="wrap article">
    <p>وكيل التوريد هو فريقك على أرض الواقع في الهند. بدلاً من البحث في الأدلة ومتابعة الردود والسفر، تخبرنا بما تحتاجه ونقوم نحن بالعمل: نجد المصنّعين المناسبين، ونقارن العروض، ونتفاوض على السعر، ونفحص العيّنات، ونتابع الإنتاج، ونفحص البضاعة قبل الشحن.</p>
    <h2>ما الذي يميّزنا</h2>
    <ul>
      <li><strong>غير مرتبطين بأي مورد:</strong> نبحث عن موردين جدد لكل طلب بدلاً من ترشيح المصانع نفسها دائماً.</li>
      <li><strong>نعمل لصالحك أنت:</strong> لا نأخذ عمولة من الموردين. مهمتنا الوحيدة أن تحصل على الجودة الصحيحة بالسعر الصحيح.</li>
      <li><strong>تعرف كل مورد:</strong> نشارك معك أسماء الموردين وتفاصيلهم، وتدفع للمورد مباشرة.</li>
      <li><strong>لغة ومعرفة محلية:</strong> نتفاوض باللغة الهندية ونعرف مراكز التصنيع في الهند.</li>
    </ul>
    <h2>ماذا نورّد</h2>
    <p>التوابل، والمكسرات والفواكه المجففة، والأعشاب الأيورفيدية، والأرز والبقوليات والحبوب، والمنتجات الجلدية بعلامتك التجارية، والحرف اليدوية من النحاس والخشب والرخام والفخار، والمنسوجات والمفروشات المنزلية.</p>
    <h2>كيف نعمل</h2>
    <ol>
      <li>ترسل لنا طلبك: المنتج، والكمية، والمواصفات، ووجهة الشحن، والسعر المستهدف.</li>
      <li>نبحث عن الموردين ونتحقق منهم، ونرسل لك مقارنة بالعروض خلال 7 إلى 10 أيام عادةً.</li>
      <li>نفحص العيّنات ونرسلها إليك للموافقة.</li>
      <li>نتابع الإنتاج بصور منتظمة، ونجري فحص الجودة قبل الشحن.</li>
      <li>ننسّق مستندات التصدير والشحن بشروط EXW أو FOB أو CIF أو DDP.</li>
    </ol>
    <h2>لماذا الهند للمشترين في الخليج؟</h2>
    <ul>
      <li>اتفاقية الشراكة الاقتصادية الشاملة بين الهند والإمارات (CEPA) سارية منذ 1 مايو 2022، وتسمح بدخول معظم السلع الهندية بدون رسوم جمركية مع شهادة منشأ صحيحة.</li>
      <li>الشحن البحري من موانئ الساحل الغربي للهند إلى موانئ الخليج من أقصر الطرق التجارية.</li>
      <li>تشتري دول الخليج من الهند الأرز البسمتي والتوابل والشاي والمنسوجات والملابس والمفروشات.</li>
    </ul>
    <p>اقرأ أيضاً: <a href="/ar/import-from-india-to-uae/">الاستيراد من الهند إلى الإمارات</a> · <a href="/ar/import-from-india-to-saudi-arabia/">الاستيراد من الهند إلى السعودية</a></p>
    {cta_ar(MA)}
    %FAQ%
  </div></section>"""
OUT.append(page("/ar/", "ar-home", "ar", "وكيل توريد في الهند للخليج | Teak & Tide", "وكيل توريد مستقل في الهند لمشتري الإمارات والسعودية والخليج: البحث عن الموردين والتفاوض وفحص العيّنات والجودة قبل الشحن.", "/sourcing-agent-in-india/", body, qs, "وكيل توريد في الهند"))

# ---------- Arabic UAE ----------
qs = [("هل تدخل السلع الهندية إلى الإمارات بدون رسوم؟", "معظم السلع الهندية تدخل بدون رسوم جمركية بموجب اتفاقية CEPA السارية منذ 1 مايو 2022، بشرط وجود شهادة منشأ صحيحة. بدونها تُطبّق الرسوم العادية بنسبة 5%."),
      ("كم ضريبة القيمة المضافة على الواردات في الإمارات؟", "5% على معظم السلع."),
      ("هل تحتاج المنتجات الغذائية إلى تسجيل؟", "نعم، تحتاج المنتجات الغذائية عادةً إلى تسجيل لدى البلدية المحلية قبل الاستيراد، وإلى ملصقات باللغة العربية.")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/ar/">وكيل توريد في الهند</a> / الإمارات</div><span class="eyebrow">دليل المشتري · الإمارات</span><h1>الاستيراد من الهند إلى الإمارات: الرسوم والضريبة والمستندات</h1><p>ما يحتاجه التاجر في الإمارات قبل أن يشتري من مورد هندي.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">بقلم Ashu Kumar Dhakre</p>
    <p>الهند من أكبر الشركاء التجاريين للإمارات. يشتري التجار في دبي وأبوظبي والشارقة من الهند الأرز والتوابل والشاي والمكسرات والمنسوجات والملابس والمفروشات والحرف اليدوية، ويعيد كثير منهم تصديرها إلى باقي دول الخليج وأفريقيا.</p>
    <h2>1. الرسوم الجمركية واتفاقية CEPA</h2>
    <p>تطبّق الإمارات التعرفة الجمركية الموحّدة لدول الخليج، والرسم الأساسي 5% على معظم السلع. لكن اتفاقية الشراكة الاقتصادية الشاملة بين الهند والإمارات (CEPA) سارية منذ 1 مايو 2022، وتسمح بدخول معظم السلع الهندية بدون رسوم جمركية.</p>
    <p>للاستفادة منها يجب أن تستوفي البضاعة قواعد المنشأ في الاتفاقية، وأن تُرفق بالشحنة شهادة منشأ تفضيلية. اطلبها من المورد قبل الشحن.</p>
    <h2>2. ضريبة القيمة المضافة</h2>
    <p>تُفرض ضريبة القيمة المضافة بنسبة 5% على معظم الواردات. الشركات المسجّلة في الضريبة يمكنها عادةً استردادها.</p>
    <h2>3. التسجيل والمستندات</h2>
    <ul>
      <li>رمز مستورد لدى الجمارك في الإمارة التي تستورد إليها.</li>
      <li>من المورد الهندي: فاتورة تجارية، وقائمة تعبئة، وبوليصة شحن، وشهادة منشأ.</li>
      <li>للمنتجات الزراعية والنباتية: شهادة صحة نباتية، وتقرير مختبر عند الحاجة.</li>
    </ul>
    <h2>4. المنتجات الغذائية</h2>
    <p>تحتاج المنتجات الغذائية عادةً إلى تسجيل لدى البلدية المحلية قبل الاستيراد، وإلى ملصقات باللغة العربية تشمل اسم المنتج وبلد المنشأ وتاريخ الإنتاج والانتهاء. قد تحتاج بعض المنتجات إلى شهادة حلال. اطلب من المورد وضع الملصقات في الهند، فهذا أرخص عادةً من إعادة التوسيم في الإمارات.</p>
    <h2>5. الشحن</h2>
    <p>الشحن البحري من ميناء نافا شيفا أو موندرا إلى جبل علي من أقصر الطرق، وغالباً ما يستغرق أسبوعاً تقريباً. الشحن الجوي من دلهي أو مومباي إلى دبي مناسب للعيّنات والطلبات العاجلة.</p>
    <h2>6. تحقّق من المورد قبل الدفع</h2>
    <p>تأكّد من تسجيل المورد في ضريبة GST ومن رمز الاستيراد والتصدير (IEC)، واطلب مكالمة فيديو من المصنع، ووافق على عيّنة من الإنتاج، وادفع الرصيد بعد فحص ما قبل الشحن فقط.</p>
    <p class="tool-note" style="font-size:14px;color:#56655e">القواعد والرسوم تتغيّر، لذلك تأكّد دائماً من المتطلبات الحالية لمنتجك مع وكيلك الجمركي. أدوات مجانية بالإنجليزية: <a href="/import-duty-checker/">فاحص الرسوم الجمركية</a> · <a href="/hs-code-finder-india/">البحث عن رمز HS</a></p>
    {cta_ar(MA)}
    %FAQ%
  </div></section>"""
OUT.append(page("/ar/import-from-india-to-uae/", "ar-uae", "ar", "الاستيراد من الهند إلى الإمارات | Teak & Tide", "دليل الاستيراد من الهند إلى الإمارات: اتفاقية CEPA والرسوم الجمركية وضريبة 5% والمستندات وتسجيل المنتجات الغذائية والشحن.", "/sourcing-from-india-for-uae-buyers/", body, qs, "الاستيراد من الهند إلى الإمارات", "الاستيراد من الهند إلى الإمارات: الرسوم والضريبة والمستندات"))

# ---------- Arabic Saudi ----------
qs = [("هل توجد اتفاقية تجارة حرة بين الهند والسعودية؟", "لا. المفاوضات بين الهند ودول مجلس التعاون مستمرة لكن لا توجد اتفاقية سارية، لذلك تدفع السلع الهندية الرسوم العادية."),
      ("ما هي ضريبة القيمة المضافة على الواردات في السعودية؟", "15% تُحسب على القيمة الجمركية مضافاً إليها الرسوم."),
      ("ما هي شهادات سابر؟", "شهادات مطابقة تصدر عبر منصة سابر: شهادة مطابقة للمنتج المنظَّم، وشهادة إرسالية لكل شحنة.")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/ar/">وكيل توريد في الهند</a> / السعودية</div><span class="eyebrow">دليل المشتري · السعودية</span><h1>الاستيراد من الهند إلى السعودية: سابر والغذاء والدواء والرسوم والضريبة</h1><p>التسجيلات والشهادات والملصقات التي تطلبها الجمارك السعودية حتى تُفسَح بضاعتك الهندية بدون تأخير.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">بقلم Ashu Kumar Dhakre</p>
    <p>السعودية من أكبر الشركاء التجاريين للهند. يشتري المستوردون السعوديون من الهند الأرز البسمتي والتوابل والشاي والمنسوجات والملابس والمفروشات ومواد البناء وقطع غيار السيارات والآلات. والشحن قصير، والطلب يزداد مع مشاريع رؤية 2030.</p>
    <h2>1. التسجيل</h2>
    <p>للاستيراد التجاري تحتاج إلى سجل تجاري من وزارة التجارة وحساب مستورد لدى هيئة الزكاة والضريبة والجمارك. يعمل معظم المستوردين مع مخلّص جمركي مرخّص في جدة أو الدمام أو الرياض.</p>
    <h2>2. منصة سابر: شهادات المنتج والإرسالية</h2>
    <p>معظم السلع الاستهلاكية والصناعية التي تنظّمها الهيئة السعودية للمواصفات (ساسو) تحتاج إلى شهادات مطابقة عبر منصة سابر:</p>
    <ul><li>شهادة مطابقة للمنتج لكل منتج منظَّم.</li><li>شهادة إرسالية لكل شحنة.</li></ul>
    <p>تصدر الشهادات من جهات مطابقة معتمدة، وبعض المنتجات تحتاج إلى اختبار أولاً. بدونها قد تُحتجز البضاعة في الميناء، لذلك أنجزها قبل أن يشحن المورد.</p>
    <h2>3. الغذاء: متطلبات هيئة الغذاء والدواء</h2>
    <p>تنظّم الهيئة العامة للغذاء والدواء الأغذية ومستحضرات التجميل والمنتجات الصحية. توقّع تسجيل المستورد والمنتجات، وفحص مدة الصلاحية والملصقات، وملصقات باللغة العربية. اللحوم وبعض الأغذية الأخرى تحتاج إلى شهادات حلال من جهات معتمدة.</p>
    <h2>4. الرسوم الجمركية والضريبة</h2>
    <p>تطبّق السعودية التعرفة الجمركية الموحّدة لدول الخليج، لكنها رفعت الرسوم على كثير من المنتجات فوق النسبة الأساسية 5%. تحقّق من رمز منتجك في التعرفة الجمركية السعودية. وإضافة إلى الرسوم تُفرض ضريبة قيمة مضافة بنسبة 15%. المفاوضات بين الهند ودول مجلس التعاون مستمرة، لكن لا توجد اتفاقية سارية، لذلك تدفع السلع الهندية الرسوم العادية.</p>
    <h2>5. الشحن</h2>
    <p>الشحن البحري من نافا شيفا أو موندرا يصل إلى جدة (البحر الأحمر) أو الدمام (الخليج) بسرعة مقارنةً بمعظم الطرق، غالباً خلال أسبوع إلى أسبوعين. الشحن الجوي من دلهي أو مومباي إلى الرياض وجدة سريع ومناسب للعيّنات.</p>
    <h2>6. الملصقات العربية والمستندات</h2>
    <p>تحتاج السلع المعروضة للبيع إلى ملصقات بالعربية (أو بالعربية والإنجليزية) تشمل اسم المنتج والمنشأ وبيانات المستورد، وللأغذية تاريخ الإنتاج والانتهاء. اطلب من المورد وضع الملصقات في الهند، فهذا أرخص عادةً. ويجب أن تتطابق الفاتورة مع قائمة التعبئة وشهادة المنشأ.</p>
    <h2>7. تحقّق من المورد</h2>
    <p>تأكّد من تسجيل GST ورمز IEC، واطلب مكالمة فيديو من المصنع، ووافق على العيّنات، وافحص البضاعة قبل الدفعة الأخيرة.</p>
    <p class="tool-note" style="font-size:14px;color:#56655e">أدوات مجانية بالإنجليزية: <a href="/import-duty-checker/">فاحص الرسوم الجمركية</a> · <a href="/import-documents-checklist/">قائمة مستندات الاستيراد</a></p>
    {cta_ar(MA)}
    %FAQ%
  </div></section>"""
OUT.append(page("/ar/import-from-india-to-saudi-arabia/", "ar-saudi", "ar", "الاستيراد من الهند إلى السعودية | Teak & Tide", "دليل الاستيراد من الهند إلى السعودية: السجل التجاري وشهادات سابر ومتطلبات هيئة الغذاء والدواء والرسوم وضريبة 15% والشحن.", "/blog/import-from-india-to-saudi-arabia/", body, qs, "الاستيراد من الهند إلى السعودية", "الاستيراد من الهند إلى السعودية: سابر والغذاء والدواء والرسوم والضريبة"))

# ---------- Spanish landing ----------
qs = [("¿Están vinculados a algún proveedor?", "No. Somos un agente independiente: buscamos proveedores nuevos para cada pedido y trabajamos solo para el comprador."),
      ("¿Cuánto tardan en enviar presupuestos?", "Normalmente de 7 a 10 días desde que recibimos la especificación completa del producto."),
      ("¿Pago directamente al proveedor?", "Sí. Le damos el nombre y los datos del proveedor y usted le paga directamente. Nosotros cobramos solo nuestros honorarios.")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">Inicio</a> / Agente de compras en la India</div><span class="eyebrow">Para compradores de España y Latinoamérica</span><h1>Agente de compras en la India que trabaja para usted</h1><p>Un agente independiente en la región de Delhi para importadores, marcas y distribuidores que quieren comprar en la India con seguridad.</p></div></section>
  <section class="block"><div class="wrap article">
    <p>Un agente de compras es su equipo sobre el terreno. En lugar de buscar en directorios, perseguir respuestas y viajar a la India, usted nos dice lo que necesita y nosotros hacemos el trabajo: encontramos a los fabricantes adecuados, comparamos ofertas, negociamos, revisamos muestras, seguimos la producción e inspeccionamos la mercancía antes del envío.</p>
    <h2>Qué nos hace diferentes</h2>
    <ul>
      <li><strong>Sin vínculos con proveedores.</strong> Buscamos proveedores nuevos para cada pedido en lugar de recomendar siempre las mismas fábricas.</li>
      <li><strong>Le paga usted, no el proveedor.</strong> Nuestro único trabajo es que reciba la calidad correcta al precio correcto.</li>
      <li><strong>Conoce a cada proveedor.</strong> Compartimos nombres y datos, y usted paga al proveedor directamente.</li>
      <li><strong>Idioma y conocimiento local.</strong> Negociamos en hindi y conocemos los polos de fabricación de la India.</li>
    </ul>
    <h2>Qué compramos para usted</h2>
    <p>Especias, frutos secos, hierbas ayurvédicas, arroz, legumbres y cereales, artículos de piel con su marca, artesanía de latón, madera, mármol y cerámica, y textiles y textil hogar.</p>
    <h2>Cómo trabajamos</h2>
    <ol>
      <li>Nos envía su necesidad: producto, cantidad, especificación, destino y precio objetivo.</li>
      <li>Buscamos y verificamos proveedores y le enviamos una comparativa de ofertas, normalmente en 7 a 10 días.</li>
      <li>Revisamos las muestras y se las enviamos para su aprobación.</li>
      <li>Seguimos la producción con fotos periódicas e inspeccionamos antes del envío.</li>
      <li>Coordinamos los documentos de exportación y el flete en condiciones EXW, FOB, CIF o DDP.</li>
    </ol>
    <p>Lea también: <a href="/es/importar-de-india-a-espana/">Cómo importar de la India a España</a></p>
    {cta_es(ME)}
    %FAQ%
  </div></section>"""
OUT.append(page("/es/", "es-home", "es", "Agente de compras en la India | Teak & Tide", "Agente de compras independiente en la India: buscamos y verificamos proveedores, negociamos, revisamos muestras e inspeccionamos antes del envío.", "/sourcing-agent-in-india/", body, qs, "Agente de compras en la India"))

# ---------- Spanish Spain guide ----------
qs = [("¿Hay acuerdo comercial entre la UE y la India?", "Las negociaciones concluyeron en enero de 2026 y la firma está prevista para diciembre de 2026. Hasta que entre en vigor se aplica el arancel normal de la UE (TARIC)."),
      ("¿Cuánto IVA se paga al importar en España?", "El 21% para la mayoría de productos, el 10% para la mayoría de alimentos y el 4% para algunos alimentos básicos."),
      ("¿Qué puerto se usa para la mercancía de la India?", "Sobre todo Valencia, y también Algeciras y Barcelona. La carga suele salir de Nhava Sheva o Mundra.")]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/es/">Agente de compras en la India</a> / Importar a España</div><span class="eyebrow">Guía para compradores · España</span><h1>Cómo importar de la India a España: EORI, aranceles, IVA y puertos</h1><p>Los registros, impuestos y normas de producto que afronta una empresa española cuando compra en la India.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">Por Ashu Kumar Dhakre</p>
    <p>Los importadores españoles compran a la India de todo: ropa y textil hogar de algodón, artículos de piel y componentes de calzado, especias, arroz, artesanía, productos químicos y piezas de automoción. España forma parte de la UE, así que los aranceles y la mayoría de las normas de producto son comunes a toda la UE. Lo propio de España es la Agencia Tributaria, los tipos de IVA y algunos territorios con régimen propio.</p>
    <h2>1. Consiga un número EORI</h2>
    <p>Toda empresa que importa en la UE necesita un número EORI. En España lo gestiona la Agencia Tributaria (AEAT) y suele basarse en el NIF de la empresa. Su agente de aduanas lo necesita antes de presentar la declaración de importación.</p>
    <h2>2. Compruebe el arancel de la UE</h2>
    <p>Busque el código de su producto en la base de datos TARIC. Los tipos son los mismos en todos los países de la UE. Muchas especias y materias primas pagan poco o nada, la ropa suele pagar un 12% y parte del calzado más. La India tiene tipos SPG reducidos en algunos productos, pero varios sectores indios, entre ellos muchos textiles, pagan el tipo completo.</p>
    <p>La UE y la India cerraron las negociaciones de un acuerdo de libre comercio en enero de 2026. La firma está prevista para diciembre de 2026 y después debe ratificarse, así que por ahora aplique el tipo TARIC vigente en la fecha de importación. Cuando entre en vigor, se espera que muchos productos indios como textiles, piel y calzado entren sin aranceles.</p>
    <h2>3. Sume el IVA de importación</h2>
    <p>España aplica IVA a las importaciones: 21% para la mayoría de productos, 10% para la mayoría de alimentos y 4% para una lista corta de alimentos básicos. Se calcula sobre el valor en aduana más el arancel y el transporte hasta la frontera de la UE. Las empresas registradas suelen recuperarlo en su declaración de IVA.</p>
    <p>Algo que sorprende a muchos compradores: Canarias, Ceuta y Melilla están fuera del territorio IVA de la UE. Canarias aplica su propio impuesto (IGIC) en lugar del IVA.</p>
    <h2>4. Normas de producto importantes</h2>
    <ul>
      <li><strong>Alimentos y especias:</strong> se aplican los límites de la UE de residuos de plaguicidas, aflatoxinas y óxido de etileno. Algunas especias indias tienen controles reforzados en frontera, así que pida un informe de laboratorio de su lote antes del envío.</li>
      <li><strong>Etiquetado:</strong> los alimentos y productos de consumo vendidos en España deben etiquetarse en español.</li>
      <li><strong>Textil y piel:</strong> la etiqueta de composición es obligatoria y REACH limita los colorantes restringidos y el cromo VI en la piel.</li>
      <li><strong>Juguetes, electricidad y cosmética:</strong> necesitan marcado CE o notificación cosmética en la UE antes de la venta.</li>
    </ul>
    <h2>5. Transporte de la India a España</h2>
    <p>La mayor parte del flete marítimo llega a Valencia, el puerto de contenedores con más tráfico de España, o a Algeciras y Barcelona. La carga suele salir de Nhava Sheva o Mundra, en la costa oeste de la India. El tránsito marítimo es de varias semanas y depende de la ruta por el mar Rojo o alrededor de África. El transporte aéreo a Madrid sirve para muestras y pedidos urgentes.</p>
    <h2>6. Verifique al proveedor antes de pagar</h2>
    <p>Compruebe el registro GST del proveedor y su código de importación y exportación (IEC), pida una videollamada desde la fábrica, apruebe una muestra de producción y pague el resto solo después de una inspección previa al envío.</p>
    <p style="font-size:14px;color:#56655e">Herramientas gratuitas (en inglés): <a href="/import-duty-checker/">comprobador de aranceles</a> · <a href="/hs-code-finder-india/">buscador de códigos HS</a> · <a href="/free-tools/">calculadora de coste puesto en destino</a></p>
    {cta_es(ME)}
    %FAQ%
  </div></section>"""
OUT.append(page("/es/importar-de-india-a-espana/", "es-spain", "es", "Cómo importar de la India a España (2026) | Teak & Tide", "Guía para importar de la India a España: número EORI, arancel TARIC, IVA del 21%, 10% o 4%, normas de producto, puertos y cómo verificar al proveedor.", "/blog/import-from-india-to-spain/", body, qs, "Importar de la India a España", "Cómo importar de la India a España: EORI, aranceles, IVA y puertos"))

json.dump(OUT, open("/home/claude/tk/lang_pairs.json", "w"))
print(OUT)
