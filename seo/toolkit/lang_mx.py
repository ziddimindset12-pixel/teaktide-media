import sys, re; sys.path.insert(0, "/home/claude/tk")
from lang_common import *
PATH = "/es/importar-de-india-a-mexico/"
MX = "Hola%2C%20quiero%20importar%20productos%20de%20la%20India%20a%20M%C3%A9xico"
qs = [
 ("¿Existe un tratado de libre comercio entre México y la India?", "No. México no tiene un tratado de libre comercio con la India, por lo que las mercancías indias pagan el arancel general de la TIGIE. Desde el 1 de enero de 2026 ese arancel subió en 1,463 fracciones para países sin tratado."),
 ("¿Qué impuestos pago al importar de la India a México?", "En general el IGI (arancel) según la fracción, el DTA y el IVA del 16%. El IVA se calcula sobre el valor en aduana más el IGI y el DTA, y los contribuyentes pueden acreditarlo."),
 ("¿Necesito estar en el Padrón de Importadores?", "Sí. Para importar de forma comercial necesita RFC activo, e.firma vigente, buzón tributario validado, inscripción en el Padrón de Importadores y un agente aduanal. Algunos sectores, como textil, confección y calzado, requieren además el Padrón de Sectores Específicos."),
 ("¿Por qué puerto llega la mercancía de la India?", "Sobre todo por Manzanillo, en el Pacífico, y también por Lázaro Cárdenas, Veracruz y Altamira. El tiempo depende de la ruta y de los transbordos."),
]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/es/">Agente de compras en la India</a> / Importar a México</div><span class="eyebrow">Guía para compradores · México</span><h1>Cómo importar de la India a México: Padrón, aranceles 2026, IVA y NOM</h1><p>Qué registros necesita una empresa mexicana, cuánto pagará de impuestos y qué normas debe cumplir la mercancía india.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="meta">Por Ashu Kumar Dhakre</p>
    <p>México compra a la India hilados y telas de algodón, ropa y textiles para el hogar, especias, productos químicos, autopartes, artículos de piel y artesanías. La India no tiene un tratado de libre comercio con México, y en 2026 cambiaron los aranceles para los países sin tratado. Por eso conviene revisar el costo total antes de cerrar un pedido.</p>

    <h2>1. Registros que necesita en México</h2>
    <ul>
      <li><strong>RFC activo y e.firma vigente</strong> ante el SAT</li>
      <li><strong>Buzón tributario</strong> con sus medios de contacto validados</li>
      <li><strong>Padrón de Importadores:</strong> se tramita en el portal del SAT antes de la primera importación</li>
      <li><strong>Padrón de Importadores de Sectores Específicos:</strong> obligatorio para algunos sectores, entre ellos textil, confección y calzado</li>
      <li><strong>Agente aduanal:</strong> debe darle el encargo conferido para que presente el pedimento por usted</li>
    </ul>

    <h2>2. Aranceles: el cambio de 2026</h2>
    <p>Desde el 1 de enero de 2026 México aplica aranceles más altos a 1,463 fracciones arancelarias cuando la mercancía viene de países sin tratado de libre comercio, entre ellos la India. Las nuevas tasas van aproximadamente del 5% al 50% según el producto. Los sectores afectados incluyen textil y confección, calzado, artículos de piel, muebles, autos y autopartes, aluminio, vidrio, cosméticos y papel y cartón.</p>
    <p>Muchas materias primas, como varias especias e insumos industriales, no están en esa lista, pero no lo dé por hecho: busque la fracción exacta de su producto en la TIGIE y pida a su agente aduanal que confirme la tasa antes de cotizar a su cliente. Si un mismo producto se puede comprar en un país con tratado, compare el costo total, no solo el precio de fábrica.</p>

    <h2>3. Impuestos al importar</h2>
    <ul>
      <li><strong>IGI (impuesto general de importación):</strong> la tasa de la fracción, sobre el valor en aduana</li>
      <li><strong>DTA (derecho de trámite aduanero):</strong> en general 8 al millar del valor en aduana en importaciones definitivas</li>
      <li><strong>IVA del 16%:</strong> sobre el valor en aduana más el IGI y el DTA. Las empresas lo acreditan en su declaración</li>
    </ul>
    <p><strong>Ejemplo sencillo</strong> con una tasa de IGI de ejemplo del 15% (revise la tasa real de su fracción):</p>
    <ul>
      <li>Valor en aduana (mercancía, flete y seguro): <strong>MXN 200,000</strong></li>
      <li>IGI al 15%: <strong>MXN 30,000</strong></li>
      <li>DTA al 0.8%: <strong>MXN 1,600</strong></li>
      <li>IVA al 16% sobre MXN 231,600: <strong>MXN 37,056</strong> (acreditable)</li>
      <li>Más honorarios del agente aduanal, maniobras en puerto y flete nacional</li>
    </ul>

    <h2>4. Normas y permisos (NOM, COFEPRIS, SENASICA)</h2>
    <ul>
      <li><strong>Etiquetado en español:</strong> los productos de consumo deben cumplir la NOM de etiquetado que les corresponda, por ejemplo la NOM-050 para información comercial general, la NOM-004 para textiles y ropa, la NOM-020 para artículos de piel y calzado y la NOM-051 para alimentos, con sus sellos de advertencia.</li>
      <li><strong>Alimentos, especias y cosméticos:</strong> COFEPRIS regula su importación y su etiquetado. Pida al proveedor análisis de laboratorio de su lote.</li>
      <li><strong>Productos vegetales:</strong> especias, semillas, granos y algunos productos de madera deben cumplir los requisitos fitosanitarios de SENASICA. Revíselos antes de embarcar, porque cambian según el producto y el país de origen.</li>
      <li><strong>Embalaje de madera:</strong> tarimas y cajas deben cumplir la norma internacional ISPM 15.</li>
    </ul>
    <p>Acuerde con el proveedor indio quién imprime las etiquetas y en qué momento. Muchos importadores las colocan en la India antes del embarque para no perder tiempo en México.</p>

    <h2>5. Documentos</h2>
    <ul>
      <li>Factura comercial con descripción clara, cantidad, valor e Incoterm</li>
      <li>Lista de empaque</li>
      <li>Conocimiento de embarque (B/L) o guía aérea</li>
      <li>Certificado de origen, aunque no haya tratado, porque el origen determina el arancel</li>
      <li>Certificado fitosanitario o sanitario cuando el producto lo requiera</li>
    </ul>
    <p>Nuestra <a href="/import-documents-checklist/">lista de documentos de importación</a> (en inglés) arma la lista completa para su producto.</p>

    <h2>6. Transporte de la India a México</h2>
    <p>La mayor parte de la carga llega por <strong>Manzanillo</strong>, el principal puerto del Pacífico y el más cercano a Guadalajara y al centro del país. También se usan <strong>Lázaro Cárdenas</strong>, <strong>Veracruz</strong> y <strong>Altamira</strong> en el Golfo. No hay muchas rutas directas: la carga suele salir de Nhava Sheva, Mundra o Chennai y hacer transbordo en un puerto de Asia o del Mediterráneo, así que cuente con varias semanas de tránsito. El flete aéreo a la Ciudad de México conviene para muestras y pedidos urgentes.</p>

    <h2>7. Verifique al proveedor antes de pagar</h2>
    <p>Confirme el registro GST y el código de importador-exportador (IEC) del proveedor, pida una videollamada en vivo desde la fábrica, apruebe una muestra de preproducción y pague el saldo solo después de una inspección antes del embarque. Para productos alcanzados por los nuevos aranceles, pida también que el proveedor revise con usted la fracción arancelaria antes de producir.</p>

    <h2>Errores comunes</h2>
    <ul>
      <li>Cotizar al cliente sin revisar la nueva tasa de 2026 de la fracción</li>
      <li>No estar inscrito en el Padrón de Sectores Específicos para textiles o calzado</li>
      <li>Mercancía sin etiqueta NOM en español al llegar a la aduana</li>
      <li>Tarimas de madera sin el sello ISPM 15</li>
      <li>Pagar el 100% antes de inspeccionar</li>
    </ul>

    <p style="font-size:14px;color:#56655e">Herramientas gratuitas (en inglés): <a href="/hs-code-finder-india/">buscador de códigos HS</a> · <a href="/free-tools/">calculadora de costo total</a> · <a href="/aql-calculator/">calculadora AQL</a> · <a href="/order-timeline-planner/">planificador de plazos</a></p>
    <p>Lea también: <a href="/es/importar-de-india-a-espana/">Cómo importar de la India a España</a></p>
    {cta_es(MX)}
    %FAQ%
  </div></section>"""
r = page(PATH, "es-mexico", "es", "Cómo importar de la India a México (2026) | Teak & Tide",
 "Guía para importar de la India a México: Padrón de Importadores, aranceles 2026 para países sin tratado, IGI, DTA, IVA 16%, NOM y puertos.",
 "/sourcing-agent-in-india/", body, qs, "Importar de la India a México", "Cómo importar de la India a México: Padrón, aranceles 2026, IVA y NOM")
# No English twin: replace hreflang cluster with Spanish (Mexico) self-reference only
f = ROOT / PATH.strip("/") / "index.html"
t = f.read_text()
t = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">', '', t)
t = t.replace(f'<link rel="canonical" href="{BASE}{PATH}">', f'<link rel="canonical" href="{BASE}{PATH}"><link rel="alternate" hreflang="es-MX" href="{BASE}{PATH}">', 1)
f.write_text(t)
print(r)
