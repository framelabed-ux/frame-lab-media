"""12 · 18 Ocak · 3D deney: Videon sesi kapalı da anlaşılıyor mu?"""
import sys, os, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", "tools"))
import reelkit as rk
st = json.load(open(os.path.join(D, "..", "state.json")))
R = [r for r in st["planned_reels"] if r.get("no") == 12][0]
A = rk.align(os.path.join(D, "voice.mp3"), R["script"]); K = rk.kare_imgs()
css = """
#btn{position:absolute;left:390px;top:520px;width:300px;height:300px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#e9ff9e,#C6F24E 45%,#6e8f14);box-shadow:0 30px 0 #4c630c,0 60px 90px rgba(0,0,0,.6);display:flex;align-items:center;justify-content:center;font-size:150px;opacity:0}
.mock{position:absolute;left:170px;top:400px;width:500px;height:889px;border-radius:40px;overflow:hidden;background:linear-gradient(170deg,#2b2e37,#16171c);box-shadow:0 0 0 10px #0f0f12,0 0 0 13px #2b2b31,0 50px 110px rgba(0,0,0,.7);opacity:0}
.mk{position:absolute;left:100px;top:300px;width:300px;height:300px}
.mk img{width:100%;height:100%;mix-blend-mode:screen;-webkit-mask-image:radial-gradient(circle,#000 52%,transparent 70%)}
.qm{position:absolute;left:0;right:0;top:170px;text-align:center;font-family:'Inter Display';font-weight:900;font-size:120px;color:#FF2E93;opacity:0}
.ttl{position:absolute;left:26px;right:26px;top:70px;text-align:center;font-family:'Inter Display';font-weight:900;font-size:40px;line-height:1.1;color:#fff;opacity:0}
.ttl em{font-style:normal;color:#C6F24E}
.sub{position:absolute;left:50px;right:50px;text-align:center;font-weight:800;font-size:28px;line-height:1.2;color:#fff;background:rgba(0,0,0,.6);border-radius:12px;padding:8px 10px;opacity:0}
.ui{position:absolute;left:0;right:0;bottom:0;height:250px;background:linear-gradient(transparent,rgba(0,0,0,.85) 35%);opacity:0}
.ui .u{position:absolute;left:26px;bottom:120px;font-weight:800;font-size:24px;color:#fff}
.ui .l{position:absolute;left:26px;height:14px;border-radius:7px;background:rgba(255,255,255,.55)}
.ui .ic{position:absolute;right:22px;width:44px;height:44px;border-radius:12px;background:rgba(255,255,255,.75)}
.lbl{position:absolute;padding:10px 20px;border-radius:999px;font-weight:800;font-size:26px;opacity:0;white-space:nowrap}
#ring{position:absolute;left:760px;top:470px;width:150px;height:150px;opacity:0}
#ans{position:absolute;left:0;right:0;top:600px;display:flex;justify-content:center;gap:30px;opacity:0}
#ans span{padding:26px 40px;border-radius:30px;font-weight:800;font-size:42px}
"""
body = f"""
<div class="hd" id="h1"><h1>Sesi kapalı izleyen<br><em>ne anlıyor?</em></h1></div>
<div class="hd" id="h2"><h1>Sessize al,<br><em>ilk 3 saniyeye</em> bak</h1></div>
<div class="hd" id="h3"><h1>Değilse <em>üç şey</em> ekle</h1></div>
<div id="btn">🔇</div>
<div class="mock" id="mk"><div class="mk"><img src="{K['saskin_sag']}"></div><div class="qm" id="qm">?</div>
 <div class="ttl" id="tt">Fiyat sorulunca<br><em>ilk ne yazmalı?</em></div>
 <div class="sub" id="sb" style="top:690px">Önce iki soru sor:<br>Ne istiyorsun? Ne zamana?</div>
 <div class="ui" id="ui"><div class="u">@hesabin</div><div class="l" style="bottom:92px;width:300px"></div><div class="l" style="bottom:66px;width:220px"></div>
  <div class="ic" style="bottom:200px"></div><div class="ic" style="bottom:140px"></div><div class="ic" style="bottom:80px"></div></div></div>
<svg id="ring" viewBox="0 0 100 100"><circle cx="50" cy="50" r="42" stroke="#2a2a30" stroke-width="10" fill="none"/><circle id="rc" cx="50" cy="50" r="42" stroke="#C6F24E" stroke-width="10" fill="none" stroke-linecap="round" stroke-dasharray="263.9" transform="rotate(-90 50 50)"/><text id="rt" x="50" y="62" text-anchor="middle" font-size="34" font-weight="900" fill="#fff" font-family="Inter Display">3</text></svg>
<div class="lbl" id="g1" style="left:690px;top:470px;background:#C6F24E;color:#0B0B0D">1 · Tam cümle başlık</div>
<div class="lbl" id="g2" style="left:690px;top:870px;background:#C6F24E;color:#0B0B0D">2 · Altyazı</div>
<div class="lbl" id="g3" style="left:690px;top:940px;background:#C6F24E;color:#0B0B0D">3 · Kısa satırlar</div>
<div class="lbl" id="g4" style="left:690px;top:1160px;background:#FF2E93;color:#fff">Bu alan kapanır</div>
<div id="ans"><span style="background:#C6F24E;color:#0B0B0D">✓ Anlaşıldı</span><span style="background:#FF2E93;color:#fff">✗ Anlaşılmadı</span></div>
<div class="el" id="cta" style="left:0;right:0;top:820px;text-align:center"><span class="pill" style="background:#17181c;box-shadow:inset 0 0 0 3px #C6F24E">💬 Sonucu yorumlara yaz</span></div>
{rk.kare_html("kr", K)}
"""
P = dict(now="Bu videoyu", yours="Peki kendi", test="Test basit", mute="Videonu sessize", three="ilk üç", clear="Ne anlattığın", add="Değilse", h="ilk karede", sub="konuşmanın", mid="Altyazıyı", ig="alt kısım", go="Testi yap", cm="sonucu", ok="Anlaşıldı mı")
t = {k: rk.at(A, v) for k, v in P.items()}
js = f"""
const t={json.dumps(t)}; window.HL=['sesi kapalı','ortasına','yorumlara yaz:'];
window.render=function(T){{
  $('glow').style.transform=`scale(${{1+0.06*Math.sin(T*2)}})`;
  hd('h1',T,0,t.test-0.1); hd('h2',T,t.test,t.add-0.1); hd('h3',T,t.add,t.go-0.1);
  // dev sessiz düğmesi: Kare basar
  const press=T>t.mute&&T<t.mute+0.35;
  st('btn',win(T,0.1,t.three,0.3,0.3),0,press?24:0,1+0.03*Math.sin(T*3),0,`perspective(1400px) rotateX(${{18}}deg)`);
  $('btn').style.boxShadow=press?'0 6px 0 #4c630c,0 30px 60px rgba(0,0,0,.6)':'0 30px 0 #4c630c,0 60px 90px rgba(0,0,0,.6)';
  // telefon önizlemesi
  st('mk',win(T,t.three,t.go,0.3,0.3),0,(1-E((T-t.three)/0.5))*120,1,0,`perspective(1600px) rotateY(${{-6+3*Math.sin(T*0.7)}}deg)`);
  st('qm',win(T,t.three+0.4,t.add,0.2,0.3),0,0,Bk((T-t.three-0.4)/0.4));
  const rq=cl((T-t.three)/(t.add-t.three)); st('ring',win(T,t.three,t.add,0.2,0.2)); $('rc').setAttribute('stroke-dashoffset',263.9*rq); $('rt').textContent=Math.max(1,3-Math.floor(rq*3));
  st('tt',cl((T-t.h)/0.25),0,(1-E((T-t.h)/0.4))*-30); st('g1',win(T,t.h,t.go,0.2,0.3),0,0,Bk((T-t.h)/0.35));
  // altyazı: önce aşağıda, sonra ortaya taşınır
  const up=E((T-t.mid)/0.6); $('sb').style.top=(690-up*230)+'px'; st('sb',cl((T-t.sub)/0.25));
  st('g2',win(T,t.sub,t.go,0.2,0.3),0,0,Bk((T-t.sub)/0.35)); st('g3',win(T,t.sub+1.0,t.go,0.2,0.3),0,0,Bk((T-t.sub-1.0)/0.35));
  st('ui',cl((T-t.ig)/0.4)); st('g4',win(T,t.ig+0.4,t.go,0.2,0.3),0,0,Bk((T-t.ig-0.4)/0.35));
  st('ans',win(T,t.ok-0.4,99,0.25,0.3),0,0,Bk((T-t.ok+0.4)/0.4));
  st('cta',win(T,t.cm,99,0.2,0.3),0,0,Bk((T-t.cm)/0.4));
  if(T<t.three) kare('kr',T,T<t.mute?'saskin':'goz',300+ E((T-t.yours)/0.8)*90,1040-E((T-t.yours)/0.8)*120,0.9);
  else if(T<t.go) kare('kr',T,'mutlu',880,1060,0.62);
  else kare('kr',T,'goz',540,480,1.0);
  $('kr').style.opacity=(T>t.three-0.15&&T<t.three+0.1)||(T>t.go-0.15&&T<t.go+0.1)?0:1;
}};
"""
sfx = [[0.1, "whoosh"], [t["mute"], "pop2"], [t["three"], "whoosh"], [t["three"] + 0.4, "tick"], [t["add"], "whoosh"], [t["h"], "pop"], [t["sub"], "pop"], [t["sub"] + 1.0, "pop"], [t["mid"], "whoosh"], [t["ig"] + 0.4, "tick"], [t["cm"], "pop2"]]
open(os.path.join(D, "scene.html"), "w").write(rk.page(body, js, sfx, round(A["dur"] + 0.8, 2), A["caps"], extra_css=css))
print(json.dumps(t))
