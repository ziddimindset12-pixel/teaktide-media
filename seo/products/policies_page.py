import sys,re
sys.path.insert(0,'/home/claude/build'); sys.path.insert(0,'/home/claude/build/policies')
from newpage import make, register, sitemap
from content import POLICIES
import html as H
items=[("Supplier Code of Conduct","Teak-and-Tide-Supplier-Code-of-Conduct.pdf","The standards every supplier signs before its first order: child labour, forced labour, wages, safety, environment, subcontracting and business integrity.","/supplier-code-of-conduct/")]+[(p["title"],p["file"],p["short"],None) for p in POLICIES]
cards=''.join(f'''<li style="list-style:none;margin:0;padding:16px 18px;border:1px solid rgba(12,51,38,.12);border-radius:12px;background:#fff;display:grid;gap:6px"><strong style="color:#0c3326;font-size:1.02rem">{H.escape(t)}</strong><span style="color:#56655e;font-size:.95rem">{H.escape(s)}</span><span><a href="/{f}" target="_blank" rel="noopener" style="font-weight:600;color:#a8742c">Download PDF →</a>{f' · <a href="{w}">Read online</a>' if w else ''}</span></li>''' for t,f,s,w in items)
body=f'''<div style="margin:0 0 22px;padding:16px 18px;border-left:4px solid #a8742c;background:#fff;border-radius:8px;line-height:1.6"><strong>Short answer:</strong> These are the policies Teak &amp; Tide Sourcing follows in the work we do for buyers in India: our Supplier Code of Conduct and policies on child labour, forced labour, modern slavery, the environment, grievances, human rights due diligence, health and safety, and anti-bribery. Each one can be downloaded as a PDF and shared with your compliance team.</div>
<h2>Policies and downloads</h2>
<ul style="padding:0;display:grid;gap:12px;margin:0 0 26px">{cards}</ul>
<h2>How these policies work in practice</h2>
<p>Every supplier signs our <a href="/supplier-code-of-conduct/">Supplier Code of Conduct</a> before its first order. We check registrations, visit the unit or run a live video walk-through, and do not allow unapproved subcontracting. When a buyer needs it, we arrange an independent social audit such as amfori BSCI, SMETA, SA8000 or WRAP. Read more on <a href="/ethical-sourcing-india/">ethical sourcing in India</a> and <a href="/factory-audit-india/">factory audits</a>.</p>
<h2>Raise a concern</h2>
<p>Anyone, including workers at our suppliers, can raise a concern in confidence under our Grievance Mechanism Policy: <a href="mailto:hello@teakandtidesourcing.com">hello@teakandtidesourcing.com</a> or WhatsApp <a href="https://wa.me/917042367845" target="_blank" rel="noopener">+91 70423 67845</a>. You can write in English or Hindi and you do not have to give your name.</p>
<p>All policies are version 1.0, effective 1 January 2027, approved by Ashu Kumar Dhakre, Founder, and reviewed at least once a year.</p>'''
faqs=[("Do you have a Supplier Code of Conduct?","Yes. Every supplier we work with for a buyer signs our Supplier Code of Conduct before the first order. It is based on the ILO core labour standards, the ETI Base Code and Indian law."),
("Can I share these policies with my compliance team?","Yes. Each policy is a PDF you can download and share. If your company has its own supplier code, we can ask suppliers to follow it as well, and the stricter rule applies."),
("Do you publish a modern slavery statement?","Yes. We publish a voluntary Statement on Modern Slavery. As a small business we are not required to, but many of our buyers are, and they need to know what we do."),
("How can a factory worker report a problem?","Under our Grievance Mechanism Policy, anyone can write to hello@teakandtidesourcing.com or WhatsApp +91 70423 67845, in English or Hindi, with or without giving their name.")]
make('policies','lp-policies','Policies & Downloads: Code of Conduct, Child Labour, Modern Slavery | Teak & Tide Sourcing',
 'Download Teak & Tide Sourcing policies: Supplier Code of Conduct, child labour, forced labour, modern slavery statement, environment, grievance mechanism, human rights due diligence, health & safety and anti-bribery.',
 'Policies & downloads','Ethics & compliance','Policies and downloads',
 'Our Supplier Code of Conduct and company policies on labour, human rights, the environment and business integrity. Download any of them as a PDF.',
 body,faqs)
register('lp-policies','/policies/','Policies & Downloads | Teak & Tide Sourcing')
sitemap('/policies/')
print('ok')
