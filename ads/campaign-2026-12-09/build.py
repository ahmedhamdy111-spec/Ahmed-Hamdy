# Builds the Google Ads Editor CSV + review sheet for the 7-project search campaign.
# Numbers come from the site (web_public_listings) on 2026-12-09 after Ahmed's Master V update. Edit DATA, then rerun.
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
SITE = "https://arabianestate.com"
SUFFIX = "utm_source=google&utm_medium=cpc&utm_campaign={_camp}"
NEG_ALL = ["ايجار", "إيجار", "للايجار", "للإيجار", "rent", "olx", "اوليكس", "وظائف", "وظيفة", "شغل", "jobs", "مجانا", "بنك الاسكان", "الاسكان الاجتماعي", "سكن اجتماعي", "شقق الاسكان"]
COMMON_H = ["أرابيان استيت للعقارات", "سيب رقمك ونكلمك النهارده", "اسأل عن الوحدات المتاحة"]
DATA = [
 dict(key="jayd", name="جايد", area="التجمع الخامس", budget=150, cpc=25, url="/new-cairo/jayd-sed-new-cairo",
  kw=["كمبوند جايد", "جايد التجمع", "جايد التجمع الخامس", "كمبوند جايد التجمع الخامس", "اسعار كمبوند جايد", "jayd new cairo", "jayd compound"],
  neg=[],
  h=["كمبوند جايد التجمع الخامس", "جايد من السعودية المصرية", "شقق 3 غرف من 150 م²", "تبدأ من 11.96 مليون جنيه", "مقدم 5% وتقسيط 10 سنين", "استلام خلال سنة", "شقق نص تشطيب في جايد"],
  d=["شقق 3 غرف في كمبوند جايد التجمع الخامس تبدأ من 11.96 مليون، بمقدم 5% وتقسيط 10 سنين.",
     "استلام خلال سنة ونص تشطيب. سيب رقمك ونبعتلك الأسعار والمساحات المتاحة دلوقتي.",
     "شوف الوحدات المتاحة في جايد بالسعر والمساحة ونظام السداد، وكلمنا على واتساب.",
     "فريق أرابيان استيت يرد عليك من السبت للخميس من 10 الصبح لـ 10 بالليل."]),
 dict(key="saada", name="سعادة", area="التجمع الخامس", budget=150, cpc=25, url="/new-cairo/saada-new-cairo-horizon",
  kw=["كمبوند سعادة", "كمبوند سعادة التجمع", "سعادة التجمع الخامس", "كمبوند سعادة التجمع الخامس", "سعادة هورايزن", "saada new cairo"],
  neg=["الساحل", "الساحل الشمالي", "sahel", "north coast", "سيدي عبد الرحمن", "راس الحكمة"],
  h=["كمبوند سعادة التجمع الخامس", "سعادة من هورايزن", "شقق تبدأ من 7.83 مليون", "شقق من غرفة لـ 3 غرف", "تاون هاوس 195 م²", "تقسيط لحد 9 سنين", "تشطيب كامل"],
  d=["شقق من 83 م² في كمبوند سعادة التجمع الخامس تبدأ من 7.83 مليون، وتقسيط لحد 9 سنين.",
     "شقق من غرفة لـ 3 غرف وتاون هاوس، متشطبين بالكامل. سيب رقمك ونبعتلك التفاصيل.",
     "شوف الوحدات المتاحة في سعادة بالسعر والمساحة ونظام السداد، وكلمنا على واتساب.",
     "فريق أرابيان استيت يرد عليك من السبت للخميس من 10 الصبح لـ 10 بالليل."]),
 dict(key="bloomfields", name="بلوم فيلدز", area="مدينة المستقبل", budget=100, cpc=20, url="/mostakbal-city/bloomfieldsmostakbal-tatweer-misr",
  kw=["كمبوند بلوم فيلدز", "بلوم فيلدز", "بلوم فيلد", "بلوم فيلدز مدينة المستقبل", "بلوم فيلدز تطوير مصر", "bloomfields", "bloom fields"],
  neg=[],
  h=["كمبوند بلوم فيلدز", "بلوم فيلدز من تطوير مصر", "بلوم فيلدز مدينة المستقبل", "شقق تبدأ من 7.99 مليون", "مقدم 10% وتقسيط 9 سنين", "شقق غرفتين من 120 م²", "دوبلكس استلام فوري"],
  d=["شقق غرفتين من 120 م² في بلوم فيلدز تبدأ من 7.99 مليون، بمقدم 10% وتقسيط 9 سنين.",
     "دوبلكس 3 غرف استلام فوري. سيب رقمك ونبعتلك الأسعار والمساحات المتاحة دلوقتي.",
     "شوف الوحدات المتاحة في بلوم فيلدز بالسعر والمساحة ونظام السداد، وكلمنا على واتساب.",
     "فريق أرابيان استيت يرد عليك من السبت للخميس من 10 الصبح لـ 10 بالليل."]),
 dict(key="catalan", name="كتالان", area="العاصمة الإدارية", budget=100, cpc=20, url="/new-capital/catalan-gates-new-capital",
  kw=["كمبوند كتالان", "كتالان العاصمة", "كتالان العاصمة الادارية", "كاتالان العاصمة الادارية", "كتالان جيتس", "catalan new capital"],
  neg=["برشلونة", "كتالونيا", "catalonia", "barcelona"],
  h=["كمبوند كتالان العاصمة", "كتالان من جيتس", "شقق 3 غرف من 175 م²", "شقق تبدأ من 7.73 مليون", "مقدم 5% وتقسيط 8 سنين", "استلام خلال سنة", "مكاتب تبدأ من 2.6 مليون"],
  d=["شقق 3 غرف في كتالان العاصمة الإدارية تبدأ من 7.73 مليون، بمقدم 5% وتقسيط 8 سنين.",
     "شقق ودوبلكس استلام خلال سنة ونص تشطيب. سيب رقمك ونبعتلك الأسعار المتاحة.",
     "شوف الوحدات المتاحة في كتالان بالسعر والمساحة ونظام السداد، وكلمنا على واتساب.",
     "فريق أرابيان استيت يرد عليك من السبت للخميس من 10 الصبح لـ 10 بالليل."]),
 dict(key="serrano", name="سيرانو", area="العاصمة الإدارية", budget=100, cpc=20, url="/new-capital/serrano-new-capital",
  kw=["كمبوند سيرانو", "سيرانو العاصمة", "سيرانو العاصمة الادارية", "سيرانو نيو بلان", "serrano new capital"],
  neg=["جامون", "لحم", "ham", "مطعم"],
  h=["كمبوند سيرانو العاصمة", "سيرانو من نيو بلان", "شقق تبدأ من 4.42 مليون", "مقدم 5% وتقسيط 7 سنين", "شقق 85 م²", "استلام خلال سنة", "محلات في سيرانو"],
  d=["شقق 85 م² في سيرانو العاصمة الإدارية تبدأ من 4.42 مليون، بمقدم 5% وتقسيط 7 سنين.",
     "استلام خلال سنة. سيب رقمك ونبعتلك الأسعار والمساحات المتاحة في سيرانو دلوقتي.",
     "شوف الوحدات المتاحة في سيرانو بالسعر والمساحة ونظام السداد، وكلمنا على واتساب.",
     "فريق أرابيان استيت يرد عليك من السبت للخميس من 10 الصبح لـ 10 بالليل."]),
 dict(key="scenario", name="سيناريو", area="العاصمة الإدارية", budget=100, cpc=20, url="/new-capital/scenario-akam-new-capital",
  kw=["كمبوند سيناريو", "سيناريو العاصمة", "سيناريو العاصمة الادارية", "سيناريو اكام", "scenario new capital"],
  neg=["فيلم", "مسلسل", "كتابة", "ورشة", "مؤلف", "ممثل"],
  h=["كمبوند سيناريو العاصمة", "سيناريو من أكام", "شقق تبدأ من 7.64 مليون", "شقق غرفتين من 160 م²", "مقدم 10% وتقسيط 10 سنين", "دوبلكس استلام فوري", "شقق نص تشطيب"],
  d=["شقق غرفتين من 160 م² في سيناريو العاصمة الإدارية تبدأ من 7.64 مليون، وتقسيط 10 سنين.",
     "دوبلكس 4 غرف استلام فوري ونص تشطيب. سيب رقمك ونبعتلك الأسعار المتاحة دلوقتي.",
     "شوف الوحدات المتاحة في سيناريو بالسعر والمساحة ونظام السداد، وكلمنا على واتساب.",
     "فريق أرابيان استيت يرد عليك من السبت للخميس من 10 الصبح لـ 10 بالليل."]),
 dict(key="lamirada", name="لاميرادا", area="مدينة المستقبل", budget=100, cpc=20, url="/mostakbal-city/la-mirada-mostakbal-grand-plaza",
  kw=["كمبوند لاميرادا", "لاميرادا", "لا ميرادا", "لاميرادا مدينة المستقبل", "la mirada compound", "la mirada mostakbal city"],
  neg=["كاليفورنيا", "california"],
  h=["كمبوند لاميرادا", "لاميرادا مدينة المستقبل", "لاميرادا من جراند بلازا", "شقق تبدأ من 6.03 مليون", "شقق غرفتين من 118 م²", "تقسيط لحد 11 سنة", "دوبلكس وتاون هاوس"],
  d=["شقق غرفتين من 118 م² في لاميرادا مدينة المستقبل تبدأ من 6.03 مليون، وتقسيط 9 سنين.",
     "دوبلكس وتاون هاوس بتقسيط لحد 11 سنة. سيب رقمك ونبعتلك الأسعار المتاحة دلوقتي.",
     "شوف الوحدات المتاحة في لاميرادا بالسعر والمساحة ونظام السداد، وكلمنا على واتساب.",
     "فريق أرابيان استيت يرد عليك من السبت للخميس من 10 الصبح لـ 10 بالليل."]),
]
errs = []
H = [f"Headline {i}" for i in range(1, 16)]; DS = [f"Description {i}" for i in range(1, 5)]
cols = ["Campaign", "Campaign Status", "Campaign Type", "Networks", "Budget", "Budget type", "Bid Strategy Type", "Max CPC Bid Limit", "Languages", "Location", "Ad Group", "Ad Group Status", "Max CPC", "Keyword", "Criterion Type", "Final URL", "Final URL suffix", "Path 1", "Path 2"] + H + DS
rows = []
def row(**k): r = {c: "" for c in cols}; r.update(k); rows.append(r)
for p in DATA:
    camp = f"Search - {p['key']} - {p['area']}"
    hs = p["h"] + COMMON_H
    for t in hs:
        if len(t) > 30: errs.append(f"{p['key']} headline {len(t)}: {t}")
    for t in p["d"]:
        if len(t) > 90: errs.append(f"{p['key']} desc {len(t)}: {t}")
    row(Campaign=camp, **{"Campaign Status": "Paused", "Campaign Type": "Search", "Networks": "Google search", "Budget": p["budget"], "Budget type": "Daily",
        "Bid Strategy Type": "Maximize clicks", "Max CPC Bid Limit": p["cpc"], "Languages": "ar;en", "Location": "Egypt"})
    ag = p["key"]
    row(Campaign=camp, **{"Ad Group": ag, "Ad Group Status": "Enabled", "Max CPC": p["cpc"]})
    for k in p["kw"]:
        row(Campaign=camp, **{"Ad Group": ag, "Keyword": k, "Criterion Type": "Exact"})
        row(Campaign=camp, **{"Ad Group": ag, "Keyword": k, "Criterion Type": "Phrase"})
    for n in NEG_ALL + p["neg"]:
        row(Campaign=camp, **{"Keyword": n, "Criterion Type": "Campaign Negative Phrase"})
    ad = {"Final URL": SITE + p["url"], "Final URL suffix": SUFFIX.replace("{_camp}", p["key"]), "Path 1": p["key"][:15], "Path 2": "اسعار"}
    for i, t in enumerate(hs[:15]): ad[H[i]] = t
    for i, t in enumerate(p["d"]): ad[DS[i]] = t
    row(Campaign=camp, **{"Ad Group": ag}, **ad)
with open(os.path.join(D, "google-ads-editor.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
print("rows", len(rows), "budget/day", sum(p["budget"] for p in DATA))
print("\n".join(errs) or "all lengths OK")
