# Variety-wise / grade-wise specification tables, keyed by product slug.
VSPEC = {
"basmati-rice": dict(
 title="Variety-wise specification",
 cols=["Variety", "Milled grain", "Cooked grain", "Crop duration", "Notes"],
 rows=[
  ["Pusa Basmati 1121", "Extra-long slender, up to about 9.0 mm", "Up to about 22 mm; elongation ratio about 2–2.5", "135–145 days", "About 70 % of India's basmati area; raw, steam, sella, golden sella"],
  ["Pusa Basmati 1718", "Same grain type as 1121", "Same as 1121", "About 135 days", "Bacterial-blight-resistant version of 1121; a top export variety"],
  ["Pusa Basmati 1509", "Extra-long slender, a little shorter than 1121", "Long, confirm on sample", "90–110 days (early)", "About 20 % of basmati area; popular in the Gulf and EU"],
  ["Pusa Basmati 1401 / PB 6, Pusa Basmati 1", "Long slender", "Confirm on sample", "Medium", "Cost-effective long-grain basmati"],
  ["Traditional basmati (e.g. Basmati 370, Type 3)", "Shorter than Pusa types (≥ 6.61 mm to qualify as basmati)", "Moderate elongation", "150–160 days", "Strongest aroma, lower yield"],
 ],
 note="Sources: ICAR-IARI (Pusa Basmati 1121 and 1718), MoSPI case study on Pusa varieties, APEDA variety notes, FSSAI basmati standard (minimum 6.61 mm milled length). Exact length, chalky % and broken % for your lot are confirmed on the pre-shipment sample."),
"red-chilli": dict(
 title="Variety-wise colour and heat",
 cols=["Variety / type", "Grown in", "ASTA colour", "Capsaicin (heat)", "Harvest"],
 rows=[
  ["Byadgi (Kaddi), GI-tagged", "Karnataka", "About 160 (very high colour)", "Negligible", "January–May"],
  ["Kashmiri type", "J&K, Himachal Pradesh, North India (winter)", "About 54", "About 0.33 %", "November–February"],
  ["Ellachipur Sannam (S4 type)", "Maharashtra", "About 70", "About 0.2 %", "September–December"],
  ["Guntur Sannam (S4 / 334 type)", "Andhra Pradesh, Telangana", "About 32", "About 0.23 %", "December–May"],
  ["Hindupur S7", "Andhra Pradesh", "About 33", "About 0.24 %", "December–March"],
  ["Teja (S17)", "Andhra Pradesh, Telangana", "Medium-high, tested per lot", "Highest of the major types, tested per lot", "December–May"],
  ["Bird's eye (Dhani)", "Mizoram, Manipur", "About 42", "About 0.59 %", "October–December"],
 ],
 note="Source: Spices Board of India variety data (ASTA colour and capsaicin). Values vary by crop year and lot, so colour (ASTA) and heat (SHU or capsaicin by HPLC) are tested on the pre-shipment sample and written into the contract."),
"turmeric": dict(
 title="Variety-wise curcumin",
 cols=["Variety / type", "Region", "Typical curcumin", "Notes"],
 rows=[
  ["Lakadong (GI-tagged)", "Meghalaya", "Above 7 %", "Highest-curcumin Indian type; small volumes"],
  ["Alleppey finger", "Kerala", "About 5–6 %", "Preferred for extraction and the US market"],
  ["Erode local (GI-tagged Erode turmeric)", "Tamil Nadu", "About 4–5 %", "Large export volumes"],
  ["Salem", "Tamil Nadu", "About 4.75 %", "Polished fingers"],
  ["Rajapuri", "Maharashtra", "Tested per lot", "Bold, bright fingers"],
  ["Nizamabad / Telangana types", "Telangana", "Tested per lot", "Large volumes, cost-effective"],
 ],
 note="Sources: ICAR-IISR and ICAR publications (Lakadong, Alleppey), TNAU (Salem, Erode). Curcumin changes with season and processing; the value for your lot is tested on the pre-shipment sample."),
"green-cardamom": dict(
 title="Grade-wise specification (Agmark, Alleppey Green)",
 cols=["Grade", "Sieve size (retained on)", "Weight per litre (approx.)", "Empty & malformed / immature (max)", "Blacks & splits (max)"],
 rows=[
  ["AGEB – Alleppey Green Extra Bold", "7.0 mm", "435 g", "2 % / 2 %", "0 %"],
  ["AGB – Alleppey Green Bold", "6.0 mm", "415 g", "2 % / 2 %", "0 %"],
  ["AGS – Alleppey Green Superior", "5.0 mm", "385 g", "3 % / 5 %", "0 %"],
  ["AGS-1 – Shipment Green 1", "4.0 mm", "350 g", "5 % / 7 %", "10 %"],
  ["AGS-2 – Shipment Green 2", "4.0 mm", "320 g", "7 % / 9 %", "12 %"],
  ["CGEB – Coorg Green Extra Bold", "8.0 mm", "—", "As per Agmark", "As per Agmark"],
 ],
 note="Source: Agmark grade designations for cardamom (WDRA / DMI). Trade also sells by size in mm (e.g. 8 mm+, 7–8 mm); colour and size are checked on the approved sample."),
"black-pepper": dict(
 title="Grade-wise specification",
 cols=["Grade", "Berry size", "Bulk density (min)", "Light berries (max)", "Moisture (max)"],
 rows=[
  ["TGSEB – Tellicherry Garbled Special Extra Bold", "4.75 mm and above", "As contracted", "As contracted", "11 %"],
  ["TGEB – Tellicherry Garbled Extra Bold", "4.25 mm and above", "As contracted", "As contracted", "11 %"],
  ["TG – Tellicherry Garbled", "4.00 mm and above", "As contracted", "As contracted", "11 %"],
  ["Processed black pepper – Special (India)", "—", "490 g/l", "5 %", "11 %"],
  ["Processed black pepper – Standard (India)", "—", "470 g/l", "10 %", "12 %"],
  ["Codex classes I / II / III", "2.5–7.0 mm", "550 / 500 / 400 g/l", "2 / 5 / 10 %", "—"],
 ],
 note="Sources: Agmark / WDRA grades for processed black pepper, Codex standard CXS 326-2017, trade size grades for Tellicherry pepper. Malabar garbled (MG-1) and density grades such as 500 or 550 g/l are sold on the tested value of the lot."),
"kashmiri-saffron": dict(
 title="Grade-wise specification (ISO 3632)",
 cols=["ISO 3632 category", "Colouring strength (crocin, 440 nm)", "Bitterness (picrocrocin, 257 nm)", "Safranal (330 nm)"],
 rows=[["Category I", "≥ 200", "≥ 70", "20–50"],["Category II", "≥ 170", "≥ 55", "20–50"],["Category III", "≥ 120", "≥ 40", "20–50"]],
 note="Source: ISO 3632-1. Trade grades (Mongra, Lachha, Guchhi) are matched to an ISO category by lab test for each lot."),
"cashew-kernels": dict(
 title="Grade-wise specification (whole kernels)",
 cols=["Grade", "Kernels per pound", "Kernels per kg (approx.)", "Notes"],
 rows=[["W180","170–180","375–395","Largest, 'king of cashews'"],["W210","200–210","440–465","Jumbo"],["W240","220–240","485–530","Large, popular for retail"],["W280","260–280","575–620","Medium-large"],["W320","300–320","660–705","Most traded grade"],["W450","400–450","880–990","Smaller, cost-effective"]],
 note="Source: AFI (Association of Food Industries) cashew grade specification. Broken grades (splits, butts, pieces) are sold separately; scorched (SW) and dessert grades are lower-priced."),
}
