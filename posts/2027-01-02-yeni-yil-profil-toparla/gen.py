"""4 · 2 Ocak · Kaydedilecek liste: Yeni yılda hesabını 10 dakikada toparla"""
import sys, os, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", "tools"))
import reelkit as rk
st = json.load(open(os.path.join(D, "..", "state.json")))
R = [r for r in st["planned_reels"] if r.get("no") == 4][0]
A = rk.align(os.path.join(D, "voice.mp3"), R["script"]); K = rk.kare_imgs()
css = """
#tm{position:absolute;left:0;right:0;top:360px;text-align:center;font-family:'Inter Display';font-weight:900;font-size:120px;color:#C6F24E;letter-spacing:2px;opacity:0;text-shadow:0 10px 0 #5f7a12,0 24px 50px rgba(0,0,0,.6)}
.stage{position:absolute;left:110px;top:520px;width:860px;height:560px;border-radius:44px;background:#17181c;box-shadow:0 40px 90px rgba(0,0,0,.6),inset 0 0 0 2px #2a2b31;opacity:0;overflow:hidden}
.num{position:absolute;left:34px;top:30px;width:84px;height:84px;border-radius:24px;background:#C6F24E;color:#0B0B0D;font-family:'Inter Display';font-weight:900;font-size:54px;display:flex;align-items:center;justify-content:center}
.ttl{position:absolute;left:140px;top:42px;font-family:'Inter Display';font-weight:800;font-size:56px}
.ln{position:absolute;left:60px;height:26px;border-radius:13px;background:#2c2e35}
.th{position:absolute;top:170px;width:230px;height:307px;border-radius:18px;background:#2a2c33;overflow:hidden}
.pin{position:absolute;top:12px;right:12px;width:46px;height:46px;border-radius:50%;background:#FF2E93;color:#fff;font-size:24px;display:flex;align-items:center;justify-content:center;opacity:0}
.th b{position:absolute;left:0;right:0;bottom:16px;text-align:center;font-size:26px;color:#fff}
.hl{position:absolute;top:190px;width:170px;text-align:center;font-size:26px;font-weight:700}
.hl i{display:block;width:150px;height:150px;margin:0 auto 14px;border-radius:50%;border:5px solid #C6F24E;background:#22242a;font-style:normal;font-size:60px;line-height:140px}
.list{position:absolute;left:110px;top:430px;width:860px;border-radius:44px;background:#F4F1E8;color:#111;padding:44px 50px;opacity:0;box-shadow:0 40px 90px rgba(0,0,0,.6)}
.list h2{font-family:'Inter Display';font-size:52px;font-weight:900;margin-bottom:24px}
.li{display:flex;gap:22px;align-items:flex-start;font-size:34px;line-height:1.3;margin-top:22px}
.li .bx{flex:none;width:50px;height:50px;border-radius:14px;border:5px solid #0B0B0D}
"""
body = f"""
<div class="hd" id="h1"><h1>Yeni yılda hesabını<br><em>10 dakikada</em> toparla</h1></div>
<div id="tm">10:00</div>
<div class="stage" id="s1"><div class="num">1</div><div class="ttl">Biyografi</div>
 <div class="ln" id="b1" style="top:200px;width:620px;background:#C6F24E"></div><div class="ln" id="b2" style="top:250px;width:520px"></div><div class="ln" id="b3" style="top:300px;width:430px"></div>
 <div style="position:absolute;left:60px;top:380px;display:flex;gap:18px">
  <span class="pill" id="p1" style="font-size:30px;padding:14px 28px;background:#2c2e35">Ne yapıyorsun</span><span class="pill" id="p2" style="font-size:30px;padding:14px 28px;background:#2c2e35">Kime</span><span class="pill" id="p3" style="font-size:30px;padding:14px 28px;background:#2c2e35">Nasıl ulaşılır</span></div></div>
<div class="stage" id="s2"><div class="num">2</div><div class="ttl">Sabitlenmiş gönderiler</div>
 <div class="th" id="th1" style="left:50px"><div class="pin" id="pn1">📌</div><b>Hizmet</b></div>
 <div class="th" id="th2" style="left:315px"><div class="pin" id="pn2">📌</div><b>En iyi iş</b></div>
 <div class="th" id="th3" style="left:580px"><div class="pin" id="pn3">📌</div><b>Yorum</b></div></div>
<div class="stage" id="s3"><div class="num">3</div><div class="ttl">Öne çıkanlar</div>
 <div class="hl" id="o1" style="left:40px"><i>₺</i>Fiyatlar</div><div class="hl" id="o2" style="left:240px"><i>★</i>İşler</div>
 <div class="hl" id="o3" style="left:440px"><i>?</i>Sık sorulanlar</div><div class="hl" id="o4" style="left:640px;color:#8a8a92"><i style="border-color:#555">%</i>Kampanya</div>
 <div id="x4" style="position:absolute;left:650px;top:255px;width:150px;height:10px;border-radius:5px;background:#FF2E93;transform:rotate(-35deg) scaleX(0);transform-origin:center"></div></div>
<div class="list" id="ls"><h2>Hesabını toparla</h2>
 <div class="li"><div class="bx" id="x1"></div><div><b>Biyografi:</b> ne, kime, nasıl ulaşılır</div></div>
 <div class="li"><div class="bx" id="x2"></div><div><b>3 sabit gönderi:</b> hizmet, en iyi iş, yorum</div></div>
 <div class="li"><div class="bx" id="x3"></div><div><b>Öne çıkanlar:</b> net isimler, eski kampanyalar silinir</div></div></div>
<div class="el" id="cta" style="left:0;right:0;top:1150px;text-align:center"><span class="pill">🔖 Listeyi kaydet</span></div>
{rk.kare_html("kr", K)}
"""
P = dict(steps="Üç adım", one="Bir:", nw="Ne yaptığını", kime="kime yaptığını", two="İki:", pin="Profilinin", sv="En çok soru", best="en iyi işini", three="Üç:", nm='Fiyatlar', faq='Sık sorulanlar', old="eski kampanyaları", save="Listeyi kaydet")
t = {k: rk.at(A, v) for k, v in P.items()}
js = f"""
const t={json.dumps(t)}; window.HL=['on dakikada','üç gönderi','net isimler','kaydet,'];
window.render=function(T){{
  $('glow').style.transform=`scale(${{1+0.06*Math.sin(T*2)}})`;
  hd('h1',T,0,t.save-0.1);
  // 10 dakikalık sayaç (kısaltılmış)
  const sec=Math.max(0,600-Math.floor(T/ (t.save) *600)); $('tm').textContent=String(Math.floor(sec/60)).padStart(2,'0')+':'+String(sec%60).padStart(2,'0');
  st('tm',win(T,0,t.one+0.2,0.2,0.3),0,0,1+0.04*Math.sin(T*6));
  const tilt=a=>`perspective(1600px) rotateX(${{6-6*E((T-a)/0.6)}}deg) rotateY(${{-4+3*Math.sin(T*0.7)}}deg)`;
  st('s1',win(T,t.one,t.two,0.3,0.3),0,(1-E((T-t.one)/0.5))*100,1,0,tilt(t.one));
  ['b1','b2','b3'].forEach((id,i)=>$(id).style.width=(E((T-t.one-0.4-i*0.25)/0.5)*[620,520,430][i])+'px');
  [['p1',t.nw],['p2',t.kime],['p3',t.kime+1.2]].forEach(([id,a])=>{{st(id,cl((T-a)/0.2),0,0,Bk((T-a)/0.35));$(id).style.background=T>a?'#C6F24E':'#2c2e35';$(id).style.color=T>a?'#0B0B0D':'#fff';}});
  st('s2',win(T,t.two,t.three,0.3,0.3),0,(1-E((T-t.two)/0.5))*100,1,0,tilt(t.two));
  [['th1','pn1',t.sv],['th2','pn2',t.best],['th3','pn3',t.best+1.2]].forEach(([th,pn,a],i)=>{{
     $(th).style.transform=`translateY(${{(1-E((T-t.pin-i*0.2)/0.4))*80}}px)`; $(th).style.boxShadow=T>a?'0 0 0 5px #C6F24E':'none'; st(pn,cl((T-a)/0.2),0,0,Bk((T-a)/0.35));}});
  st('s3',win(T,t.three,t.save,0.3,0.3),0,(1-E((T-t.three)/0.5))*100,1,0,tilt(t.three));
  [['o1',t.nm],['o2',t.nm+0.8],['o3',t.faq],['o4',t.three+0.6]].forEach(([id,a])=>st(id,cl((T-a)/0.25),0,(1-E((T-a)/0.35))*30,Bk((T-a)/0.4)));
  $('x4').style.transform=`rotate(-35deg) scaleX(${{E((T-t.old)/0.4)}})`; $('o4').style.opacity=T>t.old+0.4?0.35:$('o4').style.opacity;
  // son: tam liste
  st('ls',win(T,t.save,99,0.3,0.3),0,(1-E((T-t.save)/0.5))*80,1,0,`perspective(1600px) rotateX(${{4-4*E((T-t.save)/0.6)}}deg)`);
  ['x1','x2','x3'].forEach((id,i)=>{{const on=T>t.save+0.6+i*0.4;$(id).style.background=on?'#C6F24E':'transparent';$(id).innerHTML=on?'<div style="text-align:center;font-weight:900;font-size:34px;line-height:40px">✓</div>':'';}});
  st('cta',win(T,t.save+1.8,99,0.2,0.3),0,0,Bk((T-t.save-1.8)/0.4));
  kare('kr',T,T<t.one?'saskin':(T<t.save?'mutlu':'goz'),T<t.save?920:950,T<t.save?1210:1210,0.62);
}};
"""
sfx = [[0.1, "whoosh"], [t["one"], "whoosh"], [t["nw"], "pop"], [t["kime"], "pop"], [t["two"], "whoosh"], [t["sv"], "pop"], [t["best"], "pop"], [t["best"] + 1.2, "pop"],
       [t["three"], "whoosh"], [t["old"], "tick"], [t["save"], "whoosh"], [t["save"] + 0.6, "tick"], [t["save"] + 1.0, "tick"], [t["save"] + 1.4, "tick"], [t["save"] + 1.8, "ding"]]
open(os.path.join(D, "scene.html"), "w").write(rk.page(body, js, sfx, round(A["dur"] + 1.4, 2), A["caps"], extra_css=css))
print(json.dumps(t))
