"""Reel 2: under-60k (4 apartments, monthly instalment under 60k). Run: python build.py
Voice later: python build.py --vo vo.mp3 [--music music.mp3] [--nocap]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, ".."))
from lib import *
NAME, TOTAL = "under-60k", 30.0
W = prep(HERE)
# first photo of each listing: the-mornings, ivoire-east, crescent-walk, hyde-park-central
MOR, IVO, CRE, HYD = ("fc5945f6-9022-498d-8abf-b7de00872d68", "6cb4dccf-e91d-4ddd-b98d-234afd125dc1",
                      "5a15f138-d52e-48e4-ac5a-479284ad7ec3", "9b98dc64-22c4-4fcf-b37b-8cf37e026628")
grid = os.path.join(W, "f_grid.png"); grid_frame([MOR, IVO, CRE, HYD], grid)
F = frames(W, [MOR, IVO, CRE, HYD, "ebc495a0-46f7-4b55-aa3b-4bcdb3a3a02b"])
T = [0, 3.5, 8.5, 13.5, 18.5, 23.5]
scenes = [(T[0], grid), (T[1], F[0]), (T[2], F[1]), (T[3], F[2]), (T[4], F[3]), (T[5], F[4]), (27.0, os.path.join(W, "endcard.png"))]
NL = "\\N"
a = ASS_HEAD
a += dlg(0.2, 3.3, "Mid", "‏4 شقق في التجمع" + NL + RED + "قسطها أقل من 60 ألف" + WHITE + NL + "في الشهر", extra="{\\fs120}")
CARDS = [("ذا مورنينجز", "غرفة واحدة · 51 م", "47", "235"), ("ايفوري ايست", "غرفة واحدة · 81 م", "53", "335"),
         ("كريسنت ووك", "غرفة واحدة · 83 م", "59", "375"), ("هايد بارك سنترال", "غرفة واحدة · 63 م", "51", "320")]
for i, (nm, sz, q, d) in enumerate(CARDS):
    t0 = T[i + 1] + 0.2; t1 = T[i + 2] - 0.2
    a += dlg(t0, t1, "Top", RED + "شقة " + str(i + 1))
    a += dlg(t0, t1, "Cap", "{\\fs108}" + nm + NL + "{\\fs80}" + sz + NL + "‏{\\fs130}" + RED + "‏قسط " + q + " ألف" + NL + WHITE + "{\\fs70}في الشهر" + NL + "مقدم " + d + " ألف")
a += dlg(23.7, 26.8, "Mid", "أي واحدة تختار؟" + NL + RED + "اكتب رقمها في الكومنت")
finish(HERE, W, scenes, TOTAL, a, 27.0, NAME, 1.4)
