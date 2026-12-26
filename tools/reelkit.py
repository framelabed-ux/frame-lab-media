"""Frame Lab Reel kiti (23 Aralık 2026).

Seslendirmeli Reel sahneleri için ortak parçalar:
  align(voice, script)  -> cümle ve öbek zamanları (altyazı ve sahne geçişleri için)
  page(body, script, sfx, dur, caps) -> tools/anim.py'nin çektiği tam HTML

Sahne JS'i şu yardımcıları kullanır:
  $(id), cl(x,a,b), E(x) ease-out, S(x) smoothstep, Bk(x) geri esneyen giriş,
  win(t,a,b,fi,fo) görünürlük, st(id,op,x,y,s,r,extra) konum/ölçek,
  kare(id,t,face,x,y,s) 3D Kare (face: mutlu|saskin|goz), cap(t) altyazı,
  hd(id,t,a,b) başlık bloğu giriş/çıkış.
Kullanım örneği: posts/2026-12-26-fiyat-soran-musteri/gen.py
"""
import base64, json, os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LIME, PINK, INK = "#C6F24E", "#FF2E93", "#0B0B0D"


def _dur(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                capture_output=True, text=True).stdout)


def speech(voice, noise="-35dB", d=0.18):
    out = subprocess.run(["ffmpeg", "-i", voice, "-af", f"silencedetect=noise={noise}:d={d}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    dur = _dur(voice)
    sil = list(zip(st, en + [dur] * (len(st) - len(en))))
    sp, t = [], 0.0
    for a, b in sil:
        if a - t > 0.04:
            sp.append([t, a])
        t = b
    if dur - t > 0.08:
        sp.append([t, dur])
    return sp, dur


WEAK = {"ve", "ya", "ile", "bir", "bu", "şu", "da", "de", "ama", "çünkü", "ki", "ya da", "hem", "o", "en", "her", "çoğu", "çok", "daha", "en çok"}


def phrases_of(script):
    """Metni altyazı öbeklerine böler (noktalama ve en fazla ~7 kelime)."""
    text = re.sub(r"\s+", " ", script.replace("\n", " ")).strip()
    raw = re.findall(r'[^.?!:;,]+[.?!:;,]*"?', text)
    out = []
    for r in raw:
        r = r.strip()
        if not r:
            continue
        w = r.split()
        while len(w) > 9:
            cut = len(w) // 2
            while cut > 2 and w[cut - 1].lower().strip('"') in WEAK:
                cut -= 1
            out.append(" ".join(w[:cut])); w = w[cut:]
        out.append(" ".join(w))
    # tek kelimelik kuyrukları bir öncekine ekle ("ne?" gibi)
    merged = []
    for p in out:
        if merged and len(p.split()) == 1 and not re.search(r'[.?!:]"?$', merged[-1]) and len(merged[-1].split()) < 6:
            merged[-1] += " " + p
        else:
            merged.append(p)
    return merged


def align(voice, script):
    """Öbekleri konuşma süresine harf sayısıyla dağıtır, sınırları en yakın duraklamaya yapıştırır."""
    sp, dur = speech(voice)
    ph = phrases_of(script)
    total_sp = sum(b - a for a, b in sp)
    W = [len(p.replace(" ", "")) + 3 for p in ph]
    tot = sum(W)

    def at(frac):  # konuşma oranından gerçek zamana
        need = frac * total_sp
        for a, b in sp:
            if need <= b - a:
                return a + need
            need -= b - a
        return sp[-1][1]

    pauses = [(sp[i][1] + sp[i + 1][0]) / 2 for i in range(len(sp) - 1)]
    bounds, acc = [], 0
    for w in W[:-1]:
        acc += w
        t = at(acc / tot)
        near = min(pauses, key=lambda p: abs(p - t)) if pauses else t
        bounds.append(near if abs(near - t) < 0.7 else t)
    bounds = [sp[0][0]] + sorted(bounds) + [sp[-1][1]]
    for i in range(1, len(bounds)):  # her öbek en az 0,35 sn görünsün
        bounds[i] = max(bounds[i], bounds[i - 1] + 0.35)
    bounds[-1] = max(bounds[-1], sp[-1][1])
    caps = [{"t0": round(bounds[i], 2), "t1": round(bounds[i + 1], 2), "text": ph[i]} for i in range(len(ph))]
    # cümle başlangıçları (sahne geçişleri için)
    sents, cur = [], None
    for c in caps:
        if cur is None:
            cur = {"t0": c["t0"], "text": c["text"]}
        else:
            cur["text"] += " " + c["text"]
        if re.search(r'[.?!]"?$', c["text"]):
            cur["t1"] = c["t1"]; sents.append(cur); cur = None
    if cur:
        cur["t1"] = caps[-1]["t1"]; sents.append(cur)
    return {"dur": round(dur, 2), "caps": caps, "sents": sents}


def at(A, prefix):
    """Altyazı öbeği `prefix` ile başlayan ilk anın zamanı (sahne geçişlerini metne bağlamak için)."""
    for c in A["caps"]:
        if c["text"].lstrip('"').lower().startswith(prefix.lower()):
            return c["t0"]
    raise KeyError(prefix)


def kare_imgs():
    d = os.path.join(ROOT, "brand", "kare3d")
    return {f[:-4]: "data:image/png;base64," + base64.b64encode(open(os.path.join(d, f), "rb").read()).decode()
            for f in os.listdir(d) if f.endswith(".png")}


CSS = r"""
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:#0B0B0D;font-family:'Inter',sans-serif;color:#F4F1E8}
#bg{position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 38%,#1b1c20 0%,#0B0B0D 62%)}
#glow{position:absolute;left:140px;top:300px;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,rgba(198,242,78,.13),rgba(198,242,78,0) 65%)}
.el{position:absolute;will-change:transform,opacity;opacity:0}
.hd{position:absolute;left:70px;right:70px;top:140px;text-align:center;opacity:0}
.hd h1{font-family:'Inter Display';font-weight:800;font-size:76px;line-height:1.04;letter-spacing:-1.5px}
.hd h1 em{font-style:normal;color:#C6F24E}
.hd p{margin-top:18px;font-size:36px;color:#B9B9C0;font-weight:600}
#cap{position:absolute;left:60px;right:60px;top:1340px;text-align:center;font-family:'Inter Display';font-weight:800;font-size:58px;line-height:1.12;letter-spacing:-.5px;color:#fff;text-shadow:0 4px 24px rgba(0,0,0,.8)}
#cap span{display:inline-block;padding:4px 16px;border-radius:14px;background:rgba(11,11,13,.72)}
#cap b{color:#C6F24E;font-weight:800}
.pill{display:inline-block;padding:18px 40px;border-radius:999px;background:#FF2E93;color:#fff;font-weight:800;font-size:40px}
.card{position:absolute;border-radius:36px;background:#17181c;box-shadow:0 30px 80px rgba(0,0,0,.55),inset 0 0 0 2px #26272d;display:flex;flex-direction:column;align-items:center;justify-content:center}
.kr{position:absolute;width:300px;height:300px;opacity:0}
.kr img{position:absolute;inset:0;width:100%;height:100%;mix-blend-mode:screen;-webkit-mask-image:radial-gradient(circle,#000 52%,transparent 70%);opacity:0}
.phone{position:absolute;width:600px;height:1080px;border-radius:78px;background:#0f0f12;box-shadow:0 50px 120px rgba(0,0,0,.7),0 0 0 3px #2b2b31;padding:16px}
.scr{position:absolute;inset:16px;border-radius:64px;overflow:hidden;background:#fff;color:#111}
"""

JS = r"""
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const E=x=>1-Math.pow(1-cl(x),3), S=x=>{x=cl(x);return x*x*(3-2*x)};
const Bk=x=>{x=cl(x);const c=1.70158;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const win=(t,a,b,fi=.35,fo=.35)=>cl((t-a)/fi)*cl((b-t)/fo);
function st(id,o,x=0,y=0,s=1,r=0,extra=''){const e=$(id);if(!e)return;e.style.opacity=o;e.style.transform=`${extra} translate(${x}px,${y}px) scale(${s}) rotate(${r}deg)`;}
function hd(id,t,a,b){const v=a<=0?cl((b-t)/.3):win(t,a,b,.35,.3);st(id,v,0,a<=0?0:(1-E((t-a)/.5))*40);} // a<=0: ilk kanca 0. karede tam görünür (haftalık gelişim 26 Aralık)
function kare(id,t,face,x,y,s=1){const e=$(id);e.style.opacity=1;
  const bob=Math.sin(t*2.4)*10, tilt=Math.sin(t*1.3)*5;
  e.style.transform=`translate(${x-150}px,${y-150+bob}px) scale(${s}) rotate(${tilt}deg)`;
  for(const f of ['mutlu','saskin','goz']){const im=$(id+'_'+f);if(im)im.style.opacity=(f==face)?1:0;}}
function cap(t){const c=CAPS.find(c=>t>=c.t0-0.05&&t<c.t1+0.12);const el=$('cap');
  if(!c){el.style.opacity=0;return;}
  const k=E((t-c.t0)/.18);el.style.opacity=k;el.style.transform=`translateY(${(1-k)*16}px)`;
  if(el.dataset.k!==c.text){el.dataset.k=c.text;el.innerHTML='<span>'+hl(c.text.replace(/"/g,''))+'</span>';}}
function hl(s){return (window.HL||[]).reduce((a,w)=>a.split(w).join('<b>'+w+'</b>'),s);}
"""


def kare_html(id_, K, side="sag"):
    return (f'<div class="kr" id="{id_}">' +
            "".join(f'<img id="{id_}_{f}" src="{K[f + "_" + side]}">' for f in ("mutlu", "saskin", "goz")) + "</div>")


def page(body, script, sfx, dur, caps, hl=(), extra_css=""):
    return f"""<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>{CSS}{extra_css}</style></head><body>
<div id="bg"></div><div id="glow"></div>
{body}
<div id="cap"></div>
<script>{JS}
const CAPS={json.dumps(caps, ensure_ascii=False)};
window.HL={json.dumps(list(hl), ensure_ascii=False)};
window.DUR={dur};
window.SFX={json.dumps(sfx)};
{script}
{{const _r=window.render;window.render=function(t){{_r(t);cap(t);}};}}
window.render(0);
</script></body></html>"""
