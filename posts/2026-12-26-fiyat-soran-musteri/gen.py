"""1 · 26 Aralık · DM sahnesi: Müşteri fiyat sorunca ilk ne yazmalısın?"""
import sys, os, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", "tools"))
import reelkit as rk
st = json.load(open(os.path.join(D, "..", "state.json")))
R = [r for r in st["planned_reels"] if r.get("no") == 1][0]
A = rk.align(os.path.join(D, "voice.mp3"), R["script"]); K = rk.kare_imgs()
css = """
.dm{position:absolute;left:0;right:0;top:0;height:128px;background:#fff;border-bottom:1px solid #eee;display:flex;align-items:center;gap:16px;padding:46px 28px 0}
.av{width:58px;height:58px;border-radius:50%;background:linear-gradient(135deg,#d9c7f2,#f4c6dc);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:22px;color:#5a3d6b}
.nm{font-weight:800;font-size:27px}.sub{font-size:20px;color:#8e8e93;margin-top:2px}
.b{position:absolute;max-width:460px;padding:20px 26px;border-radius:32px;font-size:31px;line-height:1.3;opacity:0}
.in{left:24px;background:#EFEFF2;color:#111;border-bottom-left-radius:8px}
.out{right:24px;background:#3a5cff;color:#fff;border-bottom-right-radius:8px}
.seen{position:absolute;right:30px;font-size:19px;color:#8e8e93;opacity:0}
.bar{position:absolute;left:20px;right:20px;bottom:26px;height:72px;border-radius:36px;background:#F2F2F5;display:flex;align-items:center;padding:0 28px;font-size:26px;color:#9a9aa0}
.offer{position:absolute;right:24px;width:500px;border-radius:30px;background:#fff;box-shadow:0 10px 30px rgba(0,0,0,.12),inset 0 0 0 2px #e6e6ea;padding:24px 26px;opacity:0}
.offer h3{font-family:'Inter Display';font-size:30px;font-weight:800;margin-bottom:12px}
.ln{display:flex;gap:12px;align-items:flex-start;font-size:27px;line-height:1.3;margin-top:12px;opacity:0}
.ck{flex:none;width:34px;height:34px;border-radius:50%;background:#C6F24E;color:#0B0B0D;font-weight:900;font-size:22px;display:flex;align-items:center;justify-content:center}
.strike{position:absolute;left:-8px;right:-8px;top:50%;height:6px;border-radius:3px;background:#FF2E93;transform-origin:left;transform:scaleX(0)}
"""
body = f"""
<div class="hd" id="h1"><h1>Müşteri fiyat sordu.<br><em>İlk ne yazıyorsun?</em></h1></div>
<div class="hd" id="h2"><h1>Önce <em>iki soru</em> sor</h1></div>
<div class="hd" id="h3"><h1>Sonra fiyatı <em>yazılı</em> ver</h1></div>
<div class="el phone" id="ph" style="left:200px;top:400px;width:680px;height:880px"><div class="scr">
 <div class="dm"><div class="av">KL</div><div><div class="nm">Kafe Lavanta</div><div class="sub">Şu an aktif</div></div></div>
 <div class="b in" id="m1" style="top:170px">Merhaba, fiyat alabilir miyim?</div>
 <div class="b out" id="m2" style="top:290px"><span style="position:relative">5.000 TL<span class="strike" id="sk"></span></span></div>
 <div class="seen" id="seen" style="top:372px">Görüldü</div>
 <div class="b in" id="m3" style="top:440px">Bir de kartvizitle sosyal medya da olsa? 🙏</div>
 <div class="b out" id="q1" style="top:290px">Tam olarak ne istiyorsunuz?</div>
 <div class="b out" id="q2" style="top:410px">Ne zamana lazım?</div>
 <div class="b in" id="c1" style="top:510px">Logo, kartvizit ve sosyal medya seti. Ay sonuna.</div>
 <div class="offer" id="of" style="top:300px"><h3>Teklif</h3>
  <div class="ln" id="l1"><div class="ck">✓</div><div><b>İçinde:</b> logo, kartvizit, sosyal medya seti</div></div>
  <div class="ln" id="l2"><div class="ck">✓</div><div><b>Revizyon:</b> 2 tur</div></div>
  <div class="ln" id="l3"><div class="ck">✓</div><div><b>Teslim:</b> 10 iş günü</div></div>
  <div class="ln" id="l4" style="margin-top:18px;font-size:28px"><div class="ck" style="background:#FF2E93;color:#fff">₺</div><div><b>Toplam: 14.000 TL</b></div></div>
 </div>
 <div class="bar"><span id="typ">Mesaj yaz…</span></div>
</div></div>
<div class="el" id="cta" style="left:0;right:0;top:760px;text-align:center"><span class="pill">Freelancer arkadaşına ilet ➤</span></div>
{rk.kare_html("kr", K)}
"""
P = dict(ask="Mesaj geldi", num="Çoğumuz", then="Sonra ya", two="Rakamdan", q1="Tam olarak", q2="Ne zamana", why="Çünkü", offer="Cevapları", cta="Her hafta")
t = {k: rk.at(A, v) for k, v in P.items()}
js = f"""
const t={json.dumps(t)}; window.HL=['iki soru','yazılı','ilet'];
window.render=function(T){{
  $('glow').style.transform=`scale(${{1+0.06*Math.sin(T*2)}})`;
  hd('h1',T,0,t.two-0.1); hd('h2',T,t.two,t.offer-0.1); hd('h3',T,t.offer,t.cta-0.1);
  const pv=win(T,0,t.cta+0.2,0.3,0.4); st('ph',pv,0,(1-E(T/0.5))*120,1-0.06*S((T-t.cta)/0.5),0,`perspective(1600px) rotateY(${{-6+3*Math.sin(T*0.6)}}deg)`);
  const pop=(id,a,b)=>st(id,win(T,a,b,0.15,0.2),0,(1-E((T-a)/0.3))*30,0.9+0.1*Bk((T-a)/0.35));
  pop('m1',0.9,99);
  // yanlış refleks: rakamı yaz, gönder
  const typing=T>t.num&&T<t.num+1.1; $('typ').textContent= typing? '5.000 TL'.slice(0,Math.ceil((T-t.num)/1.0*8)) : 'Mesaj yaz…';
  $('typ').style.color=typing?'#111':'#9a9aa0';
  pop('m2',t.num+1.15,t.two); st('seen',win(T,t.then,t.two,0.2,0.2));
  pop('m3',t.then+1.4,t.two); $('sk').style.transform=`scaleX(${{E((T-(t.then+1.6))/0.4)}})`;
  // doğru sıra
  pop('q1',t.q1,t.offer); pop('q2',t.q2,t.offer); pop('c1',t.why+0.6,t.offer);
  st('of',win(T,t.offer+0.2,t.cta+0.2,0.25,0.3),0,(1-E((T-t.offer-0.2)/0.4))*60,0.92+0.08*Bk((T-t.offer-0.2)/0.4));
  const L=[t.offer+1.6, S2(1), S2(2), S2(3)];
  ['l1','l2','l3','l4'].forEach((id,i)=>st(id,cl((T-L[i])/0.2),(1-E((T-L[i])/0.3))*20,0));
  // kapanış
  st('cta',win(T,t.cta+0.5,99,0.25,0.3),0,0,Bk((T-t.cta-0.5)/0.4));
  if(T<t.cta) kare('kr',T,T<t.two?'saskin':(T<t.offer?'goz':'mutlu'),150,1150,0.72);
  else kare('kr',T,'mutlu',540,560+ (1-E((T-t.cta)/0.5))*500,1.25);
}};
function S2(i){{return CAPS[CAPS.findIndex(c=>c.text.startsWith('içinde'))+(i-1)]?.t0 ?? 99;}}
"""
sfx = [[0.9, "pop"], [t["num"] + 1.15, "whoosh"], [t["then"] + 1.4, "pop"], [t["then"] + 1.6, "tick"], [t["two"], "whoosh"],
       [t["q1"], "pop"], [t["q2"], "pop"], [t["why"] + 0.6, "pop"], [t["offer"] + 0.2, "ding"], [t["cta"] + 0.5, "pop2"]]
open(os.path.join(D, "scene.html"), "w").write(rk.page(body, js, sfx, round(A["dur"] + 0.6, 2), A["caps"], extra_css=css))
print(json.dumps(t))
