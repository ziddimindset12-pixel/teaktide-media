import re, json
p='/home/claude/site/blog/how-to-choose-a-sourcing-agent-in-india/index.html'; t=open(p,encoding='utf-8').read()
TOC=[('no-single-best','There is no single "best" agent'),('types','Agent, buying house or trader?'),('checklist','10-point checklist'),('fees','How sourcing agents charge'),('red-flags','Red flags'),('questions','Questions to send before you hire'),('test','Test with a small first order'),('our-answers','How we answer these questions'),('faq','FAQ')]
toc='<nav class="toc-box" aria-label="Table of contents" style="margin:0 0 26px;padding:14px 18px;border:1px solid rgba(12,51,38,.14);border-radius:10px;background:#fff;line-height:1.7"><strong style="display:block;color:#0c3326;margin-bottom:4px">Table of contents</strong><ol style="margin:0;padding-left:20px">'+''.join(f'<li><a href="#{a}">{b}</a></li>' for a,b in TOC)+'</ol></nav>'
CHECK=[
("Who pays the agent?","Ask in writing whether the agent takes any commission from suppliers. An agent paid only by you has every reason to negotiate for you. An agent paid by factories is pulled the other way, and the cost usually ends up in your unit price."),
("Do they search fresh for your product?","Some agents offer the same few factories to every buyer. Ask how they will find suppliers for your exact product, quantity and certificates, and how many options they usually compare."),
("Can you check the supplier?","A good agent can share supplier details, documents and a factory visit or live video walk-through when you need them. An agent who refuses every check makes it hard to trust quality, certificates and claims of capacity."),
("Do they know your category?","Spices, leather, home textiles and pharmaceuticals need very different checks: pesticide residues and moisture for spices, hide grade and stitching for leather, GSM and shrinkage for towels, GMP and dossiers for medicines. Ask which products they have handled and what they test for."),
("How do they check quality?","Ask what they inspect, when and to which standard. A clear answer covers sample approval, a check during production and a pre-shipment inspection using AQL sampling (ISO 2859-1), with a written report and photos before you pay the balance."),
("Are they on the ground where your goods are made?","India's products come from clusters spread across thousands of kilometres. Ask how they reach the factory: their own visits, local partners or a third-party inspector, and how quickly they can be there if something goes wrong."),
("Can they speak the suppliers' language?","Many Indian manufacturers prefer Hindi or a regional language. An agent who can negotiate locally gets clearer answers, fewer misunderstandings and often better terms."),
("Are the terms in writing?","The scope of work, the fee, who pays for samples, inspection and travel, and what happens if no suitable supplier is found should all be written down before work starts."),
("Is the business real and registered?","Check the business on an official register. In India this can be Udyam (MSME) registration, the Ministry of Corporate Affairs company register, GST (required above a turnover threshold) or an Import Export Code for businesses that export themselves. Ask who runs it and talk to that person."),
("Do they report clearly and on time?","Ask how often you will get updates during production and in what form. Photos, video and a short written note every week are normal. You should hear about delays before they happen, not when the container arrives."),
]
items=''.join(f'<h3>{i+1}. {q}</h3><p>{a}</p>' for i,(q,a) in enumerate(CHECK))
FAQ=[("Who is the best sourcing agent in India?","There is no single best agent for every buyer. The right one depends on your product, order size and market. Use the 10-point checklist in this guide and choose the agent who answers every question clearly and in writing."),
("How much does a sourcing agent in India charge?","Fees depend on the product, the services you need and the order size. Common models are a percentage of order value, a fixed fee per project or a monthly retainer. Whatever the model, it should be agreed in writing before work starts."),
("Should a sourcing agent take commission from suppliers?","It is safer if the agent is paid only by you. An agent who also takes commission from factories has a reason to push the supplier that pays them, not the one that fits you best."),
("Can a sourcing agent help with small orders?","Yes. Many Indian makers accept small first orders, especially for ready designs, digital prints and handicrafts. A good agent tells you honestly which products can start small and which need a higher MOQ."),
("How do I check an agent before paying anything?","Check the business on an official register, ask for a written proposal with scope and fee, speak to the person who will run your order, and start with a small project such as supplier verification or a sample round.")]
faqhtml='<h2 id="faq">Frequently asked questions</h2>'+''.join(f'<details><summary>{q}</summary><div class="ans"><p>{a}</p></div></details>' for q,a in FAQ)
body=f'''<p class="post-meta">10 MIN READ · SOURCING · UPDATED JANUARY 2027</p>
    <div class="short-answer" style="margin:18px 0 26px;padding:16px 18px;border-left:4px solid #a8742c;background:#fff;border-radius:8px;line-height:1.6"><strong>Short answer:</strong> The best sourcing agent in India for you is the one that is paid only by you, searches fresh suppliers for your product, lets you check suppliers when you need to, inspects goods before you pay the balance, knows your category, and puts the fee and scope in writing. Use the 10-point checklist below and test the agent with a small first project.</div>
    {toc}
    <p>A good sourcing agent saves you time, money and travel, and protects you from the most common mistakes buyers make in India. A poor one quietly takes commission from factories, pushes whatever supplier pays them most, and leaves you to find the problems when the goods arrive. This guide shows how to tell the difference before you hire anyone.</p>
    <h2 id="no-single-best">There is no single "best" agent</h2>
    <p>Lists of the "top 10 agents" are usually written by agents themselves. What matters is fit. An agent who is excellent for container loads of rice may be wrong for a small fashion brand, and an agent who knows leather well may know little about medicines. Start with your product, your order size, the country you sell in and the certificates your customers ask for, then judge each agent against those needs.</p>
    <h2 id="types">Agent, buying house or trader?</h2>
    <div class="table-scroll"><table class="ledger" style="min-width:600px"><thead><tr><th>Option</th><th>Who they work for</th><th>How they earn</th><th>Good for</th></tr></thead><tbody>
    <tr><td style="white-space:normal">Sourcing / buying agent</td><td style="white-space:normal">The buyer</td><td style="white-space:normal">A service fee agreed with the buyer</td><td style="white-space:normal">Buyers who want someone on their side in India</td></tr>
    <tr><td style="white-space:normal">Buying house</td><td style="white-space:normal">Usually larger buyers and retailers</td><td style="white-space:normal">Commission or service fee</td><td style="white-space:normal">Big, regular apparel and home orders</td></tr>
    <tr><td style="white-space:normal">Trader / merchant exporter</td><td style="white-space:normal">Itself</td><td style="white-space:normal">A margin on the goods</td><td style="white-space:normal">Buyers who want one invoice and no supplier management</td></tr>
    <tr><td style="white-space:normal">Marketplace or directory</td><td style="white-space:normal">Its paying members</td><td style="white-space:normal">Listing and lead fees</td><td style="white-space:normal">Finding names, not checking them</td></tr>
    </tbody></table></div>
    <h2 id="checklist">10-point checklist for choosing a sourcing agent in India</h2>
    {items}
    <p>Get our free <a href="/supplier-verification-checklist/">India Supplier Verification Checklist (PDF)</a> for the checks to run on any supplier before you pay a deposit.</p>
    <h2 id="fees">How sourcing agents charge</h2>
    <div class="table-scroll"><table class="ledger" style="min-width:560px"><thead><tr><th>Fee model</th><th>How it works</th><th>What to watch</th></tr></thead><tbody>
    <tr><td style="white-space:normal">Percentage of order value</td><td style="white-space:normal">A share of the goods value, often lower on large orders</td><td style="white-space:normal">Ask what is included: search, samples, inspection, documents</td></tr>
    <tr><td style="white-space:normal">Fixed fee per project</td><td style="white-space:normal">One price for a defined job, such as supplier search or verification</td><td style="white-space:normal">Check what happens if no suitable supplier is found</td></tr>
    <tr><td style="white-space:normal">Monthly retainer</td><td style="white-space:normal">A monthly fee for ongoing buying support</td><td style="white-space:normal">Suits regular buyers; agree the hours and tasks</td></tr>
    <tr><td style="white-space:normal">Hidden supplier commission</td><td style="white-space:normal">The agent is paid by the factory, not by you</td><td style="white-space:normal">Avoid: it puts the agent on the factory's side</td></tr>
    </tbody></table></div>
    <h2 id="red-flags">Red flags</h2>
    <ul>
      <li>The agent refuses any factory visit, video walk-through or document check.</li>
      <li>Payment must go to a personal account instead of a registered company account.</li>
      <li>A price far below every other quote with no clear reason.</li>
      <li>No written fee or scope, or a fee that "depends" after the order is placed.</li>
      <li>Pressure to pay 100% in advance before samples or inspection.</li>
      <li>Every supplier is called "our factory", or the same factory is offered for every product.</li>
      <li>No registration you can check, and no named person running the business.</li>
    </ul>
    <h2 id="questions">Questions to send before you hire</h2>
    <p>Copy these into your first email. A good agent answers all of them clearly and in writing.</p>
    <ol>
      <li>Who pays you: me, the supplier, or both?</li>
      <li>How will you find suppliers for my product, and how many will you compare?</li>
      <li>Can I get supplier details or visit the factory if I need to?</li>
      <li>Which products like mine have you handled, and what do you test for?</li>
      <li>How do you check quality, and will I get a written inspection report before I pay the balance?</li>
      <li>What exactly does your fee include, and is it in writing?</li>
      <li>Where can I check your business registration?</li>
    </ol>
    <h2 id="test">Test with a small first order</h2>
    <p>You do not have to hand over a full container on day one. Start with a defined project such as supplier verification, a sample round or a small first order. Watch how the agent communicates, how honest the reports are and how problems are handled. If the first project goes well, scale up.</p>
    <h2 id="our-answers">How we answer these questions</h2>
    <p>Teak &amp; Tide Sourcing is a buying agent based in India. We are paid by the buyer, not by suppliers. We search fresh suppliers for every requirement, supplier details and factory visits are available on request, we inspect with <a href="/aql-calculator/">AQL sampling</a> and send a report before you pay the balance, the fee and scope are agreed in writing, and our suppliers sign our <a href="/supplier-code-of-conduct/">Supplier Code of Conduct</a>. Our Udyam (MSME) registration number is on our <a href="/about/">About page</a>.</p>
    {faqhtml}
    '''
i=t.find('<p class="post-meta">'); j=t.find('<p><strong>Free download:</strong>')
assert i>0 and j>i
t=t[:i]+body+t[j:]
# remove the duplicate free download line (keep tools + cta)
t=t.replace('<p><strong>Free download:</strong> get our <a href="/supplier-verification-checklist/">India Supplier Verification Checklist (PDF)</a>, the checks to run before you pay any deposit.</p>','',1)
title='Best Sourcing Agent in India 2027: How to Choose (Checklist)'
desc='How to choose the best sourcing agent in India in 2027: a 10-point checklist, fee models, red flags and the questions to send before you hire.'
t=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',t,1)
t=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{desc}">',t,1)
t=re.sub(r'<meta property="og:title" content="[^"]*">',f'<meta property="og:title" content="{title}">',t,1)
t=re.sub(r'<meta property="og:description" content="[^"]*">',f'<meta property="og:description" content="{desc}">',t,1)
t=t.replace('<h1>How to choose a sourcing agent in India</h1><p>Seven questions to ask before you trust someone with your sourcing.</p>','<h1>Best sourcing agent in India 2027: how to choose</h1><p>A 10-point checklist, fee models, red flags and the questions to send before you hire anyone.</p>')
def fix(m):
    d=json.loads(m.group(1))
    if d.get('@type')=='BlogPosting':
        d['headline']='Best sourcing agent in India 2027: how to choose'; d['description']=desc; d['dateModified']='2026-12-31'
    if d.get('@type')=='FAQPage':
        d['mainEntity']=[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]
    return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False)+'</script>'
t=re.sub(r'(?s)<script type="application/ld\+json">(.*?)</script>',fix,t)
if '"FAQPage"' not in t:
    t=t.replace('</head>','<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},ensure_ascii=False)+'</script></head>',1)
open(p,'w',encoding='utf-8').write(t)
a='/home/claude/site/assets/app.js'; s=open(a,encoding='utf-8').read()
s=s.replace('"blog-choose-sourcing-agent": "How to choose a sourcing agent in India | Teak & Tide"','"blog-choose-sourcing-agent": "'+title+'"')
open(a,'w',encoding='utf-8').write(s)
txt=re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',body)); print(len(txt.split()),'words')
