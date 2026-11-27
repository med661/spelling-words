"""Generate Google Ads display banners (SVG -> PNG). Needs rsvg-convert."""
import subprocess, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "public" / "ads"
OUT.mkdir(parents=True, exist_ok=True)
FONT = "Helvetica Neue,Helvetica,Arial,sans-serif"
LETTERS = "receive"

def tiles(x, y, size, gap):
    s = []
    for i, ch in enumerate(LETTERS):
        v = ch in "aeiou"
        fill = "#fbbf24" if v else "#ffffff"
        col = "#7c2d12" if v else "#1d3a8a"
        px = x + i * (size + gap)
        s.append(f'<rect x="{px}" y="{y}" width="{size}" height="{size}" rx="{size*0.2}" fill="{fill}"/>'
                 f'<text x="{px+size/2}" y="{y+size*0.72}" font-size="{size*0.6}" font-weight="800" text-anchor="middle" fill="{col}" font-family="{FONT}">{ch}</text>')
    return "".join(s)

def cta(x, y, w, h, fs, text="Practise free"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h*0.25}" fill="#c6002b"/>'
            f'<text x="{x+w/2}" y="{y+h*0.66}" font-size="{fs}" font-weight="700" text-anchor="middle" fill="#fff" font-family="{FONT}">{text}</text>')

def wrap(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1d3a8a"/><stop offset="1" stop-color="#2f56c4"/></linearGradient></defs>'
            f'<rect width="{w}" height="{h}" fill="url(#g)"/>{body}'
            f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" fill="none" stroke="#0b1f5c" stroke-opacity=".5"/></svg>')

def t(x, y, s, fs, fill="#fff", weight=800, anchor="start", op=1):
    return f'<text x="{x}" y="{y}" font-size="{fs}" font-weight="{weight}" fill="{fill}" fill-opacity="{op}" text-anchor="{anchor}" font-family="{FONT}">{s}</text>'

banners = {}
# 300x250
banners["300x250"] = wrap(300, 250,
    t(20, 38, "IELTS SPELLING PRACTICE", 12, "#ffd0d8", 700) +
    t(20, 78, "Stop losing marks", 26) + t(20, 108, "on spelling.", 26) +
    tiles(20, 124, 32, 6) +
    t(20, 188, "100 words · videos · dictation", 13, "#dbe5ff", 500) +
    cta(20, 200, 150, 36, 15))
# 336x280
banners["336x280"] = wrap(336, 280,
    t(22, 40, "IELTS SPELLING PRACTICE", 13, "#ffd0d8", 700) +
    t(22, 84, "Stop losing marks", 29) + t(22, 117, "on spelling.", 29) +
    tiles(22, 138, 36, 7) +
    t(22, 208, "100 words · videos · dictation", 14, "#dbe5ff", 500) +
    cta(22, 224, 170, 40, 16))
# 728x90
banners["728x90"] = wrap(728, 90,
    tiles(18, 25, 36, 5) +
    t(322, 40, "Stop losing marks.", 24) +
    t(322, 64, "100 IELTS words · videos · dictation", 13, "#dbe5ff", 500) +
    cta(580, 22, 130, 46, 17, "Practise free"))
# 320x100
banners["320x100"] = wrap(320, 100,
    t(14, 32, "Stop losing marks", 20) + t(14, 56, "on IELTS spelling.", 20) +
    t(14, 82, "100 words · free practice", 12, "#dbe5ff", 500) +
    cta(206, 30, 100, 40, 14, "Try free"))
# 160x600
banners["160x600"] = wrap(160, 600,
    t(80, 50, "IELTS", 13, "#ffd0d8", 700, "middle") + t(80, 68, "SPELLING PRACTICE", 11, "#ffd0d8", 700, "middle") +
    t(80, 130, "Stop", 30, anchor="middle") + t(80, 163, "losing", 30, anchor="middle") + t(80, 196, "marks", 30, anchor="middle") + t(80, 229, "on spelling.", 22, anchor="middle") +
    "".join(
        f'<rect x="{40}" y="{260+i*46}" width="80" height="40" rx="9" fill="{"#fbbf24" if ch in "aeiou" else "#fff"}"/>'
        f'<text x="80" y="{260+i*46+29}" font-size="26" font-weight="800" text-anchor="middle" fill="{"#7c2d12" if ch in "aeiou" else "#1d3a8a"}" font-family="{FONT}">{ch}</text>'
        for i, ch in enumerate("eight")) +
    t(80, 575, "100 words · free", 12, "#dbe5ff", 500, "middle") +
    cta(20, 520, 120, 38, 15, "Practise"))
# 970x250
banners["970x250"] = wrap(970, 250,
    t(48, 58, "IELTS SPELLING PRACTICE", 16, "#ffd0d8", 700) +
    t(48, 112, "Stop losing marks", 46) + t(48, 162, "on spelling.", 46) +
    t(48, 196, "100 essential words · animated videos · voice · dictation", 16, "#dbe5ff", 500) +
    cta(48, 206, 190, 36, 16) +
    tiles(560, 84, 44, 8))

for size, svg in banners.items():
    svg_path = OUT / f"ielts-spelling-{size}.svg"
    svg_path.write_text(svg)
    png = OUT / f"ielts-spelling-{size}.png"
    subprocess.run(["rsvg-convert", "-o", str(png), str(svg_path)], check=True)
    print(png.name, png.stat().st_size // 1024, "KB")
