"""6 · 6 Ocak · 3D deney: Logon büyütünce neden bulanıklaşıyor?"""
import sys, os, json, base64
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", "tools"))
import reelkit as rk
st = json.load(open(os.path.join(D, "..", "state.json")))
R = [r for r in st["planned_reels"] if r.get("no") == 6][0]
A = rk.align(os.path.join(D, "voice.mp3"), R["script"]); K = rk.kare_imgs()
LOGO = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><circle cx="100" cy="100" r="92" fill="#FF2E93"/><path d="M58 130 L100 52 L142 130 Z" fill="#fff"/><circle cx="100" cy="138" r="14" fill="#fff"/></svg>'''
LOGO_URI = "data:image/svg+xml;base64," + base64.b64encode(LOGO.encode()).decode()
css = """
.kv{position:absolute;left:190px;top:470px;width:700px;height:400px;border-radius:26px;background:#F4F1E8;color:#111;box-shadow:0 50px 100px rgba(0,0,0,.6);opacity:0;overflow:hidden}
.kv .nm{position:absolute;left:300px;top:150px;font-family:'Inter Display';font-weight:800;font-size:46px}
.kv .sb{position:absolute;left:300px;top:212px;font-size:26px;color:#666}
#lg1,#lg2{position:absolute;left:60px;top:105px;width:190px;height:190px}
#lg1{image-rendering:pixelated}
.chip{position:absolute;padding:16px 34px;border-radius:999px;font-family:'Inter Display';font-weight:900;font-size:46px;opacity:0}
.zoom{position:absolute;top:470px;width:440px;height:440px;border-radius:40px;overflow:hidden;background:#F4F1E8;box-shadow:0 40px 90px rgba(0,0,0,.6);opacity:0}
#zp{position:absolute;left:-330px;top:-20px;width:1100px;height:1100px;image-rendering:pixelated}
#zv{position:absolute;left:-330px;top:-20px;width:1100px;height:1100px}
.zl{position:absolute;left:0;right:0;bottom:22px;text-align:center;font-weight:800;font-size:32px;color:#111}
.dot{position:absolute;width:22px;height:22px;border-radius:50%;background:#fff;border:5px solid #0B0B0D;opacity:0}
.fold{position:absolute;left:240px;top:500px;width:600px;height:460px;opacity:0}
.fold .bk{position:absolute;inset:0;border-radius:30px;background:#2a2c33}
.fold .tab{position:absolute;left:0;top:-36px;width:220px;height:60px;border-radius:20px 20px 0 0;background:#2a2c33}
.fl{position:absolute;left:60px;width:480px;height:84px;border-radius:18px;background:#F4F1E8;color:#111;display:flex;align-items:center;gap:18px;padding:0 24px;font-size:32px;font-weight:800;opacity:0}
.fl i{font-style:normal;padding:6px 12px;border-radius:10px;font-size:24px;color:#fff}
"""
body = f"""
<div class="hd" id="h1"><h1>Kartvizitler geldi,<br><em>logo bulanık mı?</em></h1></div>
<div class="hd" id="h2"><h1>Sorun logoda değil,<br><em>dosyada</em></h1></div>
<div class="hd" id="h3"><h1>Logonu <em>vektör</em> iste</h1></div>
<div class="kv" id="kv"><canvas id="lg1" width="24" height="24"></canvas><div class="nm">Kızılay Pasta</div><div class="sb">el yapımı pasta · Ankara</div></div>
<div class="chip" id="cpng" style="left:150px;top:960px;background:#2a2c33;color:#fff">PNG · JPG</div>
<div class="chip" id="csvg" style="left:560px;top:960px;background:#C6F24E;color:#0B0B0D">SVG · AI · PDF</div>
<div class="zoom" id="zA" style="left:70px"><canvas id="zp" width="24" height="24"></canvas><div class="zl">piksel</div></div>
<div class="zoom" id="zB" style="left:570px"><img id="zv" src="{LOGO_URI}"><div class="dot" id="d1" style="left:209px;top:30px"></div><div class="dot" id="d2" style="left:60px;top:95px"></div><div class="dot" id="d3" style="left:356px;top:95px"></div><div class="zl">çizgi</div></div>
<div class="fold" id="fd"><div class="tab"></div><div class="bk"></div>
 <div class="fl" id="f1" style="top:60px"><i style="background:#3a5cff">PNG</i>logo.png</div>
 <div class="fl" id="f2" style="top:170px"><i style="background:#FF2E93">SVG</i>logo.svg</div>
 <div class="fl" id="f3" style="top:280px"><i style="background:#0B0B0D">PDF</i>logo-vektor.pdf</div></div>
<div class="el" id="cta" style="left:0;right:0;top:1130px;text-align:center"><span class="pill">@ Matbaaya gidecek olanı etiketle</span></div>
<img id="lsrc" src="{LOGO_URI}" style="display:none">
{rk.kare_html("kr", K)}
"""
P = dict(card="Kartvizitler", file="Sorun logoda", png="PNG ve JPG", jag="büyüttükçe", svg="SVG", ai="AI ya da", line="çizgilerle", ask="Tasarımcından", des="Tasarımcıysan", cta="Matbaaya")
t = {k: rk.at(A, v) for k, v in P.items()}
js = f"""
const t={json.dumps(t)}; window.HL=['dosyada.','vektör','keskin','etiketle.'];
let ok=false; function prep(){{const im=$('lsrc'); if(!im.complete||!im.naturalWidth) return;
  for(const id of ['lg1','zp']){{const c=$(id).getContext('2d'); c.clearRect(0,0,24,24); c.drawImage(im,0,0,24,24);}} ok=true;}}
window.render=function(T){{
  if(!ok) prep();
  $('glow').style.transform=`scale(${{1+0.06*Math.sin(T*2)}})`;
  hd('h1',T,0,t.file-0.1); hd('h2',T,t.file,t.ask-0.1); hd('h3',T,t.ask,t.cta-0.1);
  // kutudan çıkan kartvizit
  const k=E((T-0.1)/0.7);
  st('kv',win(T,0,t.png,0.15,0.35),0,(1-k)*-500,0.9+0.1*k,0,`perspective(1600px) rotateX(${{28*(1-k)+8+3*Math.sin(T*1.2)}}deg) rotateY(${{-10+5*Math.sin(T*0.8)}}deg)`);
  $('lg1').style.filter=`blur(${{T>1.2?3.5:0}}px)`;
  st('cpng',win(T,t.file+0.4,t.png,0.2,0.3),0,0,Bk((T-t.file-0.4)/0.4)); st('csvg',win(T,t.file+0.9,t.png,0.2,0.3),0,0,Bk((T-t.file-0.9)/0.4));
  // yakınlaştırma: piksel vs çizgi
  st('zA',win(T,t.png,t.ask,0.3,0.3),0,(1-E((T-t.png)/0.5))*120,1,0,`perspective(1400px) rotateY(${{8}}deg)`);
  const zz=1+E((T-t.jag)/1.2)*0.6; $('zp').style.transform=`scale(${{zz}})`;
  st('zB',win(T,t.svg,t.ask,0.3,0.3),0,(1-E((T-t.svg)/0.5))*120,1,0,`perspective(1400px) rotateY(${{-8}}deg)`);
  $('zv').style.transform=`scale(${{1+E((T-t.line)/1.2)*0.6}})`;
  ['d1','d2','d3'].forEach((d,i)=>st(d,cl((T-t.line-0.3-i*0.2)/0.2),0,0,Bk((T-t.line-0.3-i*0.2)/0.3)));
  // teslim klasörü
  st('fd',win(T,t.ask,t.cta,0.3,0.3),0,(1-E((T-t.ask)/0.5))*120,1,0,`perspective(1600px) rotateX(${{6}}deg)`);
  [['f1',t.ask+0.5],['f2',t.ask+1.6],['f3',t.des+0.8]].forEach(([f,a])=>st(f,cl((T-a)/0.2),0,(1-E((T-a)/0.4))*-90));
  $('f2').style.boxShadow=T>t.ask+2.0?'0 0 0 5px #C6F24E':'none'; $('f3').style.boxShadow=T>t.des+1.2?'0 0 0 5px #C6F24E':'none';
  st('cta',win(T,t.cta+0.4,99,0.2,0.3),0,0,Bk((T-t.cta-0.4)/0.4));
  if(T<t.cta) kare('kr',T,T<t.file?'saskin':(T<t.ask?'goz':'mutlu'),930,1230,0.62);
  else kare('kr',T,'mutlu',540,780,1.3);
  $('kr').style.opacity=(T>t.cta-0.2&&T<t.cta+0.1)?0:1;
}};
"""
sfx = [[0.1, "whoosh"], [0.8, "pop"], [t["file"] + 0.4, "pop"], [t["file"] + 0.9, "pop"], [t["png"], "whoosh"], [t["jag"], "tick"], [t["svg"], "whoosh"], [t["line"] + 0.3, "pop2"],
       [t["ask"], "whoosh"], [t["ask"] + 0.5, "pop"], [t["ask"] + 1.6, "pop"], [t["des"] + 0.8, "ding"], [t["cta"] + 0.4, "pop2"]]
open(os.path.join(D, "scene.html"), "w").write(rk.page(body, js, sfx, round(A["dur"] + 0.6, 2), A["caps"], extra_css=css))
print(json.dumps(t))
