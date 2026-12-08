"""Reel 3: gulf (3 steps to buy in Egypt from the Gulf). Run: python build.py
Voice later: python build.py --vo vo.mp3 [--music music.mp3] [--nocap]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, ".."))
from lib import *
NAME, TOTAL = "gulf", 28.5
W = prep(HERE)
# calm New Cairo project photos, no people (Midtown / Crescent Walk / Hyde Park Central listings)
P = ["6d141c5a-303c-4dfa-8970-2aa24c6ad20f", "6ca824f6-d0d8-47f1-845e-da5a387c568d", "cb22e6d9-9789-460a-ba66-2f23982c1142",
     "afb2616a-4168-4391-8676-e819966327a3", "8c0defae-2113-4279-8f23-d6e7ea73fef4"]
T = [0, 4.5, 10.5, 17.0, 23.0]
F = frames(W, P)
scenes = list(zip(T, F)) + [(25.5, os.path.join(W, "endcard.png"))]
NL = "\\N"
a = ASS_HEAD
a += dlg(0.2, 3.3, "Big", "مقيم في الخليج" + NL + "وعايز تشتري شقة في مصر؟")
a += dlg(3.3, 4.8, "Big", RED + "‏3 خطوات بس")
CIRCLE = "{\\an7\\pos(450,1090)\\p1\\c&H000100E4&}m 90 0 b 140 0 180 40 180 90 b 180 140 140 180 90 180 b 40 180 0 140 0 90 b 0 40 40 0 90 0{\\p0}"
def step(n, t0, t1, text):
    s = f"Dialogue: 0,{ts(t0)},{ts(t1)},Cap,,0,0,0,,{{\\fad(250,250)}}{CIRCLE}\n"
    s += f"Dialogue: 1,{ts(t0)},{ts(t1)},Cap,,0,0,0,,{{\\fad(250,250)\\an5\\pos(540,1180)\\fs120\\c&H00FFFFFF&}}{n}\n"
    s += dlg(t0, t1, "Cap", text, extra="{\\an2\\pos(540,1600)}")
    return s
a += step(1, 4.7, 10.3, "نختارلك الوحدة" + NL + "ونبعتلك فيديوهات وصور")
a += step(2, 10.7, 16.8, "توكيل لحد تثق فيه" + NL + "أو من القنصلية")
a += step(3, 17.2, 22.8, "تدفع بتحويل بنكي" + NL + "من مكانك")
a += dlg(23.2, 25.3, "Mid", "واحنا معاك" + NL + RED + "خطوة بخطوة")
finish(HERE, W, scenes, TOTAL, a, 25.5, NAME, 2.2)
