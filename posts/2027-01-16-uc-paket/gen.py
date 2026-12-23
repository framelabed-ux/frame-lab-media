"""11 · 16 Ocak · Piksel oyun: Neden hep üç paket sunulur?"""
import sys, os, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", "tools"))
import reelkit as rk
st = json.load(open(os.path.join(D, "..", "state.json")))
R = [r for r in st["planned_reels"] if r.get("no") == 11][0]
A = rk.align(os.path.join(D, "voice.mp3"), R["script"]); K = rk.kare_imgs()
css = """
#bg{background:#0d0f14}
#grid{position:absolute;inset:0;background-image:linear-gradient(rgba(198,242,78,.06) 2px,transparent 2px),linear-gradient(90deg,rgba(198,242,78,.06) 2px,transparent 2px);background-size:60px 60px}
#scan{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.18) 0 3px,transparent 3px 6px);pointer-events:none;z-index:50}
.px{font-family:'Inter Display';font-weight:900;letter-spacing:4px}
#ban{position:absolute;left:0;right:0;top:170px;text-align:center;font-size:72px;color:#C6F24E;text-shadow:5px 5px 0 #3d4d0b,10px 10px 0 #000;opacity:0}
#ban small{display:block;font-size:40px;color:#fff;text-shadow:4px 4px 0 #000;margin-top:10px}
.pk{position:absolute;top:500px;width:290px;height:450px;border:6px solid #3b4150;background:#151821;opacity:0;text-align:center;padding-top:40px}
.pk .nm{font-size:30px;color:#8a90a0;letter-spacing:3px}
.pk .pr{font-size:64px;color:#fff;margin-top:24px}
.pk .bl{display:flex;flex-direction:column;gap:12px;align-items:center;margin-top:34px}
.pk .bl i{display:block;width:160px;height:16px;background:#3b4150}
.flag{position:absolute;left:10px;right:10px;bottom:-96px;padding:8px 10px;font-size:20px;line-height:1.25;opacity:0}
#ach{position:absolute;left:150px;top:1185px;width:780px;padding:22px 28px;border:6px solid #C6F24E;background:#1b2410;color:#C6F24E;font-size:34px;opacity:0;display:flex;gap:20px;align-items:center}
#ach b{font-size:60px}
#ask{position:absolute;left:0;right:0;top:520px;text-align:center;opacity:0}
#ask .q{font-size:70px;color:#fff;text-shadow:5px 5px 0 #000}
#ask .opts{display:flex;justify-content:center;gap:26px;margin-top:50px}
#ask .opts span{width:130px;height:130px;border:6px solid #C6F24E;background:#151821;color:#C6F24E;font-size:70px;display:flex;align-items:center;justify-content:center}
#pkr{position:absolute;width:200px;height:200px;image-rendering:pixelated;mix-blend-mode:screen}
"""
pk = lambda i, x, nm, pr, n: (f'<div class="pk px" id="k{i}" style="left:{x}px"><div class="flag px" id="f{i}"></div><div class="nm">{nm}</div><div class="pr">{pr}</div><div class="nm" style="margin-top:6px">TL</div>'
                              f'<div class="bl">{"<i></i>" * n}</div></div>')
body = f"""<div id="grid"></div>
<div id="ban" class="px">BÖLÜM 2<small>FİYAT LİSTESİ</small></div>
{pk(0, 105, "TEMEL", "4.000", 2)}{pk(1, 395, "STANDART", "8.000", 4)}{pk(2, 685, "KAPSAMLI", "14.000", 6)}
<div id="ach" class="px"><b>★</b><div>BAŞARIM AÇILDI<br><span style="color:#fff">Orta seçenek etkisi</span></div></div>
<div id="ask" class="px"><div class="q">KAÇ PAKET?</div><div class="opts"><span>1</span><span>2</span><span>3</span><span>4</span></div></div>
<div class="el" id="cta" style="left:0;right:0;top:1060px;text-align:center"><span class="pill" style="border-radius:0;box-shadow:6px 6px 0 #000">💬 Yorumlara sayıyı yaz</span></div>
<canvas id="pkr" width="56" height="56"></canvas><img id="src" src="{K['mutlu_sag']}" style="display:none"><img id="src2" src="{K['saskin_sag']}" style="display:none">
<div id="scan"></div>"""
P = dict(ep="Bölüm iki", two="Ekranda iki", prices="dört bin ve", pick4="Müşteri dört", add="Şimdi üçüncü", p14="on dört bin", mid="Bir anda", reason="makul bir", eff="Buna orta", people="İnsanlar üç", put="Yani en çok", top="üstüne daha", ask="Sen kaç", cta="Yorumlara")
t = {k: rk.at(A, v) for k, v in P.items()}
js = f"""
const t={json.dumps(t)}; window.HL=['orta seçenek','ortaya koy,','sayıyı yaz.'];
const cv=$('pkr'),cx=cv.getContext('2d');
function pix(id){{const im=$(id); if(!im.complete)return; cx.clearRect(0,0,56,56); cx.drawImage(im,6,6,44,44);}}
window.render=function(T){{
  pix(T>t.add&&T<t.mid?'src2':'src');
  const blink=Math.floor(T*4)%2;
  st('ban',win(T,0,t.ask,0.05,0.3)*(T<t.ep+1.6?(0.6+0.4*blink):1));
  const vis=i=>[t.two,t.two+0.4,t.add][i];
  [0,1,2].forEach(i=>{{const a=vis(i); st('k'+i,win(T,a,t.ask,0.15,0.3),0,(1-E((T-a)/0.35))*-260,1);}});
  // seçim: önce 4.000, sonra 8.000
  const sel = T>t.mid? 1 : (T>t.pick4? 0 : -1);
  [0,1,2].forEach(i=>{{$('k'+i).style.borderColor=(i==sel)?'#C6F24E':'#3b4150'; $('k'+i).style.background=(i==sel)?'#1b2410':'#151821';}});
  // bayraklar (ipucu)
  const fl=[['f1','EN ÇOK SATMAK İSTEDİĞİN',t.put+0.6,'#C6F24E','#0B0B0D'],['f2','KAPSAMLI ÜST PAKET',t.top+0.4,'#FF2E93','#fff']];
  fl.forEach(([id,txt,a,bg,c])=>{{$(id).textContent=txt; $(id).style.background=bg; $(id).style.color=c; $(id).style.opacity=win(T,a,t.ask,0.15,0.3);}});
  st('ach',win(T,t.eff,t.put,0.15,0.3),0,(1-E((T-t.eff)/0.3))*120,Bk((T-t.eff)/0.4));
  st('ask',win(T,t.ask,99,0.2,0.3),0,0,Bk((T-t.ask)/0.4));
  st('cta',win(T,t.cta,99,0.2,0.3),0,0,Bk((T-t.cta)/0.4));
  // piksel müşteri: seçtiği paketin altına yürür
  const xs=[250,540,830]; let x=540; if(T<t.pick4) x=540; else if(T<t.mid) x=xs[0]+(540-xs[0])*(1-E((T-t.pick4)/0.8)); else x=xs[0]+(xs[1]-xs[0])*E((T-t.mid)/0.9);
  if(T>t.put&&T<t.ask) x=980; if(T>t.ask) x=540;
  const y=T>t.ask?1300:(T>t.put?1190:1090), hop=Math.round(Math.abs(Math.sin(T*8)))*10*((T>t.pick4&&T<t.pick4+0.8)||(T>t.mid&&T<t.mid+0.9)?1:0.3);
  cv.style.transform=`translate(${{x-100}}px,${{y-100-hop}}px) scale(${{T>t.ask?1.2:1}})`;
}};
"""
sfx = [[0.05, "ding"], [t["two"], "pop"], [t["two"] + 0.4, "pop"], [t["pick4"], "tick"], [t["add"], "pop2"], [t["mid"], "tick"], [t["eff"], "ding"], [t["put"] + 0.6, "pop"], [t["top"] + 0.4, "pop"], [t["ask"], "whoosh"], [t["cta"], "pop2"]]
open(os.path.join(D, "scene.html"), "w").write(rk.page(body, js, sfx, round(A["dur"] + 0.6, 2), A["caps"], extra_css=css))
print(json.dumps(t))
