import sys; sys.path.insert(0,'/home/claude/build')
from newpage import make, register, sitemap
def card(kind,date,title,src,url,note=''):
    return f'''<li style="list-style:none;margin:0 0 12px;padding:14px 16px;border:1px solid rgba(12,51,38,.12);border-radius:12px;background:#fff"><span style="display:block;font-size:12px;letter-spacing:.08em;color:#a8742c;font-weight:600">{kind} · {date}</span><a href="{url}" target="_blank" rel="noopener" style="font-weight:600;color:#0c3326">{title}</a><span style="display:block;font-size:14px;color:#56655e">{src}{(' · '+note) if note else ''}</span></li>'''
items=[
 card('PRESS RELEASE','28 Dec 2026','India Exported US$ 441.7 Billion of Goods in FY 2025-26: New Free Table Shows What the World Buys from India','openPR','https://www.openpr.com/news/4724770.html'),
 card('PRESS RELEASE','28 Dec 2026','Teak &amp; Tide Sourcing Launches Partner Program for Sourcing Agents and Publishes India Export Data','PRLog','https://www.prlog.org/13192463'),
]
data=[
 card('ORIGINAL DATA','Dec 2026','India merchandise exports by product group, FY 2024-25 and FY 2025-26 (official DGCI&amp;S figures)','teakandtidesourcing.com','/india-export-data-2025-26/','free table, chart and CSV'),
 card('OPEN DATASET','Dec 2026','India Exports by Product Group 2024-25 &amp; 2025-26','Kaggle','https://www.kaggle.com/datasets/ashukumardhakre/india-exports-by-product-group-2024-25-and-2025-26','CC BY 4.0'),
 card('GUIDE','Dec 2026','EU–India FTA: EU duty on Indian goods, line by line','teakandtidesourcing.com','/blog/eu-india-fta-duty-cuts/','from the EU tariff schedule'),
]
profiles=[
 card('COMPANY PROFILE','','Teak &amp; Tide Sourcing','Crunchbase','https://www.crunchbase.com/organization/teak-tide-sourcing'),
 card('COMPANY PROFILE','','Teak &amp; Tide Sourcing (Q143239932)','Wikidata','https://www.wikidata.org/wiki/Q143239932'),
]
body=f'''    <div style="margin:0 0 22px;padding:14px 18px;border-left:4px solid #c4924a;background:#faf7f0;border-radius:8px"><strong>For journalists and editors:</strong> Teak &amp; Tide Sourcing is a buying agent in India for overseas importers. Our founder, Ashu Kumar Dhakre, can give a short written comment on sourcing from India, India's exports, trade deals (EU–India FTA, India–UK CETA, US tariffs) and supplier checks. Write to <a href="mailto:hello@teakandtidesourcing.com">hello@teakandtidesourcing.com</a>.</div>
    <h2>Press releases</h2>
    <!-- PRESS:releases --><ul style="padding:0">{''.join(items)}</ul>
    <h2>Original data and research</h2>
    <p>Free to use with a link to the source page.</p>
    <!-- PRESS:data --><ul style="padding:0">{''.join(data)}</ul>
    <h2>Company profiles</h2>
    <!-- PRESS:profiles --><ul style="padding:0">{''.join(profiles)}</ul>
    <h2>Media kit</h2>
    <ul>
      <li><a href="/Teak-and-Tide-Company-Profile.pdf" target="_blank" rel="noopener">Company profile (PDF)</a></li>
      <li><a href="/logo.webp" target="_blank" rel="noopener">Logo (WebP)</a></li>
      <li><a href="/Teak-and-Tide-Supplier-Code-of-Conduct.pdf" target="_blank" rel="noopener">Supplier Code of Conduct (PDF)</a></li>
    </ul>
    <h3>About Teak &amp; Tide Sourcing</h3>
    <p>Teak &amp; Tide Sourcing is a buying and sourcing agent based in India. It helps overseas brands, importers and retailers find and check Indian manufacturers, manage samples and production, inspect goods before shipment and coordinate export documents. Categories include spices, herbs, dry fruits, rice and pulses, home textiles and rugs, apparel, leather goods, handicrafts and, through licensed GMP manufacturers, pharmaceuticals. The business is registered under Udyam (MSME) as UDYAM-DL-05-0017529.</p>
    <h3>About the founder</h3>
    <p>Ashu Kumar Dhakre is the founder of Teak &amp; Tide Sourcing. He grew up in a family that has worked in Indian agricultural trade for about 30 years and studied at Delhi University. He writes about sourcing from India, Indian export data and trade agreements on the <a href="/blog/">Teak &amp; Tide buyer guides</a>.</p>
    <h2>Press contact</h2>
    <p>Email <a href="mailto:hello@teakandtidesourcing.com">hello@teakandtidesourcing.com</a> or WhatsApp <a href="https://wa.me/917042367845" target="_blank" rel="noopener">+91 70423 67845</a>. We reply within one working day. Comments are given in writing.</p>'''
faqs=[("Can I quote Teak & Tide in an article?","Yes. Email hello@teakandtidesourcing.com with your question and deadline, and our founder will send a short written comment."),
("Can I use your India export data?","Yes. The data comes from official DGCI&S figures. You are welcome to use it with a link to our data page as the source.")]
make('press','lp-press','Press & Media | Teak & Tide Sourcing, India',
 'Press releases, original India export data, company profiles and media kit for Teak & Tide Sourcing, a buying agent in India. Press contact for written expert comment.',
 'Press & media','Press & media','Press and media',
 'Press releases, our original data, company profiles and a media kit. Journalists can ask for a written comment on sourcing from India.',
 body,faqs)
register('lp-press','/press/','Press & Media | Teak & Tide Sourcing, India')
sitemap('/press/')
print('ok')
