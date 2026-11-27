import json, os, subprocess, textwrap, sys
from concurrent.futures import ThreadPoolExecutor
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import tempfile; TXT=tempfile.mkdtemp()
def pick(*paths):
    return next(p for p in paths if os.path.exists(p))
FONT=pick("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/System/Library/Fonts/Supplemental/Arial Bold.ttf")
FONTR=pick("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf","/System/Library/Fonts/Supplemental/Arial.ttf")
ALL="--all" in sys.argv  # default: only render words that have no video yet
words=json.load(open(f"{ROOT}/data/words.json"))
VOW=set("aeiouAEIOU")
def esc(p): return p.replace("\\","/").replace(":","\\:").replace("'","\\'")
def dt(f, tf, size, color, x, y, enable=None, font=FONT, spacing=None):
    s=f"drawtext=fontfile={font}:textfile={esc(tf)}:fontsize={size}:fontcolor={color}:x={x}:y={y}"
    if spacing: s+=f":line_spacing={spacing}"
    if enable is not None: s+=f":enable='gte(t,{enable:.2f})'"
    return s
def wtxt(name, text):
    p=f"{TXT}/{name}.txt"; open(p,"w").write(text); return p
def render(i_w):
    i,w=i_w
    word=w["word"]; slug=w["slug"]; n=len(word)
    start=2.0; dt_l=0.7
    tip_t=start+n*dt_l+0.4
    total=tip_t+3.5
    parts=[]
    fs=int(min(120, 640/(0.68*n)))
    parts.append(dt(None, wtxt(slug+"_w", word), fs, "white", "(w-text_w)/2", 250))
    parts.append(dt(None, wtxt(slug+"_p", w["pron"]), 46, "0x94a3b8", "(w-text_w)/2", 250+fs+40, font=FONTR))
    meaning="\n".join(textwrap.wrap(w["meaning"], 28))
    parts.append(dt(None, wtxt(slug+"_m", meaning), 38, "0xe2e8f0", "(w-text_w)/2", 250+fs+130, font=FONTR, spacing=10))
    cw=min(90, 660/n); lfs=int(cw*0.95)
    x0=(720-n*cw)/2
    for k,ch in enumerate(word.lower()):
        color="0xfbbf24" if ch in VOW else "0xffffff"
        cx=x0+k*cw+cw/2
        parts.append(dt(None, wtxt(f"{slug}_l{k}", ch), lfs, color, f"{cx:.1f}-text_w/2", "940-ascent", enable=start+k*dt_l))
    parts.append(dt(None, wtxt(slug+"_t", "Tip: "+w["tip"]), 34, "0x38bdf8", "(w-text_w)/2", 1050, enable=tip_t, font=FONTR))
    parts.append(dt(None, wtxt(slug+"_c", f"{i+1} / {len(words)}"), 28, "0x64748b", "(w-text_w)/2", 1190, font=FONTR))
    vf=",".join(parts)
    out=f"{ROOT}/public/videos/{slug}.mp4"
    if os.path.exists(out) and not ALL: return slug, 0, "", 0
    cmd=["ffmpeg","-y","-loglevel","error","-f","lavfi","-i",f"color=c=0x0f172a:s=720x1280:r=25:d={total:.2f}","-vf",vf,
         "-c:v","libx264","-preset","veryfast","-crf","30","-pix_fmt","yuv420p","-movflags","+faststart",out]
    r=subprocess.run(cmd,capture_output=True,text=True)
    return slug, r.returncode, r.stderr[-300:], round(total,1)
with ThreadPoolExecutor(4) as ex:
    res=list(ex.map(render, enumerate(words)))
bad=[r for r in res if r[1]!=0]
print("ok",len(res)-len(bad),"bad",len(bad))
for b in bad[:3]: print(b)

