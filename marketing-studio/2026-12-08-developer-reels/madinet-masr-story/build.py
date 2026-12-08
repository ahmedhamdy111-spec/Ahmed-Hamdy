"""Madinet Masr company-story reel (silent, burned Arabic captions). Run: python build.py
Voice later: python build.py --vo vo.mp3 [--music m.mp3] [--nocap]   (needs the silent build first)"""
import os, sys, shutil
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
REELS = os.path.join(HERE, "..", "..", "2026-12-08-reels")
FOOT = os.path.join(HERE, "..", "..", "footage", "taj-city")
sys.path.insert(0, REELS)
import lib
from lib import *
lib.SRC = os.path.join(HERE, "src")
NAME, TOTAL = "madinet-masr-story", 83.459
W = os.path.join(HERE, "work"); os.makedirs(W, exist_ok=True)
for f in ["Cairo-Bold.ttf", "Cairo-Black.ttf", "Cairo-Regular.ttf", "logo-light.png"]:
    shutil.copy(os.path.join(REELS, f), W)

# ---------- end card ----------
html = """<!doctype html><html lang=ar dir=rtl><head><meta charset=utf-8><style>
@font-face{font-family:C;src:url(Cairo-Bold.ttf);font-weight:700}
@font-face{font-family:C;src:url(Cairo-Black.ttf);font-weight:900}
*{margin:0;padding:0}body{width:1080px;height:1920px;background:#000;color:#fff;font-family:C;direction:rtl;overflow:hidden}
.n{direction:ltr;unicode-bidi:isolate;display:inline-block}</style></head><body>
<div style="position:absolute;top:260px;left:0;right:0;text-align:center">
<img src=logo-light.png style="width:520px">
<div style="font-size:78px;font-weight:900;margin:70px 80px 0;line-height:1.35">عايز تعرف المتاح<br>في مشاريع مدينة مصر<br>وأسعارها؟</div>
<div style="font-size:86px;font-weight:900;margin-top:70px"><span class=n>arabianestate.com</span></div>
<div style="font-size:60px;font-weight:700;margin-top:6px"><span class=n>/developer/madinet-masr</span></div>
<div style="font-size:68px;font-weight:700;margin-top:60px">أو ابعتلنا</div><div style="font-size:110px;font-weight:900;margin-top:0px">واتساب</div>
<div style="font-size:130px;font-weight:900;margin-top:0px;color:#e40001"><span class=n>01000261129</span></div>
</div></body></html>"""
open(os.path.join(W, "endcard.html"), "w", encoding="utf-8").write(html)
END = os.path.join(W, "endcard.png")
run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
     "--window-size=1080,1920", "--virtual-time-budget=3000", f"--screenshot={END}",
     "file:///" + os.path.join(W, "endcard.html").replace("\\", "/")])

# ---------- stills ----------
def _open(name):
    p = os.path.join(lib.SRC, name)
    if not os.path.splitext(name)[1]: p += ".png"
    return Image.open(p).convert("RGB")
def cover(name, out, fx=0.5):
    im = _open(name)
    s = max(1080 / im.width, 1920 / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    l = int((im.width - 1080) * fx); t = (im.height - 1920) // 2
    im.crop((l, t, l + 1080, t + 1920)).save(out)
def still(png, out, dur, zin=True):
    kb(png, out, dur, zin)

def vclip(name, out, dur, t0=0.0, pan=(0.3, 0.7)):
    """16:9 footage -> full-bleed 9:16 (centre crop with slow pan), slowed if shorter than dur."""
    p = os.path.join(FOOT, name)
    import subprocess
    cd = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], text=True).strip())
    avail = cd - t0
    f = max(1.0, dur / avail)
    vf = (f"setpts={f:.4f}*PTS,fps=30,scale=-2:1920,crop=1080:1920:(iw-1080)*({pan[0]}+({pan[1]}-{pan[0]})*t/{dur}):0,format=yuv420p")
    run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t0), "-i", p, "-vf", vf, "-t", str(dur), "-an", "-c:v", "libx264", "-crf", "17", "-r", "30", out])

def black(out, dur):
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"color=c=black:s=1080x1920:r=30:d={dur}", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", out])

# photos: official madinetmasr.com images (src/off) and our own web_public_listings photos
SARAI1, SARAI2 = "b429113e-e8aa-4f13-bed6-d5095338cdf4", "0656288e-1625-4f16-890b-bf9a84d0f859"
BUTT, TALALA, TAJ = "15e602a0-e90a-4122-83c4-a99c05363987", "2f2c48a6-c16d-41a8-aabe-db724da4e8a8", "80c66758-b282-4b82-b8ab-46a9f1ca31ee"
cover("nasa_nasr_city", os.path.join(W, "n1.png"), 0.2)
cover("nasa_nasr_city", os.path.join(W, "n2.png"), 0.85)
for k, n in [("s1", SARAI1), ("s2", SARAI2), ("bu", BUTT), ("ta", TALALA), ("tj", TAJ),
             ("o_sa", "off/sa_banner.webp"), ("o_tj", "off/tj_banner.webp"), ("o_star", "off/ta_star.webp"),
             ("o_bf", "off/bf_pano.webp"), ("o_zahw", "off/zahw_banner.jpg"), ("o_ta", "off/ta_banner.webp")]:
    cover(n, os.path.join(W, k + ".png"), 0.5)

# ---------- timeline: (duration, kind, arg) ----------
V = lambda f, t0, pan: ("vid", (f, t0, pan))
TL = [
 (1.886, 'still', 'n1'),  # 0
 (2.919, 'still', 'n2'),  # 1
 (1.736, 'black', None),  # 2
 (4.1, 'black', None),  # 3
 (3.882, 'still', 'n1'),  # 4
 (4.827, *V("taj-city_construction_03.mp4", 1.5, (0.55, 0.3))),  # 5
 (4.882, *V("taj-city_drone_03.mp4", 0, (0.3, 0.7))),  # 6
 (3.354, *V("taj-city_drone_06.mp4", 0, (0.7, 0.3))),  # 7
 (2.7, 'still', 'o_sa'),  # 8
 (2.837, 'still', 's1'),  # 9
 (3.2, *V("taj-city_drone_01.mp4", 0, (0.5, 0.5))),  # 10
 (2.272, *V("taj-city_landscape_01.mp4", 0, (0.35, 0.65))),  # 11
 (1.773, *V("taj-city_landscape_03.mp4", 0, (0.35, 0.65))),  # 12
 (3.473, 'still', 'o_tj'),  # 13
 (3.609, 'still', 'tj'),  # 14
 (2.736, 'still', 'o_star'),  # 15
 (3.046, 'still', 'o_bf'),  # 16
 (2.491, 'still', 's2'),  # 17
 (2.877, *V("taj-city_entrance_01.mp4", 0, (0.5, 0.5))),  # 18
 (2.973, 'still', 's1'),  # 19
 (3.136, 'still', 'bu'),  # 20
 (3.955, 'still', 'o_ta'),  # 21
 (3.13, 'black', None),  # 22 North Coast
 (4.159, 'black', None),  # 23 North Coast 101 feddan
]
T = [0.0]
for d, *_ in TL: T.append(round(T[-1] + d, 3))
ENDT = T[-1]; print('ENDT',ENDT,'TOTAL',TOTAL)
segs = []
for i, (d, kind, arg) in enumerate(TL):
    out = os.path.join(W, f"seg_{i}.mp4")
    if kind == "black": black(out, d)
    elif kind == "vid": vclip(arg[0], out, d, t0=arg[1], pan=arg[2])
    else: still(os.path.join(W, arg + ".png"), out, d, zin=(i % 2 == 0))
    segs.append(out)
kb(END, os.path.join(W, "seg_end.mp4"), TOTAL - ENDT, zin=True); segs.append(os.path.join(W, "seg_end.mp4"))

os.chdir(W)
open("list.txt", "w").write("".join(f"file '{os.path.basename(s)}'\n" for s in segs))
run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "list.txt", "-vf", "eq=brightness=-0.14:contrast=1.06,fps=30,format=yuv420p",
     "-c:v", "libx264", "-crf", "17", "-t", str(TOTAL), "cat.mp4"])
# legibility gradient (not on end card)
ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); px = ov.load()
for y in range(1920):
    a = 0
    if y > 1000: a = min(150, int((y - 1000) / 600 * 150))
    if y < 380: a = max(a, int((380 - y) / 380 * 130))
    if 640 < y < 1300: a = max(a, int(110 * (1 - abs(y - 970) / 330)))
    for x in range(0, 1080): px[x, y] = (0, 0, 0, a)
ov.save("grad.png")
run(["ffmpeg", "-y", "-loglevel", "error", "-i", "cat.mp4", "-i", "grad.png", "-i", "logo-light.png", "-filter_complex",
     f"[0:v][1:v]overlay=0:0:enable='lt(t,{ENDT})'[a];[2:v]scale=210:-1[l];[a][l]overlay=W-w-50:80:enable='lt(t,{ENDT})',format=yuv420p[v]",
     "-map", "[v]", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "30", "-t", str(TOTAL), "base.mp4"])

# ---------- captions ----------
NL = "\\N"
def push(d): return f"{{\\fscx90\\fscy90\\t(0,200,\\fscx100\\fscy100)\\t(200,{max(300, int(d * 1000))},\\fscx106\\fscy106)}}"
def L(style_color, size, text): return f"{{\\c{style_color}\\fs{size}}}{text}"
R, Wh = "&H000100E4&", "&H00FFFFFF&"
RLM = "‏"
a = ASS_HEAD.replace("70,70,", "80,80,")
def ev(i, text, style="Mid", j=None):
    """caption for timeline segment i (through segment j if given)"""
    global a
    t0 = T[i] + 0.05; t1 = T[(j if j is not None else i) + 1]
    a += dlg(t0, t1 - 0.05, style, text, extra=push(t1 - t0))
def big(num, label, note=None, nsize=380, lsize=140):
    s = L(R, nsize, RLM + num) + NL + L(Wh, lsize, label)
    if note: s += NL + L(Wh, 95, note)
    return s

ev(0, big("1959", "اتأسست شركة", nsize=400, lsize=170))
ev(1, L(Wh, 170, "علشان تطوّر") + NL + L(R, 250, "مدينة نصر"))
ev(2, L(R, 520, "؟") + NL + L(Wh, 160, "تعرف اسمها") + NL + L(Wh, 160, "إيه النهارده؟"))
ev(3, big("1975", "خلّصت نصب", None, 380, 140) + NL + L(Wh, 140, "الجندي المجهول"))
ev(4, big("1996", "اتدرجت في", None, 380, 140) + NL + L(Wh, 140, "البورصة المصرية"))
ev(5, big("2012", "إطلاق", None, 400, 160) + NL + L(Wh, 190, "تاج سيتي"))
ev(6, big("3.7", "مليون متر مربع", "تاج سيتي، طريق السويس", 420, 140))
ev(7, big("15", "دقيقة من مطار القاهرة", "تاج سيتي، حسب موقع الشركة", 420, 120))
ev(8, big("2017", "افتتاح", None, 400, 160) + NL + L(Wh, 190, "سراي"))
ev(9, big("5.5", "مليون متر مربع", "سراي، حسب موقع الشركة", 420, 140))
ev(10, big("2023", "غيّرت اسمها رسميًا", None, 380, 125))
ev(11, L(Wh, 140, "من") + NL + L(Wh, 165, "مدينة نصر") + NL + L(Wh, 140, "للإسكان والتعمير"))
ev(12, L(Wh, 140, "إلى") + NL + L(R, 270, "مدينة مصر"))
ev(13, L(Wh, 130, "حسب نتايج الشركة") + NL + L(Wh, 150, "أول 9 شهور") + NL + L(R, 330, RLM + "2026"))
ev(14, big("45.4", "مليار جنيه مبيعات جديدة", "أول 9 شهور من 2026، حسب نتايج الشركة", 380, 105))
ev(15, big("4,256", "وحدة اتباعت", "أول 9 شهور من 2026", 330, 140))
ev(16, big("1,787", "وحدة اتسلّمت", "أول 9 شهور من 2026", 330, 140))
ev(17, big("76%", "زيادة في التسليمات", "أول 9 شهور من 2026، حسب بيان الشركة", 380, 125))
# project cards: red name, white place, white plan
def proj(name, place, plan):
    return L(R, 215, name) + NL + L(Wh, 120, place) + NL + L(Wh, 120, plan)
ev(18, proj("تاج سيتي", "طريق السويس", "تقسيط حتى 12 سنة"))
ev(19, proj("سراي", "القاهرة الجديدة", "تقسيط حتى 12 سنة"))
ev(20, proj("ذا بترفلاي", "مستقبل سيتي", "تقسيط حتى 12 سنة"))
ev(21, proj("تلالا", "هليوبوليس الجديدة", "تقسيط حتى 15 سنة"))
ev(22, big("2026", "دخلت", None, 400, 160) + NL + L(Wh, 170, "الساحل الشمالي"))
ev(23, big("101", "فدان", "عند الكيلو 183، حسب بيان الشركة", 420, 170))
open("cap.ass", "w", encoding="utf-8").write(a)

args = cli()
silp = os.path.join(HERE, f"{NAME}_silent.mp4")
if args.vo:
    assert os.path.exists(silp), "run build.py once without --vo first"
    mux_voice(silp, os.path.join(W, "base.mp4"), os.path.abspath(args.vo), os.path.abspath(args.music) if args.music else None, args.nocap, os.path.join(HERE, f"{NAME}_vo.mp4"), TOTAL)
    print("wrote", f"{NAME}_vo.mp4"); sys.exit(0)
run(["ffmpeg", "-y", "-loglevel", "error", "-i", "base.mp4", "-vf", "ass=cap.ass:fontsdir=.,format=yuv420p", "-c:v", "libx264", "-crf", "19",
     "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30", "-movflags", "+faststart", "-an", silp])
run(["ffmpeg", "-y", "-loglevel", "error", "-i", silp, "-ss", "13.5", "-frames:v", "1", os.path.join(HERE, f"{NAME}_cover.png")])
print("built", silp, "end card at", ENDT)
