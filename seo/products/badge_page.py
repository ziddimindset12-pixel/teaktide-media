import sys,html as H
sys.path.insert(0,'/home/claude/build')
from newpage import make, register, sitemap
code='<a href="https://teakandtidesourcing.com/" target="_blank" rel="noopener" title="Registered supplier of Teak &amp; Tide Sourcing, India"><img src="https://teakandtidesourcing.com/assets/badge/registered-supplier.png" alt="Registered supplier – Teak &amp; Tide Sourcing, India" width="240" height="84" loading="lazy"></a>'
body=f'''<div style="margin:0 0 22px;padding:16px 18px;border-left:4px solid #a8742c;background:#fff;border-radius:8px;line-height:1.6"><strong>Short answer:</strong> Indian manufacturers and exporters who have registered with Teak &amp; Tide Sourcing and signed our Supplier Code of Conduct can show this badge on their own website. It tells overseas buyers that the company is part of our registered supplier network.</div>
<p><img src="/assets/badge/registered-supplier.png" alt="Registered supplier – Teak &amp; Tide Sourcing, India" width="240" height="84"></p>
<h2>Who can use the badge</h2>
<ul><li>Companies that have filled in our <a href="/supplier-registration/">supplier registration</a>, and</li><li>have signed and returned the acknowledgement page of our <a href="/supplier-code-of-conduct/">Supplier Code of Conduct</a> (<a href="/Teak-and-Tide-Supplier-Code-of-Conduct.pdf" target="_blank" rel="noopener">PDF</a>).</li></ul>
<p>The badge means "registered supplier". It is not a certificate, an audit result or a guarantee of orders, and it must not be described as one. Each buyer order still goes through our normal checks, samples and inspection.</p>
<h2>How to add it to your website</h2>
<p>Copy this code and paste it into your website (for example in the footer, the "About us" page or the certificates section):</p>
<pre style="white-space:pre-wrap;word-break:break-all;background:#f6f3ec;padding:14px;border-radius:8px;font-size:13px">{H.escape(code)}</pre>
<p>If your website builder does not accept code, upload the image and link it to <code>https://teakandtidesourcing.com/</code>. Need help? Write to <a href="mailto:hello@teakandtidesourcing.com">hello@teakandtidesourcing.com</a> or WhatsApp <a href="https://wa.me/917042367845" target="_blank" rel="noopener">+91 70423 67845</a>.</p>
<h2>Rules</h2>
<ul><li>Use the badge only while you remain a registered supplier who follows the Code.</li><li>Do not change the badge or its wording.</li><li>We may ask you to remove it if the Code is broken.</li></ul>'''
make('supplier-badge','lp-supplier-badge','Registered Supplier Badge | Teak & Tide Sourcing, India','Badge for Indian manufacturers and exporters registered with Teak & Tide Sourcing who have signed our Supplier Code of Conduct.','Supplier badge','For Indian suppliers','Registered supplier badge','For Indian manufacturers and exporters in our registered supplier network.',body,[])
register('lp-supplier-badge','/supplier-badge/','Registered Supplier Badge | Teak & Tide Sourcing')
print('ok')
