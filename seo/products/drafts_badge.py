import json
S=[("1798672361894130200","faize@edencityexport.com","Mohammad","Edencity Marketing & Exports","leather handbags, wallets and natural-fibre home furnishings","edencity.com",True),
("1798672362809108000","nandhini@hntextiles.in","Nandhini","H&N TEX","kitchen, dining, bath and bed linen and other home textiles","hntextiles.in",False),
("1798672363655108000","labbaikleathercorporation@gmail.com","Mahidul","Labbaik Leather Corporation","leather garments and leather goods","",True),
("1798672364535130100","karan@bestbuyindia.org","Karan","BEST BUY INDIA","bath mats and bedding",None,True),
("1798672365369130100","jasmineuniforms26@gmail.com","Fadi","Jasmine Uniforms","institutional, hospital, industrial and corporate uniforms",None,False),
("1798672366246119300","infopoonamscreations@gmail.com","","Poonam's Creations","customised tufted wool rugs",None,True),
("1798672367086108000","asmoraglobalfoods@gmail.com","Aman","Asmora Global Foods","rice, wheat, spices, corn and dry fruits",None,True)]
out=[]
for did,to,fn,co,pr,site,hi in S:
    greet=f"Hello {fn}," if fn else "Hello,"
    if site is None:
        intro='If you have a company website (or create one later), you can show our "Registered supplier" badge on it.'
    else:
        intro='You can now show our "Registered supplier" badge on your website'+(f" ({site})" if site else "")+"."
    extra="\n\nWhen your IEC is issued, please send us a copy." if "Asmora" in co else ""
    hin=" Aap chahein to Hindi mein WhatsApp par baat kar sakte hain." if hi else ""
    body=f"""{greet}

Thank you for registering {co} as a supplier with Teak & Tide Sourcing. We have your details on file for {pr}, and we will contact you when a buyer requirement matches your products.{extra}

{intro} It tells overseas buyers that you are part of our registered supplier network.

How to add it (3 steps):
1. Open https://teakandtidesourcing.com/supplier-badge/ and click "Copy code".
2. Paste the code on your website, for example in the footer, on the About us page or in your certificates section. In WordPress use a "Custom HTML" block; in Wix or Shopify use "Embed code". If your website does not accept code, download the badge image from the same page and link it to https://teakandtidesourcing.com/
3. Reply to this email (or WhatsApp us) with the link of the page where you added it, so we can check that it shows correctly.

The badge means "registered supplier". It is not a certificate or a guarantee of orders; every buyer order goes through samples and inspection as usual.{hin}

Best regards,
Ashu Kumar Dhakre
Founder, Teak & Tide Sourcing
hello@teakandtidesourcing.com | WhatsApp +91 70423 67845
https://teakandtidesourcing.com"""
    out.append({"draftId":did,"toAddress":to,"content":body})
json.dump(out,open("/home/claude/build/drafts_badge.json","w"),indent=1)
print(out[0]["content"])
