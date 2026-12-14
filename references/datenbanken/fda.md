# openFDA API

> **تنبيه الربط:** بيانات أمريكية. تقارير FAERS **ليست** تقدير حدوث (Inzidenz) ولا دليل سببية؛
> لا تُعرض كـ"نسبة الأعراض الجانبية". Rückrufe/Zulassungen أمريكية — لألمانيا/أوروبا ابحث BfArM/EMA.

## Base URL
```
https://api.fda.gov
```

## المصادقة
مفتاح مجاني اختياري (240 طلب/دقيقة مع أو بدون). التسجيل: https://open.fda.gov/apis/authentication/
يُمرَّر: `?api_key=YOUR_KEY`

## نقاط النهاية

| Endpoint | الوصف |
|----------|-------|
| `/drug/event.json` | الأعراض الجانبية المبلَّغة (FAERS) |
| `/drug/label.json` | نشرات المنتجات (SPL) |
| `/drug/ndc.json` | دليل NDC |
| `/drug/drugsfda.json` | Drugs@FDA (الموافقات) |
| `/drug/enforcement.json` | سحب الأدوية (Rückrufe) |
| `/device/event.json` | حوادث الأجهزة الطبية |
| `/device/510k.json` | موافقات 510(k) |
| `/food/event.json` | حوادث الأغذية |
| `/food/enforcement.json` | إجراءات الأغذية |

## معاملات الاستعلام
- `search` — استعلام بصيغة openFDA
- `count` — عدّ القيم الفريدة لحقل
- `limit` — نتائج لكل طلب (حد 1000)
- `skip` — إزاحة الصفحات (حد 25000)

### صيغة البحث
- حقل: `field:"value"`
- و: `field1:value1+AND+field2:value2`
- أو: `field1:value1+OR+field2:value2`
- مدى تاريخ: `field:[20230101+TO+20231231]`
- Wildcard: `field:aspir*`
- الحقول الموحّدة تبدأ بـ`openfda.`

## أمثلة

```
# أعراض جانبية لـAspirin
/drug/event.json?search=patient.drug.openfda.brand_name:"aspirin"&limit=5

# أكثر التفاعلات المبلَّغة لدواء
/drug/event.json?search=patient.drug.openfda.generic_name:"metformin"&count=patient.reaction.reactionmeddrapt.exact

# نشرات حسب الاسم العلمي
/drug/label.json?search=openfda.generic_name:"ibuprofen"&limit=3

# سحب أدوية في مدى زمني
/drug/enforcement.json?search=report_date:[20230101+TO+20231231]&limit=10

# الأحداث الخطيرة فقط
/drug/event.json?search=patient.drug.openfda.brand_name:"warfarin"+AND+serious:1&limit=10
```

## حدود المعدّل
| المستوى | طلب/دقيقة | طلب/يوم |
|---------|-----------|---------|
| بلا مفتاح | 240 | 1,000 |
| مع مفتاح مجاني | 240 | 120,000 |

احفظ إصدارات التقارير وتجنّب العدّ المزدوج للمتابعات. التوحيد في openFDA ناقص؛ غياب اسم موحّد
**ليس دليلاً على الغياب**.
