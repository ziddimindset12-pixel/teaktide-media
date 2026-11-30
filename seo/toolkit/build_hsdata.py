import csv, json, sys, re
sys.path.insert(0, "/home/claude/tk")
R = list(csv.DictReader(open("/home/claude/hsdata/hs/data/harmonized-system.csv", encoding="utf-8")))
six = [r for r in R if r["level"] == "6"]
G = [("07","Vegetables, pulses and dried vegetables"),("08","Fruit and nuts"),("09","Coffee, tea and spices"),("10","Cereals and rice"),("11","Flours, malt and starches"),
     ("12","Oilseeds, seeds and medicinal plants"),("13","Gums, resins and plant extracts"),("14","Plaiting materials (bamboo, rattan)"),("15","Vegetable oils and fats"),
     ("17","Sugar and jaggery"),("19","Cereal preparations and bakery"),("20","Preserved vegetables, fruit and nuts"),("21","Other food preparations"),
     ("33","Essential oils, perfumes, cosmetics and incense"),("34","Soaps and candles"),("41","Hides, skins and leather"),("42","Leather goods, bags and travel goods"),
     ("44","Wooden articles"),("46","Baskets and wickerwork"),("48","Paper articles"),("50","Silk"),("51","Wool and animal hair"),("52","Cotton yarn and fabric"),
     ("53","Jute and other plant fibres"),("54","Man-made filaments"),("55","Man-made staple fibres"),("56","Wadding, felt, twine and rope"),("57","Carpets and rugs"),
     ("58","Special fabrics, lace and embroidery"),("59","Coated and technical fabrics"),("60","Knitted fabrics"),("61","Clothing, knitted"),("62","Clothing, woven"),
     ("63","Home textiles and made-ups"),("64","Footwear"),("65","Headgear"),("67","Artificial flowers"),("68","Stone and marble articles"),("69","Ceramics and pottery"),
     ("70","Glassware"),("71","Jewellery"),("73","Iron and steel household articles"),("74","Copper household articles"),("76","Aluminium household articles"),
     ("82","Cutlery and kitchen tools"),("83","Brass and base-metal decor"),("94","Furniture, bedding and lamps"),("95","Toys and festive decorations"),("96","Brushes, buttons, combs"),("97","Paintings and art")]
GI = {c: i for i, (c, _) in enumerate(G)}
CH = {"07","08","09","10","11","12","13","14","15","17","19","20","21","33","41","42","46","50","51","52","53","54","55","56","57","58","59","60","61","62","63","64","65"}
HD = {"3401","3406","4414","4415","4416","4417","4419","4420","4421","4802","4817","4819","4823","6702","6802","6911","6912","6913","6914","7013","7018","7020","7113","7114","7116","7117","7323","7326","7418","7419","7615","8211","8215","8306","9401","9403","9404","9405","9503","9505","9602","9603","9606","9615","9701","9703"}
heads = {r["hscode"]: r["description"] for r in R if r["level"] == "4"}
O = []
for r in six:
    c = r["hscode"]
    if not (c[:2] in CH or c[:4] in HD): continue
    d = r["description"].strip(); d = d[0].upper() + d[1:]
    O.append([c[:4] + "." + c[4:], d, GI[c[:2]]])
from t_hs_list import H as H1
from hs_extra import EXTRA
cur = [{"g": g, "n": n, "c": c, "k": k} for g, n, c, k in H1 + EXTRA]
json.dump({"g": [n for _, n in G], "o": O, "c": cur}, open("/home/claude/site3/assets/hs-codes.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(O), len(cur), len(O) + len(cur))
