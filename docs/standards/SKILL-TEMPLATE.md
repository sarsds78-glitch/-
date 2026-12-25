# قالب المهارة الإلزامي — Skill Template

انسخ البنية التالية حرفياً لكل مهارة جديدة (غيّر القيم فقط). انظر مهارة
MG-FND-001 كمثال حيّ من الـPilot.

```markdown
---
id: MG-XXX-NNN
title_ar: "عنوان المهارة بالعربية"
title_en: "Skill title in English"
track: 00-track-slug
level: foundation            # foundation | intermediate | advanced | expert
status: draft                # planned | draft | in-review | verified | deprecated
platform: platform-independent
# platform-independent | android | desktop-windows-macos-required
tested_on: []                # e.g. ["Android 14 · Pixel · owner"] — ONLY after a real test
estimated_minutes: 30
prerequisites: []            # [MG-...]
has_script: false
has_expression_file: false
assets: []                   # ids from assets/register.csv
---

# <title_ar> — <title_en>

> ⚠️ راية المنصة: <platform> · الحالة: <status> · <تحذير إن كان الاختبار غير مسجل>

## النتيجة (Outcome)
ماذا سيستطيع المتعلم فعله بعد هذه المهارة، بفعلٍ قابل للتحقق؟

## الأدوات المطلوبة (Required tools) — إلزامي (Phase 3؛ وظائف لا أسماء غير مُختبرة)

## قائمة الجودة (Quality checklist) — إلزامي (Phase 3؛ بوابة pass/fail قبل النشر)

## النتيجة المتوقعة (Expected result) — إلزامي
وصف ملموس قابل للقياس للناتج (مدة/إطارات/مواصفات) + معيار نجاح واحد واضح.

## التنفيذ حسب المنصة (Platform implementation) — إلزامي
- طبقة A (مستقل): …
- طبقة B (Android): … أو «لا ينطبق»
- طبقة C (سطح مكتب ⚠️): … أو «لا ينطبق» — انظر PLATFORM-SEPARATION.md

## متى تستخدمه ومتى لا (When / when not)

## الإعدادات (Setup)
- المنصة/الأداة، الأبعاد، FPS، المدة، الأصول المطلوبة بتراخيصها.

## الخطوات (Steps)
1. …
2. …

## أخطاء شائعة (Common failures) — 3 على الأقل بعلاج كلٍّ منها.

## تمرين القبول (Exercise + acceptance checklist)
- [ ] معيار قابل للملاحظة …

## الاستخدام الإنتاجي (Production use)

## القيود والترخيص (Limitations & licensing)

## سجل الاختبار (Test record)
| المنصة/الإصدار | المُختبِر | التاريخ | النتيجة |
|---|---|---|---|
| — لم يُختبر بعد — | | | |

## English summary
5 lines: outcome, platform flag, status, and limits.
```
