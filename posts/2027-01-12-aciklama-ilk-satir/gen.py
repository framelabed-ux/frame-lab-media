"""9 · 12 Ocak · Önce / sonra: Açıklamanın ilk satırı aranınca bulunuyor mu?"""
import sys, os, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", "tools"))
import reelkit as rk
st = json.load(open(os.path.join(D, "..", "state.json")))
R = [r for r in st["planned_reels"] if r.get("no") == 9][0]
A = rk.align(os.path.join(D, "voice.mp3"), R["script"]); K = rk.kare_imgs()
css = """
.pimg{position:absolute;left:0;right:0;top:128px;height:430px;background:radial-gradient(circle at 50% 60%,#fff3e6 0 110px,transparent 112px),radial-gradient(circle at 50% 48%,#f7c6d9 0 150px,transparent 152px),linear-gradient(160deg,#ffe2c7,#f4b9a3)}
.top{position:absolute;left:0;right:0;top:0;height:128px;background:#fff;display:flex;align-items:center;gap:16px;padding:46px 28px 0}
.av{width:58px;height:58px;border-radius:50%;background:linear-gradient(135deg,#ffe0b5,#f7c9a8)}
.capt{position:absolute;left:28px;right:28px;top:600px;font-size:31px;line-height:1.38;color:#111}
.capt b{font-weight:800}
.lab{position:absolute;left:28px;top:-58px;padding:6px 18px;border-radius:12px;font-weight:800;font-size:24px;color:#fff}
.srch{position:absolute;left:24px;right:24px;top:60px;height:76px;border-radius:20px;background:#EFEFF2;display:flex;align-items:center;gap:14px;padding:0 24px;font-size:30px;color:#111}
.res{position:absolute;left:24px;right:24px;height:170px;border-radius:24px;background:#fff;box-shadow:inset 0 0 0 2px #ececf0;display:flex;gap:20px;align-items:center;padding:0 20px;opacity:0}
.res .im{width:130px;height:130px;border-radius:16px;background:linear-gradient(160deg,#ffe2c7,#f4b9a3)}
.res .tx{font-size:26px;line-height:1.3}
.kw{border-radius:8px;padding:0 4px}
.tag{position:absolute;padding:12px 24px;border-radius:999px;background:#C6F24E;color:#0B0B0D;font-weight:800;font-size:30px;opacity:0;white-space:nowrap}
.cm{position:absolute;left:140px;top:560px;width:800px;border-radius:34px;background:#F4F1E8;color:#111;padding:34px 40px;box-shadow:0 40px 90px rgba(0,0,0,.6);opacity:0}
"""
body = f"""
<div class="hd" id="h1"><h1>Açıklamanın ilk satırı<br><em>aranınca bulunuyor mu?</em></h1></div>
<div class="hd" id="h2"><h1>Biri bulunur,<br><em>diğeri bulunmaz</em></h1></div>
<div class="hd" id="h3"><h1>Aranacak kelimeler<br><em>ilk cümlede</em></h1></div>
<div class="el phone" id="ph" style="left:200px;top:400px;width:680px;height:880px"><div class="scr">
 <div id="post"><div class="top"><div class="av"></div><b style="font-size:27px">kizilaypasta</b></div><div class="pimg"></div>
  <div class="capt" id="cA"><span class="lab" style="background:#FF2E93">ÖNCE</span><b>kizilaypasta</b> <span id="tA"></span></div>
  <div class="capt" id="cB" style="opacity:0"><span class="lab" style="background:#5E9E00">SONRA</span><b>kizilaypasta</b> <span class="kw" id="k2">Ankara'da</span> <span class="kw" id="k3">glutensiz</span> <span class="kw" id="k1">doğum günü pastası</span>, siparişler iki gün önceden.</div></div>
 <div id="srch" style="position:absolute;inset:0;background:#fff;opacity:0">
  <div class="srch">🔍 <span id="q"></span></div>
  <div class="res" id="rB" style="top:170px"><div class="im"></div><div class="tx"><b>kizilaypasta</b><br>Ankara'da glutensiz doğum günü pastası…</div></div>
  <div class="res" id="rA" style="top:360px;background:#f6f6f8"><div class="im" style="filter:grayscale(1);opacity:.5"></div><div class="tx" style="color:#999"><b>Yeni ürünümüz sizlerle!</b><br>bu aramada çıkmıyor</div></div></div>
</div></div>
<div class="tag" id="g1" style="left:120px;top:1225px">Ne satıyorsun?</div><div class="tag" id="g2" style="left:420px;top:1225px">Nerede?</div><div class="tag" id="g3" style="left:640px;top:1225px">Kime göre?</div>
<div class="cm" id="cm"><div style="font-size:26px;color:#888;margin-bottom:12px">Yorum ekle…</div><div style="font-size:36px;font-weight:800">İlk satırım: "<span id="cmt"></span>"</div></div>
<div class="el" id="cta" style="left:0;right:0;top:860px;text-align:center"><span class="pill">💬 Yorumlara yaz</span></div>
{rk.kare_html("kr", K)}
"""
P = dict(once="Önce", sonra="Sonra", same="İkisi de", find="Ama biri", nofind="diğeri", ig="Instagram aramada", put="İnsanların", ne="ne sattığını", nerede="nerede", kime="kime göre", cta="Son gönderinin")
t = {k: rk.at(A, v) for k, v in P.items()}
js = f"""
const t={json.dumps(t)}; window.HL=['aranınca bulunur,','ilk cümleye','yorumlara yaz,'];
const typ=(s,a,d)=>s.slice(0,Math.max(0,Math.ceil((T0-a)/d*s.length))); let T0=0;
window.render=function(T){{ T0=T;
  $('glow').style.transform=`scale(${{1+0.06*Math.sin(T*2)}})`;
  hd('h1',T,0,t.find-0.1); hd('h2',T,t.find,t.put-0.1); hd('h3',T,t.put,t.cta-0.1);
  st('ph',win(T,0,t.cta,0.3,0.3),0,(1-E(T/0.5))*120,1,0,`perspective(1600px) rotateY(${{-5+3*Math.sin(T*0.6)}}deg)`);
  $('tA').textContent=typ('Yeni ürünümüz sizlerle! 🎉',t.once+0.6,1.2);
  const sw=S((T-t.sonra)/0.5); $('cA').style.opacity=1-sw; $('cB').style.opacity=sw; $('cB').style.transform=`translateX(${{(1-sw)*60}}px)`;
  // arama ekranı
  const sv=win(T,t.same+1.0,t.put,0.3,0.3); $('srch').style.opacity=sv; $('post').style.opacity=1-sv;
  $('q').textContent=typ('glutensiz pasta ankara',t.same+1.2,1.4);
  st('rB',cl((T-t.find)/0.25),0,(1-E((T-t.find)/0.4))*30,1); st('rA',cl((T-t.nofind)/0.25)*0.9,0,(1-E((T-t.nofind)/0.4))*30,1);
  $('rB').style.boxShadow=T>t.find+0.3?'0 0 0 5px #C6F24E':'inset 0 0 0 2px #ececf0';
  // anahtar kelimeler
  [['k1','g1',t.ne],['k2','g2',t.nerede],['k3','g3',t.kime]].forEach(([k,g,a])=>{{const on=T>a&&T<t.cta; $(k).style.background=on?'#C6F24E':'transparent'; st(g,win(T,a,t.cta,0.2,0.3),0,(1-E((T-a)/0.3))*20,Bk((T-a)/0.35));}});
  if(T>t.put&&T<t.ne) $('cB').style.transform=`scale(${{1+0.02*Math.sin(T*6)}})`;
  st('cm',win(T,t.cta+0.2,99,0.3,0.3),0,(1-E((T-t.cta-0.2)/0.5))*80); $('cmt').textContent=typ('Ankara\\'da el yapımı…',t.cta+0.8,1.4);
  st('cta',win(T,t.cta+1.6,99,0.2,0.3),0,0,Bk((T-t.cta-1.6)/0.4));
  if(T<t.cta) kare('kr',T,T<t.find?'saskin':(T<t.put?'mutlu':'goz'),T<t.put?140:930,T<t.put?1230:1150,0.62);
  else kare('kr',T,'mutlu',540,1100,0.9);
  $('kr').style.opacity=(T>t.cta-0.2&&T<t.cta+0.1)||(T>t.put-0.15&&T<t.put+0.1)?0:1;
}};
"""
sfx = [[t["once"] + 0.6, "tick"], [t["sonra"], "whoosh"], [t["same"] + 1.0, "whoosh"], [t["find"], "ding"], [t["nofind"], "pop"], [t["ne"], "pop"], [t["nerede"], "pop"], [t["kime"], "pop"], [t["cta"] + 0.2, "whoosh"], [t["cta"] + 1.6, "pop2"]]
open(os.path.join(D, "scene.html"), "w").write(rk.page(body, js, sfx, round(A["dur"] + 0.8, 2), A["caps"], extra_css=css))
print(json.dumps(t))
