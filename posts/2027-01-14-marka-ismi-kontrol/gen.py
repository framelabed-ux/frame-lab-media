"""10 · 14 Ocak · Kaydedilecek liste: Marka ismini seçmeden önce üç kontrol"""
import sys, os, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", "tools"))
import reelkit as rk
st = json.load(open(os.path.join(D, "..", "state.json")))
R = [r for r in st["planned_reels"] if r.get("no") == 10][0]
A = rk.align(os.path.join(D, "voice.mp3"), R["script"]); K = rk.kare_imgs()
css = """
.sign{position:absolute;left:190px;top:480px;width:700px;height:300px;border-radius:30px;background:#14161b;box-shadow:0 0 0 10px #2a2c33,0 50px 100px rgba(0,0,0,.6);display:flex;align-items:center;justify-content:center;opacity:0}
.sign b{font-family:'Inter Display';font-weight:900;font-size:110px;color:#C6F24E;letter-spacing:4px;text-shadow:0 0 30px rgba(198,242,78,.6)}
.rope{position:absolute;top:-120px;width:6px;height:120px;background:#555}
#stamp{position:absolute;left:230px;top:820px;padding:20px 38px;border:8px solid #FF2E93;color:#FF2E93;font-family:'Inter Display';font-weight:900;font-size:52px;border-radius:16px;opacity:0;transform-origin:center}
.ck{position:absolute;left:110px;width:860px;height:200px;border-radius:34px;background:#17181c;box-shadow:inset 0 0 0 2px #2a2b31;padding:26px 32px;opacity:0}
.ck .n{position:absolute;left:32px;top:26px;width:64px;height:64px;border-radius:18px;background:#C6F24E;color:#0B0B0D;font-family:'Inter Display';font-weight:900;font-size:40px;display:flex;align-items:center;justify-content:center}
.ck .t{position:absolute;left:120px;top:32px;font-size:36px;font-weight:800}
.ck .f{position:absolute;left:120px;right:32px;top:100px;height:72px;border-radius:18px;background:#F4F1E8;color:#111;display:flex;align-items:center;justify-content:space-between;padding:0 22px;font-size:30px}
.ck .r{font-weight:800;font-size:28px;padding:6px 16px;border-radius:12px;opacity:0}
.cost{position:absolute;top:620px;width:240px;text-align:center;font-size:32px;font-weight:800;opacity:0}
.cost i{display:block;font-style:normal;font-size:110px;margin-bottom:8px}
#tmr{position:absolute;left:0;right:0;top:470px;text-align:center;font-family:'Inter Display';font-weight:900;font-size:90px;color:#C6F24E;opacity:0}
"""
body = f"""
<div class="hd" id="h1"><h1>Tabelayı astın,<br><em>isim başkasınınmış</em></h1></div>
<div class="hd" id="h2"><h1>İsmi seçmeden önce<br><em>üç kontrol</em></h1></div>
<div class="hd" id="h3"><h1>Birkaç dakika mı,<br><em>her şeyi yeniden mi?</em></h1></div>
<div class="sign" id="sg"><div class="rope" style="left:120px"></div><div class="rope" style="right:120px"></div><b>MAVİ KUPA</b></div>
<div id="stamp">BU İSİM ALINMIŞ</div>
<div class="ck" id="c1" style="top:440px"><div class="n">1</div><div class="t">Alan adı boşta mı?</div><div class="f"><span>mavikupa.com</span><span class="r" id="r1" style="background:#C6F24E">✓ boşta</span></div></div>
<div class="ck" id="c2" style="top:670px"><div class="n">2</div><div class="t">Instagram kullanıcı adı</div><div class="f"><span>@mavikupa</span><span class="r" id="r2" style="background:#FF2E93;color:#fff">✗ alınmış</span></div></div>
<div class="ck" id="c3" style="top:900px"><div class="n">3</div><div class="t">Türk Patent marka araştırması</div><div class="f"><span>MAVİ KUPA</span><span class="r" id="r3" style="background:#FF2E93;color:#fff">benzer kayıt var</span></div></div>
<div id="tmr">⏱ 5 dk</div>
<div class="cost" id="x1" style="left:60px"><i>🪧</i>Tabela</div><div class="cost" id="x2" style="left:420px"><i>🎨</i>Logo</div><div class="cost" id="x3" style="left:780px"><i>🗂️</i>Her şey</div>
<div class="el" id="cta" style="left:0;right:0;top:1110px;text-align:center"><span class="pill">@ Arkadaşını etiketle</span></div>
{rk.kare_html("kr", K)}
"""
P = dict(logo="Logoyu", sign="tabelayı", own="sonra o ismin", three="Bunu yaşamamak", one="Bir:", two="İki:", ig="Instagram'da", tp="Üç:", tm="Türk Patent", same="aynı ya da", min="Bu kontroller", redo="İsim değiştirmek", all="her şeyi", cta="İş kurma")
t = {k: rk.at(A, v) for k, v in P.items()}
js = f"""
const t={json.dumps(t)}; window.HL=['üç şeye','birkaç dakika','etiketle;'];
window.render=function(T){{
  $('glow').style.transform=`scale(${{1+0.06*Math.sin(T*2)}})`;
  hd('h1',T,0,t.three-0.1); hd('h2',T,t.three,t.min-0.1); hd('h3',T,t.min,t.cta-0.1);
  const sw=E((T-t.sign)/0.6);
  st('sg',win(T,0,t.three+0.4,0.2,0.3),0,(1-sw)*-420,1,4*Math.sin(T*2)*(1-cl((T-t.sign-0.6)/1.5)),`perspective(1600px) rotateX(${{8}}deg)`);
  const sp=Bk((T-t.own)/0.25); st('stamp',win(T,t.own,t.three+0.4,0.05,0.3),0,0,2-sp,-8);
  [['c1','r1',t.one,t.one+1.6],['c2','r2',t.two,t.ig+1.6],['c3','r3',t.tp,t.same+1.4]].forEach(([c,r,a,b])=>{{
     st(c,win(T,a,t.min,0.25,0.3),(1-E((T-a)/0.4))*-200,0,1,0,`perspective(1600px) rotateY(${{6-6*E((T-a)/0.5)}}deg)`);
     st(r,cl((T-b)/0.2),0,0,Bk((T-b)/0.35));}});
  st('tmr',win(T,t.min,t.redo,0.2,0.3),0,0,Bk((T-t.min)/0.4));
  [['x1',t.redo+0.4],['x2',t.redo+1.0],['x3',t.all]].forEach(([x,a])=>st(x,win(T,a,t.cta,0.2,0.3),0,(1-E((T-a)/0.4))*-200,1,(T>a+0.3?Math.sin(T*9)*4:0)));
  st('cta',win(T,t.cta+0.8,99,0.2,0.3),0,0,Bk((T-t.cta-0.8)/0.4));
  if(T<t.cta) kare('kr',T,T<t.three?'saskin':(T<t.min?'goz':'saskin'),930,1240,0.62);
  else kare('kr',T,'mutlu',540,780,1.3);
  $('kr').style.opacity=(T>t.cta-0.2&&T<t.cta+0.1)?0:1;
}};
"""
sfx = [[t["sign"], "whoosh"], [t["own"], "alarm"], [t["three"], "whoosh"], [t["one"], "pop"], [t["one"] + 1.6, "ding"], [t["two"], "pop"], [t["ig"] + 1.6, "tick"], [t["tp"], "pop"], [t["same"] + 1.4, "tick"],
       [t["min"], "ding"], [t["redo"] + 0.4, "pop"], [t["redo"] + 1.0, "pop"], [t["all"], "pop"], [t["cta"] + 0.8, "pop2"]]
open(os.path.join(D, "scene.html"), "w").write(rk.page(body, js, sfx, round(A["dur"] + 0.6, 2), A["caps"], extra_css=css))
print(json.dumps(t))
