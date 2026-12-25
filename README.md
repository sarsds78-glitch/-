# مكتبة الموشن جرافيك — Motion Graphics Knowledge & Development Library

> **مكتبة معرفية وتطويرية متخصصة في الموشن جرافيك والأنيميشن وإنتاج الفيديو** —
> مبادئ، سير عمل موبايل (Android)، ذكاء اصطناعي، ومهارات سطح مكتب موثّقة بصدق.
>
> A bilingual (Arabic-primary), platform-independent motion-graphics knowledge
> base: animation principles, Android/mobile production, AI-assisted video,
> typography, transitions, colour/VFX, sound sync — plus a clearly-labelled
> desktop (After Effects) branch ready for future testing.

| الحالة | القيمة الصادقة |
|---|---|
| الإصدار | `v0.1` — Phase 1 Scaffold + Phase 2 Pilot |
| المهارات | **48 مسوّدة (draft)** مكتملة الكتابة (12 Pilot أصلية + 24 Phase 3 + 12 Completion) · **1,052 مخططة (planned)** · **0 مُتحقق منها (verified)** بعد |
| إجمالي المستهدف | 1,100 مهارة في 16 مساراً — يُحتسب دائماً بالحالة الفعلية من الكتالوج |
| الاختبار | **لا شيء مُختبر بعد**: اختبار Android بانتظار جهاز المالك، واختبار After Effects بانتظار Windows/macOS |
| الترخيص | MIT (انظر [`LICENSE`](./LICENSE) — © 2026 Aboodstrong) ما لم يُذكر خلافه لكل ملف/أصل |

## كيف تستخدم هذه المكتبة؟

1. ابدأ من [`docs/catalogue/skills-catalogue.csv`](./docs/catalogue/skills-catalogue.csv)
   — كل مهارة بمعرّفها (`MG-…`) وحالتها ومنصتها.
2. المهارات الجاهزة للقراءة الآن موسومة `draft` في الكتالوج، وملفاتها في `skills/…`.
3. اتبع خطوات المهارة، نفّذ تمرين القبول، ثم سجّل اختبارك في قسم *سجل الاختبار*
   داخل ملف المهارة — هكذا فقط تترقّى إلى `in-review` ثم `verified`.
4. أي أصل (خط، موسيقى، صورة، مقطع) بلا سطر في [`assets/register.csv`](./assets/register.csv)
   لا يدخل المكتبة — راجع [`docs/standards/LICENSING.md`](./docs/standards/LICENSING.md).

## رايات المنصة (Platform labels)

| الراية | المعنى |
|---|---|
| `platform-independent` | مفهوم/سير عمل يعمل على موبايل أو سطح مكتب أو ورقياً |
| `android` | سير عمل موبايل — يُكتب وظيفياً، وبانتظار اختبار على جهاز |
| ⚠️ `desktop-windows-macos-required` | يتطلب Windows أو macOS — **غير مُختبر** حتى يُسجَّل اختبار فعلي |

## خريطة المستودع

```
skills/          المهارات الـ1,100 (48 مسوّدة: 12 Pilot + 24 Phase 3 + 12 Completion) في 16 مساراً — فهرس كل مسار: INDEX.md
scripts/         سكربتات مسوّدة (jsx/expressions) — كلٌّ بوثيقة أداة كاملة
examples/        أمثلة عملية تربط المهارات ببعضها
docs/
  audit/         تدقيق المستودع الأصلي (2026-12-25) + جرد آلي inventory.json
  planning/      خطة التنفيذ v2 + قرارات المالك
  standards/     قوالب المهارة والأداة + سياسة التراخيص
  compatibility/ مصفوفة المنصات بحالتها الصادقة
  catalogue/     كتالوج المهارات الكامل (CSV مُولّد) + خارطة طريق التوسع بالموجات
  workflows/     أدلة إنتاج: Android Playbook · سرد بصري · طباعة حركية وصوت · تراخيص AI
  checklists/    قائمة فحص جودة 9:16 و16:9 قبل النشر
  audit/         + مراجعة الجودة المهنية للـPilot (QUALITY-REVIEW-2026-12-25.md)
assets/          سجل تراخيص الأصول register.csv
tools/validators/ فحص آلي للمكتبة (عدد، فرادة، اكتمال)
```

## المسارات الـ16 (ملخص — التفاصيل في الخطة v2)

01 أساسيات ومبادئ · 02 توقيت وEasing · 03 أنيميشن 2D · 04 طباعة حركية ·
05 انتقالات وكاميرا · 06 هوية بصرية · 07 لون وإضاءة · 08 مؤثرات بصرية ·
09 صوت ومزامنة · 10 تحرير Android · 11 موشن Android · 12 إنتاج AI ·
13 تسليم وQC · 14 After Effects (سطح مكتب) · 15 أتمتة سطح مكتب · 16 ممارسة مهنية

## الحالة الحالية بصدق

- المستودع الأصلي كان فارغاً إلا من `LICENSE` (MIT) — انظر
  [`docs/audit/REPOSITORY-AUDIT.md`](./docs/audit/REPOSITORY-AUDIT.md).
- هذه النسخة تضيف هيكلاً و12 مهارة مسوّدة؛ **لم تُختبر أي مهارة على جهاز/إصدار بعد**
  — حالة كل مهارة وراية منصتها مذكورتان في ملفها وفي [`docs/compatibility/COMPATIBILITY.md`](./docs/compatibility/COMPATIBILITY.md).
- لا يُسمح بنشر/حذف/تعديل شيء دون إذن المالك — راجع [`CONTRIBUTING.md`](./CONTRIBUTING.md).
