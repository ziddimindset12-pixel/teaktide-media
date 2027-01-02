import sys; sys.path.insert(0,'/home/claude/build')
from newpage import make, register, sitemap
from coc_content import SECTIONS
body=['''    <div style="margin:0 0 22px;padding:14px 18px;border-left:4px solid #c4924a;background:#faf7f0;border-radius:8px"><strong>Short answer:</strong> every supplier we work with in India agrees to this Code before production starts. It covers child labour, forced labour, wages and hours, health and safety, environment, subcontracting and business integrity. It is based on the ILO core labour standards, the ETI Base Code and Indian law.</div>
    <p>Buyers in Europe, the UK, the USA and beyond are responsible for how their products are made. This Code sets the minimum standards we expect from every manufacturer, workshop and exporter we work with on behalf of our buyers. Where Indian law, the buyer's own code or this Code cover the same issue, the supplier must follow the strictest one.</p>
    <p><a class="btn btn-gold" href="/Teak-and-Tide-Supplier-Code-of-Conduct.pdf" download target="_blank" rel="noopener">Download the Code (PDF)</a></p>
    <h2>Who this Code applies to</h2>
    <p>It applies to every supplier, factory, workshop, artisan group and subcontractor that makes, finishes or packs goods for an order we manage, and to their managers and workers. Suppliers must share it with any approved subcontractor and explain it to workers in a language they understand.</p>
    <h2>Our standards</h2>''']
for h,items in SECTIONS:
    body.append(f'    <h3>{h}</h3>\n    <ul>'+''.join(f'<li>{x}</li>' for x in items)+'</ul>')
body.append('''    <h2>How we check</h2>
    <ul>
      <li><strong>Before the first order:</strong> we check registrations (GST, IEC, Udyam or factory licence where relevant) and certificates, and we visit the unit or run a live video walk-through.</li>
      <li><strong>During production:</strong> our in-process and pre-shipment inspections also note visible issues such as blocked exits, missing protective equipment or unapproved subcontracting.</li>
      <li><strong>Third-party audits:</strong> when a buyer needs one, we arrange a recognised social audit or certification check, such as amfori BSCI, SMETA (Sedex), SA8000 or WRAP, with an approved audit firm.</li>
      <li><strong>Records:</strong> suppliers keep age, attendance, wage and accident records and show them when asked.</li>
    </ul>
    <h2>If a supplier does not meet the Code</h2>
    <p>For most issues we agree a written corrective action plan with clear dates, and we check that it is done. Some issues mean we stop working with the supplier on our buyers' orders: child labour that is hidden or not corrected, forced or bonded labour, serious threats to life (such as locked fire exits), bribery, or false certificates and documents.</p>
    <h2>Raising a concern</h2>
    <p>Workers, suppliers, buyers or anyone else can report a concern about a supplier we work with by writing to <a href="mailto:hello@teakandtidesourcing.com">hello@teakandtidesourcing.com</a>. We treat reports in confidence and do not allow anyone to be punished for raising a concern in good faith.</p>
    <h2>Supplier acknowledgement</h2>
    <p>Each supplier signs the acknowledgement page in the PDF before its first order with us. We review this Code at least once a year. Related: <a href="/ethical-sourcing-india/">ethical sourcing in India</a>, <a href="/factory-audit-india/">factory audits</a>, <a href="/supplier-audit-checklist/">supplier audit checklist</a> and <a href="/supplier-registration/">supplier registration</a>.</p>
    <p style="font-size:14px;color:#56655e">Version 1.0 · Effective 1 January 2027 · Teak &amp; Tide Sourcing, India</p>''')
faqs=[("Do all your suppliers sign this Code?","Yes. Every supplier signs the acknowledgement page before its first order with us, and must share the Code with any subcontractor we approve."),
("Is this the same as a social audit?","No. The Code sets the rules; an audit checks them. When a buyer needs it, we arrange a recognised audit such as amfori BSCI, SMETA, SA8000 or WRAP with an approved audit firm."),
("Can our company's own supplier code be used instead?","Yes. If you have your own code, we share it with the supplier as well. Where two codes cover the same point, the stricter rule applies."),
("What happens if child labour is found?","The child is removed from work safely and supported back into school, and we agree corrective steps with the supplier. If it is hidden or not corrected, we stop working with that supplier on our buyers' orders.")]
make('supplier-code-of-conduct','lp-supplier-coc','Supplier Code of Conduct | Teak & Tide Sourcing, India',
 'Teak & Tide Sourcing Supplier Code of Conduct: child labour, forced labour, wages, safety, environment and subcontracting rules every Indian supplier signs.',
 'Supplier Code of Conduct','Ethics & compliance','Supplier Code of Conduct',
 'The rules every supplier we work with in India agrees to, based on the ILO core labour standards, the ETI Base Code and Indian law.',
 '\n'.join(body),faqs,
 img='https://images.pexels.com/photos/40540925/pexels-photo-40540925/free-photo-of-expansive-cotton-field-in-full-bloom.jpeg?auto=compress&cs=tinysrgb&w=1600',img_alt='Cotton field in India')
register('lp-supplier-coc','/supplier-code-of-conduct/','Supplier Code of Conduct | Teak & Tide Sourcing, India')
sitemap('/supplier-code-of-conduct/')
print('done')
