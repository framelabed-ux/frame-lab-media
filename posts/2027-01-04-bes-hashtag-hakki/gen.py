"""5 · 4 Ocak · Piksel oyun: Hashtag hakkın artık beş"""
import sys, os, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", "tools"))
import reelkit as rk
st = json.load(open(os.path.join(D, "..", "state.json")))
R = [r for r in st["planned_reels"] if r.get("no") == 5][0]
A = rk.align(os.path.join(D, "voice.mp3"), R["script"]); K = rk.kare_imgs()
css = """
#bg{background:#0d0f14}
#grid{position:absolute;inset:0;background-image:linear-gradient(rgba(198,242,78,.06) 2px,transparent 2px),linear-gradient(90deg,rgba(198,242,78,.06) 2px,transparent 2px);background-size:60px 60px}
#scan{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.18) 0 3px,transparent 3px 6px);pointer-events:none;z-index:50}
.px{font-family:'Inter Display';font-weight:900;letter-spacing:4px}
#lvl{position:absolute;left:0;right:0;top:300px;text-align:center;font-size:96px;color:#C6F24E;text-shadow:6px 6px 0 #3d4d0b,12px 12px 0 #000;opacity:0}
#hud{position:absolute;left:70px;right:70px;top:150px;display:flex;justify-content:space-between;align-items:center;font-size:34px;color:#fff;opacity:0}
.slots{display:flex;gap:14px}.sl{width:58px;height:58px;border:5px solid #C6F24E;background:#1b2410;color:#C6F24E;font-size:34px;display:flex;align-items:center;justify-content:center}
.tg{position:absolute;padding:10px 18px;background:#262a35;border:4px solid #3b4150;color:#cfd3dc;font-size:28px;font-weight:800;opacity:0;white-space:nowrap}
.slot{position:absolute;left:140px;width:800px;height:96px;border:5px solid #3b4150;background:#151821;display:flex;align-items:center;gap:22px;padding:0 26px;font-size:34px;font-weight:800;opacity:0}
.slot .k{width:200px;color:#8a90a0;font-size:26px;letter-spacing:2px}
.slot .v{color:#C6F24E;text-transform:none;letter-spacing:1px}
#cap2{position:absolute;left:110px;width:860px;top:520px;border:5px solid #C6F24E;background:#151821;padding:34px;opacity:0}
#cap2 .k{font-size:26px;color:#8a90a0;letter-spacing:3px;margin-bottom:16px}
#cap2 .v{font-size:40px;font-weight:800;line-height:1.3;color:#fff}
#cap2 mark{background:#C6F24E;color:#0B0B0D;padding:0 6px}
#pk{position:absolute;width:240px;height:240px;image-rendering:pixelated;opacity:0;mix-blend-mode:screen}
"""
gen = ["#love", "#instagood", "#photooftheday", "#keşfet", "#tbt", "#follow", "#happy", "#like4like", "#instadaily", "#beautiful", "#fun", "#picoftheday"]
tags = "".join(f'<div class="tg" id="z{i}">{g}</div>' for i, g in enumerate(gen * 2))
slots = [("KONU", "#doğumgünüpastası"), ("SEKTÖR", "#pastane"), ("ŞEHİR", "#ankara"), ("ÖZEL", "#glutensizpasta"), ("ÖZEL", "#kızılaypasta")]
sl = "".join(f'<div class="slot px" id="s{i}" style="top:{470 + i * 120}px"><span class="k">{k}</span><span class="v">{v}</span></div>' for i, (k, v) in enumerate(slots))
body = f"""<div id="grid"></div>
<div id="hud" class="px"><span>HASHTAG HAKKI</span><div class="slots">{''.join(f'<div class="sl" id="h{i}">#</div>' for i in range(5))}</div></div>
<div id="lvl" class="px">YENİ SEVİYE</div>
{tags}{sl}
<div id="cap2"><div class="k px">AÇIKLAMA · İLK CÜMLE</div><div class="v"><mark>Ankara'da glutensiz doğum günü pastası</mark>, siparişler iki gün önceden.</div></div>
<div class="el" id="cta" style="left:0;right:0;top:1130px;text-align:center"><span class="pill" style="border-radius:0;box-shadow:6px 6px 0 #000">Ona yolla ➤</span></div>
<canvas id="pk" width="56" height="56"></canvas>
<img id="src" src="{K['mutlu_sag']}" style="display:none">
<div id="scan"></div>"""
P = dict(lvl="Yeni seviye", five="Hashtag hakkın", ig="Instagram bir", thirty="otuz tane", how="Beş hakkı", gen="Genel etiketleri", k1="Biri konunu", k2="biri sektörünü", k3="biri şehrini", k4="kalan ikisi", cap="Asıl iş", kw="Aranacak", cta="Hâlâ otuz")
t = {k: rk.at(A, v) for k, v in P.items()}
js = f"""
const t={json.dumps(t)}; window.HL=['beş.','ilk cümleye','yolla.'];
const pk=$('pk'),px=pk.getContext('2d'); let ready=false;
function pixKare(){{const im=$('src'); if(!im.complete)return; px.imageSmoothingEnabled=true; px.clearRect(0,0,56,56); px.drawImage(im,6,6,44,44); ready=true;}}
window.render=function(T){{
  if(!ready) pixKare();
  st('hud',win(T,0,t.cta,0.2,0.3));
  // kalan hak sayısı: başta 30 yazılı, sonra 5 kutu
  for(let i=0;i<5;i++){{const on=T>t.five+i*0.15; $('h'+i).style.opacity=on?1:0.15; $('h'+i).style.background=(T>[t.k1,t.k2,t.k3,t.k4,t.k4+0.9][i])?'#C6F24E':'#1b2410'; $('h'+i).style.color=(T>[t.k1,t.k2,t.k3,t.k4,t.k4+0.9][i])?'#0B0B0D':'#C6F24E';}}
  const blink=Math.floor(T*4)%2; st('lvl',win(T,0,t.ig,0.05,0.3)*(T<t.five?(0.6+0.4*blink):1),0,0,1+0.03*Math.sin(T*8));
  // 30 hashtag yağmuru, sonra patlama
  for(let i=0;i<24;i++){{const a=t.ig+i*0.08, x=60+(i*173)%860, y0=430+((i*97)%520);
     const fall=E((T-a)/0.4), boom=E((T-t.thirty-0.6)/0.6);
     const dx=(x-470)*boom*1.6, dy=(y0-700)*boom*1.6-400*boom;
     st('z'+i, cl((T-a)/0.15)*(1-boom)*(T<t.how?1:0), x+dx, y0-260*(1-fall)+dy, 1, (boom*180*((i%2)?1:-1)));}}
  // genel etiketler bırakılır (başlıkta)
  // 5 yuva
  [t.k1,t.k2,t.k3,t.k4,t.k4+0.9].forEach((a,i)=>st('s'+i,win(T,t.how+i*0.12,t.cap,0.2,0.3)*(T>a-0.05?1:0.35),(1-E((T-t.how-i*0.12)/0.35))*-300,0,T>a&&T<a+0.3?1.04:1));
  [0,1,2,3,4].forEach(i=>$('s'+i).style.borderColor=T>[t.k1,t.k2,t.k3,t.k4,t.k4+0.9][i]?'#C6F24E':'#3b4150');
  st('cap2',win(T,t.cap,t.cta,0.25,0.3),0,(1-E((T-t.cap)/0.4))*60);
  $('cap2').querySelector('mark').style.background=T>t.kw?'#C6F24E':'transparent'; $('cap2').querySelector('mark').style.color=T>t.kw?'#0B0B0D':'#fff';
  st('cta',win(T,t.cta+0.8,99,0.2,0.3),0,0,Bk((T-t.cta-0.8)/0.4));
  // piksel Kare
  const kx=T<t.cta?880:420, ky=T<t.cta?1230:760, ks=T<t.cta?0.7:1.3;
  pk.style.opacity=1; pk.style.transform=`translate(${{kx-120}}px,${{ky-120+Math.round(Math.sin(T*6))*8}}px) scale(${{ks}})`;
}};
"""
sfx = [[0.05, "ding"], [t["five"], "pop"], [t["ig"], "tick"], [t["thirty"] + 0.6, "whoosh"], [t["how"], "pop2"], [t["k1"], "pop"], [t["k2"], "pop"], [t["k3"], "pop"],
       [t["k4"], "pop"], [t["k4"] + 0.9, "pop"], [t["cap"], "whoosh"], [t["kw"], "ding"], [t["cta"] + 0.8, "pop2"]]
open(os.path.join(D, "scene.html"), "w").write(rk.page(body, js, sfx, round(A["dur"] + 0.6, 2), A["caps"], extra_css=css))
print(json.dumps(t))
