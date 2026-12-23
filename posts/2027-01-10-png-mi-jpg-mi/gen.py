"""8 · 10 Ocak · Hangisi?: PNG mi, JPG mi?"""
import sys, os, json, base64
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", "tools"))
import reelkit as rk
st = json.load(open(os.path.join(D, "..", "state.json")))
R = [r for r in st["planned_reels"] if r.get("no") == 8][0]
A = rk.align(os.path.join(D, "voice.mp3"), R["script"]); K = rk.kare_imgs()
LOGO = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><circle cx="100" cy="100" r="92" fill="#FF2E93"/><path d="M58 130 L100 52 L142 130 Z" fill="#fff"/><circle cx="100" cy="138" r="14" fill="#fff"/></svg>'
LU = "data:image/svg+xml;base64," + base64.b64encode(LOGO.encode()).decode()
css = """
.ph{position:absolute;top:440px;width:450px;height:600px;border-radius:30px;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.6);opacity:0;
 background:radial-gradient(circle at 30% 30%,rgba(255,220,150,.9) 0 40px,transparent 42px),radial-gradient(circle at 75% 20%,rgba(255,240,200,.6) 0 26px,transparent 28px),radial-gradient(circle at 60% 70%,rgba(255,200,120,.5) 0 60px,transparent 62px),linear-gradient(160deg,#8a5a3c,#4a2f22 55%,#2a1b15)}
.lg{position:absolute;left:125px;top:180px;width:200px;height:200px}
.wb{position:absolute;left:95px;top:150px;width:260px;height:260px;background:#fff}
.chk{position:absolute;left:95px;top:150px;width:260px;height:260px;background-image:linear-gradient(45deg,#ccc 25%,transparent 25%),linear-gradient(-45deg,#ccc 25%,transparent 25%),linear-gradient(45deg,transparent 75%,#ccc 75%),linear-gradient(-45deg,transparent 75%,#ccc 75%);background-size:40px 40px;background-position:0 0,0 20px,20px -20px,-20px 0;background-color:#fff;opacity:0}
.lbl{position:absolute;top:-30px;left:50%;margin-left:-34px;width:68px;height:68px;border-radius:50%;background:#0B0B0D;color:#fff;font-family:'Inter Display';font-weight:800;font-size:36px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px #2a2a30;z-index:3}
.ft{position:absolute;bottom:26px;left:50%;transform:translateX(-50%);padding:12px 30px;border-radius:999px;font-family:'Inter Display';font-weight:900;font-size:44px;opacity:0}
.rule{position:absolute;left:110px;top:450px;width:860px;border-radius:40px;background:#F4F1E8;color:#111;padding:44px 48px;box-shadow:0 40px 90px rgba(0,0,0,.6);opacity:0}
.rule h2{font-family:'Inter Display';font-weight:900;font-size:50px;margin-bottom:26px}
.rr{display:flex;align-items:center;justify-content:space-between;font-size:34px;font-weight:700;padding:20px 0;border-bottom:2px solid #e3dfd4;opacity:0}
.rr b{padding:8px 20px;border-radius:14px;color:#fff;font-size:30px}
#ring{position:absolute;left:470px;top:1060px;width:140px;height:140px;opacity:0}
"""
def photo(i, box):
    return (f'<div class="ph" id="p{i}" style="left:{50 if i == 1 else 580}px"><div class="lbl">{i}</div>'
            + ('<div class="wb" id="wb"></div>' if box else '') + f'<div class="chk" id="ck{i}"></div><img class="lg" id="lg{i}" src="{LU}">'
            + f'<div class="ft" id="ft{i}" style="background:{"#FF2E93" if box else "#C6F24E"};color:{"#fff" if box else "#0B0B0D"}">{"JPG" if box else "PNG"}</div></div>')
body = f"""
<div class="hd" id="h1"><h1>Logon fotoğrafta<br><em>beyaz kutuyla mı</em> çıkıyor?</h1></div>
<div class="hd" id="h2"><h1>Hangisi <em>doğru dosya?</em></h1></div>
<div class="hd" id="h3"><h1>Kural <em>basit</em></h1></div>
{photo(1, True)}{photo(2, False)}
<svg id="ring" viewBox="0 0 100 100"><circle cx="50" cy="50" r="42" stroke="#2a2a30" stroke-width="10" fill="none"/><circle id="rc" cx="50" cy="50" r="42" stroke="#C6F24E" stroke-width="10" fill="none" stroke-linecap="round" stroke-dasharray="263.9" transform="rotate(-90 50 50)"/></svg>
<div class="rule" id="ru"><h2>Hangi dosya?</h2>
 <div class="rr" id="r1"><span>Logo</span><b style="background:#0B0B0D">PNG · SVG</b></div>
 <div class="rr" id="r2"><span>İkon, üst üste binen her şey</span><b style="background:#0B0B0D">PNG · SVG</b></div>
 <div class="rr" id="r3" style="border:none"><span>Fotoğraf</span><b style="background:#FF2E93">JPG</b></div></div>
<div class="el" id="cta" style="left:0;right:0;top:1130px;text-align:center"><span class="pill">Müşterine gönder ➤</span></div>
{rk.kare_html("kr", K)}
"""
P = dict(two="İki logo", box="Birinin etrafında", clean="diğeri temiz", q="Fark nereden", jpg="Beyaz kutulu", nojpg="JPG şeffaf", fill="boş alanı", png="Temiz duran", keep="şeffaf zemini korur", rule="Kural", logo="Logo,", icon="ikon ve", photo="Fotoğraflar", cta="Logoyu yanlış")
t = {k: rk.at(A, v) for k, v in P.items()}
js = f"""
const t={json.dumps(t)}; window.HL=['JPG.','PNG;','PNG ya da SVG','JPG.','onlara gönder;'];
window.render=function(T){{
  $('glow').style.transform=`scale(${{1+0.06*Math.sin(T*2)}})`;
  hd('h1',T,0,t.q-0.1); hd('h2',T,t.q,t.rule-0.1); hd('h3',T,t.rule,t.cta-0.1);
  const inP=win(T,0,t.rule,0.3,0.3);
  st('p1',inP*cl((T-0.2)/0.3),(1-E((T-0.2)/0.5))*-200,0,1,-2+1.5*Math.sin(T*0.9),'perspective(1400px)');
  st('p2',inP*cl((T-0.9)/0.3),(1-E((T-0.9)/0.5))*200,0,1,2-1.5*Math.sin(T*0.9),'perspective(1400px)');
  $('p1').style.boxShadow=T>t.box&&T<t.clean?'0 0 0 6px #FF2E93,0 40px 90px rgba(0,0,0,.6)':'0 40px 90px rgba(0,0,0,.6)';
  $('p2').style.boxShadow=T>t.png?'0 0 0 6px #C6F24E,0 40px 90px rgba(0,0,0,.6)':(T>t.clean&&T<t.q?'0 0 0 6px #fff,0 40px 90px rgba(0,0,0,.6)':'0 40px 90px rgba(0,0,0,.6)');
  const rq=cl((T-t.q)/(t.jpg-t.q)); st('ring',win(T,t.q,t.jpg,0.2,0.15)); $('rc').setAttribute('stroke-dashoffset',263.9*rq);
  st('ft1',cl((T-t.jpg)/0.2),0,0,Bk((T-t.jpg)/0.35),0,'translateX(-50%)'); st('ft2',cl((T-t.png)/0.2),0,0,Bk((T-t.png)/0.35),0,'translateX(-50%)');
  // logo katmanını kaldır: altında ne var?
  const up1=S((T-t.nojpg)/0.6)*(1-S((T-t.png)/0.4)), up2=S((T-t.keep)/0.6);
  $('lg1').style.transform=`translate(${{up1*120}}px,${{-up1*120}}px)`; $('wb').style.transform=`translate(${{up1*120}}px,${{-up1*120}}px)`;
  $('ck1').style.opacity=0; $('ck1').style.transform=`translate(${{up1*120}}px,${{-up1*120}}px)`;
  $('wb').style.boxShadow=up1>0.05?'0 0 0 5px #FF2E93':'none';  // JPG: beyaz kutu logonun parçası
  $('ck2').style.opacity=up2>0.05?1:0; $('ck2').style.transform=`translate(${{up2*120}}px,${{-up2*120}}px)`; $('lg2').style.transform=`translate(${{up2*120}}px,${{-up2*120}}px)`;
  // kural kartı
  st('ru',win(T,t.rule,t.cta,0.3,0.3),0,(1-E((T-t.rule)/0.5))*100,1,0,`perspective(1600px) rotateX(${{5-5*E((T-t.rule)/0.6)}}deg)`);
  [['r1',t.logo],['r2',t.icon],['r3',t.photo]].forEach(([id,a])=>st(id,cl((T-a)/0.2),(1-E((T-a)/0.35))*-60,0));
  st('cta',win(T,t.cta+1.0,99,0.2,0.3),0,0,Bk((T-t.cta-1.0)/0.4));
  if(T<t.cta) kare('kr',T,T<t.jpg?'saskin':(T<t.rule?'goz':'mutlu'),T<t.rule?540:930,T<t.rule?1250:1230,0.62);
  else kare('kr',T,'goz',540,780,1.3);
  $('kr').style.opacity=(T>t.cta-0.2&&T<t.cta+0.1)||(T>t.q&&T<t.jpg)||(T>t.rule-0.15&&T<t.rule+0.1)?0:1;
}};
"""
sfx = [[0.2, "whoosh"], [0.9, "whoosh"], [t["box"], "pop"], [t["clean"], "pop"], [t["q"], "tick"], [t["jpg"], "pop2"], [t["nojpg"], "whoosh"], [t["png"], "ding"], [t["keep"], "whoosh"],
       [t["rule"], "whoosh"], [t["logo"], "tick"], [t["icon"], "tick"], [t["photo"], "tick"], [t["cta"] + 1.0, "pop2"]]
open(os.path.join(D, "scene.html"), "w").write(rk.page(body, js, sfx, round(A["dur"] + 0.6, 2), A["caps"], extra_css=css))
print(json.dumps(t))
