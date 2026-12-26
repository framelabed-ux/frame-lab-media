"""2 · 28 Aralık · Hangisi?: Hangi biyografi takip ettirir?"""
import sys, os, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", "tools"))
import reelkit as rk
st = json.load(open(os.path.join(D, "..", "state.json")))
R = [r for r in st["planned_reels"] if r.get("no") == 2][0]
A = rk.align(os.path.join(D, "voice.mp3"), R["script"]); K = rk.kare_imgs()
# yazım: "ve"den önce virgül konmaz (altyazı öbeği virgülle bitip sonraki "ve" ile başlıyorsa virgülü kaldır)
for i in range(len(A["caps"]) - 1):
    if A["caps"][i]["text"].endswith(",") and A["caps"][i + 1]["text"].lower().startswith("ve "):
        A["caps"][i]["text"] = A["caps"][i]["text"][:-1]
css = """
.pf{position:absolute;top:430px;width:470px;height:760px;border-radius:44px;background:#fff;color:#111;box-shadow:0 40px 90px rgba(0,0,0,.6);padding:40px 34px;opacity:0}
.pav{width:120px;height:120px;border-radius:50%;margin:0 auto 18px;display:flex;align-items:center;justify-content:center;font-size:56px}
.pn{text-align:center;font-weight:800;font-size:32px}
.pk{display:flex;justify-content:space-around;margin:22px 0 20px;font-size:20px;color:#666;text-align:center}.pk b{display:block;font-size:28px;color:#111}
.bio{font-size:29px;line-height:1.38;min-height:190px}
.bio i{font-style:normal;border-radius:8px;padding:0 4px;transition:none}
.fb{margin-top:18px;height:70px;border-radius:18px;background:#3a5cff;color:#fff;font-weight:800;font-size:28px;display:flex;align-items:center;justify-content:center}
.lbl{position:absolute;top:-26px;left:50%;margin-left:-34px;width:68px;height:68px;border-radius:50%;background:#0B0B0D;color:#fff;font-family:'Inter Display';font-weight:800;font-size:36px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px #2a2a30}
.tag{position:absolute;padding:12px 22px;border-radius:999px;background:#C6F24E;color:#0B0B0D;font-weight:800;font-size:28px;opacity:0;white-space:nowrap}
#ring{position:absolute;left:470px;top:1060px;width:140px;height:140px;opacity:0}
.chk{position:absolute;left:150px;width:780px;height:96px;border-radius:26px;background:#17181c;box-shadow:inset 0 0 0 2px #2a2b31;display:flex;align-items:center;gap:22px;padding:0 30px;font-size:36px;font-weight:700;opacity:0}
.box{width:46px;height:46px;border-radius:12px;border:4px solid #C6F24E;display:flex;align-items:center;justify-content:center;color:#0B0B0D;font-weight:900;font-size:30px}
"""
body = f"""
<div class="hd" id="h1"><h1>Hangi profili<br><em>takip ederdin?</em></h1></div>
<div class="hd" id="h2"><h1>Üç soruya cevap veren<br><em>kazanır</em></h1></div>
<div class="hd" id="h3"><h1>Şimdi kendi<br><em>biyografine</em> bak</h1></div>
<div class="pf" id="pa" style="left:50px"><div class="lbl">1</div>
 <div class="pav" style="background:linear-gradient(135deg,#f6d6e4,#e8d9f7)">🧁</div><div class="pn">tatlidunyam</div>
 <div class="pk"><div><b>48</b>gönderi</div><div><b>212</b>takipçi</div></div>
 <div class="bio">Hayalleriniz bizim tutkumuz ✨</div><div class="fb" style="background:#c9c9ce">Takip et</div></div>
<div class="pf" id="pb" style="left:560px"><div class="lbl">2</div>
 <div class="pav" style="background:linear-gradient(135deg,#ffe0b5,#f7c9a8)">🎂</div><div class="pn">kizilaypasta</div>
 <div class="pk"><div><b>48</b>gönderi</div><div><b>212</b>takipçi</div></div>
 <div class="bio"><i id="w2">Kızılay'da</i> <i id="w1">el yapımı pasta.</i> Siparişler iki gün önceden, <i id="w3">DM'den.</i></div><div class="fb" id="fb2">Takip et</div></div>
<div class="tag" id="t1" style="left:590px;top:1222px">Ne yapıyorsun?</div>
<div class="tag" id="t2" style="left:590px;top:1222px">Nerede, kime?</div>
<div class="tag" id="t3" style="left:560px;top:1222px">Şimdi ne yapmalıyım?</div>
<svg id="ring" viewBox="0 0 100 100"><circle cx="50" cy="50" r="42" stroke="#2a2a30" stroke-width="10" fill="none"/><circle id="rc" cx="50" cy="50" r="42" stroke="#C6F24E" stroke-width="10" fill="none" stroke-linecap="round" stroke-dasharray="263.9" transform="rotate(-90 50 50)"/></svg>
<div class="chk" id="k1" style="top:470px"><div class="box" id="b1"></div>Ne yapıyorsun?</div>
<div class="chk" id="k2" style="top:600px"><div class="box" id="b2"></div>Nerede ya da kime?</div>
<div class="chk" id="k3" style="top:730px"><div class="box" id="b3"></div>Şimdi ne yapmalıyım?</div>
<div class="el" id="cta" style="left:0;right:0;top:1080px;text-align:center"><span class="pill">Ona sessizce gönder ➤</span></div>
{rk.kare_html("kr", K)}
"""
P = dict(a="Birincisi", b="İkincisi:", q="Profilde", ans="İkincisini", why="Çünkü", n1="Ne yapıyorsun", n2="nerede ya da", n3="ve şimdi", own="Kendi", fix="Bu üç", cta="Biyografisi")
t = {k: rk.at(A, v) for k, v in P.items()}
js = f"""
const t={json.dumps(t)}; window.HL=['İkincisini.','tutku','sessizce'];
window.render=function(T){{
  $('glow').style.transform=`scale(${{1+0.06*Math.sin(T*2)}})`;
  hd('h1',T,0,t.why-0.1); hd('h2',T,t.why,t.own-0.1); hd('h3',T,t.own,t.cta-0.1);
  const inP=win(T,0,t.own,0.3,0.35);
  const pa=E((T-0.15)/0.5), pb=E((T-t.b+0.2)/0.5);
  const dimA=T>t.ans?0.35:1;
  st('pa',inP*cl(pa*3)*dimA,(1-pa)*-200,(T>t.ans?20:0),T>t.ans?0.94:1,-2+1.5*Math.sin(T*0.9),'perspective(1400px)');
  st('pb',inP*cl(pb*3),(1-pb)*200,0,T>t.ans?1.04+0.01*Math.sin(T*3):1,2-1.5*Math.sin(T*0.9),'perspective(1400px)');
  $('pb').style.boxShadow=T>t.ans?'0 0 0 6px #C6F24E,0 40px 90px rgba(0,0,0,.6)':'0 40px 90px rgba(0,0,0,.6)';
  const f=T>t.ans+0.3; $('fb2').textContent=f?'Takip ediliyor':'Takip et'; $('fb2').style.background=f?'#EFEFF2':'#3a5cff'; $('fb2').style.color=f?'#111':'#fff';
  // geri sayım halkası
  const rq=cl((T-t.q)/(t.ans-t.q)); st('ring',win(T,t.q,t.ans,0.2,0.15)); $('rc').setAttribute('stroke-dashoffset',263.9*rq);
  // biyografi parçaları + etiketler
  [['w1','t1',t.n1],['w2','t2',t.n2],['w3','t3',t.n3]].forEach(([w,g,a],i)=>{{
     const on=T>a&&T<t.own; $(w).style.background=on?'#C6F24E':'transparent';
     st(g,win(T,a,[t.n2,t.n3,t.own][i],0.15,0.15),0,(1-E((T-a)/0.3))*20,0.9+0.1*Bk((T-a)/0.35));}});
  // kontrol listesi
  [['k1','b1'],['k2','b2'],['k3','b3']].forEach(([k,b],i)=>{{const a=t.own+0.3+i*0.35; st(k,win(T,a,t.cta,0.25,0.3),(1-E((T-a)/0.4))*-120,0);
     const done=T>t.fix+0.5+i*0.45; $(b).style.background=done?'#C6F24E':'transparent'; $(b).textContent=done?'✓':'';}});
  st('cta',win(T,t.cta+1.2,99,0.25,0.3),0,0,Bk((T-t.cta-1.2)/0.4));
  if(T<t.own) kare('kr',T,T<t.ans?'saskin':'mutlu',290,1245,0.62);
  else if(T<t.cta) kare('kr',T,'mutlu',920,1190,0.62);
  else kare('kr',T,'goz',540,800,1.3);
  $('kr').style.opacity=(T>t.own-0.25&&T<t.own+0.1)||(T>t.cta-0.2&&T<t.cta+0.1)?0:1;
}};
"""
sfx = [[0.15, "whoosh"], [t["b"] - 0.2, "whoosh"], [t["q"], "tick"], [t["ans"], "ding"], [t["n1"], "pop"], [t["n2"], "pop"], [t["n3"], "pop"],
       [t["own"] + 0.3, "whoosh"], [t["fix"] + 0.5, "tick"], [t["fix"] + 0.95, "tick"], [t["fix"] + 1.4, "tick"], [t["cta"] + 1.2, "pop2"]]
open(os.path.join(D, "scene.html"), "w").write(rk.page(body, js, sfx, round(A["dur"] + 0.6, 2), A["caps"], extra_css=css))
print(json.dumps(t))
