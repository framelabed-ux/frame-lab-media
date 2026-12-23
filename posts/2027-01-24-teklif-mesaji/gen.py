"""15 · 24 Ocak · Önce / sonra: Aynı fiyat, iki teklif"""
import sys, os, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", "tools"))
import reelkit as rk
st = json.load(open(os.path.join(D, "..", "state.json")))
R = [r for r in st["planned_reels"] if r.get("no") == 15][0]
A = rk.align(os.path.join(D, "voice.mp3"), R["script"]); K = rk.kare_imgs()
css = """
.bub{position:absolute;left:150px;top:520px;padding:30px 40px;border-radius:40px;border-bottom-right-radius:10px;background:#3a5cff;color:#fff;font-size:44px;font-weight:600;opacity:0}
.tagx{position:absolute;padding:10px 22px;border-radius:12px;font-weight:900;font-size:30px;color:#fff;opacity:0}
.tp{position:absolute;left:110px;top:430px;width:860px;border-radius:40px;background:#F4F1E8;color:#111;padding:40px 46px;box-shadow:0 40px 90px rgba(0,0,0,.6);opacity:0}
.tp h2{font-family:'Inter Display';font-weight:900;font-size:48px;margin-bottom:12px}
.tl{display:flex;gap:20px;align-items:flex-start;padding:18px 0;border-bottom:2px solid #e3dfd4;font-size:32px;line-height:1.3;opacity:0}
.tl .n{flex:none;width:54px;height:54px;border-radius:16px;background:#C6F24E;font-family:'Inter Display';font-weight:900;font-size:32px;display:flex;align-items:center;justify-content:center}
.tot{display:flex;justify-content:space-between;font-family:'Inter Display';font-weight:900;font-size:40px;padding-top:20px;opacity:0}
.argue{position:absolute;left:200px;top:1190px;padding:22px 32px;border-radius:30px;background:#2a2c33;color:#fff;font-size:34px;font-weight:700;opacity:0}
.argue i{position:absolute;left:-10px;right:-10px;top:50%;height:8px;border-radius:4px;background:#FF2E93;transform-origin:left;transform:scaleX(0)}
"""
lines = [("Ne yapılacak:", "8 gönderi tasarımı ve açıklamaları"), ("Teslim:", "10 iş günü"), ("Revizyon:", "2 tur dahil"), ("Ödeme:", "yarısı başta, yarısı teslimde")]
tl = "".join(f'<div class="tl" id="l{i}"><div class="n">{i + 1}</div><div><b>{a}</b> {b}</div></div>' for i, (a, b) in enumerate(lines))
body = f"""
<div class="hd" id="h1"><h1>Aynı fiyat,<br><em>iki teklif</em></h1></div>
<div class="hd" id="h2"><h1>İşini bilen biri <em>böyle yazar</em></h1></div>
<div class="bub" id="bb">Merhaba, fiyatım 5.000 TL.</div>
<div class="tagx" id="ta" style="left:150px;top:460px;background:#FF2E93">ÖNCE</div>
<div class="tp" id="tp"><div class="tagx" id="tb" style="position:relative;display:inline-block;background:#5E9E00;margin-bottom:16px">SONRA</div><h2>Teklif</h2>{tl}
 <div class="tot" id="tt"><span>Toplam</span><span>5.000 TL</span></div></div>
<div class="argue" id="ar">"Ama bunu da yapacaktın!"<i id="ax"></i></div>
<div class="el" id="cta" style="left:0;right:0;top:1120px;text-align:center"><span class="pill">Şablonu ona gönder ➤</span></div>
{rk.kare_html("kr", K)}
"""
P = dict(once="Önce", price="fiyatım", sonra="Sonra", same="aynı fiyat", four="dört satırlık", l1="Ne yapılacak", l2="Teslim tarihi", l3="Kaç revizyon", l4="Ödeme planı", amt="Rakam aynı", pro="işini bilen", argue="Üstelik", cta="Teklifini hâlâ")
t = {k: rk.at(A, v) for k, v in P.items()}
js = f"""
const t={json.dumps(t)}; window.HL=['dört satırlık','işini bilen','şablonu'];
window.render=function(T){{
  $('glow').style.transform=`scale(${{1+0.06*Math.sin(T*2)}})`;
  hd('h1',T,0,t.amt-0.1); hd('h2',T,t.amt,t.cta-0.1);
  // önce: tek satırlık mesaj, sonra kenara küçülür
  const shrink=E((T-t.sonra)/0.6);
  st('bb',win(T,t.once+0.5,t.amt+0.2,0.2,0.3)*(1-0.6*shrink),0,(1-E((T-t.once-0.5)/0.4))*40-shrink*120,1-0.45*shrink,0);
  st('ta',win(T,t.once+0.3,t.sonra,0.15,0.2));
  // sonra: dört satırlık teklif
  st('tp',win(T,t.four-0.4,99,0.3,0.3),0,(1-E((T-t.four+0.4)/0.5))*120,T>t.cta?0.94:1,0,`perspective(1600px) rotateX(${{5-5*E((T-t.four+0.4)/0.6)}}deg) translateY(${{T>t.cta?-40:0}}px)`);
  st('tb',cl((T-t.sonra)/0.2));
  [[0,t.l1],[1,t.l2],[2,t.l3],[3,t.l4]].forEach(([i,a])=>st('l'+i,cl((T-a)/0.2),(1-E((T-a)/0.35))*-60,0));
  st('tt',cl((T-t.amt)/0.25)); $('tp').style.boxShadow=T>t.pro?'0 0 0 6px #C6F24E,0 40px 90px rgba(0,0,0,.6)':'0 40px 90px rgba(0,0,0,.6)';
  st('ar',win(T,t.argue+0.3,t.cta,0.2,0.3),0,(1-E((T-t.argue-0.3)/0.4))*40); $('ax').style.transform=`scaleX(${{E((T-t.argue-2.2)/0.4)}})`;
  st('cta',win(T,t.cta+0.5,99,0.2,0.3),0,0,Bk((T-t.cta-0.5)/0.4));
  kare('kr',T,T<t.sonra?'saskin':(T<t.argue?'mutlu':'goz'),930,T>t.cta?1250:1245,0.62);
}};
"""
sfx = [[t["once"] + 0.5, "pop"], [t["sonra"], "whoosh"], [t["four"] - 0.4, "whoosh"], [t["l1"], "tick"], [t["l2"], "tick"], [t["l3"], "tick"], [t["l4"], "tick"], [t["amt"], "ding"], [t["argue"] + 0.3, "pop"], [t["argue"] + 2.2, "alarm"], [t["cta"] + 0.5, "pop2"]]
open(os.path.join(D, "scene.html"), "w").write(rk.page(body, js, sfx, round(A["dur"] + 1.2, 2), A["caps"], extra_css=css))
print(json.dumps(t))
