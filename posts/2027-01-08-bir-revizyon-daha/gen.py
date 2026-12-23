"""7 · 8 Ocak · DM sahnesi: 'Sadece küçük bir değişiklik daha'"""
import sys, os, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", "tools"))
import reelkit as rk
st = json.load(open(os.path.join(D, "..", "state.json")))
R = [r for r in st["planned_reels"] if r.get("no") == 7][0]
A = rk.align(os.path.join(D, "voice.mp3"), R["script"]); K = rk.kare_imgs()
css = """
.dm{position:absolute;left:0;right:0;top:0;height:128px;background:#fff;border-bottom:1px solid #eee;display:flex;align-items:center;gap:16px;padding:46px 28px 0}
.av{width:58px;height:58px;border-radius:50%;background:linear-gradient(135deg,#ffd9c2,#f6c1d8);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:22px;color:#7a3d4b}
.nm{font-weight:800;font-size:27px}.sub{font-size:20px;color:#8e8e93;margin-top:2px}
.b{position:absolute;left:24px;max-width:500px;padding:20px 26px;border-radius:32px;border-bottom-left-radius:8px;font-size:30px;line-height:1.3;background:#EFEFF2;color:#111;opacity:0}
#cnt{position:absolute;right:-30px;top:-30px;width:130px;height:130px;border-radius:50%;background:#FF2E93;color:#fff;font-family:'Inter Display';font-weight:900;font-size:70px;display:flex;align-items:center;justify-content:center;box-shadow:0 20px 40px rgba(0,0,0,.4);opacity:0}
.doc{position:absolute;left:140px;top:430px;width:800px;border-radius:34px;background:#F4F1E8;color:#111;padding:44px 48px;box-shadow:0 40px 90px rgba(0,0,0,.6);opacity:0}
.doc h2{font-family:'Inter Display';font-weight:900;font-size:50px;margin-bottom:22px}
.row{display:flex;justify-content:space-between;font-size:32px;padding:16px 0;border-bottom:2px solid #e3dfd4}
.miss{margin-top:22px;height:110px;border-radius:20px;border:5px dashed #FF2E93;display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:800;color:#FF2E93}
.add{margin-top:22px;border-radius:20px;background:#C6F24E;padding:22px 26px;font-size:32px;font-weight:800;line-height:1.35;opacity:0}
.sh{position:absolute;top:1010px;width:300px;text-align:center;font-size:34px;font-weight:800;opacity:0}
.sh i{display:block;font-style:normal;font-size:96px;margin-bottom:6px}
"""
body = f"""
<div class="hd" id="h1"><h1>"Sadece küçük bir<br><em>değişiklik daha</em>"</h1></div>
<div class="hd" id="h2"><h1>Sorun müşteride değil,<br><em>anlaşmada</em></h1></div>
<div class="hd" id="h3"><h1>Teklifine <em>bir satır</em> ekle</h1></div>
<div class="el phone" id="ph" style="left:200px;top:400px;width:680px;height:880px"><div class="scr">
 <div class="dm"><div class="av">BM</div><div><div class="nm">Butik Mina</div><div class="sub">yazıyor…</div></div></div>
 <div class="b" id="m0" style="top:170px">Çok güzel olmuş, sadece küçük bir değişiklik daha 🙏</div>
 {''.join(f'<div class="b" id="m{i}" style="top:{232 + i * 76}px;white-space:nowrap">Küçük bir değişiklik daha 🙏</div>' for i in range(1, 8))}
</div><div id="cnt">1</div></div>
<div class="doc" id="dc"><h2>Teklif</h2>
 <div class="row"><span>Logo + sosyal medya seti</span><b>14.000 TL</b></div>
 <div class="row"><span>Teslim</span><b>10 iş günü</b></div>
 <div class="miss" id="ms">Revizyon: ?</div>
 <div class="add" id="ad">Fiyata 2 revizyon dahildir;<br><span id="ad2" style="opacity:0">sonraki her revizyon ayrıca ücretlendirilir.</span></div></div>
<div class="sh" id="s1" style="left:170px"><i>🛡️</i>Sen</div><div class="sh" id="s2" style="left:610px"><i>🛡️</i>Müşterin</div>
<div class="el" id="cta" style="left:0;right:0;top:1130px;text-align:center"><span class="pill">Tasarımcı arkadaşını kurtar ➤</span></div>
{rk.kare_html("kr", K)}
"""
P = dict(msg="Mesaj", ok="Çok güzel", eight="sekizinci küçük", why="Sorun müşteride", free="Revizyon sayısı", add="Teklifine", l1="Fiyata iki", l2="sonraki her", both="Bu cümle", fine="kimse kendini", cta="Sekizinci revizyondaki")
t = {k: rk.at(A, v) for k, v in P.items()}
js = f"""
const t={json.dumps(t)}; window.HL=['sekizinci','anlaşmada.','iki revizyon','kurtar:'];
window.render=function(T){{
  $('glow').style.transform=`scale(${{1+0.06*Math.sin(T*2)}})`;
  hd('h1',T,0,t.why-0.1); hd('h2',T,t.why,t.add-0.1); hd('h3',T,t.add,t.cta-0.1);
  const shake=T>t.eight&&T<t.eight+0.5?Math.sin(T*60)*8:0;
  st('ph',win(T,0,t.why+0.3,0.3,0.35),shake,(1-E(T/0.5))*120,1,0,`perspective(1600px) rotateY(${{-5+3*Math.sin(T*0.6)}}deg)`);
  // 8 kez aynı mesaj, hızlanarak
  const times=[t.ok,t.ok+1.3,t.ok+2.3,t.ok+3.0,t.ok+3.5,t.ok+3.9,t.ok+4.2,t.eight];
  let n=0; times.forEach((a,i)=>{{if(T>a)n=i+1; const sc=Math.max(0,n-7); st('m'+i,cl((T-a)/0.12),0,(1-E((T-a)/0.25))*30-(Math.max(0,n-8))*0,0.95+0.05*Bk((T-a)/0.3));}});
  $('cnt').textContent=Math.max(1,n); st('cnt',cl((T-t.ok)/0.15),0,0,(T>t.eight&&T<t.eight+0.4)?1.35:1);
  // teklif belgesi
  st('dc',win(T,t.free-0.6,t.both,0.3,0.3),0,(1-E((T-t.free+0.6)/0.5))*100,1,0,`perspective(1600px) rotateX(${{5-5*E((T-t.free+0.6)/0.6)}}deg)`);
  $('ms').style.display=T>t.l1?'none':'flex'; st('ms',1,0,0,(T>t.free&&T<t.add)?1+0.03*Math.sin(T*10):1);
  st('ad',cl((T-t.l1)/0.25),0,0,Bk((T-t.l1)/0.4)); $('ad2').style.opacity=cl((T-t.l2)/0.3);
  // iki taraf korunur
  st('s1',win(T,t.both+0.3,t.cta,0.25,0.3),0,(1-E((T-t.both-0.3)/0.4))*60,Bk((T-t.both-0.3)/0.4));
  st('s2',win(T,t.both+0.9,t.cta,0.25,0.3),0,(1-E((T-t.both-0.9)/0.4))*60,Bk((T-t.both-0.9)/0.4));
  st('cta',win(T,t.cta+0.6,99,0.2,0.3),0,0,Bk((T-t.cta-0.6)/0.4));
  if(T<t.cta) kare('kr',T,T<t.why?'saskin':(T<t.both?'goz':'mutlu'),T<t.why?140:930,1230,0.62);
  else kare('kr',T,'mutlu',540,780,1.3);
  $('kr').style.opacity=(T>t.cta-0.2&&T<t.cta+0.1)||(T>t.why-0.15&&T<t.why+0.1)?0:1;
  if(T>t.both&&T<t.cta) $('dc').style.opacity=1-E((T-t.both)/0.3)*0.7;
}};
"""
sfx = [[t["ok"], "pop"], [t["ok"] + 1.3, "pop"], [t["ok"] + 2.3, "pop"], [t["ok"] + 3.0, "pop"], [t["ok"] + 3.5, "pop"], [t["ok"] + 3.9, "pop"], [t["ok"] + 4.2, "pop"], [t["eight"], "alarm"],
       [t["free"] - 0.6, "whoosh"], [t["l1"], "ding"], [t["l2"], "tick"], [t["both"] + 0.3, "pop"], [t["both"] + 0.9, "pop"], [t["cta"] + 0.6, "pop2"]]
open(os.path.join(D, "scene.html"), "w").write(rk.page(body, js, sfx, round(A["dur"] + 0.6, 2), A["caps"], extra_css=css))
print(json.dumps(t))
