"""Talaat Moustafa (TMG) reel, DESIGN 3 (same renderer as the Palm Hills reel; d3/ is a copy that does not preload video frames)."""
"""Palm Hills reel, DESIGN 3 (Ahmed 2026-12-09 picked "all four" ideas): search-bar hook, giant counting numbers with the
photo inside the digits, dossier polaroids with a red "اتسلم" stamp, and an Egypt map with pins for the regions.
Frames are drawn by Chromium (d3/render.html, driven by d3/render.js), with light sound effects (typing, whoosh, stamp, pin pop)
made here with numpy. Same voice and timeline as build.py (work/vo_raw.mp3, TL in raw voice seconds, sped x1.1).
Run: python3 build_design3.py   ->  work/d3/palm-hills-story-design3.mp4"""
import os, re, sys, json, subprocess, wave, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "work"); SRC = os.path.join(WORK, "src"); D3 = os.path.join(HERE, "d3")
OUT = os.path.join(WORK, "d3"); os.makedirs(OUT, exist_ok=True)
NAME, SPEED, FPS = "talaat-moustafa-story-design3", 1.1, 30

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(" ".join(cmd)); print(r.stderr[-2500:]); sys.exit(1)

# ---------- timeline (same as build.py) ----------
src = open(os.path.join(HERE, "build.py"), encoding="utf-8").read()
TL = eval(src[src.index("TL = [") + 5: src.index("\n]\n", src.index("TL = [")) + 2])
run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(WORK, "vo_raw.mp3"), "-af", f"atempo={SPEED}", "-ar", "44100", os.path.join(OUT, "vo.wav")])
VOD = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(OUT, "vo.wav")], text=True))
TOTAL = round(VOD + 1.8, 2)
T = [0.0] + [round(e / SPEED, 3) for e, _ in TL]; ENDT = T[-1]

# ---------- content per TL entry ----------
ST = "اتسلم"   # stamp only on projects the script itself calls delivered / inhabited
def big(num, label, note=None, kicker=None, stamp=None, nsize=None, lsize=None):
    m = re.fullmatch(r"([+]?)([\d,]+(?:\.\d+)?)(%?)", num)
    d = dict(type="big", num=num, label=label, note=note, kicker=kicker, stamp=stamp)
    if nsize: d["nsize"] = nsize
    if lsize: d["lsize"] = lsize
    if m and not re.fullmatch(r"(19|20)\d\d", num):
        v = m.group(2); d.update(count=True, val=float(v.replace(",", "")), dec=len(v.split(".")[1]) if "." in v else 0,
                                 comma="," in v, pre=m.group(1), suf=m.group(3))
    return d
def dos(title, sub=None, kicker=None, extra=None, stamp=None, cap=None, tsize=None):
    d = dict(type="dossier", title=title, sub=sub, kicker=kicker, extra=extra, stamp=stamp, cap=cap)
    if tsize: d["tsize"] = tsize
    return d
def mp(pin, title=None, kicker="المنطقة", sub=None, drop=False, extra=None):
    return dict(type="map", pin=pin, title=title, kicker=kicker, sub=sub, drop=drop, extra=extra)
Y = lambda y: f'<span class=n>{y}</span>'
C = [
    dict(type="search", q="طلعت مصطفى سلمت كام وحدة؟", typeDur=1.5),                     # 0
    big("+130,000", "وحدة اتسلمت", kicker="الاجابة"),                                     # 1
    big("+55", "سنة"),                                                                    # 2
    dos("م. طلعت مصطفى", "شركة مقاولات اسسها<br>مع ولاده التلاتة", kicker="البداية", tsize=120, cap="مدينتي"),   # 3
    dos("م. هشام طلعت مصطفى", "الرئيس التنفيذي<br>والعضو المنتدب", kicker="والنهارده بيقودها", tsize=104, cap="مدينتي"),  # 4
    dos(Y("1986 - 1994"), kicker="اول مشاريعها", cap="ماي فير"),                                         # 5
    dos("الربوة", "الشيخ زايد", stamp=ST),                                                # 6
    dos("ماي فير", "الشروق", stamp=ST),                                                   # 7
    dos("فيرجينيا بيتش", "الساحل الشمالي", stamp=ST),                                     # 8
    dos("ساكنين وعايشين", kicker="وكلهم", stamp=ST, cap="الربوة · ماي فير"),                                      # 9
    dos("الرحاب", Y(1997), stamp=ST),                                                     # 10
    big("+10", "مليون متر"),                                                              # 11
    big("300,000", "ساكن"),                                                               # 12
    dos("مدينتي", Y(2006), stamp=ST),                                                     # 13
    big("8,000", "فدان"),                                                                 # 14
    big("400,000", "ساكن"),                                                               # 15
    big("1", "مليون ساكن", "في 2035", kicker="والمستهدف"),                                # 16
    big("200", "فدان", kicker="نادي على"),                                                # 17
    big("18", "حفرة", kicker="ملعب جولف"),                                                # 18
    dos("اوبن اير مول", "مدينتي"),                                                        # 19
    dos("ذا ستريب", "بطول 7 كيلو"),                                                       # 20
    dos("ذا سباين", kicker="الجديد في مدينتي"),                                          # 21
    big("165", "برج", "تقريبا"),                                                          # 22
    big("70%", "مساحات خضرا"),                                                            # 23
    dos("سيليا", "العاصمة الادارية"),                                                     # 24
    big("500", "فدان", Y(2018)),                                                          # 25
    dos("النهر الاخضر", "الكمبوند السكني الوحيد في قلبه"),                               # 26
    dos("سيليا", "وبدات تتسلم", stamp=ST),                                                # 27
    dos("نور", "حدائق العاصمة " + Y(2021)),                                               # 28
    big("5,000", "فدان"),                                                                 # 29
    big("500", "مليار جنيه", "استثمارات"),                                                # 30
    dos("نور", "اول وحداتها اتسلمت السنة دي", stamp=ST),                                  # 31
    dos("ساوث ميد", "الساحل الشمالي"),                                                    # 32
    big("23", "مليون متر"),                                                               # 33
    big("165", "الكيلو", kicker="عند"),                                                   # 34
    big("8", "كيلو", kicker="شاطئ طوله"),                                                 # 35
    dos("بحيرات كريستال", "تقدر تعوم فيها"),                                              # 36
    dos("مارينا", "لليخوت"),                                                              # 37
    big("18", "حفرة", "قدام البحر", kicker="ملاعب جولف"),                                 # 38
    dos("اوبن اير مول", "ساوث ميد"),                                                      # 39
    dos("مجموعة من الفنادق", tsize=120),                                                  # 40
    dos("طول السنة", "مش في الصيف بس", kicker="معمولة تعيش فيها"),                        # 41
    big("+130", "مليار جنيه مبيعات", "ساوث ميد في اول 9 شهور من 2026", lsize=96),        # 42
    dos("فور سيزونز", "نايل بلازا", kicker="الفنادق"),                                     # 43
    dos("فور سيزونز", "شرم الشيخ"),                                                       # 44
    dos("فور سيزونز", "سان ستيفانو - اسكندرية"),                                          # 45
    dos("كمبينسكي", "نايل"),                                                              # 46
    dos("بنان", "الرياض - " + Y(10) + " مليون متر", kicker="وبره مصر"),                   # 47
    dos("جود ويمال", "مسقط - عمان"),                                                      # 48
    dos("بغداد", "مشروع لحوالي " + Y("250,000") + " ساكن"),                               # 49
    big("+290", "مليار جنيه مبيعات", "في اول 9 شهور من 2026", lsize=96),                  # 50
]
assert len(C) == len(TL), (len(C), len(TL))
TASHKEEL = re.compile("[ً-ْ]")
imgs = {"__logo": "file://" + os.path.join(WORK, "logo-light.png"), "__end": "file://" + os.path.join(WORK, "endcard.png")}
# Real video clips (Ahmed 2026-12-09): official Palm Hills Badya drone film from the developer's sales group,
# kept in work/src/vid/badya_official_progress.mov; clean shots (no logos/text) cut to 30fps JPG frames in work/src/vid/<clip>/.
# Real clips (Ahmed 2026-12-09): official TMG videos from the developer's own TikTok (@talaatmoustafagroup; YouTube blocks the server).
# Only shots with no people and no on-screen text; corner logos and captions cropped out. Frames in work/src/vid/<clip>/ (see sources.md).
VIDEO = {0: "vid:mad_hook", 13: "vid:mad_lake", 14: "vid:mad_golf", 15: "vid:mad_apts", 16: "vid:mad_park", 18: "vid:mad_resort",
         21: "vid:sp_a", 22: "vid:sp_c", 24: "vid:cel_gate", 25: "vid:cel_aer", 27: "vid:cel_apts",
         28: "vid:noor_aer", 29: "vid:noor_b", 30: "vid:noor_bld", 31: "vid:noor_d",
         32: "vid:sm_town", 33: "vid:sm_coast", 35: "vid:sm_beach", 36: "vid:sm_lagoon", 37: "vid:sm_marina", 38: "vid:sm_golf", 40: "vid:sm_hotel",
         43: "vid:fs_nile", 44: "vid:fs_sharm", 45: "vid:fs_ss", 47: "vid:banan", 48: "vid:oman"}
STILL = {49: ["baghdad_tmgvid_01.jpg"]}   # Baghdad: clean frame of the official TMG film ("Soon in Iraq" shot, text faded out)
vids = {}
for clip in set(VIDEO.values()):
    d = os.path.join(SRC, "vid", clip[4:]); fr = sorted(os.listdir(d))
    vids[clip] = len(fr)
    for k, f in enumerate(fr): imgs[f"{clip}#{k}"] = "file://" + os.path.join(d, f)
segs = []
for i, ((_, ph), c) in enumerate(zip(TL, C)):
    c = {k: (TASHKEEL.sub("", v) if isinstance(v, str) else v) for k, v in c.items() if v is not None}
    if i in VIDEO: ph = [VIDEO[i]]
    if i in STILL: ph = STILL[i]
    c.update(t0=T[i], t1=T[i + 1], photos=ph or [])
    for p in ph or []:
        if p.startswith("vid:"): continue
        for q in p.split("+"): imgs[q] = "file://" + os.path.join(SRC, q)
    segs.append(c)
segs.append(dict(type="end", t0=ENDT, t1=TOTAL + 1))
spec = dict(segs=segs, imgs=imgs, vids=vids, endt=ENDT, html=os.path.join(OUT, "render.html"))
html = open(os.path.join(D3, "render.html"), encoding="utf-8").read().replace("FONTDIR", "file://" + WORK)
open(spec["html"], "w", encoding="utf-8").write(html)
json.dump(spec, open(os.path.join(OUT, "spec.json"), "w"), ensure_ascii=False)

# ---------- sound effects ----------
SR = 44100; sfx = np.zeros(int((TOTAL + 1) * SR))
rng = np.random.default_rng(7)
def add(t, x, g):
    i = int(t * SR); n = min(len(x), len(sfx) - i)
    if n > 0: sfx[i:i + n] += g * x[:n]
def env(n, a=0.002, k=30.0):
    tt = np.arange(n) / SR; return np.minimum(1, tt / a) * np.exp(-k * tt)
SFXD = os.path.join(HERE, "..", "..", "sfx")   # real sound effects made on ElevenLabs (see marketing-studio/sfx/README.md)
def load(name):
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", os.path.join(SFXD, name), "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"])
    x = np.frombuffer(raw, "<i2").astype(float) / 32768; return x / max(1e-6, np.abs(x).max())
thump, typing, whoosh, pop = load("stamp.mp3"), load("typing.mp3"), load("whoosh.mp3"), load("pop.mp3")
for s in segs:
    t0, t1, ty = s["t0"], s["t1"], s["type"]
    if ty == "search":
        n_ = int((s["typeDur"] + 0.1) * SR); ty_ = typing[:n_].copy(); ty_[-2000:] *= np.linspace(1, 0, 2000); add(t0 + 0.15, ty_, 0.5)
    if ty == "dossier":
        n_ = max(1, len(s["photos"]))
        for k in range(n_): add(t0 + k * (t1 - t0) / n_, whoosh, 0.35)
        if s.get("stamp"): add(t0 + 0.45, thump, 1.0)
    if ty == "big":
        add(t0, whoosh, 0.3)
        if s.get("stamp"): add(t0 + 0.6, thump, 1.0)
    if ty == "map":
        if s.get("drop"):
            for k in range(4): add(t0 + 0.15 + k * 0.38 + 0.3, pop, 0.4)
        elif s.get("pin"): add(t0 + 0.05, pop, 0.4)
sfx = np.clip(sfx / max(1e-6, np.abs(sfx).max()) * 0.9, -1, 1)
with wave.open(os.path.join(OUT, "sfx.wav"), "wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((sfx * 32767).astype("<i2").tobytes())

if "--spec-only" in sys.argv: sys.exit(0)
# ---------- render (4 parallel Chromium workers) ----------
NF = int(round(TOTAL * FPS)); K = 4; cuts = [NF * k // K for k in range(K + 1)]
procs = [subprocess.Popen(["node", os.path.join(D3, "render.js"), os.path.join(OUT, "spec.json"), os.path.join(OUT, f"part{k}.mp4"), str(cuts[k]), str(cuts[k + 1])]) for k in range(K)]
for p in procs:
    if p.wait(): sys.exit("render failed")
open(os.path.join(OUT, "parts.txt"), "w").write("".join(f"file 'part{k}.mp4'\n" for k in range(K)))
run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(OUT, "parts.txt"), "-c", "copy", os.path.join(OUT, "silent.mp4")])
fc = (f"[1:a]apad=whole_dur={TOTAL},atrim=0:{TOTAL},aformat=sample_rates=44100:channel_layouts=stereo[vo];"
      f"[2:a]atrim=0:{TOTAL},volume=0.22,aformat=sample_rates=44100:channel_layouts=stereo[fx];"
      "[vo][fx]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(OUT, "silent.mp4"), "-i", os.path.join(OUT, "vo.wav"), "-i", os.path.join(OUT, "sfx.wav"),
     "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), "-movflags", "+faststart",
     os.path.join(OUT, NAME + ".mp4")])
print("built", NAME, "total", TOTAL, "endcard at", ENDT)
