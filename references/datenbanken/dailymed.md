# DailyMed (NIH/NLM — نشرات الأدوية الأمريكية)

> **تنبيه الربط:** نشرة أمريكية (SPL). للدواء المتداول في ألمانيا الـ**Fachinformation** تسبقها؛
> اذكر الفرق المحتمل في الاسم التجاري والتركيز والاستطبابات.

## Base URL
```
https://dailymed.nlm.nih.gov/dailymed/services/
```

## المصادقة
بلا مفتاح.

## نقاط النهاية

| Endpoint | الوصف |
|----------|-------|
| `v2/spls.json?drug_name={name}` | بحث النشرات بالاسم |
| `v2/spls/{setid}.json` | metadata النشرة بالـSetID |
| `v2/spls/{setid}/ndcs.json` | رموز NDC للنشرة |
| `v2/spls/{setid}/media.json` | صور/وسائط النشرة |
| `v2/drugnames.json?drug_name={prefix}` | إكمال تلقائي لاسم الدواء |
| `v2/drugclasses.json?drug_class_name={name}` | بحث بالفئة الدوائية |
| `v2/rxcuis.json?rxcui={rxcui}` | استعلام RxNorm CUIs |
| `v2/spls.json?ndc={ndc_code}` | النشرات حسب رمز NDC |

## مرشّحات إضافية لـ`/v2/spls.json`
- `drug_class_code` و`drug_class_coding_system` — رمز الفئة ونظام المصطلحات؛ اكتشف الرموز عبر `/drugclasses.json`
- `labeler` — اسم المصنّع
- `page` / `pagesize` — الصفحات (حد أقصى 100)

## أمثلة

```
# نشرات Metformin
https://dailymed.nlm.nih.gov/dailymed/services/v2/spls.json?drug_name=metformin

# إكمال اسم الدواء
https://dailymed.nlm.nih.gov/dailymed/services/v2/drugnames.json?drug_name=ator

# بحث بالفئة الدوائية
https://dailymed.nlm.nih.gov/dailymed/services/v2/spls.json?drug_class_code={code_from_drugclasses}

# النشرة الكاملة XML (محتوى SPL بأقسامه: Indications، Contraindications، Warnings، Drug Interactions، Pregnancy…)
https://dailymed.nlm.nih.gov/dailymed/services/v2/spls/{setid}.xml
```

## شكل الاستجابة
```json
{
  "metadata": {
    "total_elements": 12,
    "elements_per_page": 10,
    "current_page": 1,
    "total_pages": 2
  },
  "data": [
    {
      "published_date": "2024-01-15",
      "title": "METFORMIN HYDROCHLORIDE tablet",
      "setid": "b03f295f-..."
    }
  ]
}
```

## حدود المعدّل
غير منشورة. كن معتدلاً.
