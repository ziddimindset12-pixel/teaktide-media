import sys; sys.path.insert(0, ".")
from engine2 import build, render
G = 'stroke="#f0cf8c" fill="none" stroke-linecap="round" stroke-linejoin="round"'
def chk(a): return f'<div class="dot"><svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="#0c3326" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path data-draw="{a},0.45" d="M5 12.5l4.5 4.5L19 7"/></svg></div>'
def card(icon, b, s): return f'<div class="c"><div class="ic">{icon}</div><div><b>{b}</b><span>{s}</span></div></div>'
def pin(a): return f'<svg width="64" height="64" viewBox="0 0 64 64" data-bob="{3+a%3}"><path {G} stroke-width="4" data-draw="{a},0.6" d="M32 58s-18-17-18-31a18 18 0 0 1 36 0c0 14-18 31-18 31z"/><circle cx="32" cy="27" r="6" fill="#f0cf8c"/></svg>'
# ---------- Reel 1: turmeric ----------
root = f'''<svg width="940" height="560" viewBox="0 0 940 560">
 <g data-bob="5"><path {G} stroke-width="7" data-draw="0.5,1.2" d="M250 250c40-60 150-70 230-40s170 10 220 40c40 25 20 70-30 70-60 0-120-25-190-20s-150 40-200 20c-40-15-50-45-30-70z"/>
 <path {G} stroke-width="7" data-draw="0.9,0.8" d="M330 230c-30-50-20-110 20-140 30-20 50 10 40 40-10 35-20 70-10 100"/>
 <path {G} stroke-width="7" data-draw="1.1,0.8" d="M560 220c10-60 50-110 100-120 35-6 45 30 20 50-30 25-60 50-70 80"/>
 <path {G} stroke-width="7" data-draw="1.3,0.8" d="M700 290c50-10 100 10 120 50 12 25-15 45-40 30-25-15-50-40-80-40"/>
 <path stroke="#d9a62e" stroke-width="3" data-draw="1.6,0.6" d="M300 280c60 5 120-5 180 0M520 270c50 0 90 10 130 20"/></g>
 <g data-bob="6"><ellipse cx="470" cy="470" rx="230" ry="40" fill="rgba(240,207,140,.12)" stroke="#f0cf8c" stroke-width="5"/>
 <path {G} stroke-width="5" d="M240 470c20 70 120 90 230 90s210-20 230-90"/>
 <rect data-fill="1.8,1.4,46" data-base="480" x="270" y="480" width="400" height="0" rx="20" fill="#d9a62e"/></g>
 <g fill="#f0cf8c"><circle cx="160" cy="160" r="7" data-bob="9"/><circle cx="800" cy="120" r="6" data-bob="7"/><circle cx="860" cy="420" r="5" data-bob="11"/></g></svg>'''
flask = f'''<svg width="330" height="380" viewBox="0 0 330 380"><path {G} stroke-width="8" data-draw="13.8,0.9" d="M120 30h90M135 30v110L45 320c-12 24 4 44 30 44h180c26 0 42-20 30-44L195 140V30"/>
 <path d="M70 300 L260 300 L285 340c8 16-2 24-20 24H65c-18 0-28-8-20-24z" fill="#d9a62e" opacity=".85"/>
 <g fill="#fff"><circle cx="120" cy="320" r="9" data-bob="14"/><circle cx="170" cy="300" r="7" data-bob="18"/><circle cx="210" cy="325" r="10" data-bob="12"/></g></svg>'''
ship = f'''<svg width="940" height="200" viewBox="0 0 940 200"><path stroke="#f0cf8c" stroke-width="4" stroke-dasharray="14 14" d="M0 160h940" opacity=".6"/>
 <g data-move="19.9,3.6,560"><path d="M40 120h260l-30 40H70z" fill="#f0cf8c"/><rect x="80" y="70" width="60" height="50" fill="#c9a24a"/><rect x="146" y="70" width="60" height="50" fill="#e6c27a"/><rect x="212" y="70" width="60" height="50" fill="#c9a24a"/><rect x="110" y="24" width="60" height="46" fill="#e6c27a"/></g></svg>'''
R1 = [
 (0.15, 4.7, "z", 300, '<div class="kick">USA buyers · Turmeric</div>'),
 (0.3, 4.7, "", 370, '<div class="h">Buying <em>turmeric</em><br>from India?</div>'),
 (0.5, 4.7, "", 610, root),
 (1.8, 4.7, "", 1200, '<div class="h" style="font-size:70px;color:#f0cf8c">Start with the region.</div>'),
 (5.0, 13.4, "", 300, '<div class="kick">Where it comes from</div>'),
 (5.3, 13.4, "l", 370, card(pin(5.3), "Erode", "Bright yellow fingers, popular with spice packers")),
 (6.7, 13.4, "r", 580, card(pin(6.7), "Nizamabad", "Big trading hub, high volumes, sharp prices")),
 (8.1, 13.4, "l", 790, card(pin(8.1), "Sangli", "Major market known for good colour")),
 (9.5, 13.4, "r", 1000, card(pin(9.5), "Lakadong", "Small volumes, high curcumin, for supplement brands")),
 (10.9, 13.4, "l", 1210, card(pin(10.9), "Alleppey", "Deep colour, higher oil, for oleoresin and extracts")),
 (13.6, 19.7, "", 300, '<div class="kick">Test every lot for</div>'),
 (13.7, 19.7, "p", 420, f'<div style="display:flex;justify-content:flex-end">{flask}</div>'),
 (14.2, 19.7, "l", 440, f'<div class="ck">{chk(14.5)}Lead</div>'),
 (15.0, 19.7, "l", 600, f'<div class="ck">{chk(15.3)}Pesticides</div>'),
 (15.8, 19.7, "l", 760, f'<div class="ck">{chk(16.1)}Ethylene oxide</div>'),
 (16.6, 19.7, "l", 920, f'<div class="ck">{chk(16.9)}Aflatoxins</div>'),
 (17.4, 19.7, "", 1130, '<div class="c" style="display:block"><span style="margin:0;font-size:36px;color:#fff">Ask for <b style="display:inline;color:#f0cf8c;font-size:40px">curcumin %</b> tested by HPLC, not just "high curcumin".</span></div>'),
 (19.8, 24.0, "z", 330, '<div class="h" style="font-size:80px">We find and check<br><em>turmeric suppliers</em><br>in India for you.</div>'),
 (20.0, 24.0, "", 800, ship),
 (20.8, 24.0, "", 1080, '<div style="font:600 40px/1.4 Inter;color:#f0cf8c">Full buyer guide:</div><div style="font:600 40px/1.4 Inter;color:#fff" data-type="21.0">teakandtidesourcing.com/blog/turmeric-suppliers-india</div>'),
]
# ---------- Reel 2: rugs ----------
warp = "".join(f'<path stroke="#f0cf8c" stroke-width="3" data-draw="{0.5+i*0.05},0.8" d="M{180+i*40} 40v420"/>' for i in range(15))
weft = "".join(f'<path stroke="{"#d9a62e" if i%2 else "#f4efe2"}" stroke-width="16" data-draw="{1.2+i*0.18},0.5" d="M160 {70+i*36}h620"/>' for i in range(11))
rug = f'''<svg width="940" height="520" viewBox="0 0 940 520"><rect x="150" y="30" width="640" height="440" rx="8" fill="rgba(240,207,140,.08)" stroke="#f0cf8c" stroke-width="5" data-draw="0.3,1.0"/>{warp}{weft}
 <path {G} stroke-width="6" data-draw="3.2,0.8" d="M470 150l70 100-70 100-70-100z"/><g stroke="#f0cf8c" stroke-width="3">{"".join(f'<path data-draw="3.6,0.3" d="M{170+i*30} 470v30"/>' for i in range(21))}</g></svg>'''
knot = f'<svg width="76" height="76" viewBox="0 0 76 76"><path {G} stroke-width="5" data-draw="5.0,1.0" d="M10 38c10-20 20-20 28 0s18 20 28 0M10 22c10-20 20-20 28 0s18 20 28 0M10 54c10-20 20-20 28 0s18 20 28 0"/></svg>'
tuft = '<svg width="76" height="76" viewBox="0 0 76 76"><g fill="#f0cf8c">' + "".join(f'<circle cx="{14+(i%5)*12}" cy="{14+(i//5)*12}" r="4" data-bob="{2+i%3}"/>' for i in range(25)) + '</g></svg>'
flat = f'<svg width="76" height="76" viewBox="0 0 76 76"><path {G} stroke-width="5" data-draw="8.6,1.0" d="M6 20l12 12 12-12 12 12 12-12 12 12M6 44l12 12 12-12 12 12 12-12 12 12"/></svg>'
ruler = f'''<svg width="940" height="130" viewBox="0 0 940 130"><rect x="20" y="30" width="900" height="70" rx="10" fill="rgba(240,207,140,.12)" stroke="#f0cf8c" stroke-width="4"/>
 {"".join(f'<path stroke="#f0cf8c" stroke-width="3" data-draw="{13.5+i*0.04},0.2" d="M{40+i*44} 30v{30 if i%5==0 else 16}"/>' for i in range(20))}
 <g data-move="13.6,2.2,700"><path d="M60 0v130" stroke="#fff" stroke-width="5"/><circle cx="60" cy="65" r="10" fill="#fff"/></g></svg>'''
R2 = [
 (0.15, 4.7, "z", 300, '<div class="kick">Australia buyers · Rugs</div>'),
 (0.3, 4.7, "", 370, '<div class="h">3 rug types from India</div>'),
 (0.4, 4.7, "", 620, rug),
 (2.4, 4.7, "", 1190, '<div class="h" style="font-size:68px;color:#f0cf8c">and where they\'re made</div>'),
 (4.9, 13.0, "l", 340, card(knot, "Hand-knotted", "Most durable and expensive, priced by knot density. Bhadohi, Mirzapur, Jaipur")),
 (6.7, 13.0, "r", 650, card(tuft, "Hand-tufted", "Made with a tufting gun on a backing cloth. Faster and cheaper than knotted")),
 (8.5, 13.0, "l", 960, card(flat, "Flat-weave", "Dhurries and kilims: no pile, reversible, light to ship. Panipat, Jaipur")),
 (10.3, 13.0, "", 1280, '<div style="font:500 34px/1.4 Inter;color:#e6e1d3">Hand-knotted rugs take longest: often a couple of months or more.</div>'),
 (13.2, 19.7, "", 300, '<div class="kick">Check before shipment</div>'),
 (13.3, 19.7, "", 360, ruler),
 (14.0, 19.7, "l", 560, f'<div class="ck">{chk(14.3)}Size and squareness</div>'),
 (14.8, 19.7, "l", 710, f'<div class="ck">{chk(15.1)}Colour match to sample</div>'),
 (15.6, 19.7, "l", 860, f'<div class="ck">{chk(15.9)}Weight and pile height</div>'),
 (16.4, 19.7, "l", 1010, f'<div class="ck">{chk(16.7)}Backing glue and smell</div>'),
 (17.2, 19.7, "l", 1160, f'<div class="ck">{chk(17.5)}Shedding and edges</div>'),
 (19.8, 24.0, "z", 330, '<div class="h" style="font-size:80px">We find rug makers,<br>check samples and<br><em>inspect before you pay.</em></div>'),
 (20.0, 24.0, "", 800, ship.replace("19.9,3.6", "19.9,3.6")),
 (20.8, 24.0, "", 1080, '<div style="font:600 40px/1.4 Inter;color:#f0cf8c">Full buyer guide:</div><div style="font:600 40px/1.4 Inter;color:#fff" data-type="21.0">teakandtidesourcing.com/blog/rug-dhurrie-manufacturers-india</div>'),
]
mode = sys.argv[1]
for name, els, w in [("reel1-turmeric-regions-usa", R1, [4.75, 13.45, 19.7]), ("reel2-rug-types-australia", R2, [4.75, 13.05, 19.7])]:
    build(name, 24, w, els)
    render(name, 24, frames=[1.2, 3.4, 7.5, 12.0, 15.2, 18.6, 22.8]) if mode == "keys" else render(name, 24)
print("done")
