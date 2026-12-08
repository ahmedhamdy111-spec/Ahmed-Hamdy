# سيشن 2026-12-08: تطوير الـ CRM بالدفعات + متابعة الـ No answer بالواتساب

**الموضوع:** تنفيذ خطة تطوير الـ CRM اللي في `crm-roadmap.md` (طلب أحمد: "شغّل كل حاجة معادا القواعد الأوتوماتيك")، دفعة دفعة: صور الأول، وبعدين بناء، وتطبيق الـ migration، ورفع، وتجربة على الموقع. وآخر حاجة في السيشن كانت رسالة واتساب أوتوماتيك للعميل اللي مردّش.

**طريقة الشغل:** Sonnet subagent بينفّذ، وOpus بيراجع الـ diff، ويطبّق الـ migration بالـ Supabase MCP، ويعمل commit لملفاته بس، ويرفع، ويتأكد على https://arabian-crm.arabianestate.workers.dev.

---

## اللي اتعمل (كله على `main` في arabian-crm، ومترفع ولايف)

### الدفعة 1 (`20261207000069`، و`20261207000070`)
- `lead_score(lead)` (0–100) وعمود Score في قايمة الليدز وكارت الموبايل، والـ Sort بالدرجة في تابات السيلز.
- `best_call_time(lead)` (أحسن وقت للاتصال)، وبيظهر في صفحة الليد.
- `match_units(lead)`: لحد 10 وحدات ريسيل مناسبة، في قسم "Matching units".
- `crm_anomalies()`: كارت تنبيهات أحمر فوق `/reports` (قناة وقفت، PF ساكت، Deal Maker ساكت، سيلز متأخر عنده كتير، فشل دفع واتساب). والحدود في `app_settings.anomalies`.
- `4901ac7`: تصليح التاريخ اللي بيظهر جنب كل نوع تنبيه.

### الدفعة 2 (`9e2eb1f`، migration `20261207000071`)
- حقول إجبارية لكل مرحلة، ومهلة (SLA) وتنبيه لو المهلة عدّت، من Settings ← Stages.
- تارجت شهري لكل سيلز.

### الدفعة 3 (`4bc1412`، migration `20261207000072`)
- الديلز (Deals).
- العمولات: نسبة السيلز من عمولة الشركة، والافتراضي لكل سيلز في Settings ويتعدّل في كل ديل. **ومستحقة بعد ما المطوّر يدفع بس.**
- التحصيل (Receivables).

### الدفعة 4 (`dc7da06`، migration `20261207000073`)
- صرف الإعلانات وتكلفة النتيجة، وصفحة `/reports/cost`.
- Google click id (gclid) والـ offline conversions.
- Facebook Lead Ads webhook على `/api/facebook/webhook`، ولسه **مش متوصّل** (شوف المفتوح تحت).
- جدول متابعة الـ No answer (cadence)، وده اتبنى **مقفول**.

### متابعة الـ No answer بالواتساب (`3bf11cc`، migration `20261207000074_cadence_sender.sql`)
- **رسالة واتساب واحدة** للعميل بعد **6 ساعات من أول No answer**، ومفيش رسالة تانية بعدها.
- **تنبيه للسيلز**: تاني يوم الساعة 11 الصبح (بتوقيت القاهرة) بيوصله push "Call again" يكلّم العميل تاني، من غير اسم العميل ولا رقمه.
- قالبين جداد في Meta، والاتنين **اتوافق عليهم**، وفيهم زرار URL "مهتم" بيفتح شات **السيلز الحالي بتاع الليد**:
  - `noanswer_pf_go` (id 32): لليدز بروبرتي فايندر.
  - `noanswer_general_go` (id 33): لأي مصدر تاني.
  - `{{1}}` = اسم العميل، و`{{2}}` = اسم المشروع بالعربي لو واضح في الـ CRM، وإلا اسم المنطقة (`region_ar`، و`cadence_project_label`).
- **الحدود:** من 10 الصبح لـ 9 بالليل بتوقيت القاهرة، والجمعة لأ، وبحد أقصى 45 رسالة في كل دفعة. وبيقف لو العميل رد، أو عمل opt-out، أو مالوش رقم. وقاعدة الـ 5 أيام بين أي رسالتين لنفس الرقم شغالة عليه.
- **الحاجات الجديدة في الداتابيز:**
  - جدول `cadence_sends`.
  - الدوال: `cadence_enqueue` (للـ service role بس، وبترجع على طول لو الجدول مقفول)، و`cadence_plan` (definer + `can_view_lead`)، و`rep_whatsapp`، و`save_cadence`.
  - تعديل في `wa_go`، علشان رسالة الـ cadence تفتح السيلز الحالي.
  - الإعدادات في `app_settings.cadence`.
- **الكود:**
  - `src/app/api/whatsapp/cadence/route.ts` و`src/lib/cadence.ts`.
  - `worker.ts`: الـ cadence اتضاف لجوبز الـ 5 دقايق.
  - `src/lib/push.ts`: نوع push جديد اسمه `cadence`.
  - `CadenceEditor.tsx`: اختيار القالبين.
  - `FollowUpPlan.tsx`: بيعرض الحالة الحقيقية في صفحة الليد.
- **فورم New template** بقى يقبل Variables (الاسم والمشروع) (`wa-templates.ts`، و`NewTemplateForm.tsx`، و`whatsapp/actions.ts`).
- **اتجرّب جوه transaction واترجع:** 145 ليد هيكونوا مؤهلين وقت التشغيل (61 منهم PF)، وحوالي 22 بس هيتبعتلهم فعلًا، والباقي واقفين بقاعدة الـ 5 أيام.
- **الـ Test وصل لموبايل أحمد** (رسالة 12471 general اتوصّلت، و12470 PF اتبعتت).

### رقم واتساب لكل يوزر (`e1c865a`، من غير migration)
- صفحة Users فيها عمود **WhatsApp** (لو فاضي بيظهر — أحمر)، وخانة في ✏️ Edit. الرقم بيتحفظ في `profiles.phone` (والأرقام العربي بتتحوّل).
- الملفات: `src/app/(app)/users/actions.ts`، و`UsersView.tsx`، و`page.tsx`.
- **أحمد ملا أرقام السيلز كلهم**، ما عدا Ahmed Sese، ورقمه بيتاخد من آخر قالب ليه (01277002015).

---

## قرارات وقواعد جديدة
- **جدول الـ No answer يفضل مقفول** (`app_settings.cadence.enabled = false`). أحمد قال **"لسه مش دلوقتي"**، فمحدش يشغّله غير لما أحمد يقول.
- لما يتشغّل، بيشتغل على الليدز اللي بقت No answer في آخر 7 أيام قبل التشغيل، وعلى أي ليد جديد بعدها (`start_from = now() - 7 days`).
- رسالة واحدة بس للعميل، وتنبيه السيلز يفضل زي ما هو.
- زرار "مهتم" بيفتح شات السيلز الحالي بتاع الليد، مش صاحب القالب.
- العمولة مستحقة بعد دفع المطوّر بس.
- القواعد الأوتوماتيك (24 ساعة، والروتيشن) لسه **مقفولة**: `auto_rules_enabled = false`، وjob `arabians-lead-rules` مش active.

## حاجات مفتوحة / مستنية أحمد
1. **تشغيل متابعة الـ No answer:** لما أحمد يقول. من Settings ← Automation ← No-answer follow-up: اختار `noanswer_pf_go` و`noanswer_general_go`، ودوس الزرار.
2. **فشل الدفع في Meta (131042):** الكارت اترفض أكتر من مرة. أحمد دفع، والـ Test نجح بعدها بحوالي 3 دقايق. **الاقتراح:** كارت احتياطي في Meta Billing.
3. **Facebook Lead Ads:** محتاج من أحمد Meta app والـ Secrets دي في Cloudflare: `FB_VERIFY_TOKEN`، و`FB_APP_SECRET`، و`FB_PAGE_TOKEN` (و`FB_APP_ID` لو حب). والـ Webhook URL: `https://arabian-crm.arabianestate.workers.dev/api/facebook/webhook`.
4. **رقم واتساب Ahmed Sese** في Users (اختياري).
5. **الدفعة 5 (متبدأتش):** 2FA للأدمن، وظبط الفرق (محتاجين من أحمد مين تحت مين).
6. **إشعار موبايل لتنبيهات `crm_anomalies`:** متعملش، ومحتاج تعديل في `push_claim`.
7. تحديث `crm-roadmap.md` و`CLAUDE.md` في arabian-crm بالدفعات 2–4 والـ cadence.

## كود في arabian-crm مترفعش
- **مفيش كود من السيشن دي مش مرفوع.** كل الـ commits بتاعتها (`9e2eb1f`، و`4bc1412`، و`dc7da06`، و`3bf11cc`، و`e1c865a`) على `main` ولايف.
- فيه ملفات متعدّلة على `main` من **جلسات تانية** (`CLAUDE.md`، و`.gitignore`، و`.claude/skills/arabian-crm/SKILL.md`، و`.claude/launch.json`، وفولدر `.claude/skills/arabian-marketing/`)، ومتلمستش.
