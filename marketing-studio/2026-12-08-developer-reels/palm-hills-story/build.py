"""Palm Hills company-story reel, built on the server. Run: python3 build.py
Image rule (Ahmed 2026-12-08): real photos of the project itself only; no renders, no people; else a black card.
Needs work/ to hold: vo_raw.mp3 (Sattar, ElevenLabs), Cairo-*.ttf, logo-light.png, and src/ images
(official palmhillsdevelopments.com images = o<N>.*, our web_public_listings photos = <project>_<n>.webp).
Voice is sped up x1.1 (v2 voice raw 99.9s -> 90.8s); the timeline below is in RAW voice seconds (ElevenLabs Scribe word times)."""
import os, sys, subprocess
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "2026-12-08-reels"))
import lib
from lib import run, kb, ASS_HEAD, dlg, mux_voice
CHROME = "/opt/pw-browsers/chromium" if os.path.exists("/opt/pw-browsers/chromium") else lib.CHROME
NAME, SPEED = "palm-hills-story", 1.1
W = os.path.join(HERE, "work"); SRC = os.path.join(W, "src")
os.chdir(W)

# ---------- voice ----------
run(["ffmpeg", "-y", "-loglevel", "error", "-i", "vo_raw.mp3", "-af", f"atempo={SPEED}", "-ar", "44100", "vo.wav"])
VOD = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "vo.wav"], text=True))
TOTAL = round(VOD + 1.8, 2)

# ---------- end card ----------
html = """<!doctype html><html lang=ar dir=rtl><head><meta charset=utf-8><style>
@font-face{font-family:C;src:url(Cairo-Bold.ttf);font-weight:700}
@font-face{font-family:C;src:url(Cairo-Black.ttf);font-weight:900}
*{margin:0;padding:0}body{width:1080px;height:1920px;background:#000;color:#fff;font-family:C;direction:rtl;overflow:hidden}
.n{direction:ltr;unicode-bidi:isolate;display:inline-block}</style></head><body>
<div style="position:absolute;top:300px;left:0;right:0;text-align:center">
<img src=logo-light.png style="width:560px">
<div style="font-size:80px;font-weight:900;margin:80px 80px 0;line-height:1.35">عايز تعرف المتاح<br>في مشاريع بالم هيلز؟</div>
<div style="font-size:80px;font-weight:900;margin-top:70px"><span class=n>arabianestate.com</span></div>
<div style="font-size:70px;font-weight:700;margin-top:70px">أو ابعتلنا</div><div style="font-size:115px;font-weight:900">واتساب</div>
<div style="font-size:130px;font-weight:900;color:#e40001"><span class=n>01000261129</span></div>
</div></body></html>"""
open("endcard.html", "w", encoding="utf-8").write(html)
run([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
     "--window-size=1080,1920", "--virtual-time-budget=3000", "--screenshot=" + os.path.join(W, "endcard.png"),
     "file://" + os.path.join(W, "endcard.html")])

# ---------- frames ----------
def frame(name, out, fx=0.5):
    """Full-bleed cover when the photo is big enough, else blurred fill + sharp photo across the middle."""
    p = os.path.join(SRC, name)
    im = Image.open(p).convert("RGB")
    s = max(1080 / im.width, 1920 / im.height)
    bg = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    l = int((bg.width - 1080) * fx); t = (bg.height - 1920) // 2
    bg = bg.crop((l, t, l + 1080, t + 1920))
    if s <= 1.6 and im.height >= im.width * 0.9:   # portrait-ish and sharp enough: cover
        bg.save(out); return
    bg = Image.eval(bg.filter(ImageFilter.GaussianBlur(30)), lambda v: int(v * 0.6))
    fs = 1080 / im.width
    if im.height * fs > 1150: fs = 1150 / im.height
    fg = im.resize((int(im.width * fs), int(im.height * fs)), Image.LANCZOS)
    bg.paste(fg, ((1080 - fg.width) // 2, 560))
    bg.save(out)

def black(out, dur):
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"color=c=0x0b0b0b:s=1080x1920:r=30:d={dur}", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", out])

# ---------- timeline: (raw end time, image or None for black) ----------
TL = [
 (3.02, "o23.jpg"),      # 0 hook
 (5.00, "o103.jpg"),     # 1 20,000
 (6.92, "o104.jpg"),     # 2 1997
 (8.60, "o119.jfif"),    # 3 50 projects
 (11.72, "o126.jpeg"),   # 4 34 delivered
 (14.76, "o23.jpg"),     # 5 40.5M sqm
 (16.84, None),          # 6 region by region
 (20.76, "o31.webp"),    # 7 West Cairo
 (23.08, "o101.jpg"),    # 8 PH October 2004
 (24.46, None),    # 9 Bamboo
 (25.40, "o79.webp"),    # 10 Golf Views
 (26.44, "parks_2.webp"),# 11 Palm Parks
 (29.56, "o54.png"),     # 12 Badya
 (32.20, None),# 13 3,000 feddan (Ahmed)
 (36.12, None),    # 14 2,700 units
 (40.20, None),# 15 Jirian
 (42.54, None),# 16 361 feddan
 (43.62, None),          # 17 PH One
 (44.86, None),     # 18 The Crown Extension
 (46.98, None),    # 19 Ritz-Carlton
 (48.26, None),          # 20 East Cairo
 (50.68, None),          # 21 PH Katameya 2006
 (52.20, None),     # 22 Village Gate
 (55.80, "o35.jpg"),     # 23 Village Gardens Katameya
 (59.00, "o88.jpg"),     # 24 PH New Cairo
 (62.52, "o124.jfif"),   # 25 8bn financing
 (67.00, None), # 26 Village de la Capitale
 (69.96, None),     # 27 North Coast / Hacienda Bay
 (71.00, None),     # 28 Hacienda White
 (73.40, None),   # 29 Hacienda West
 (75.80, None),# 30 Heneish
 (76.82, None), # 31 Blue
 (79.80, None),    # 32 Ras El Hekma
 (82.44, None),     # 33 5.65M
 (84.76, None),    # 34 4.8 km
 (87.40, None),    # 35 86%
 (89.82, None),     # 36 Alexandria
 (94.36, None),          # 37 Abu Dhabi
 (96.44, None),          # 38 Saadiyat
]
T = [0.0] + [round(e / SPEED, 3) for e, _ in TL]
ENDT = T[-1]
segs = []
for i, (_, img) in enumerate(TL):
    d = round(T[i + 1] - T[i], 3); out = f"seg_{i}.mp4"
    if img is None: black(out, d)
    else:
        png = f"f_{i}.png"; frame(img, png, 0.25 if i == 0 else (0.85 if i == 5 else 0.5)); kb(png, out, d, zin=(i % 2 == 0))
    segs.append(out)
kb(os.path.join(W, "endcard.png"), "seg_end.mp4", round(TOTAL - ENDT, 3), zin=True); segs.append("seg_end.mp4")
open("list.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "list.txt", "-vf", "eq=brightness=-0.12:contrast=1.06,fps=30,format=yuv420p",
     "-c:v", "libx264", "-crf", "17", "-t", str(TOTAL), "cat.mp4"])
ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); px = ov.load()
for y in range(1920):
    a = 0
    if y > 1000: a = min(150, int((y - 1000) / 600 * 150))
    if y < 380: a = max(a, int((380 - y) / 380 * 130))
    if 640 < y < 1300: a = max(a, int(110 * (1 - abs(y - 970) / 330)))
    for x in range(1080): px[x, y] = (0, 0, 0, a)
ov.save("grad.png")
run(["ffmpeg", "-y", "-loglevel", "error", "-i", "cat.mp4", "-i", "grad.png", "-i", "logo-light.png", "-filter_complex",
     f"[0:v][1:v]overlay=0:0:enable='lt(t,{ENDT})'[a];[2:v]scale=210:-1[l];[a][l]overlay=W-w-50:80:enable='lt(t,{ENDT})',format=yuv420p[v]",
     "-map", "[v]", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "30", "-t", str(TOTAL), "base.mp4"])

# ---------- captions ----------
NL = "\\N"; R, Wh = "&H000100E4&", "&H00FFFFFF&"; RLM = "‏"
def L(c, size, text): return f"{{\\c{c}\\fs{size}}}{text}"
def push(d): return f"{{\\fscx90\\fscy90\\t(0,200,\\fscx100\\fscy100)\\t(200,{max(300, int(d * 1000))},\\fscx106\\fscy106)}}"
a = ASS_HEAD.replace("70,70,", "80,80,")
def ev(i, text):
    global a
    t0 = T[i] + 0.05; t1 = T[i + 1]
    a += dlg(t0, t1 - 0.05, "Mid", text, extra=push(t1 - t0))
def big(num, label, note=None, nsize=380, lsize=140):
    s = L(R, nsize, RLM + num) + NL + L(Wh, lsize, label)
    if note: s += NL + L(Wh, 90, note)
    return s
def proj(name, sub=None, size=190):
    s = L(R, size, name)
    if sub: s += NL + L(Wh, 110, sub)
    return s
def region(name, sub=None):
    s = L(Wh, 120, "المنطقة") + NL + L(R, 200, name)
    if sub: s += NL + L(Wh, 105, sub)
    return s

ev(0, L(R, 420, "؟") + NL + L(Wh, 140, "بالم هيلز سلّمت") + NL + L(Wh, 140, "كام وحدة؟"))
ev(1, big("20,000", "وحدة اتسلّمت", "حسب علاقات المستثمرين بالشركة", 300, 140))
ev(2, big("1997", "بدأت الشركة", None, 400, 150))
ev(3, big("50", "مشروع", None, 440, 170))
ev(4, big("34", "مشروع اتسلّم", "والناس ساكنة فيهم", 440, 150))
ev(5, big("40.5", "مليون متر أرض", None, 400, 140))
ev(6, L(Wh, 140, "تعالى نلف") + NL + L(R, 190, "منطقة منطقة"))
ev(7, region("غرب القاهرة", "مشاريع ناسها ساكنة فيها"))
ev(8, proj("بالم هيلز أكتوبر") + NL + L(Wh, 200, RLM + "2004"))
ev(9, proj("بامبو"))
ev(10, proj("جولف فيوز"))
ev(11, proj("بالم باركس"))
ev(12, L(Wh, 120, "أكبر مشروع ليها") + NL + L(R, 260, "بادية"))
ev(13, big("3,000", "فدان", "في قلب أكتوبر الجديدة", 380, 160))
ev(14, big("+2,700", "وحدة", "في أول مرحلة بس", 320, 160))
ev(15, L(Wh, 110, "الجديد في الغرب") + NL + proj("جريان", "على فرع من النيل"))
ev(16, big("361", "فدان", "الشيخ زايد الجديدة", 420, 170))
ev(17, L(Wh, 110, "الجديد في الغرب") + NL + proj("بالم هيلز وان"))
ev(18, proj("ذا كراون إكستنشن", None, 160))
ev(19, proj("ريتز كارلتون", "مع ماريوت"))
ev(20, region("شرق القاهرة"))
ev(21, proj("بالم هيلز القطامية", None, 160) + NL + L(Wh, 200, RLM + "2006"))
ev(22, proj("فيليدج جيت"))
ev(23, proj("فيليدج جاردنز", "القطامية") + NL + L(Wh, 100, "ناسهم ساكنين فيهم"))
ev(24, proj("بالم هيلز", "القاهرة الجديدة"))
ev(25, big("8", "مليار جنيه تمويل", "بنك مصر والبنك الأهلي، 2026", 440, 140))
ev(26, L(Wh, 110, "أجدد مشروع في الشرق") + NL + proj("فيليج دي لا كابيتال", "العاصمة الإدارية", 150))
ev(27, region("الساحل الشمالي") + NL + L(Wh, 110, "هاسيندا باي " + RLM + "2007"))
ev(28, proj("هاسيندا وايت"))
ev(29, proj("هاسيندا ويست") + NL + L(Wh, 100, "وكلهم مسكونين"))
ev(30, L(Wh, 110, "الجديد في الساحل") + NL + proj("هاسيندا سيدي حنيش", None, 160))
ev(31, proj("هاسيندا بلو"))
ev(32, proj("هاسيندا راس الحكمة", "مع ميران هيلز", 160))
ev(33, big("5.65", "مليون متر", "هاسيندا راس الحكمة", 400, 150))
ev(34, big("4.8", "كيلو بحر", None, 420, 160))
ev(35, big("86%", "مساحات خضرا", None, 400, 150))
ev(36, region("إسكندرية", "بالم هيلز إسكندرية"))
ev(37, L(Wh, 120, "وبرّه مصر كمان") + NL + L(R, 230, "أبوظبي") + NL + big("1.87", "مليون متر أرض", None, 260, 120))
ev(38, L(Wh, 130, "جنب جزيرة") + NL + L(R, 220, "السعديات"))
open("cap.ass", "w", encoding="utf-8").write(a)

sil = os.path.join(W, f"{NAME}_silent.mp4")
run(["ffmpeg", "-y", "-loglevel", "error", "-i", "base.mp4", "-vf", "ass=cap.ass:fontsdir=.,format=yuv420p", "-c:v", "libx264", "-crf", "19",
     "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30", "-movflags", "+faststart", "-an", sil])
mux_voice(sil, "base.mp4", os.path.join(W, "vo.wav"), None, False, os.path.join(W, f"{NAME}_vo.mp4"), TOTAL)
run(["ffmpeg", "-y", "-loglevel", "error", "-i", sil, "-ss", "1.0", "-frames:v", "1", os.path.join(W, f"{NAME}_cover.png")])
print("built", NAME, "total", TOTAL, "endcard at", ENDT)
