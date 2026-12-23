"""3 · 30 Aralık · Önce / sonra: Reel kapağın profilde neden kesiliyor?"""
import sys, os, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", "tools"))
import reelkit as rk
st = json.load(open(os.path.join(D, "..", "state.json")))
R = [r for r in st["planned_reels"] if r.get("no") == 3][0]
A = rk.align(os.path.join(D, "voice.mp3"), R["script"]); K = rk.kare_imgs()
def cover(cid, title_top, extra=""):
    return f"""<div id="{cid}" style="position:absolute;inset:0;background:linear-gradient(160deg,#20222a,#0f1013);overflow:hidden;{extra}">
 <div style="position:absolute;left:0;right:0;top:{title_top}%;text-align:center;font-family:'Inter Display';font-weight:900;color:#C6F24E;font-size:1em;line-height:1">3 HATA</div>
 <div style="position:absolute;left:0;right:0;top:{title_top+11}%;text-align:center;font-weight:800;color:#fff;font-size:.42em">kapakta yapılan</div>
 <img src="{K['saskin_sag']}" style="position:absolute;left:18%;width:64%;top:{title_top+22}%;mix-blend-mode:screen;-webkit-mask-image:radial-gradient(circle,#000 52%,transparent 70%)"></div>"""
css = """
.grid{position:absolute;left:22px;right:22px;top:250px;display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
.cell{position:relative;aspect-ratio:3/4;background:#e9e9ee;overflow:hidden}
.big{position:absolute;left:330px;top:330px;width:420px;height:747px;border-radius:22px;overflow:hidden;font-size:110px;box-shadow:0 40px 90px rgba(0,0,0,.6)}
.crop{position:absolute;left:0;right:0;background:rgba(255,46,147,.55);display:flex;align-items:center;justify-content:center;color:#fff;font-weight:800;font-size:30px;opacity:0}
.frame{position:absolute;left:-6px;right:-6px;border:6px solid #C6F24E;border-radius:10px;opacity:0}
.badge{position:absolute;padding:10px 22px;border-radius:999px;font-weight:800;font-size:30px;opacity:0}
.pv{position:absolute;left:24px;right:24px;bottom:40px;height:86px;border-radius:20px;background:#F2F2F5;display:flex;align-items:center;justify-content:space-between;padding:0 26px;font-size:28px;font-weight:700;opacity:0}
.tg{width:84px;height:48px;border-radius:24px;background:#d0d0d6;position:relative}.tg i{position:absolute;top:4px;left:4px;width:40px;height:40px;border-radius:50%;background:#fff}
"""
cells = "".join(f'<div class="cell" id="g{i}" style="background:{c}"></div>' for i, c in enumerate(["#d7e7c3", "#f3d5e2", "#cfd8f0", "#efe4cf", "#d9d1f0", "#cde9e4"]))
body = f"""
<div class="hd" id="h1"><h1>Reel kapağın profilde<br><em>neden kesiliyor?</em></h1></div>
<div class="hd" id="h2"><h1>Izgara artık <em>3:4</em></h1><p>Dikey kapağın üstü ve altı kırpılıyor</p></div>
<div class="hd" id="h3"><h1>Önemli olan <em>ortada</em> kalsın</h1></div>
<div class="el phone" id="ph" style="left:200px;top:400px;width:680px;height:880px"><div class="scr">
 <div style="position:absolute;left:0;right:0;top:40px;text-align:center;font-weight:800;font-size:30px">kizilaypasta</div>
 <div style="position:absolute;left:0;right:0;top:100px;display:flex;justify-content:space-around;font-size:22px;color:#666;text-align:center"><div><b style="display:block;font-size:30px;color:#111">48</b>gönderi</div><div><b style="display:block;font-size:30px;color:#111">212</b>takipçi</div><div><b style="display:block;font-size:30px;color:#111">96</b>takip</div></div>
 <div class="grid"><div class="cell" id="gc" style="font-size:52px">{cover('cvA', -2)}{cover('cvB', 24, 'opacity:0')}</div>{cells}</div>
 <div class="pv" id="pv">Profil önizlemesi<div class="tg" id="tg"><i id="tgi"></i></div></div>
</div></div>
<div class="big el" id="bg9">{cover('bA', 6)}
 <div class="crop" id="cr1" style="top:0;height:12.5%">kırpılır</div><div class="crop" id="cr2" style="bottom:0;height:12.5%">kırpılır</div>
 <div class="frame" id="fr" style="top:12.5%;bottom:12.5%"></div></div>
<div class="badge" id="bd" style="left:780px;top:640px;background:#C6F24E;color:#0B0B0D">3:4</div>
<div class="el" id="cta" style="left:0;right:0;top:1120px;text-align:center"><span class="pill">🔖 Kaydet</span></div>
{rk.kare_html("kr", K)}
"""
P = dict(post="Reel'ini", cut="profiline", why="Neden?", ig="Instagram", ratio="üçe dört", top="Dikey Reel", fix="Çözüm", mid="Kapaktaki", edge="üst ve alt", prev="Kapağı seçerken", save="Kaydet")
t = {k: rk.at(A, v) for k, v in P.items()}
js = f"""
const t={json.dumps(t)}; window.HL=['üçe dört','ortada','Kaydet;'];
window.render=function(T){{
  $('glow').style.transform=`scale(${{1+0.06*Math.sin(T*2)}})`;
  hd('h1',T,0,t.ig-0.1); hd('h2',T,t.ig,t.fix-0.1); hd('h3',T,t.fix,t.save-0.1);
  const showPh=win(T,0,t.ig,0.3,0.3)+win(T,t.fix,t.save,0.3,0.3);
  st('ph',cl(showPh),0,(1-E(T/0.5))*120,1,0,`perspective(1600px) rotateY(${{-5+3*Math.sin(T*0.6)}}deg)`);
  // ızgaraya düşen kapak (önce: başlık kesik)
  const drop=E((T-t.cut)/0.6); $('gc').style.transform=`scale(${{1+(1-drop)*0.6}})`; $('gc').style.boxShadow=T>t.cut+0.6&&T<t.ig?'0 0 0 5px #FF2E93':'none';
  $('cvA').style.opacity=T<t.fix+0.5?1:1-E((T-t.fix-0.5)/0.4); $('cvB').style.opacity=T<t.fix+0.5?0:E((T-t.fix-0.5)/0.4);
  $('gc').style.boxShadow=T>t.fix+0.9&&T<t.save?'0 0 0 5px #C6F24E':$('gc').style.boxShadow;
  // büyük 9:16 kapak + 3:4 çerçeve
  st('bg9',win(T,t.ig+0.1,t.fix,0.35,0.3),0,(1-E((T-t.ig)/0.5))*80,1,0,'translateX(-120px)');
  st('fr',cl((T-t.ratio)/0.3)); st('cr1',cl((T-t.top)/0.3)); st('cr2',cl((T-t.top-0.3)/0.3));
  st('bd',win(T,t.ratio,t.fix,0.2,0.3),0,0,Bk((T-t.ratio)/0.4));
  // profil önizlemesi anahtarı
  st('pv',win(T,t.prev,t.save,0.25,0.3)); const on=T>t.prev+0.8; $('tg').style.background=on?'#C6F24E':'#d0d0d6'; $('tgi').style.left=on?'40px':'4px';
  st('cta',win(T,t.save,99,0.2,0.3),0,0,Bk((T-t.save)/0.4));
  if(T<t.save) kare('kr',T,T<t.ig?'saskin':(T<t.fix?'goz':'mutlu'),940,1230,0.62);
  else kare('kr',T,'mutlu',540,800,1.3);
  $('kr').style.opacity=(T>t.save-0.2&&T<t.save+0.1)?0:1;
}};
"""
sfx = [[t["cut"], "whoosh"], [t["cut"] + 0.6, "pop"], [t["ig"] + 0.1, "whoosh"], [t["ratio"], "ding"], [t["top"], "tick"], [t["top"] + 0.3, "tick"],
       [t["fix"], "whoosh"], [t["fix"] + 0.5, "pop2"], [t["prev"] + 0.8, "pop"], [t["save"], "ding"]]
open(os.path.join(D, "scene.html"), "w").write(rk.page(body, js, sfx, round(A["dur"] + 0.6, 2), A["caps"], extra_css=css))
print(json.dumps(t))
