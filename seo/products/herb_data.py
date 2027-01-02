# Herb product data. References: USP = United States Pharmacopeia monograph; Ph. Eur. = European Pharmacopoeia;
# API = Ayurvedic Pharmacopoeia of India; WHO/AYUSH heavy-metal limits for herbal raw materials.
def px(i):
    return f"https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb"

HM = ("Heavy metals", "Lead ≤ 10 · arsenic ≤ 3 · mercury ≤ 1 · cadmium ≤ 0.3 mg/kg", "WHO / AYUSH")
MICRO = ("Microbial limits (TAMC, yeast & mould, pathogens)", "As per USP / Ph. Eur. or buyer spec", "Agreed")
PEST = ("Pesticide residues", "Within MRLs of the destination market", "EU / US EPA / Codex")
AFL = ("Aflatoxins", "As per destination limits; tested on request", "Agreed")
LOD = ("Moisture / loss on drying", "Typically ≤ 10–12 %, as contracted", "Agreed")
FM = ("Foreign matter", "As per API monograph or buyer spec (typically ≤ 2 %)", "API / Agreed")
MESH = ("Particle size (powder)", "Mesh as contracted (e.g. 60–100 mesh)", "Agreed")
BAGS = "25 kg bags or fibre drums with double food-grade liners; retail packs and private label on request"
OILPACK = "HDPE, aluminium or lacquered drums (5, 25, 50 or 180 kg); small packs for samples"
NOTE = "Sold as a botanical raw material. We do not make health claims; buyers check how it may be sold in their market."

HERBS = [
dict(slug="psyllium-husk", name="Psyllium Husk (Isabgol)", short="Psyllium husk", bot="Plantago ovata", img=px(7420736), img_rep=True,
 group="Herbs: dried and powder", finder="Psyllium husk (isabgol)", guide="/blog/psyllium-husk-suppliers-india/",
 intro="India grows almost all of the world's psyllium, mainly in Gujarat and Rajasthan, and exports most of the crop. Husk is sold by purity; higher purity means higher swelling volume and a higher price.",
 varieties=[("Husk 85 %, 95 %, 98 %, 99 % purity","Purity grades used in the trade"),("Husk powder","40–100 mesh, for food and supplements"),("Whole seed","For processors"),("Organic husk","NPOP / USDA / EU organic certified units")],
 phys=[("Purity","85 %, 95 %, 98 % or 99 % as contracted","Agreed"),("Light extraneous matter","As per grade","Agreed"),LOD,MESH],
 chem=[("Swell volume","As per grade and USP method","USP / Agreed"),HM,MICRO,PEST],
 hs="1211.90 (husk) · 1209.99 (seed for sowing) — confirm with your broker", pack=BAGS, faq=[]),

dict(slug="ashwagandha", name="Ashwagandha (Root, Powder & Extract)", short="Ashwagandha", bot="Withania somnifera", img=px(7615608), img_rep=True,
 group="Herbs: dried and powder", finder="Ashwagandha", guide="/blog/ashwagandha-supplier-india/",
 intro="Ashwagandha is grown mainly in Madhya Pradesh and Rajasthan. Buyers purchase dried root, root powder or standardised extracts, and the key number is the withanolide content tested by HPLC.",
 varieties=[("Dried root","Graded by root thickness and colour"),("Root powder","60–100 mesh"),("Standardised extracts","Commonly sold at 1.5 %, 2.5 % or 5 % withanolides"),("Organic root and powder","From certified units")],
 phys=[("Loss on drying (root powder)","≤ 12.0 %","USP"),FM,MESH],
 chem=[("Total withanolides (root)","≥ 0.3 %","USP"),("Withanolides (extract)","As contracted, by HPLC","Agreed"),("Total ash (root powder)","≤ 7.0 %","USP"),HM,MICRO,PEST],
 hs="1211.90 (root / powder) · 1302.19 (extract)", pack=BAGS, faq=[]),

dict(slug="senna", name="Senna Leaves & Pods (Sonamukhi)", short="Senna", bot="Cassia angustifolia (Senna alexandrina)", img=px(12255178), img_rep=True,
 group="Herbs: dried and powder", finder="Senna (sonamukhi)", guide=None,
 intro="India is a leading supplier of senna, known in world trade as Tinnevelly senna after its traditional growing area in Tamil Nadu; it is also grown in Rajasthan and Gujarat. It is sold by sennoside content.",
 varieties=[("Leaves (whole, cut, tea-bag cut)","Graded by colour and sennoside %"),("Pods","Sold separately"),("Powder","Ground to order"),("Extract (calcium sennosides)","Sold at a tested %")],
 phys=[FM,LOD,("Cut size","As contracted","Agreed")],
 chem=[("Hydroxyanthracene glycosides (as sennoside B), leaf","≥ 2.5 %","Ph. Eur."),("Hydroxyanthracene glycosides, Tinnevelly pods","≥ 2.2 %","Ph. Eur."),HM,MICRO,PEST],
 hs="1211.90 · 1302.19 (extract)", pack="Pressed bales or 25 kg bags with liner", faq=[]),

dict(slug="henna", name="Henna Powder & Leaves (Mehendi)", short="Henna", bot="Lawsonia inermis", img=px(7176447), img_rep=True,
 group="Herbs: dried and powder", finder="Henna (mehendi)", guide="/blog/henna-powder-suppliers-india/",
 intro="Rajasthan grows most of India's henna, and Sojat henna carries a GI tag. It is sold as dried leaves, fine powder and henna-based hair colour; the colour strength depends on lawsone content and fineness.",
 varieties=[("Sojat henna (GI-tagged)","Rajasthan origin"),("Body-art quality (BAQ) powder","Very fine, triple-sifted"),("Hair henna powder","Natural or blended"),("Dried leaves","For processors")],
 phys=[("Fineness","Mesh as contracted (BAQ is very fine)","Agreed"),("Sand and foreign matter","As contracted","Agreed"),LOD],
 chem=[("Lawsone content","As contracted, tested per lot","Agreed"),("PPD and other added dyes (natural henna)","Not detected","Agreed"),HM,PEST],
 hs="1404.90 (henna leaves / powder) — confirm with your broker", pack="25 kg bags or retail packs under your label", faq=[]),

dict(slug="moringa", name="Moringa Leaf Powder, Leaves & Seeds", short="Moringa", bot="Moringa oleifera", img=None,
 group="Herbs: dried and powder", finder="Moringa", guide="/blog/moringa-powder-suppliers-india/",
 intro="India is the largest grower of moringa, mainly in Tamil Nadu, Andhra Pradesh and Karnataka. Export demand is mostly for dried leaf powder, with green colour and low microbial count as the key quality points.",
 varieties=[("Leaf powder","Shade-dried or machine-dried, 60–100 mesh"),("Dried leaves / tea cut","For tea blends"),("Seeds","For oil and planting"),("Seed oil (ben oil)","Cold-pressed")],
 phys=[LOD,MESH,("Colour","Bright green, agreed on sample","Agreed")],
 chem=[HM,MICRO,PEST],
 hs="1211.90 (leaves / powder) · 1207.99 (seeds)", pack=BAGS, faq=[]),

dict(slug="amla", name="Amla (Indian Gooseberry): Dried, Powder & Extract", short="Amla", bot="Phyllanthus emblica", img=None,
 group="Herbs: dried and powder", finder="Amla (Indian gooseberry)", guide=None,
 intro="Amla is grown widely in Uttar Pradesh, Tamil Nadu, Gujarat and Madhya Pradesh. It is exported as dried slices or candy, powder and extracts standardised to tannins.",
 varieties=[("Dried slices / flakes","Seedless pieces"),("Powder","Ground dried fruit"),("Extract","Sold on tannin or polyphenol %")],
 phys=[FM,LOD,MESH],
 chem=[("Tannins (extract)","As contracted","Agreed"),HM,MICRO,PEST],
 hs="0813.40 (dried fruit) · 1211.90 (powder) · 1302.19 (extract) — confirm with your broker", pack=BAGS, faq=[]),

dict(slug="neem", name="Neem Leaves, Powder & Neem Cake", short="Neem", bot="Azadirachta indica", img=None,
 group="Herbs: dried and powder", finder="Neem", guide=None,
 intro="Neem grows across India. Dried leaf and powder are used in personal care and herbal products, while neem cake (the pressed seed residue) is sold as an organic soil input.",
 varieties=[("Dried leaves","Whole or cut"),("Leaf powder","Ground to order"),("Neem cake","Powder or pellets"),("Neem oil","See the neem oil page")],
 phys=[FM,LOD,MESH],
 chem=[("Azadirachtin (cake / oil)","As contracted, in ppm","Agreed"),HM,PEST],
 hs="1211.90 (leaves) · 2306.90 (neem cake)", pack=BAGS, faq=[]),

dict(slug="tulsi", name="Tulsi (Holy Basil): Leaves, Tea Cut & Powder", short="Tulsi", bot="Ocimum tenuiflorum", img=None,
 group="Herbs: dried and powder", finder="Tulsi (holy basil)", guide=None,
 intro="Tulsi is grown in Uttar Pradesh, Madhya Pradesh, Rajasthan and other states. Tea makers buy tea-bag cut (TBC) leaves; supplement makers buy powder and extract.",
 varieties=[("Rama, Krishna and Vana tulsi","Common types"),("Tea-bag cut (TBC)","Sized for tea bags"),("Powder and extract","Made to order")],
 phys=[FM,LOD,("Cut size","As contracted","Agreed")],
 chem=[("Volatile oil / eugenol","As contracted","Agreed"),("Pyrrolizidine alkaloids (herbal tea, EU)","Within EU limits for herbal infusions","EU 2023/915"),HM,MICRO,PEST],
 hs="1211.90", pack=BAGS, faq=[]),

dict(slug="aloe-vera", name="Aloe Vera Powder & Gel Concentrate", short="Aloe vera", bot="Aloe barbadensis", img=None,
 group="Herbs: dried and powder", finder="Aloe vera", guide=None,
 intro="Aloe vera is farmed in Rajasthan and Gujarat. Processors sell freeze-dried or spray-dried powders (such as 200:1) and gel or juice concentrates (such as 10x or 40x).",
 varieties=[("200:1 powder","Freeze-dried or spray-dried"),("Gel / juice concentrate","10x, 40x and other strengths"),("Decolourised grades","Low aloin")],
 phys=[("Concentration ratio","As contracted","Agreed"),LOD],
 chem=[("Aloin (products for oral use)","Low-aloin grades, tested per lot","Agreed"),("Polysaccharide content","As contracted","Agreed"),MICRO,PEST],
 hs="1302.19 (extract / concentrate) — confirm with your broker", pack="Powder in fibre drums; concentrates in aseptic drums", faq=[]),

dict(slug="shatavari", name="Shatavari (Root, Powder & Extract)", short="Shatavari", bot="Asparagus racemosus", img=px(17820710), img_rep=True,
 group="Herbs: dried and powder", finder="Shatavari", guide=None,
 intro="Shatavari is collected and cultivated in central and northern India. It is traded as dried root, root powder and extracts standardised to saponins.",
 varieties=[("Dried root","Cleaned and cut"),("Root powder","Ground to order"),("Extract","Sold on saponin %")],
 phys=[FM,LOD,MESH],
 chem=[("Saponins (extract)","As contracted","Agreed"),HM,MICRO,PEST],
 hs="1211.90 · 1302.19 (extract)", pack=BAGS, faq=[]),

dict(slug="safed-musli", name="Safed Musli (Root & Powder)", short="Safed musli", bot="Chlorophytum borivilianum", img=px(7772021), img_rep=True,
 group="Herbs: dried and powder", finder="Safed musli", guide=None,
 intro="Safed musli is cultivated mainly in Madhya Pradesh, Rajasthan, Gujarat and Maharashtra. Peeled, dried roots are graded by colour and size; powder and extracts are sold by saponin content.",
 varieties=[("Peeled dried roots","Graded by colour and size"),("Powder","Ground to order"),("Extract","Sold on saponin %")],
 phys=[FM,LOD,MESH],
 chem=[("Saponins","As contracted","Agreed"),HM,MICRO,PEST],
 hs="1211.90", pack=BAGS, faq=[]),

dict(slug="brahmi", name="Brahmi (Bacopa): Herb, Powder & Extract", short="Brahmi", bot="Bacopa monnieri", img=px(5078587), img_rep=True,
 group="Herbs: dried and powder", finder="Brahmi", guide=None,
 intro="Brahmi (bacopa) grows in wet lands across India and is also cultivated. It is sold as dried herb, powder and extracts standardised to bacosides.",
 varieties=[("Dried whole herb","Cleaned and cut"),("Powder","Ground to order"),("Extract","Commonly sold at 20 % or higher bacosides")],
 phys=[FM,LOD,MESH],
 chem=[("Bacosides (extract)","As contracted, by HPLC or UV","Agreed"),HM,MICRO,PEST],
 hs="1211.90 · 1302.19 (extract)", pack=BAGS, faq=[]),

dict(slug="giloy", name="Giloy (Guduchi): Stem, Powder & Extract", short="Giloy", bot="Tinospora cordifolia", img=px(12255178), img_rep=True,
 group="Herbs: dried and powder", finder="Giloy (guduchi)", guide=None,
 intro="Giloy is a climbing plant found across India. The dried stem is cut, powdered or extracted for herbal products.",
 varieties=[("Dried stem pieces","Cleaned and cut"),("Powder","Ground to order"),("Extract","Aqueous or hydro-alcoholic")],
 phys=[FM,LOD,MESH],
 chem=[HM,MICRO,PEST],
 hs="1211.90 · 1302.19 (extract)", pack=BAGS, faq=[]),

dict(slug="triphala-haritaki-baheda", name="Haritaki, Baheda & Triphala", short="Triphala", bot="Terminalia chebula · T. bellirica · Phyllanthus emblica", img=px(7526071), img_rep=True,
 group="Herbs: dried and powder", finder="Haritaki, baheda & triphala", guide=None,
 intro="Haritaki and baheda are collected from forests in central and southern India. With amla they make triphala, sold as a powder blend or as extracts standardised to tannins.",
 varieties=[("Haritaki (whole, deseeded, powder)","Dried fruit"),("Baheda (whole, deseeded, powder)","Dried fruit"),("Triphala powder","Equal-part or custom blend"),("Extracts","Sold on tannin %")],
 phys=[FM,LOD,MESH],
 chem=[("Tannins (extract)","As contracted","Agreed"),HM,MICRO,PEST],
 hs="1211.90 · 1302.19 (extract)", pack=BAGS, faq=[]),

dict(slug="lemongrass-oil", name="Lemongrass Oil", short="Lemongrass oil", bot="Cymbopogon flexuosus", img=None,
 group="Herbal & essential oils", finder="Lemongrass oil", guide=None,
 intro="India is a major producer of East Indian lemongrass oil, distilled in Kerala, the North-East and other states. Citral content decides the grade.",
 varieties=[("Natural lemongrass oil","Steam-distilled"),("High-citral grades","Sold on tested citral %"),("Organic oil","From certified units")],
 phys=[("Appearance","Yellow to amber liquid","Agreed"),("Specific gravity, refractive index","As per ISO / buyer spec","Agreed")],
 chem=[("Citral content","As contracted, by GC","Agreed"),("Adulteration check","GC profile per lot","Agreed")],
 hs="3301.29", pack=OILPACK, faq=[]),

dict(slug="citronella-oil", name="Citronella Oil", short="Citronella oil", bot="Cymbopogon winterianus (Java type)", img=px(6915310), img_rep=True,
 group="Herbal & essential oils", finder="Citronella oil", guide=None,
 intro="India distils Java-type citronella oil mainly in the North-East and some northern and southern states. It is used in repellents, soaps and fragrance.",
 varieties=[("Java-type citronella oil","Main trade grade"),("Rectified oil","On request")],
 phys=[("Appearance","Pale yellow liquid","Agreed"),("Specific gravity, refractive index","As per ISO / buyer spec","Agreed")],
 chem=[("Total geraniol and citronellal","As contracted, by GC","Agreed")],
 hs="3301.29", pack=OILPACK, faq=[]),

dict(slug="eucalyptus-oil", name="Eucalyptus Oil", short="Eucalyptus oil", bot="Eucalyptus globulus / citriodora", img=None,
 group="Herbal & essential oils", finder="Eucalyptus oil", guide=None,
 intro="India produces eucalyptus oil from plantations, mainly in the south. Pharmaceutical buyers ask for rectified oil with a minimum 1,8-cineole content.",
 varieties=[("Crude and rectified oil","Globulus type"),("Citriodora oil","Citronellal-rich, for fragrance and repellents")],
 phys=[("Appearance","Colourless to pale yellow liquid","Agreed")],
 chem=[("1,8-Cineole (eucalyptol), pharma grade","≥ 70 %","Ph. Eur."),("Full GC profile","Per certificate of analysis","Agreed")],
 hs="3301.29", pack=OILPACK, faq=[]),

dict(slug="rose-oil-attar", name="Rose Oil, Attar & Rose Water", short="Rose oil & attar", bot="Rosa damascena", img=None,
 group="Herbal & essential oils", finder="Rose oil & attar", guide="/sourcing-from-kannauj/",
 intro="India makes rose products in Uttar Pradesh (Kannauj is the traditional attar centre) and elsewhere: rose attar distilled into sandalwood oil, rose otto, rose absolute and rose water.",
 varieties=[("Rose attar","Traditional deg-bhapka distillation into a base oil"),("Rose oil (otto)","Steam-distilled, very high value"),("Rose water (hydrosol)","Food, cosmetic and religious use")],
 phys=[("Appearance and odour","Agreed on sample","Agreed")],
 chem=[("GC profile (citronellol, geraniol etc.)","Per certificate of analysis","Agreed"),("Base oil declared (attar)","Stated on the COA","Agreed")],
 hs="3301.29 (oils) · 3301.30 (resinoids) · 3302.90 / 3307 (rose water, by use) — confirm with your broker", pack="Aluminium bottles or drums; rose water in HDPE cans", faq=[]),

dict(slug="jasmine-concrete-absolute", name="Jasmine Concrete & Absolute", short="Jasmine concrete", bot="Jasminum grandiflorum / J. sambac", img=None,
 group="Herbal & essential oils", finder="Jasmine concrete & absolute", guide=None,
 intro="Tamil Nadu and Karnataka grow most of India's jasmine flowers, which are solvent-extracted into concrete and then absolute for perfumery.",
 varieties=[("Jasmine grandiflorum concrete and absolute","Perfumery grade"),("Jasmine sambac concrete and absolute","Perfumery grade")],
 phys=[("Appearance","Waxy concrete / viscous absolute","Agreed")],
 chem=[("Absolute yield and GC profile","Per certificate of analysis","Agreed"),("Residual solvent","As per buyer spec","Agreed")],
 hs="3301.29 · 3301.90", pack="Aluminium containers, nitrogen-flushed", faq=[]),

dict(slug="vetiver-oil", name="Vetiver (Khus) Oil & Roots", short="Vetiver oil", bot="Chrysopogon zizanioides", img=px(6693878), img_rep=True,
 group="Herbal & essential oils", finder="Vetiver (khus) oil", guide=None,
 intro="Vetiver (khus) is grown in North and South India; its roots are steam-distilled into a heavy, woody oil used in perfumery and attars. Dried roots are also sold.",
 varieties=[("North Indian (wild-type) khus oil","Traditional, high value"),("South Indian cultivated vetiver oil","Larger volumes"),("Dried roots","For crafts and distillation")],
 phys=[("Appearance","Viscous amber to brown liquid","Agreed")],
 chem=[("GC profile (vetiverols etc.)","Per certificate of analysis","Agreed")],
 hs="3301.29 (oil) · 1211.90 (roots)", pack=OILPACK, faq=[]),

dict(slug="neem-oil", name="Neem Oil (Cold-Pressed)", short="Neem oil", bot="Azadirachta indica", img=px(16496064),
 group="Herbal & essential oils", finder="Neem oil", guide=None,
 intro="Neem oil is pressed from neem seeds collected across India. Buyers in agriculture and personal care choose grades by azadirachtin content and pressing method.",
 varieties=[("Cold-pressed neem oil","Higher azadirachtin"),("Expeller / refined grades","Industrial use"),("Emulsifiable grades","For formulators")],
 phys=[("Appearance","Yellow-brown oil, solidifies when cold","Agreed"),("Free fatty acid, moisture","As contracted","Agreed")],
 chem=[("Azadirachtin","As contracted, in ppm (by HPLC)","Agreed"),PEST],
 hs="1515.90", pack=OILPACK, faq=[]),
]
