# OMIM (Online Mendelian Inheritance in Man)

> **تنبيه الربط:** يحتاج مفتاحاً أكاديمياً. بلا مفتاح: ClinVar + Monarch + HPO + NCBI Gene، وقل ذلك.

## Base URL
```
https://api.omim.org/api
```

## المصادقة
**مفتاح API إلزامي.** اطلبه من https://omim.org/api (مجاني للاستعمال الأكاديمي/غير التجاري).
يُمرَّر `?apiKey=YOUR_API_KEY`؛ الطلبات بلا مفتاح تُرفض.

## حدود المعدّل
غير موثّقة بالتفصيل؛ استعمال معقول حسب الشروط.

## صيغة الاستجابة
JSON مع `&format=json`، وإلا XML (افتراضي). أضف `&format=json` دائماً.

## نقاط النهاية

### 1. مدخل بالـMIM
```
GET https://api.omim.org/api/entry?mimNumber={mim_number}&apiKey={key}&format=json
```
مثال: `...entry?mimNumber=141900&apiKey=YOUR_KEY&format=json` — metadata المدخل؛ النص وخرائط
الجينات والمتغيّرات الأليلية والمراجع عبر خيارات `include`.

### 2. مدخل مع إضافات
```
GET https://api.omim.org/api/entry?mimNumber=141900&include=text&include=allelicVariantList&include=geneMap&apiKey={key}&format=json
```
خيارات `include`: `text`، `clinicalSynopsis`، `geneMap`، `allelicVariantList`، `referenceList`،
`existFlags`، `externalLinks`.

### 3. بحث المداخل
```
GET https://api.omim.org/api/entry/search?search={query}&apiKey={key}&format=json
```
مثال: `...entry/search?search=marfan+syndrome&apiKey=YOUR_KEY&format=json&start=0&limit=10`

### 4. مرشّحات البحث
`/entry/search` يقبل تعبير `filter` و`fields` و`operator=AND|OR` و`sort`. `filter` **ليس** enum
من `gene`/`phenotype`/`clinical_synopsis`. استعمل صيغة البحث الحقلية من
[مساعدة OMIM](https://omim.org/help/search) أو [نموذج الـAPI الرسمي](https://api.omim.org/api/html/index.html).
**لا تخترع** قيم مرشّحات غير مدعومة.

### 5. خريطة الجينات
```
GET https://api.omim.org/api/geneMap?chromosome={chrom}&apiKey={key}&format=json
```
مثال: `...geneMap?chromosome=17&apiKey=YOUR_KEY&format=json&start=0&limit=10`

### 6. بحث خريطة الجينات
```
GET https://api.omim.org/api/geneMap/search?search={query}&apiKey={key}&format=json
```

### 7. بحث Clinical Synopsis
```
GET https://api.omim.org/api/clinicalSynopsis/search?search={query}&apiKey={key}&format=json
```

## بنية الاستجابة (توضيحية؛ الحقول حسب الإضافات)
```json
{
  "omim": {
    "version": "1.0",
    "entryList": [
      {
        "entry": {
          "mimNumber": 141900,
          "status": "live",
          "titles": {"preferredTitle": "HEMOGLOBIN--BETA LOCUS; HBB"},
          "textSectionList": [...],
          "geneMap": {"chromosome": "11", "cytoLocation": "11p15.4", "geneSymbols": "HBB"}
        }
      }
    ]
  }
}
```

## الصفحات
`&start=0&limit=20`

## أنواع أرقام MIM
- **نجمة (*)**: جين
- **زائد (+)**: جين بنمط ظاهري معروف
- **علامة رقم (#)**: نمط ظاهري (الأساس الجزيئي معروف)
- **نسبة (%)**: نمط ظاهري (الأساس الجزيئي مجهول)
- **بلا رمز**: أنواع أخرى

## ملاحظات
- بيانات OMIM محمية بحقوق النشر؛ الـAPI مجاني أكاديمياً بتسجيل.
- لا تنزيل جماعي عبر الـAPI؛ صفحة التنزيل باتفاقية منفصلة.
- اربط أرقام MIM مع ClinVar وNCBI Gene وHPO لتحليل متكامل.
