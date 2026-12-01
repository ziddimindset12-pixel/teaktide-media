C = {}

EU_DOCS = """
    <h2>Documents for an EU import</h2>
    <ul>
      <li><strong>Commercial invoice:</strong> with the Incoterm, the product description and the HS code</li>
      <li><strong>Packing list:</strong> carton count, net and gross weights and dimensions</li>
      <li><strong>Bill of lading or air waybill</strong></li>
      <li><strong>Proof of origin:</strong> for GSP rates, the Indian exporter must be registered in the EU's REX system and put a statement on origin on the invoice</li>
      <li><strong>Lab reports and certificates:</strong> for food, spices, leather and textiles where your product rules require them</li>
      <li><strong>Phytosanitary certificate:</strong> for plant products and some wooden goods</li>
    </ul>
    <p>Our <a href="/import-documents-checklist/">import documents checklist</a> builds the full list for your product and country.</p>
"""

C["import-from-india-to-spain"] = dict(read=10, html=EU_DOCS + """
    <h2>Worked example: landed cost of cotton clothing</h2>
    <p>Here is a simple example for a shipment of cotton T-shirts to Valencia, with round numbers. Check the real rates for your product before you quote.</p>
    <ul>
      <li>Customs value (goods plus freight and insurance to the EU border): <strong>€10,000</strong></li>
      <li>EU duty at 12%: <strong>€1,200</strong></li>
      <li>IVA at 21% on €11,200: <strong>€2,352</strong> (recoverable if you are VAT registered)</li>
      <li>Plus port charges, customs agent fees and delivery to your warehouse</li>
    </ul>
    <p>For a VAT-registered business, the real cost is about €11,200 plus local charges, because the IVA comes back on the VAT return. Run your own numbers in the <a href="/free-tools/">landed cost calculator</a> or the <a href="/incoterms-cost-comparison/">Incoterms cost comparison</a>.</p>

    <h2>What Spanish buyers often source from India</h2>
    <ul>
      <li><a href="/textiles/">Cotton clothing, home textiles</a> and <a href="/blog/rug-dhurrie-manufacturers-india/">rugs</a></li>
      <li><a href="/leather-goods/">Leather bags, wallets and footwear</a></li>
      <li><a href="/spices/">Spices</a>, including paprika and chilli for Spanish food factories</li>
      <li><a href="/handicrafts/">Home décor and handicrafts</a> for gift and interior shops</li>
    </ul>

    <h2>Common mistakes</h2>
    <ul>
      <li>Shipping to the Canary Islands with mainland Spain paperwork</li>
      <li>Not checking whether the Indian exporter is registered in REX, so the GSP rate cannot be claimed</li>
      <li>Missing Spanish-language labels, which delays sale after clearance</li>
      <li>Paying the full amount before an inspection</li>
    </ul>
""", faq=[
 ("How much does it cost to import clothing from India to Spain?", "As a simple example, on a customs value of 10,000 euros, EU duty at 12% adds 1,200 euros and IVA at 21% adds 2,352 euros, which VAT-registered businesses recover. Port and agent fees come on top."),
 ("Which documents do I need to import from India to Spain?", "A commercial invoice, packing list, bill of lading or air waybill, proof of origin if you claim a lower rate, and any lab reports or certificates your product rules require."),
])

C["import-from-india-to-italy"] = dict(read=10, html=EU_DOCS + """
    <h2>Worked example: landed cost of cotton bed linen</h2>
    <p>A simple example for cotton bed linen shipped to Genoa, with round numbers. Check the real rate for your product code.</p>
    <ul>
      <li>Customs value (goods plus freight and insurance to the EU border): <strong>€10,000</strong></li>
      <li>EU duty at 12%: <strong>€1,200</strong></li>
      <li>IVA at 22% on €11,200: <strong>€2,464</strong> (recoverable for VAT-registered businesses)</li>
      <li>Plus port charges, customs broker fees and trucking to your warehouse</li>
    </ul>
    <p>Compare delivery terms in the <a href="/incoterms-cost-comparison/">Incoterms cost comparison</a> and run the numbers in the <a href="/free-tools/">landed cost calculator</a>.</p>

    <h2>What Italian buyers often source from India</h2>
    <ul>
      <li><a href="/textiles/">Yarn, fabrics, home linen and clothing</a></li>
      <li><a href="/leather-goods/">Finished leather, leather goods</a> and <a href="/blog/leather-shoe-manufacturers-india/">footwear and shoe uppers</a></li>
      <li><a href="/spices/">Spices</a> and <a href="/blog/basmati-rice-exporters-india/">basmati rice</a></li>
      <li><a href="/handicrafts/">Home décor</a>, <a href="/blog/brass-handicrafts-moradabad/">brass</a> and <a href="/blog/wooden-handicraft-manufacturers-india/">wooden items</a></li>
    </ul>

    <h2>Common mistakes</h2>
    <ul>
      <li>Putting "Made in Italy" or Italian flags on goods made in India</li>
      <li>Forgetting that the Indian exporter needs REX registration for GSP rates</li>
      <li>No Italian label on consumer goods</li>
      <li>No chemical test report for leather and textiles before the goods ship</li>
    </ul>
""", faq=[
 ("How much does it cost to import bed linen from India to Italy?", "As a simple example, on a customs value of 10,000 euros, EU duty at 12% adds 1,200 euros and IVA at 22% adds 2,464 euros, which VAT-registered businesses recover. Port and broker fees come on top."),
 ("Which documents do I need to import from India to Italy?", "A commercial invoice, packing list, bill of lading or air waybill, proof of origin if you claim a lower rate, and any certificates or lab reports your product needs."),
])

C["import-from-india-to-france"] = dict(read=10, html=EU_DOCS + """
    <h2>Worked example: landed cost of home linen</h2>
    <p>A simple example for cotton cushion covers and table linen shipped to Le Havre, with round numbers.</p>
    <ul>
      <li>Customs value (goods plus freight and insurance to the EU border): <strong>€10,000</strong></li>
      <li>EU duty at 12%: <strong>€1,200</strong></li>
      <li>TVA at 20% on €11,200: <strong>€2,240</strong>, declared on your VAT return under autoliquidation, so there is no cash outlay at the border</li>
      <li>Plus port charges, customs representative fees and delivery</li>
    </ul>
    <p>Try the numbers for your own product in the <a href="/free-tools/">landed cost calculator</a>.</p>

    <h2>What French buyers often source from India</h2>
    <ul>
      <li><a href="/textiles/">Home linen, cotton clothing</a> and <a href="/blog/rug-dhurrie-manufacturers-india/">rugs and dhurries</a></li>
      <li><a href="/leather-goods/">Leather bags and small leather goods</a></li>
      <li><a href="/handicrafts/">Décor, brass, wood and gift items</a></li>
      <li><a href="/spices/">Spices</a> and tea</li>
    </ul>

    <h2>Common mistakes</h2>
    <ul>
      <li>Labels or instructions only in English</li>
      <li>Forgetting French packaging and recycling rules (Triman logo and sorting information)</li>
      <li>Treating Réunion or Martinique like mainland France</li>
      <li>Ordering before checking whether the exporter is registered in REX</li>
    </ul>
""", faq=[
 ("How much does it cost to import home linen from India to France?", "As a simple example, on a customs value of 10,000 euros, EU duty at 12% adds 1,200 euros and TVA at 20% adds 2,240 euros, which VAT-registered businesses declare on their return instead of paying at the border."),
 ("Which documents do I need to import from India to France?", "A commercial invoice, packing list, bill of lading or air waybill, proof of origin if you claim a lower rate, and the certificates or lab reports your product needs."),
])

C["import-from-india-to-malaysia"] = dict(read=10, html="""
    <h2>Documents you will need</h2>
    <ul>
      <li><strong>Commercial invoice and packing list</strong></li>
      <li><strong>Bill of lading or air waybill</strong></li>
      <li><strong>Certificate of origin</strong> under AIFTA (Form AI) or MICECA, if you claim a lower duty rate</li>
      <li><strong>Import permit</strong> for controlled goods, issued before the goods arrive</li>
      <li><strong>Phytosanitary or health certificate</strong> for plant and food products, and MAQIS clearance where required</li>
      <li><strong>Halal certificate</strong> for meat and for products with a halal claim</li>
    </ul>
    <p>Build the full list in our <a href="/import-documents-checklist/">import documents checklist</a>.</p>

    <h2>How to work out the landed cost</h2>
    <p>Malaysia charges import duty on the customs value, and sales tax on the value plus duty. A simple way to estimate:</p>
    <ol>
      <li>Start with the CIF value: goods plus freight and insurance to Port Klang</li>
      <li>Add import duty at the rate for your product code, or the AIFTA or MICECA rate if you have the right certificate of origin</li>
      <li>Add sales tax at 5% or 10% on the CIF value plus duty, unless the item is exempt</li>
      <li>Add port charges, forwarding agent fees and local delivery</li>
    </ol>
    <p>Our <a href="/free-tools/">landed cost calculator</a> and <a href="/import-duty-checker/">import duty checker</a> help with the estimate.</p>

    <h2>What Malaysian buyers often source from India</h2>
    <ul>
      <li><a href="/spices/">Spices</a> and spice mixes for food factories and Indian restaurants</li>
      <li><a href="/textiles/">Sarees, fabrics and clothing</a>, including festival wear for Deepavali</li>
      <li><a href="/handicrafts/">Brass, pooja items and décor</a> and <a href="/blog/incense-stick-manufacturers-india/">incense sticks</a></li>
      <li><a href="/agricultural-products/">Food and agricultural products</a></li>
    </ul>
    <p>For Deepavali stock, order early. Indian factories are also busy before Diwali, so check the <a href="/india-holiday-calendar/">India holiday calendar</a> and plan with the <a href="/order-timeline-planner/">order timeline planner</a>.</p>

    <h2>Common mistakes</h2>
    <ul>
      <li>Shipping before the import permit is issued</li>
      <li>A certificate of origin with a wrong HS code or description, so the lower rate is refused</li>
      <li>Trying to import rice directly instead of through BERNAS</li>
      <li>Food labels without Bahasa Malaysia</li>
    </ul>
""", faq=[
 ("Which documents do I need to import from India to Malaysia?", "A commercial invoice, packing list, bill of lading or air waybill, a certificate of origin under AIFTA or MICECA if you claim a lower rate, and any import permit, phytosanitary, health or halal certificate your product needs."),
 ("How is the landed cost calculated in Malaysia?", "Import duty is charged on the CIF value, and sales tax at 5% or 10% on the value plus duty unless the item is exempt. Add port, agent and delivery charges on top."),
])

C["import-from-india-to-qatar"] = dict(read=9, html="""
    <h2>Worked example: duty on a shipment from India</h2>
    <p>A simple example for a container of ceramic tiles or furniture shipped to Hamad Port, with round numbers:</p>
    <ul>
      <li>CIF value (goods plus freight and insurance to Qatar): <strong>QAR 100,000</strong></li>
      <li>Customs duty at 5%: <strong>QAR 5,000</strong></li>
      <li>No import VAT</li>
      <li>Plus document legalisation fees, port charges, clearing agent fees and delivery</li>
    </ul>
    <p>For duty-free basic foods, you pay no duty but still pay the port, clearance and inspection costs. Check your own product in the <a href="/import-duty-checker/">import duty checker</a> and the <a href="/free-tools/">landed cost calculator</a>.</p>

    <h2>What Qatari buyers often source from India</h2>
    <ul>
      <li><a href="/blog/basmati-rice-exporters-india/">Basmati rice</a>, <a href="/spices/">spices</a> and <a href="/agricultural-products/">fresh and dry food products</a></li>
      <li><a href="/textiles/">Fabrics, uniforms and home textiles</a></li>
      <li><a href="/handicrafts/">Furniture, décor and handicrafts</a> for homes, hotels and offices</li>
      <li>Building materials such as ceramic tiles, granite and marble</li>
    </ul>

    <h2>Timing around Ramadan</h2>
    <p>Demand for rice, spices, dates and food products rises sharply before Ramadan. Ships and ports are also busier then. Order early enough that goods reach Qatar a few weeks before Ramadan starts, and check Indian festival dates such as Diwali that can slow production. Our <a href="/order-timeline-planner/">order timeline planner</a> helps you work back from the date you need stock.</p>

    <h2>Common mistakes</h2>
    <ul>
      <li>Invoice or certificate of origin not legalised, so the goods wait at the port</li>
      <li>Food labels without Arabic, or too little shelf life left on arrival</li>
      <li>Meat or poultry from a plant that is not approved</li>
      <li>Quoting a customer before checking whether the product has a special duty rate</li>
    </ul>
""", faq=[
 ("How much duty do I pay on goods from India to Qatar?", "Most goods pay 5% customs duty on the CIF value, so a shipment with a CIF value of QAR 100,000 pays about QAR 5,000. Many basic foods are duty-free, and there is no import VAT."),
 ("When should I order food products from India for Ramadan in Qatar?", "Order early enough that the goods arrive a few weeks before Ramadan, because demand and port traffic rise sharply before it starts."),
])

C["import-from-india-to-new-zealand"] = dict(read=9, html="""
    <h2>Documents you will need</h2>
    <ul>
      <li><strong>Commercial invoice and packing list</strong></li>
      <li><strong>Bill of lading or air waybill</strong></li>
      <li><strong>Proof of origin</strong> under the India–New Zealand FTA, to claim duty-free entry</li>
      <li><strong>Fumigation or treatment certificate</strong> for wooden goods and some plant products</li>
      <li><strong>Phytosanitary certificate</strong> where the Import Health Standard asks for one</li>
      <li><strong>Packing declaration</strong> confirming the type of packing and pallets used</li>
    </ul>
    <p>Our <a href="/import-documents-checklist/">import documents checklist</a> builds the full list for your product.</p>

    <h2>Worked example: landed cost</h2>
    <p>A simple example for a shipment of cotton home textiles with round numbers:</p>
    <ul>
      <li>Value of goods plus freight and insurance: <strong>NZ$20,000</strong></li>
      <li>Duty: <strong>NZ$0</strong> with valid proof of origin under the FTA</li>
      <li>GST at 15%: <strong>NZ$3,000</strong> (GST-registered businesses can claim it back)</li>
      <li>Plus customs and biosecurity fees, broker fees, port charges and delivery</li>
    </ul>
    <p>Check your figures in the <a href="/free-tools/">landed cost calculator</a> and your rate in the <a href="/import-duty-checker/">import duty checker</a>.</p>

    <h2>What New Zealand buyers often source from India</h2>
    <ul>
      <li><a href="/textiles/">Clothing, home textiles</a> and <a href="/blog/rug-dhurrie-manufacturers-india/">rugs</a></li>
      <li><a href="/spices/">Spices</a>, <a href="/blog/basmati-rice-exporters-india/">rice</a> and tea</li>
      <li><a href="/handicrafts/">Furniture, décor and handicrafts</a>, with careful treatment for biosecurity</li>
      <li><a href="/leather-goods/">Leather goods</a> and jewellery</li>
    </ul>

    <h2>Common mistakes</h2>
    <ul>
      <li>Untreated wooden pallets or crates</li>
      <li>Bark or soil left on wooden products</li>
      <li>No proof of origin, so duty-free entry under the FTA is lost</li>
      <li>Ordering food or plant products before checking the Import Health Standard</li>
    </ul>
""", faq=[
 ("Which documents do I need to import from India to New Zealand?", "A commercial invoice, packing list, bill of lading or air waybill, proof of origin to claim the FTA rate, and any fumigation, treatment or phytosanitary certificate the Import Health Standard requires."),
 ("Do goods from India pay duty in New Zealand?", "Under the India–New Zealand FTA, in force since 20 October 2026, Indian goods that meet the rules of origin enter duty-free with valid proof of origin. GST at 15% still applies."),
])
