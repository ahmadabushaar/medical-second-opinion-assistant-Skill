# ClinicalTrials.gov (API v2)

> **تنبيه الربط:** سجل أمريكي عالمي. للتجارب في ألمانيا ابحث أيضاً **DRKS** و**EU CTR** (بحث ويب).
> وجود تجربة ليس توصية بالمشاركة؛ الأهلية يقرّرها فريق التجربة.

## Base URL
```
https://clinicaltrials.gov/api/v2/
```

## المصادقة
بلا مفتاح. عام بالكامل.

## نقاط النهاية

### الإصدار وحداثة البيانات
```
GET /version
```
افحص `dataTimestamp` قبل الاستعلامات الحساسة للوقت للتأكد من اكتمال التحديث اليومي. البيانات
تُحدَّث عادةً من الاثنين للجمعة حتى 9 صباحاً ET / 14:00 UTC.
حدّثت ClinicalTrials.gov نظام الإدخال في 26 آب 2025؛ عند المقارنة مع تصديرات أقدم قد تختلف بعض
حقول النص المنسّق وبيانات المواقع/الإحداثيات.

### بحث الدراسات
```
GET /studies
```
المعاملات:
- `query.cond` — المرض (مثلاً `breast cancer`)
- `query.intr` — التدخل/العلاج (مثلاً `pembrolizumab`)
- `query.term` — كلمات عامة
- `query.spons` — الراعي
- `query.id` — رقم NCT
- `filter.overallStatus` — مفصول بـ`|`: `RECRUITING|COMPLETED|ACTIVE_NOT_RECRUITING|...`
- `filter.advanced` — تعبير Essie، مثلاً `AREA[Phase]PHASE3`؛ **لا يوجد** `filter.phase`
- `filter.geo` — `distance(lat,lon,dist)` مثلاً `distance(38.89,-77.03,50mi)`
- `fields` — قائمة حقول لتقليل الحجم
- `sort` — مثلاً `LastUpdatePostDate:desc`
- `pageSize` — لكل صفحة (افتراضي 10، حد 1000)
- `pageToken` — مؤشر الصفحة التالية (من `nextPageToken`)
- `countTotal=true` — تضمين المجموع

مثال — تجارب Phase 3 تجنّد لسرطان الثدي:
```
/studies?query.cond=breast+cancer&filter.overallStatus=RECRUITING&filter.advanced=AREA%5BPhase%5DPHASE3&pageSize=5&countTotal=true
```

شكل الاستجابة:
```json
{
  "totalCount": 1234,
  "studies": [
    {
      "protocolSection": {
        "identificationModule": {"nctId": "NCT05123456", "briefTitle": "..."},
        "statusModule": {"overallStatus": "RECRUITING"},
        "designModule": {"phases": ["PHASE3"], "enrollmentInfo": {"count": 500}},
        "conditionsModule": {"conditions": ["Breast Cancer"]},
        "eligibilityModule": {"minimumAge": "18 Years", "sex": "ALL"}
      }
    }
  ],
  "nextPageToken": "CAYQAg"
}
```

### دراسة واحدة بالـNCT
```
GET /studies/{nctId}
```
مثال: `/studies/NCT05123456`

### عدد الدراسات
```
GET /studies?query.cond={condition}&filter.overallStatus=RECRUITING&pageSize=1&countTotal=true
```
اقرأ `totalCount` من أول استجابة. `/stats/size` لا يقبل معاملات بحث ويعطي إحصاءات السجل كله.

### metadata الحقول
```
GET /studies/metadata
```

## الصفحات
بمؤشر `pageToken` (**لا** إزاحات رقمية). أضف `countTotal=true` لأول طلب.

## حدود المعدّل
بلا مفتاح. بضعة طلبات بالثانية.

## التنزيل الجماعي
فضّل `/studies` مع `pageToken`. الرابط القديم `https://clinicaltrials.gov/AllAPIJSON.zip` يعطي
**404** ولا يُستعمل. لتفريغ XML كامل: `https://clinicaltrials.gov/AllPublicXML.zip` (يحوّل إلى
`https://clinicaltrials.gov/api/legacy/public-xml?format=zip` بنوع `application/zip`)؛ تأكّد من
التحويل قبل تنزيلات كبيرة.
