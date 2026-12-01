import subprocess, pathlib
CSS = """*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1920px;overflow:hidden;background:linear-gradient(160deg,#0c3326 0%,#123f2f 60%,#0b2c21 100%);font-family:Inter,sans-serif;color:#f4efe2;position:relative}
#globe{position:absolute;left:470px;top:-170px;width:860px;height:860px;opacity:.38}
.top{position:absolute;left:70px;top:90px;display:flex;align-items:center;gap:20px;z-index:5}
.top img{width:86px;height:86px;border-radius:50%}.top b{font:700 38px/1 "TeX Gyre Pagella",serif;letter-spacing:.14em;color:#fff}.top b i{font-style:normal;color:#f0cf8c}
.top small{display:block;font:500 16px/1 "TeX Gyre Pagella",serif;letter-spacing:.5em;color:#f0cf8c;margin-top:8px}
.el{position:absolute;left:70px;right:70px;opacity:0;will-change:transform,opacity}
.kick{font:700 30px/1 Inter;letter-spacing:.22em;color:#f0cf8c;text-transform:uppercase}
.h{font:700 92px/1.05 "TeX Gyre Pagella",serif;color:#fff}.h em{color:#f0cf8c}
.c{background:rgba(255,255,255,.06);border:2px solid rgba(240,207,140,.45);border-radius:28px;padding:26px 30px;display:flex;gap:26px;align-items:center}
.c .ic{width:104px;height:104px;border-radius:24px;background:rgba(240,207,140,.12);display:grid;place-items:center;flex:none}
.c b{display:block;font:700 46px/1.1 "TeX Gyre Pagella",serif;color:#fff}.c span{display:block;font:400 29px/1.35 Inter;color:#e6e1d3;margin-top:8px}
.ck{display:flex;align-items:center;gap:28px;font:600 50px/1.2 Inter;color:#fff}
.ck .dot{width:66px;height:66px;border-radius:50%;background:#f0cf8c;display:grid;place-items:center;flex:none}
.bar{position:absolute;left:0;right:0;bottom:0;height:200px;background:#081f17;border-top:5px solid #c9a24a;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;z-index:5}
.bar b{font:700 44px/1 Inter;color:#fff}.bar b span{color:#f0cf8c;letter-spacing:.16em;margin-right:16px}.bar small{font:500 32px/1 Inter;color:#e6e1d3}
#prog{position:absolute;left:0;top:0;height:8px;background:#f0cf8c;z-index:6}
#wipe{position:absolute;top:0;bottom:0;width:1400px;left:-1500px;background:linear-gradient(90deg,transparent,#c9a24a 30%,#f0cf8c 50%,#c9a24a 70%,transparent);opacity:.9;z-index:4;transform:skewX(-14deg)}
.pt{position:absolute;width:10px;height:10px;border-radius:50%;background:#f0cf8c}
"""
JS = r"""
var D=%DUR%,WIPES=%WIPES%;
function cl(x){return Math.max(0,Math.min(1,x))}function ez(x){x=cl(x);return 1-Math.pow(1-x,3)}
function back(x){x=cl(x);var c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}
var E=[].slice.call(document.querySelectorAll('.el')),DR=[].slice.call(document.querySelectorAll('[data-draw]'));
DR.forEach(function(p){var L=p.getTotalLength?p.getTotalLength():400;p.__L=L;p.style.strokeDasharray=L;p.style.strokeDashoffset=L});
var SP=[].slice.call(document.querySelectorAll('[data-spin]')),BB=[].slice.call(document.querySelectorAll('[data-bob]')),TY=[].slice.call(document.querySelectorAll('[data-type]')),CN=[].slice.call(document.querySelectorAll('[data-count]')),MV=[].slice.call(document.querySelectorAll('[data-move]')),FL=[].slice.call(document.querySelectorAll('[data-fill]'));
TY.forEach(function(e){e.__t=e.textContent;e.textContent=''});
var P=[];for(var i=0;i<26;i++){var d=document.createElement('div');d.className='pt';document.body.appendChild(d);P.push({e:d,x:(i*397)%1080,y:(i*631)%1700+100,s:.4+(i%5)*.15,v:18+(i%7)*6})}
window.render=function(t){document.getElementById('prog').style.width=(t/D*100)+'%';
 var mg=document.getElementById('mer'),hh='';for(var m=0;m<8;m++){var th=(t*0.45+m*Math.PI/8)%Math.PI;var rx=Math.abs(290*Math.cos(th));hh+='<ellipse cx="300" cy="300" rx="'+rx.toFixed(1)+'" ry="290" opacity="'+(0.35+0.65*Math.sin(th)).toFixed(2)+'"/>'}mg.innerHTML=hh;document.getElementById('globe').style.transform='rotate(-18deg)';
 P.forEach(function(p){var y=(p.y-t*p.v)%1800;if(y<0)y+=1800;p.e.style.transform='translate('+(p.x+Math.sin(t*1.3+p.y)*20)+'px,'+y+'px) scale('+p.s+')';p.e.style.opacity=.10+.12*Math.sin(t*2+p.x)});
 var w=document.getElementById('wipe'),wx=-1500;WIPES.forEach(function(a){var k=(t-a)/0.6;if(k>=0&&k<=1)wx=-1500+k*3200});w.style.left=wx+'px';
 E.forEach(function(e){var a=+e.dataset.a,b=+e.dataset.b,m=e.dataset.d,k=(t-a)/0.55,o=Math.min(ez(k),1-ez((t-b)/0.35));
  var dx=0,dy=0,s=1;if(m==='l'){dx=(1-ez(k))*-160}else if(m==='r'){dx=(1-ez(k))*160}else if(m==='p'){s=k<=0?0.6:Math.min(back(k),1.08);if(k>1)s=1}else if(m==='z'){s=.85+.15*ez(k)}else{dy=(1-ez(k))*70}
  e.style.opacity=Math.max(0,o);e.style.transform='translate('+dx+'px,'+dy+'px) scale('+s+')'});
 DR.forEach(function(p){var a=+p.dataset.draw.split(',')[0],du=+p.dataset.draw.split(',')[1];p.style.strokeDashoffset=p.__L*(1-ez((t-a)/du))});
 SP.forEach(function(e){var v=+e.dataset.spin;e.style.transform='rotate('+(t*v)+'deg)'});
 BB.forEach(function(e){var a=+e.dataset.bob;e.style.transform='translateY('+(Math.sin(t*3+a)*a)+'px)'});
 TY.forEach(function(e){var a=+e.dataset.type,n=Math.floor(cl((t-a)/1.6)*e.__t.length);e.textContent=e.__t.slice(0,n)+(n<e.__t.length&&t>a?'|':'')});
 CN.forEach(function(e){var x=e.dataset.count.split(','),a=+x[0],to=+x[1];e.textContent=Math.round(ez((t-a)/1.2)*to)});
 MV.forEach(function(e){var x=e.dataset.move.split(','),a=+x[0],du=+x[1],dx=+x[2];e.style.transform='translateX('+(ez((t-a)/du)*dx)+'px) translateY('+(Math.sin(t*4)*4)+'px)'});
 FL.forEach(function(e){var x=e.dataset.fill.split(','),a=+x[0],du=+x[1],h=+x[2];var k=ez((t-a)/du);e.setAttribute('height',h*k);e.setAttribute('y',+e.dataset.base-h*k)});
};render(0);"""
def build(name, dur, wipes, els):
    html = "".join(f'<div class="el" data-a="{a}" data-b="{b}" data-d="{d}" style="top:{y}px">{h}</div>' for a, b, d, y, h in els)
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<svg id="globe" viewBox="0 0 600 600" fill="none" stroke="#f0cf8c" stroke-width="1.6"><circle cx="300" cy="300" r="290" stroke-width="2.2"/><ellipse cx="300" cy="70" rx="176.6" ry="21.2"/><ellipse cx="300" cy="140" rx="241.9" ry="29.0"/><ellipse cx="300" cy="220" rx="278.7" ry="33.4"/><ellipse cx="300" cy="300" rx="290.0" ry="34.8"/><ellipse cx="300" cy="380" rx="278.7" ry="33.4"/><ellipse cx="300" cy="460" rx="241.9" ry="29.0"/><ellipse cx="300" cy="530" rx="176.6" ry="21.2"/><g id="mer"></g></svg>
<div id="prog"></div><div id="wipe"></div>
<div class="top"><img src="logo-seal.webp"><div><b>TEAK <i>&amp;</i> TIDE</b><small>SOURCING</small></div></div>
{html}
<div class="bar"><b><span>WHATSAPP</span>+91 70423 67845</b><small>teakandtidesourcing.com</small></div>
<script>{JS.replace('%DUR%', str(dur)).replace('%WIPES%', str(wipes))}</script></body></html>"""
    pathlib.Path(f"{name}.html").write_text(page)
def render(name, dur, fps=30, frames=None):
    from playwright.sync_api import sync_playwright
    out = f"{name}.part.mp4"
    ff = None
    if frames is None:
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg", "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto(f"file://{pathlib.Path(name + '.html').resolve()}"); pg.wait_for_timeout(400)
        for t in (frames if frames is not None else [i / fps for i in range(int(dur * fps))]):
            pg.evaluate(f"render({t})"); img = pg.screenshot(type="jpeg", quality=92)
            if ff: ff.stdin.write(img)
            else: open(f"{name}_k{t:05.1f}.jpg", "wb").write(img)
        b.close()
    if ff:
        ff.stdin.close(); ff.wait(); pathlib.Path(out).rename(f"{name}.mp4")
