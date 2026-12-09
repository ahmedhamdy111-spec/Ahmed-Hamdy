"""Palm Hills company-story reel, built on the server. Run: python3 build.py
Image rule (Ahmed 2026-12-08): real photos of the project itself only; no renders, no people; else a black card.
Needs work/ to hold: vo_raw.mp3 (Sattar, ElevenLabs), Cairo-*.ttf, logo-light.png, and src/ images
(official palmhillsdevelopments.com images = o<N>.* and w<N>.* (2nd pull, Dec 8), our web_public_listings photos = <project>_<n>.webp).
A TL entry holds a list of photos; the line's time is split evenly between them. "a+b" = two photos side by side.
Photo rule (Ahmed, Dec 8 update): live/inhabited projects = real photos only, as many as fit; projects under construction may use
official 3D renders, kept to a minimum. Nawy compound photos (n_*.webp) come from nawy.com compound pages.
Voice is sped up x1.1 (v3 voice raw 101.3s -> 92.1s); the timeline below is in RAW voice seconds (ElevenLabs Scribe word times)."""
import os, re, sys, subprocess
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "2026-12-08-reels"))
import lib
from lib import run, kb, ASS_HEAD, dlg, mux_voice, house_frame, house_pos, house_black
CHROME = "/opt/pw-browsers/chromium" if os.path.exists("/opt/pw-browsers/chromium") else lib.CHROME
NAME, SPEED = "palm-hills-story-design2", 1.1
WORK = os.path.join(HERE, "work"); SRC = os.path.join(WORK, "src")
W = os.path.join(WORK, "d2"); os.makedirs(W, exist_ok=True)
for f in ["Cairo-Bold.ttf", "Cairo-Black.ttf", "Cairo-Regular.ttf", "logo-light.png", "vo_raw.mp3"]:
    if not os.path.exists(os.path.join(W, f)): os.symlink(os.path.join(WORK, f), os.path.join(W, f))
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
<div style="font-size:76px;font-weight:900;margin:80px 70px 0;line-height:1.35">تفاصيل مشاريع بالم هيلز<br>والوحدات المتاحة</div>
<div style="font-size:70px;font-weight:700;margin-top:60px">ادخل على</div>
<div style="font-size:96px;font-weight:900;color:#e40001"><span class=n>arabianestate.com</span></div>
<div style="font-size:56px;font-weight:700;margin-top:110px;color:#bbb">أو واتساب <span class=n>01000261129</span></div>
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
 (3.13, ['o23.jpg', 'n_palm-hills-gol_376.webp']),  # 0 hook
 (5.04, ['o103.jpg', 'w037.jpg']),  # 1 20,000
 (6.84, ['o104.jpg', 'n_palm-hills-oct_371.webp']),  # 2 1997
 (8.60, ['o119.jfif', 'w043.jpg']),  # 3 50 projects
 (12.48, ['o126.jpeg', 'n_palm-hills-kat_337.webp+n_the-village-ga_352.webp', 'w084.jpg']),  # 4 34 delivered
 (15.48, ['w058.jpg+n_palm-parks_11623.webp', 'w102.jpg']),  # 5 40.5M sqm
 (20.51, ['w064.jpg', 'o49.jpg']),  # 6 Yasseen Mansour (Chairman & Group CEO)
 (22.59, ['w105.jpg', 'n_palm-hills-oct_368.webp']),  # 7 region by region
 (26.87, ['o31.webp', 'n_palm-hills-oct_365.webp+n_palm-hills-oct_367.webp']),  # 8 West Cairo
 (29.23, ['o101.jpg', 'w099.jpg', 'n_palm-hills-oct_370.webp']),  # 9 PH October 2004
 (30.55, None),  # 10 Bamboo
 (31.43, ['n_palm-hills-gol_377.webp']),  # 11 Golf Views
 (32.51, ['n_palm-parks_11622.webp']),  # 12 Palm Parks
 (35.47, ['o54.png', 'n_badya_13630.webp']),  # 13 Badya
 (38.03, ['n_badya_13629.webp']),  # 14 3,000 feddan (Ahmed)
 (41.95, ['n_badya_13631.webp', 'n_badya_13636.webp']),  # 15 2,700 units
 (45.95, ['jirian_1.webp', 'jirian_2.webp']),  # 16 Jirian
 (48.23, ['jirian_3.webp']),  # 17 361 feddan
 (49.31, None),  # 18 PH One
 (50.63, ['w049.jpg']),  # 19 The Crown Extension
 (52.71, None),  # 20 Ritz-Carlton
 (53.99, ['n_palm-hills-kat_336.webp']),  # 21 East Cairo
 (56.47, ['n_palm-hills-kat_339.webp', 'n_palm-hills-kat_341.webp+n_palm-hills-kat_344.webp']),  # 22 PH Katameya 2006
 (58.03, ['n_the-village-ga_350.webp', 'n_the-village-ga_353.webp']),  # 23 Village Gate
 (61.47, ['o35.jpg', 'n_palm-hills-kat_343.webp+n_palm-hills-kat_348.webp']),  # 24 Village Gardens Katameya
 (63.39, ['o88.jpg', 'n_palm-hills-new_9867.webp']),  # 25 PH New Cairo
 (68.35, ['o124.jfif', 'w086.jpg', 'n_palm-hills-new_9868.webp', 'n_palm-hills-new_9866.webp']),  # 26 8bn financing
 (73.07, ['vdlc_1.webp', 'vdlc_3.webp']),  # 27 Village de la Capitale
 (76.03, None),  # 28 North Coast / Hacienda Bay
 (77.11, ['n_hacienda-white_421.webp']),  # 29 Hacienda White
 (80.11, None),  # 30 Hacienda West
 (82.55, ['n_hacienda-henei_8964.webp']),  # 31 Heneish
 (83.55, ['n_hacienda-blue_10568.webp']),  # 32 Blue
 (86.67, ['rh_1.webp', 'rh_3.webp']),  # 33 Ras El Hekma
 (89.43, ['rh_2.webp']),  # 34 5.65M
 (91.71, None),  # 35 4.8 km
 (94.35, None),  # 36 86%
 (96.83, ['n_palm-hills-ale_4284.webp']),  # 37 Alexandria
 (101.35, None),  # 38 Abu Dhabi
 (103.39, None),  # 39 Saadiyat
]
T = [0.0] + [round(e / SPEED, 3) for e, _ in TL]
ENDT = T[-1]
from PIL import ImageDraw
CARD_X, CARD_W, CARD_TOP, CARD_MAXH, RAD = 50, 980, 290, 860, 44
def rounded(im, r=RAD):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255); return m
def fit(im, w, h):
    s = max(w / im.width, h / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    l = (im.width - w) // 2; t = (im.height - h) // 2; return im.crop((l, t, l + w, t + h))
def card_frame(names, out):
    """Design 2: black page, photo as a rounded card with side margins, soft red glow under it, short red accent bar."""
    bg = Image.new("RGB", (1080, 1920), (0, 0, 0))
    ims = [Image.open(os.path.join(SRC, n)).convert("RGB") for n in names]
    if len(ims) == 1:
        im = ims[0]; h = min(CARD_MAXH, int(im.height * CARD_W / im.width)); h = max(h, 560)
        cards = [(fit(im, CARD_W, h), CARD_X)]
    else:
        cw = (CARD_W - 20) // 2; h = 760
        cards = [(fit(ims[0], cw, h), CARD_X + cw + 20), (fit(ims[1], cw, h), CARD_X)]   # RTL: first photo on the right
    glow = Image.new("RGB", (1080, 1920), (0, 0, 0)); gd = ImageDraw.Draw(glow)
    for c, x in cards: gd.rounded_rectangle((x + 30, CARD_TOP + 40, x + c.width - 30, CARD_TOP + c.height + 30), RAD, fill=(150, 0, 0))
    bg = Image.blend(bg, glow.filter(ImageFilter.GaussianBlur(45)), 0.55)
    for c, x in cards: bg.paste(c, (x, CARD_TOP), rounded(c))
    bot = CARD_TOP + h
    ImageDraw.Draw(bg).rounded_rectangle((540 - 90, bot + 38, 540 + 90, bot + 50), 6, fill=(228, 1, 0))
    bg.save(out); return bot + 50

def black_frame(out):
    Image.new("RGB", (1080, 1920), (0, 0, 0)).save(out)

segs = []; PB = {}
for i, (_, img) in enumerate(TL):
    d = round(T[i + 1] - T[i], 3); out = f"seg_{i}.mp4"
    if img is None: house_black(out, d); segs.append(out); continue
    n = len(img); sub = round(d / n, 3); bots = []
    for j, name in enumerate(img):
        png = f"f_{i}_{j}.png"; o = f"seg_{i}_{j}.mp4"
        bots.append(card_frame(name.split("+"), png))
        kb(png, o, round(d - sub * (n - 1), 3) if j == n - 1 else sub, zin=((i + j) % 2 == 0)); segs.append(o)
    PB[i] = max(bots)
kb(os.path.join(W, "endcard.png"), "seg_end.mp4", round(TOTAL - ENDT, 3), zin=True); segs.append("seg_end.mp4")
open("list.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "list.txt", "-vf", "fps=30,format=yuv420p",
     "-c:v", "libx264", "-crf", "17", "-t", str(TOTAL), "cat.mp4"])

run(["ffmpeg", "-y", "-loglevel", "error", "-i", "cat.mp4", "-i", "logo-light.png", "-filter_complex",
     f"[1:v]scale=240:-1[l];[0:v][l]overlay=(W-w)/2:130:enable='lt(t,{ENDT})'[a];color=c=0x3a3a3a:s=1000x8:r=30[g];color=c=0xE40001:s=1000x8:r=30[p];[g][p]overlay=x='-1000+1000*t/{ENDT}':y=0[bar];[a][bar]overlay=40:70:shortest=1:enable='lt(t,{ENDT})',format=yuv420p[v]",
     "-map", "[v]", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "30", "-t", str(TOTAL), "base.mp4"])

# ---------- captions ----------
NL = "\\N"; R, Wh = "&H000100E4&", "&H00FFFFFF&"; RLM = "‏"
def L(c, size, text): return f"{{\\c{c}\\fs{size}}}{text}"
def push(d): return f"{{\\fscx90\\fscy90\\t(0,200,\\fscx100\\fscy100)\\t(200,{max(300, int(d * 1000))},\\fscx106\\fscy106)}}"
a = ASS_HEAD.replace("70,70,", "80,80,")
def ev(i, text):
    global a
    t0 = T[i] + 0.05; t1 = T[i + 1]
    text = re.sub("[\u064B-\u0652]", "", text)   # no tashkeel on screen: Cairo places shadda badly
    y = max(1200, PB[i] + 110) if i in PB else None
    pos = f"{{\\an8\\move(540,{y+70},540,{y},0,320)}}" if y else "{\\an5\\move(540,1030,540,960,0,320)}"
    a += dlg(t0, t1 - 0.05, "Mid", text, extra=pos + push(t1 - t0))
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
ev(4, big("34", "مشروع اتسلّم", "وكلهم ساكنين وعايشين", 440, 150))
ev(5, big("40.5", "مليون متر أرض", None, 400, 140))
ev(6, L(Wh, 120, "بيقودها") + NL + L(R, 190, "ياسين منصور") + NL + L(Wh, 84, "رئيس مجلس الادارة") + NL + L(Wh, 84, "والرئيس التنفيذي للمجموعة"))
ev(7, L(Wh, 140, "تعالى نلف") + NL + L(R, 190, "منطقة منطقة"))
ev(8, region("غرب القاهرة", "كلهم ساكنين وعايشين"))
ev(9, proj("بالم هيلز أكتوبر") + NL + L(Wh, 200, RLM + "2004"))
ev(10, proj("بامبو"))
ev(11, proj("جولف فيوز"))
ev(12, proj("بالم باركس"))
ev(13, L(Wh, 120, "أكبر مشروع ليها") + NL + L(R, 260, "بادية"))
ev(14, big("3,000", "فدان", "في قلب أكتوبر الجديدة", 380, 160))
ev(15, big("+2,700", "وحدة", "في أول مرحلة بس", 320, 160))
ev(16, L(Wh, 110, "الجديد في الغرب") + NL + proj("چيريان", "على فرع من النيل"))
ev(17, big("361", "فدان", "الشيخ زايد الجديدة", 420, 170))
ev(18, L(Wh, 110, "الجديد في الغرب") + NL + proj("بالم هيلز وان"))
ev(19, proj("ذا كراون إكستنشن", None, 160))
ev(20, proj("ريتز كارلتون", "مع ماريوت"))
ev(21, region("شرق القاهرة"))
ev(22, proj("بالم هيلز القطامية", None, 160) + NL + L(Wh, 200, RLM + "2006"))
ev(23, proj("فيليدج جيت"))
ev(24, proj("فيليدج جاردنز", "القطامية") + NL + L(Wh, 100, "وكلهم ساكنين وعايشين"))
ev(25, proj("بالم هيلز", "القاهرة الجديدة"))
ev(26, big("8", "مليار جنيه تمويل", "بنك مصر والبنك الأهلي، 2026", 440, 140))
ev(27, L(Wh, 110, "أجدد مشروع في الشرق") + NL + proj("فيليج دي لا كابيتال", "العاصمة الإدارية", 150))
ev(28, region("الساحل الشمالي") + NL + L(Wh, 110, "هاسيندا باي " + RLM + "2007"))
ev(29, proj("هاسيندا وايت"))
ev(30, proj("هاسيندا ويست") + NL + L(Wh, 100, "وكلهم ساكنين وعايشين"))
ev(31, L(Wh, 110, "الجديد في الساحل") + NL + proj("هاسيندا سيدي حنيش", None, 160))
ev(32, proj("هاسيندا بلو"))
ev(33, proj("هاسيندا راس الحكمة", "مع ميران هيلز", 160))
ev(34, big("5.65", "مليون متر", "هاسيندا راس الحكمة", 400, 150))
ev(35, big("4.8", "كيلو بحر", None, 420, 160))
ev(36, big("86%", "مساحات خضرا", None, 400, 150))
ev(37, region("إسكندرية", "بالم هيلز إسكندرية"))
ev(38, L(Wh, 120, "وبرّه مصر كمان") + NL + L(R, 230, "أبوظبي") + NL + big("1.87", "مليون متر أرض", None, 260, 120))
ev(39, L(Wh, 130, "جنب جزيرة") + NL + L(R, 220, "السعديات"))
open("cap.ass", "w", encoding="utf-8").write(a)

sil = os.path.join(W, f"{NAME}_silent.mp4")
run(["ffmpeg", "-y", "-loglevel", "error", "-i", "base.mp4", "-vf", "ass=cap.ass:fontsdir=.,format=yuv420p", "-c:v", "libx264", "-crf", "19",
     "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30", "-movflags", "+faststart", "-an", sil])
mux_voice(sil, "base.mp4", os.path.join(W, "vo.wav"), None, False, os.path.join(W, f"{NAME}_vo.mp4"), TOTAL)
run(["ffmpeg", "-y", "-loglevel", "error", "-i", sil, "-ss", "1.0", "-frames:v", "1", os.path.join(W, f"{NAME}_cover.png")])
print("built", NAME, "total", TOTAL, "endcard at", ENDT)
