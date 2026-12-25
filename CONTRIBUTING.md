# المساهمة — Contributing

> قواعد هذه المكتبة تحمي صدقها: لا مهارة «موجودة» إلا بملفها، ولا «مُختبرة» إلا بسجل اختبارها.

## قبل أن تكتب أي شيء

1. **لا تعدّل/تحذف/تسلّم (commit) أي شيء دون إذن صريح من مالك المستودع.**
2. اقرأ: [`docs/audit/REPOSITORY-AUDIT.md`](./docs/audit/REPOSITORY-AUDIT.md) (ما كان موجوداً فعلاً) ·
   [`docs/planning/OWNER-DECISIONS-2026-12-25.md`](./docs/planning/OWNER-DECISIONS-2026-12-25.md) (قرارات المنصة/اللغة) ·
   [`docs/standards/LICENSING.md`](./docs/standards/LICENSING.md).
3. ابحث في [`docs/catalogue/skills-catalogue.csv`](./docs/catalogue/skills-catalogue.csv)
   عن معرّف (`MG-…`) المهارة وحالتها قبل التأليف.

## دورة حياة المهارة (إلزامية)

`planned` → `draft` (نص كامل بالقالب) → `in-review` (اختبرها إنسان على جهاز/إصدار وسجّل) →
`verified` (سجل اختبار مكتمل: منصة + إصدار + مُختبِر + تاريخ + نتيجة) → `deprecated` (مع السبب والبديل)

- قالب المهارة: [`docs/standards/SKILL-TEMPLATE.md`](./docs/standards/SKILL-TEMPLATE.md) — كل أقسامه إلزامية.
- قالب الأداة (لكل سكربت/إضافة): [`docs/standards/TOOL-DOC-TEMPLATE.md`](./docs/standards/TOOL-DOC-TEMPLATE.md)
  — Name & purpose · Installation · Usage · Examples · Compatibility & dependencies · Limitations · Licensing.
- **المنصة:** ضع الراية الصحيحة في رأس المهارة (`platform-independent` / `android` /
  `desktop-windows-macos-required`). أدوات سطح المكتب تُوسم ⚠️ ولا تُدّعى مُختبرة أبداً بلا سجل.
- **الإصدارات:** لا تكتب «متوافق مع AE 202x» إلا لمن جرّب فعلياً على ذلك الإصدار وسجّله.
- **الأصول:** أي خط/صورة/صوت/فيديو يحتاج سطراً في `assets/register.csv` قبل استخدامه في مثال.
  الموسيقى والخطوط التجارية: اربط المصدر واشرح الحصول عليها — لا تضمّن الملف إلا إذا صرّح الترخيص بذلك.

## فحص قبل الطلب (قبل أي سلّم/commit بإذن)

```bash
python3 tools/validators/validate_library.py
```

يجب أن يخرج `VALIDATION PASSED` — يتحقق من: 1,100 صفّ كتالوج، فرادة المعرّفات،
وجود ملفات المهارات غير `planned`، اكتمال حقول الاختبار للمهارات `verified`،
وسلامة سجل التراخيص.

## أسلوب الكتابة

- عربي أولاً، مصطلحات تقنية إنجليزية عند الحاجة، ملخّص إنجليزي قصير في نهاية كل مهارة.
- خطوات مرقّمة بأزمنة/إطارات صريحة وFPS مذكور؛ لا «عيّنك ميزانك» بلا هامش قبول.
- قيود معروفة وأخطاء شائعة إلزامية في كل مهارة — الصدق عن الحدود جزء من الجودة.
