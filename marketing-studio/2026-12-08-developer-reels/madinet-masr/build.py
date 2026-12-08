"""Developer reel #4: Madinet Masr (silent, burned Arabic captions). Run: python build.py
Voice later: python build.py --vo vo.mp3 [--music music.mp3] [--nocap]"""
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
REELS = os.path.join(HERE, "..", "..", "2026-12-08-reels")
sys.path.insert(0, REELS)
import lib
from lib import *
lib.SRC = os.path.join(HERE, "src")   # photos (PNG copies of the public site-media webp files)
NAME, TOTAL = "madinet-masr", 28.5

W = os.path.join(HERE, "work"); os.makedirs(W, exist_ok=True)
for f in ["Cairo-Bold.ttf", "Cairo-Black.ttf", "Cairo-Regular.ttf", "logo-light.png"]:
    shutil.copy(os.path.join(REELS, f), W)

# end card: logo, big URL, WhatsApp, CTA line
html = """<!doctype html><html lang=ar dir=rtl><head><meta charset=utf-8><style>
@font-face{font-family:C;src:url(Cairo-Bold.ttf);font-weight:700}
@font-face{font-family:C;src:url(Cairo-Black.ttf);font-weight:900}
*{margin:0;padding:0}body{width:1080px;height:1920px;background:#000;color:#fff;font-family:C;direction:rtl;overflow:hidden}
.n{direction:ltr;unicode-bidi:isolate;display:inline-block}</style></head><body>
<div style="position:absolute;top:430px;left:0;right:0;text-align:center">
<img src=logo-light.png style="width:520px">
<div style="font-size:42px;font-weight:900;margin-top:100px;color:#fff"><span class=n>arabianestate.com/developer/madinet-masr</span></div>
<div style="font-size:84px;font-weight:900;margin-top:90px">واتساب</div>
<div style="font-size:112px;font-weight:900;margin-top:10px;color:#e40001"><span class=n>01000261129</span></div>
<div style="font-size:44px;font-weight:700;margin:90px 40px 0;line-height:1.6">عايز تشوف المتاح في مشاريع مدينة مصر؟<br>ادخل على موقعنا وشوف كل الوحدات المتاحة</div>
</div></body></html>"""
open(os.path.join(W, "endcard.html"), "w", encoding="utf-8").write(html)
END = os.path.join(W, "endcard.png")
run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
     "--window-size=1080,1920", "--virtual-time-budget=3000", f"--screenshot={END}",
     "file:///" + os.path.join(W, "endcard.html").replace("\\", "/")])

# shots: Taj City, Sarai, The Butterfly, Kinda, Talala, Taj City (pool; replaces Zayed Yard, which had an "Activate Windows" watermark)
P = ["80c66758-b282-4b82-b8ab-46a9f1ca31ee", "b429113e-e8aa-4f13-bed6-d5095338cdf4", "15e602a0-e90a-4122-83c4-a99c05363987",
     "7b723b0b-6707-4d10-8bd9-e228fbd8b102", "2f2c48a6-c16d-41a8-aabe-db724da4e8a8", "76c25e22-0f74-4c13-9634-872328150c15"]
T = [0, 4.2, 7.0, 10.5, 14.5, 19.5]
F = frames(W, P)
scenes = list(zip(T, F)) + [(24.0, END)]
NL = "\\N"
a = ASS_HEAD
a += dlg(0.1, 1.45, "Big", "مدينة مصر" + NL + RED + "‏من 1959", extra="{\\fs170}")
a += dlg(1.6, 6.9, "Cap", "تاج سيتي ‏2012" + NL + "سراي ‏2017")
a += dlg(7.1, 12.9, "Cap", RED + "‏26 وحدة" + NL + WHITE + "6 مشاريع")
a += dlg(13.1, 18.9, "Big", RED + "من 4 مليون جنيه", extra="{\\fs120}")
a += dlg(19.1, 23.9, "Cap", RED + "‏قسط من 36 ألف" + NL + WHITE + "في الشهر" + NL + "لحد 16 سنة")
finish(HERE, W, scenes, TOTAL, a, 24.0, NAME, 1.0)
