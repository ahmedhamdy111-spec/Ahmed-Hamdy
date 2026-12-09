"""Talaat Moustafa (TMG) company-story reel, built on the server. Run: python3 build.py
Image rule (Ahmed 2026-12-08): real photos of the project itself only; no renders, no people; else a black card.
Needs work/ to hold: vo_raw.mp3 (Sattar, ElevenLabs), Cairo-*.ttf, logo-light.png, and src/ images
(images: <project>_tmg_* from talaatmoustafa.com, <project>_nawy_* from nawy.com compound pages; see sources.md).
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
NAME, SPEED = "talaat-moustafa-story", 1.1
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
<div style="font-size:76px;font-weight:900;margin:80px 70px 0;line-height:1.35">تفاصيل مشاريع طلعت مصطفى<br>والوحدات المتاحة</div>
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

# ---------- timeline: (raw end time in v4 voice seconds, images or None for black) ----------
# v4 voice = lines 1-2 + Hisham (test take #4) + v1 take (+5.07s) + new SouthMed clip (at 74.23s) + v1 take (+27.61s) + CTA
TL = [
 (3.22, ['madinaty_nawy_1760.webp', 'madinaty_tmg_02_aerial.webp']),  # 0 hook
 (6.36, ['madinaty_tmg_18_tmg92.jpg', 'rehab_tmg_08_sporting.jpg']),  # 1 130k delivered
 (9.6, ['madinaty_nawy_1761.webp', 'rehab_tmg_01_city.jpg']),  # 2 55 years
 (13.92, ['madinaty_nawy_1765.webp', 'madinaty_nawy_3673.webp']),  # 3 founder + 3 sons
 (17.67, ['madinaty_tmg_17_centralpark.jpg', 'madinaty_nawy_1762.webp']),  # 4 Hisham Talaat Moustafa
 (20.79, ['mayfair_tmg_01.jpg']),  # 5 1986-1994
 (22.03, ['rabwa_tmg_01.jpg']),  # 6 Al Rabwa
 (23.23, ['mayfair_tmg_02_club.jpg']),  # 7 May Fair
 (24.87, ['virginia_tmg_01.jpg']),  # 8 Virginia Beach
 (26.79, ['rabwa_tmg_01.jpg+mayfair_tmg_01.jpg']),  # 9 all inhabited
 (29.23, ['rehab_tmg_10_club2026.webp', 'rehab_tmg_07_gateway.jpg']),  # 10 Al Rehab 1997
 (31.19, ['rehab_commons_01.jpg+rehab_tmg_05_souk.jpg']),  # 11 10M sqm
 (33.75, ['rehab_tmg_12_foodcourt.jpg', 'rehab_commons_02.jpg+rehab_tmg_04_mall2.jpg']),  # 12 300k residents
 (35.99, ['madinaty_tmg_01_gate.jpg', 'madinaty_nawy_3675.webp']),  # 13 Madinaty 2006
 (37.31, ['madinaty_tmg_02_aerial.webp']),  # 14 8000 feddan
 (39.31, ['madinaty_nawy_1764.webp', 'madinaty_nawy_1763.webp+madinaty_nawy_3683.webp']),  # 15 400k residents
 (42.63, ['madinaty_tmg_34_southpark.jpg', 'madinaty_tmg_24_education.jpg', 'madinaty_tmg_13_transport.jpg']),  # 16 1M by 2035
 (44.95, ['madinaty_tmg_04_sporting.webp', 'madinaty_tmg_20_sporting_club.jpg']),  # 17 club 200 feddan
 (46.83, ['madinaty_tmg_03_golf.webp']),  # 18 golf
 (47.87, ['madinaty_tmg_38_oam_header.webp']),  # 19 Open Air Mall
 (49.91, ['madinaty_tmg_16_strip.jpg']),  # 20 The Strip
 (52.07, ['spine_tmg_01.jpg']),  # 21 The Spine (render)
 (54.07, ['spine_nawy_g03.webp']),  # 22 165 towers (render)
 (56.39, ['spine_tmg_02.jpg']),  # 23 70% green (render)
 (58.15, ['celia_ahmed_01.jpg']),  # 24 Celia (Ahmed's photo)
 (60.95, ['celia_tmg_01_villas.jpg']),  # 25 500 feddan
 (63.87, ['celia_tmg_09_mosque.jpeg']),  # 26 Green River
 (65.19, ['celia_tmg_08_clubhouse.jpg']),  # 27 delivering
 (68.39, ['noor_ahmed_01.jpg']),  # 28 Noor (Ahmed's photo)
 (69.55, ['noor_nawylisting_05.jpg']),  # 29 5000 feddan
 (71.91, ['noor_nawylisting_01.jpg+noor_nawylisting_07.jpg', 'noor_nawylisting_04.jpg']),  # 30 500bn
 (74.23, ['noor_nawylisting_06.jpg+noor_nawylisting_08.jpg']),  # 31 first handover
 (76.75, ['southmed_tmg_03_beach.png']),  # 32 SouthMed (render)
 (78.55, ['southmed_nawy_9057.webp']),  # 33 23M sqm (render)
 (80.75, ['southmed_nawy_9058.webp']),  # 34 km 165 (render)
 (82.71, ['southmed_tmg_03_beach.png']),  # 35 8 km beach (render)
 (85.07, ['southmed_tmg_04_lagoon.png']),  # 36 crystal lagoons (render)
 (86.47, ['southmed_tmg_05_marina.png']),  # 37 marina (render)
 (89.19, ['southmed_nawy_9059.webp']),  # 38 golf (render)
 (90.39, ['southmed_nawy_9060.webp']),  # 39 open air mall (render)
 (91.87, ['southmed_tmg_01_marinatower.jpg']),  # 40 hotels (render)
 (95.43, ['southmed_nawy_9061.webp']),  # 41 all year (render)
 (102.61, ['southmed_nawy_9062.webp', 'southmed_nawy_9063.webp']),  # 42 SouthMed 130bn sales (render)
 (104.89, ['hotel_tmg_01_fs_nileplaza.webp', 'fs-nileplaza_commons_01.jpg']),  # 43 FS Nile Plaza
 (106.45, ['hotel_tmg_04_fs_sharm.webp']),  # 44 FS Sharm
 (108.69, ['hotel_tmg_03_sanstefano.webp', 'fs-sanstefano_commons_01.jpg']),  # 45 FS San Stefano
 (110.09, ['hotel_tmg_02_kempinski.webp']),  # 46 Kempinski Nile
 (113.17, ['banan_tmgmedia_01_model.jpg']),  # 47 Banan Riyadh (model photo)
 (114.57, None),  # 48 Jood & Yamal Muscat
 (118.09, None),  # 49 Baghdad
 (123.92, ['madinaty_tmg_39_final.webp', 'madinaty_commons_03.jpg', 'rehab_tmg_08_sporting.jpg']),  # 50 9M26 sales
]
T = [0.0] + [round(e / SPEED, 3) for e, _ in TL]
ENDT = T[-1]
def pair(name, i, j):
    """Two photos side by side (live projects): two centre crops 535x780 with a 10px black gap."""
    out = Image.new("RGB", (1080, 780), "black")
    for k, nm in enumerate(name.split("+")):
        im = Image.open(os.path.join(SRC, nm)).convert("RGB")
        s = max(535 / im.width, 780 / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
        l = (im.width - 535) // 2; t = (im.height - 780) // 2
        out.paste(im.crop((l, t, l + 535, t + 780)), (k * 545, 0))
    p = os.path.join(W, f"pair_{i}_{j}.png"); out.save(p); return p

segs = []; PB = {}   # house style: black background, photo band on top, text under it
for i, (_, img) in enumerate(TL):
    d = round(T[i + 1] - T[i], 3); out = f"seg_{i}.mp4"
    if img is None: house_black(out, d); segs.append(out); continue
    n = len(img); sub = round(d / n, 3); bots = []
    for j, name in enumerate(img):
        png = f"f_{i}_{j}.png"; o = f"seg_{i}_{j}.mp4"
        bots.append(house_frame(pair(name, i, j) if "+" in name else os.path.join(SRC, name), png))
        kb(png, o, round(d - sub * (n - 1), 3) if j == n - 1 else sub, zin=((i + j) % 2 == 0)); segs.append(o)
    PB[i] = max(bots)
kb(os.path.join(W, "endcard.png"), "seg_end.mp4", round(TOTAL - ENDT, 3), zin=True); segs.append("seg_end.mp4")
open("list.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", "list.txt", "-vf", "fps=30,format=yuv420p",
     "-c:v", "libx264", "-crf", "17", "-t", str(TOTAL), "cat.mp4"])

run(["ffmpeg", "-y", "-loglevel", "error", "-i", "cat.mp4", "-i", "logo-light.png", "-filter_complex",
     f"[1:v]scale=260:-1[l];[0:v][l]overlay=(W-w)/2:120:enable='lt(t,{ENDT})',format=yuv420p[v]",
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
    pos = house_pos(PB[i]) if i in PB else ""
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


ev(0, L(R, 420, "؟") + NL + L(Wh, 140, "طلعت مصطفى سلمت") + NL + L(Wh, 140, "كام وحدة؟"))
ev(1, big("+130,000", "وحدة اتسلمت", None, 300, 140))
ev(2, big("+55", "سنة", None, 440, 170))
ev(3, L(Wh, 110, "شركة مقاولات اسسها") + NL + L(R, 150, "م. طلعت مصطفى") + NL + L(Wh, 110, "مع ولاده التلاتة"))
ev(4, L(Wh, 110, "والنهارده بيقودها") + NL + L(R, 120, "م. هشام طلعت مصطفى") + NL + L(Wh, 84, "الرئيس التنفيذي") + NL + L(Wh, 84, "والعضو المنتدب"))
ev(5, L(Wh, 120, "اول مشاريعها") + NL + L(R, 200, RLM + "1986 - 1994"))
ev(6, proj("الربوة", "الشيخ زايد"))
ev(7, proj("ماي فير", "الشروق"))
ev(8, proj("فيرجينيا بيتش", "الساحل الشمالي", 170))
ev(9, L(Wh, 130, "وكلهم") + NL + L(R, 170, "ساكنين وعايشين"))
ev(10, proj("الرحاب") + NL + L(Wh, 200, RLM + "1997"))
ev(11, big("+10", "مليون متر", None, 420, 160))
ev(12, big("300,000", "ساكن", None, 320, 170))
ev(13, proj("مدينتي") + NL + L(Wh, 200, RLM + "2006"))
ev(14, big("8,000", "فدان", None, 400, 170))
ev(15, big("400,000", "ساكن", None, 320, 170))
ev(16, L(Wh, 110, "والمستهدف") + NL + big("1", "مليون ساكن", "في 2035", 300, 130))
ev(17, L(Wh, 120, "نادي على") + NL + big("200", "فدان", None, 420, 160))
ev(18, L(Wh, 120, "ملعب جولف") + NL + big("18", "حفرة", None, 420, 160))
ev(19, proj("اوبن اير مول"))
ev(20, proj("ذا ستريب") + NL + L(Wh, 130, "بطول 7 كيلو"))
ev(21, L(Wh, 110, "الجديد في مدينتي") + NL + proj("ذا سباين"))
ev(22, big("165", "برج", "تقريبا", 420, 170))
ev(23, big("70%", "مساحات خضرا", None, 400, 150))
ev(24, region("العاصمة الادارية") + NL + L(R, 170, "سيليا"))
ev(25, big("500", "فدان", RLM + "2018", 420, 170))
ev(26, L(Wh, 100, "الكمبوند السكني الوحيد") + NL + L(Wh, 100, "في قلب") + NL + L(R, 170, "النهر الاخضر"))
ev(27, L(R, 170, "وبدات تتسلم"))
ev(28, proj("نور", "حدائق العاصمة") + NL + L(Wh, 200, RLM + "2021"))
ev(29, big("5,000", "فدان", None, 380, 170))
ev(30, big("500", "مليار جنيه", "استثمارات", 420, 150))
ev(31, L(Wh, 110, "اول وحداتها") + NL + L(R, 160, "اتسلمت") + NL + L(Wh, 110, "السنة دي"))
ev(32, region("الساحل الشمالي") + NL + L(R, 170, "ساوث ميد"))
ev(33, big("23", "مليون متر", None, 440, 160))
ev(34, L(Wh, 120, "عند") + NL + big("165", "الكيلو", None, 420, 150))
ev(35, L(Wh, 120, "شاطئ طوله") + NL + big("8", "كيلو", None, 440, 160))
ev(36, proj("بحيرات كريستال", "تقدر تعوم فيها", 170))
ev(37, proj("مارينا", "لليخوت"))
ev(38, L(Wh, 120, "ملاعب جولف") + NL + big("18", "حفرة", "قدام البحر", 400, 150))
ev(39, proj("اوبن اير مول"))
ev(40, proj("مجموعة من الفنادق", None, 150))
ev(41, L(Wh, 120, "معمولة تعيش فيها") + NL + L(R, 190, "طول السنة") + NL + L(Wh, 100, "مش في الصيف بس"))
ev(42, L(Wh, 100, "ساوث ميد في اول 9 شهور من 2026") + NL + big("+130", "مليار جنيه", "مبيعات", 400, 150))
ev(43, L(Wh, 110, "الفنادق") + NL + proj("فور سيزونز", "نايل بلازا"))
ev(44, proj("فور سيزونز", "شرم الشيخ"))
ev(45, proj("فور سيزونز", "سان ستيفانو - اسكندرية"))
ev(46, proj("كمبينسكي", "نايل"))
ev(47, L(Wh, 120, "وبره مصر") + NL + L(R, 200, "بنان - الرياض") + NL + big("10", "مليون متر", None, 260, 120))
ev(48, proj("جود ويمال", "مسقط - عمان"))
ev(49, proj("بغداد", "مشروع لحوالي") + NL + big("250,000", "ساكن", None, 240, 120))
ev(50, L(Wh, 110, "في اول 9 شهور من 2026") + NL + big("+290", "مليار جنيه", "مبيعات", 400, 150))
open("cap.ass", "w", encoding="utf-8").write(a)

sil = os.path.join(W, f"{NAME}_silent.mp4")
run(["ffmpeg", "-y", "-loglevel", "error", "-i", "base.mp4", "-vf", "ass=cap.ass:fontsdir=.,format=yuv420p", "-c:v", "libx264", "-crf", "19",
     "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30", "-movflags", "+faststart", "-an", sil])
mux_voice(sil, "base.mp4", os.path.join(W, "vo.wav"), None, False, os.path.join(W, f"{NAME}_vo.mp4"), TOTAL)
run(["ffmpeg", "-y", "-loglevel", "error", "-i", sil, "-ss", "1.0", "-frames:v", "1", os.path.join(W, f"{NAME}_cover.png")])
print("built", NAME, "total", TOTAL, "endcard at", ENDT)
