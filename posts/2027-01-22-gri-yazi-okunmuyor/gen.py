"""14 · 22 Ocak · Hangisi?: Zarif mi, okunaklı mı?"""
import sys, os, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", "tools"))
import reelkit as rk
st = json.load(open(os.path.join(D, "..", "state.json")))
R = [r for r in st["planned_reels"] if r.get("no") == 14][0]
A = rk.align(os.path.join(D, "voice.mp3"), R["script"]); K = rk.kare_imgs()
css = """
.pc{position:absolute;top:470px;width:440px;height:600px;border-radius:26px;background:#F2EEE6;box-shadow:0 40px 90px rgba(0,0,0,.6);opacity:0;overflow:hidden;padding:60px 40px}
.pc .a{font-family:'Inter Display';font-size:62px;line-height:1.05}
.pc .b{margin-top:26px;font-size:32px;line-height:1.35}
.pc .art{position:absolute;left:40px;right:40px;bottom:40px;height:170px;border-radius:20px;background:linear-gradient(135deg,#e9dfcf,#dccbb0)}
.lbl{position:absolute;top:-30px;left:50%;margin-left:-34px;width:68px;height:68px;border-radius:50%;background:#0B0B0D;color:#fff;font-family:'Inter Display';font-weight:800;font-size:36px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px #2a2a30;z-index:3}
.sun{position:absolute;inset:0;background:radial-gradient(circle at 80% 10%,rgba(255,255,255,.95),rgba(255,255,255,.55) 40%,rgba(255,255,255,.25) 75%);opacity:0;pointer-events:none}
.dev{position:absolute;left:30px;top:415px;width:1020px;height:710px;border-radius:30px;border:12px solid #2b2b31;opacity:0}
.tagb{position:absolute;padding:12px 26px;border-radius:999px;font-weight:800;font-size:32px;opacity:0;white-space:nowrap}
.rule{position:absolute;left:110px;top:450px;width:860px;border-radius:40px;background:#F4F1E8;color:#111;padding:44px 48px;box-shadow:0 40px 90px rgba(0,0,0,.6);opacity:0}
.rule h2{font-family:'Inter Display';font-weight:900;font-size:50px;margin-bottom:26px}
.sw{display:flex;gap:20px;align-items:center;margin-top:22px;font-size:32px;font-weight:700;opacity:0}
.sw i{flex:none;width:200px;height:90px;border-radius:16px;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:40px}
"""
def card(i, light):
    col = "#cfcac0" if light else "#1a1a1a"; w1 = 200 if light else 900; w2 = 300 if light else 700
    return (f'<div class="pc" id="c{i}" style="left:{50 if i == 1 else 590}px"><div class="lbl">{i}</div>'
            f'<div class="a" style="color:{col};font-weight:{w1}">Hafta sonu kahvaltısı</div><div class="b" style="color:{col};font-weight:{w2}">Cumartesi ve pazar, 09.00–13.00</div>'
            f'<div class="art"></div><div class="sun" id="sun{i}"></div></div>')
body = f"""
<div class="hd" id="h1"><h1>Zarif mi,<br><em>okunaklı mı?</em></h1></div>
<div class="hd" id="h2"><h1>Paylaşım <em>telefonda</em>,<br>güneşte görülür</h1></div>
<div class="hd" id="h3"><h1>Basit <em>kural</em></h1></div>
<div class="dev" id="dv"></div>
{card(1, True)}{card(2, False)}
<div class="tagb" id="t1" style="left:120px;top:1100px;background:#17181c;color:#fff;box-shadow:inset 0 0 0 3px #fff">🖥️ Zarif</div>
<div class="tagb" id="t2" style="left:640px;top:1100px;background:#C6F24E;color:#0B0B0D">📱 Okunur</div>
<div class="rule" id="ru"><h2>Okunaklı yazı</h2>
 <div class="sw" id="s1"><i style="background:#F2EEE6;color:#cfcac0;font-weight:300">Aa</i><span>Zayıf zıtlık: kaybolur</span></div>
 <div class="sw" id="s2"><i style="background:#F2EEE6;color:#111;font-weight:900">Aa</i><span>Güçlü zıtlık: okunur</span></div>
 <div class="sw" id="s3"><i style="background:#111;color:#F4F1E8;font-weight:200;font-size:56px">Aa</i><span>İnce yazı yalnızca büyük başlıkta</span></div></div>
<div class="el" id="cta" style="left:0;right:0;top:1120px;text-align:center"><span class="pill">Müşterine göster ➤</span></div>
{rk.kare_html("kr", K)}
"""
P = dict(same="Aynı tasarım", one="Birinde", two="diğerinde", pc="Bilgisayarda", a1="Birincisi", ph="Telefonda", a2="İkincisi", sunny="Paylaşımlar", walk="yürürken", lost="Açık zemin", rule="Basit kural", con="Yazıyla zemin", thin="ince yazıyı", cta="Gri yazıda")
t = {k: rk.at(A, v) for k, v in P.items()}
js = f"""
const t={json.dumps(t)}; window.HL=['Birincisi.','İkincisi.','güçlü bir zıtlık','göster.'];
window.render=function(T){{
  $('glow').style.transform=`scale(${{1+0.06*Math.sin(T*2)}})`;
  hd('h1',T,0,t.sunny-0.1); hd('h2',T,t.sunny,t.rule-0.1); hd('h3',T,t.rule,t.cta-0.1);
  const inC=win(T,0,t.rule,0.3,0.3);
  st('c1',inC*cl((T-t.one+0.3)/0.3),(1-E((T-t.one+0.3)/0.5))*-200,0,(T>t.ph&&T<t.rule)?0.93:1,-2+1.5*Math.sin(T*0.9),'perspective(1400px)');
  st('c2',inC*cl((T-t.two+0.3)/0.3),(1-E((T-t.two+0.3)/0.5))*200,0,(T>t.a2&&T<t.rule)?1.04:1,2-1.5*Math.sin(T*0.9),'perspective(1400px)');
  // bilgisayar çerçevesi (geniş, düz) -> telefon (dar, güneşli)
  st('dv',win(T,t.pc,t.ph,0.3,0.3));
  const sun=win(T,t.ph,t.rule,0.4,0.3)*(0.75+0.25*Math.sin(T*3)); $('sun1').style.opacity=sun; $('sun2').style.opacity=sun*0.9;
  st('t1',win(T,t.a1,t.rule,0.2,0.3),0,0,Bk((T-t.a1)/0.35)); st('t2',win(T,t.a2,t.rule,0.2,0.3),0,0,Bk((T-t.a2)/0.35));
  $('c2').style.boxShadow=T>t.a2&&T<t.rule?'0 0 0 6px #C6F24E,0 40px 90px rgba(0,0,0,.6)':'0 40px 90px rgba(0,0,0,.6)';
  st('ru',win(T,t.rule,t.cta,0.3,0.3),0,(1-E((T-t.rule)/0.5))*100,1,0,`perspective(1600px) rotateX(${{5-5*E((T-t.rule)/0.6)}}deg)`);
  [['s1',t.rule+0.6],['s2',t.con],['s3',t.thin]].forEach(([id,a])=>st(id,cl((T-a)/0.2),(1-E((T-a)/0.35))*-60,0));
  st('cta',win(T,t.cta+0.9,99,0.2,0.3),0,0,Bk((T-t.cta-0.9)/0.4));
  if(T<t.cta) kare('kr',T,T<t.a1?'saskin':(T<t.lost?'mutlu':(T<t.rule?'saskin':'goz')),930,1240,0.62);
  else kare('kr',T,'goz',540,780,1.3);
  $('kr').style.opacity=(T>t.cta-0.2&&T<t.cta+0.1)?0:1;
}};
"""
sfx = [[t["one"] - 0.3, "whoosh"], [t["two"] - 0.3, "whoosh"], [t["pc"], "tick"], [t["a1"], "pop"], [t["ph"], "whoosh"], [t["a2"], "ding"], [t["rule"], "whoosh"], [t["con"], "tick"], [t["thin"], "tick"], [t["cta"] + 0.9, "pop2"]]
open(os.path.join(D, "scene.html"), "w").write(rk.page(body, js, sfx, round(A["dur"] + 0.6, 2), A["caps"], extra_css=css))
print(json.dumps(t))
