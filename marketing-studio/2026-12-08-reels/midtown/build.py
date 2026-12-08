"""Reel 1: midtown ("تفتكر سعر الشقة دي كام؟"). Run: python build.py
Voice later: python build.py --vo vo.mp3 [--music music.mp3] [--nocap]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, ".."))
from lib import *
NAME, TOTAL = "midtown", 27.5
W = prep(HERE)
# photos from listing midtown-new-cairo-2-bedrooms (+ scene start seconds)
P = ["afb2616a-4168-4391-8676-e819966327a3", "6ca824f6-d0d8-47f1-845e-da5a387c568d", "cb22e6d9-9789-460a-ba66-2f23982c1142",
     "6d141c5a-303c-4dfa-8970-2aa24c6ad20f", "e2e506e2-297a-4eb0-b097-d1bd16bde798", "cb22e6d9-9789-460a-ba66-2f23982c1142"]
T = [0, 3.0, 6.5, 10.5, 14.5, 19.0]
F = frames(W, P)
scenes = list(zip(T, F)) + [(24.5, os.path.join(W, "endcard.png"))]
NL = "\\N"
a = ASS_HEAD
a += dlg(0.2, 2.9, "Big", "تفتكر سعر الشقة دي كام؟")
a += dlg(3.1, 6.4, "Cap", "ميدتاون · التجمع الخامس" + NL + "شقة غرفتين · 135 م")
a += dlg(6.7, 10.3, "Cap", "استلام فوري" + NL + "ومتشطبة بالكامل")
a += dlg(10.6, 14.3, "Big", "تتوقع كام؟")
a += dlg(14.7, 19.0, "Cap", "السعر" + NL + RED + "{\\fs220}‏8.5 مليون", extra="{\\t(0,350,\\fscx108\\fscy108)\\t(350,600,\\fscx100\\fscy100)}")
a += dlg(19.2, 24.2, "Cap", "المقدم" + NL + RED + "‏850 ألف" + WHITE + NL + "والباقي على سنتين")
finish(HERE, W, scenes, TOTAL, a, 24.5, NAME, 1.4)
