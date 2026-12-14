# WHO Global Health Observatory (GHO) — مؤشرات صحية عالمية

> **تنبيه الربط:** إحصاءات سكانية على مستوى الدول، **لا تُطبَّق على فرد**. لألمانيا تحديداً
> RKI/Destatis (بحث) أحدث غالباً؛ بيانات WHO قد تتأخر سنوات.

## نظرة عامة
OData API لإحصاءات 194 دولة عضو، أكثر من 2000 مؤشر: متوسط العمر، عبء الأمراض، الوفيات،
تغطية التطعيم، القوى العاملة الصحية، تلوث الهواء، المياه والصرف، ومؤشرات أهداف التنمية المستدامة.

## Base URL
```
https://ghoapi.azureedge.net/api
```

## المصادقة
**بلا مفتاح.** مفتوح ومجاني.

## حدود المعدّل
لا حدود رسمية؛ عبر Azure CDN. 1–2 طلب/ثانية.

---

## نقاط النهاية
بروتوكول OData v4: `$filter`، `$select`، `$orderby`، `$top`، `$skip`، `$count`.

### 1. كل المؤشرات
```
GET /Indicator
```
```json
{
  "@odata.context": "...",
  "value": [
    {"IndicatorCode": "WHOSIS_000001", "IndicatorName": "Life expectancy at birth (years)", "Language": "EN"},
    {"IndicatorCode": "WHOSIS_000002", "IndicatorName": "Healthy life expectancy (HALE) at birth (years)", "Language": "EN"},
    {"IndicatorCode": "WHS4_100", "IndicatorName": "Measles (MCV1) immunization coverage among 1-year-olds (%)", "Language": "EN"}
  ]
}
```

### 2. بيانات مؤشر
```
GET /{IndicatorCode}
```
مثال: `https://ghoapi.azureedge.net/api/WHOSIS_000001`
```json
{
  "@odata.context": "...",
  "value": [
    {
      "Id": 12345,
      "IndicatorCode": "WHOSIS_000001",
      "SpatialDim": "USA",
      "SpatialDimType": "COUNTRY",
      "TimeDim": 2019,
      "TimeDimType": "YEAR",
      "Dim1": "SEX_BTSX",
      "Dim1Type": "SEX",
      "Dim2": null, "Dim2Type": null, "Dim3": null, "Dim3Type": null,
      "DataSourceDim": null,
      "Value": "78.5",
      "NumericValue": 78.5,
      "Low": 78.2,
      "High": 78.8,
      "Comments": "",
      "Date": "2024-01-15T00:00:00+00:00",
      "TimeDimensionValue": "2019",
      "TimeDimensionBegin": "2019-01-01T00:00:00+00:00",
      "TimeDimensionEnd": "2019-12-31T00:00:00+00:00"
    }
  ]
}
```

### 3. ترشيح بالدولة
```
https://ghoapi.azureedge.net/api/WHOSIS_000001?$filter=SpatialDim eq 'DEU'
https://ghoapi.azureedge.net/api/WHOSIS_000001?$filter=SpatialDim eq 'DEU' or SpatialDim eq 'SYR' or SpatialDim eq 'USA'
```

### 4. ترشيح بالسنة
```
https://ghoapi.azureedge.net/api/WHOSIS_000001?$filter=TimeDim eq 2019
https://ghoapi.azureedge.net/api/WHOSIS_000001?$filter=SpatialDim eq 'DEU' and TimeDim ge 2015
```

### 5. ترشيح بالجنس/البُعد
```
https://ghoapi.azureedge.net/api/WHOSIS_000001?$filter=SpatialDim eq 'DEU' and TimeDim ge 2015 and Dim1 eq 'SEX_BTSX'
```
قيم Dim1: `SEX_BTSX` (الجنسان)، `SEX_MLE` (ذكور)، `SEX_FMLE` (إناث).

### 6. الصفحات والحد
```
https://ghoapi.azureedge.net/api/WHOSIS_000001?$top=10
https://ghoapi.azureedge.net/api/WHOSIS_000001?$top=50&$skip=100
```

### 7. اختيار حقول
```
https://ghoapi.azureedge.net/api/WHOSIS_000001?$filter=SpatialDim eq 'DEU'&$select=SpatialDim,TimeDim,NumericValue,Dim1
```

### 8. الترتيب
```
https://ghoapi.azureedge.net/api/WHOSIS_000001?$filter=SpatialDim eq 'DEU'&$orderby=TimeDim desc
```

### 9. قيم الأبعاد
```
GET /DIMENSION/{DimensionType}/DimensionValues
```
أمثلة: `/DIMENSION/COUNTRY/DimensionValues` · `/DIMENSION/REGION/DimensionValues` ·
`/DIMENSION/SEX/DimensionValues`

---

## رموز مؤشرات شائعة

### متوسط العمر والوفيات
| الرمز | الوصف |
|------|-------|
| `WHOSIS_000001` | متوسط العمر عند الولادة (سنوات) |
| `WHOSIS_000002` | متوسط العمر الصحي (HALE) |
| `WHOSIS_000004` | وفيات حديثي الولادة (لكل 1000 ولادة حية) |
| `MDG_0000000001` | وفيات الرضّع (لكل 1000) |
| `MDG_0000000007` | وفيات دون الخامسة (لكل 1000) |
| `MORT_MATERNALNUM` | عدد وفيات الأمهات |
| `MDG_0000000026` | نسبة وفيات الأمهات (لكل 100000) |
| `NCDMORT3070` | احتمال الوفاة بأمراض غير سارية بين 30–70 |
| `LIFE_0000000029` | وفيات البالغين (احتمال الوفاة 15–60) |

### الأمراض السارية
| الرمز | الوصف |
|------|-------|
| `WHS3_49` | انتشار HIV (% من 15–49) |
| `MDG_0000000029` | حدوث السل (لكل 100,000) |
| `MALARIA_EST_INCIDENCE` | حدوث الملاريا (لكل 1000 معرّض) |
| `WHS3_62` | إصابات HIV جديدة (لكل 1000 غير مصاب) |

### التطعيم (Impfung)
| الرمز | الوصف |
|------|-------|
| `WHS4_100` | الحصبة MCV1 (% من عمر سنة) |
| `WHS4_117` | DTP3 (% من عمر سنة) |
| `WHS4_129` | التهاب الكبد B (HepB3) (%) |
| `WHS4_543` | شلل الأطفال Pol3 (% من عمر سنة) |

### الأمراض غير السارية وعوامل الخطر
| الرمز | الوصف |
|------|-------|
| `NCD_BMI_30A` | انتشار السمنة (BMI ≥ 30) معيارياً بالعمر |
| `NCD_HYP_PREVALENCE_A` | انتشار ارتفاع الضغط |
| `NCD_GLUC_04` | انتشار السكري (%) |
| `M_Est_smk_curr_std` | انتشار التدخين الحالي |
| `SA_0000001462` | استهلاك الكحول للفرد (لتر) |

### النظم الصحية
| الرمز | الوصف |
|------|-------|
| `HWF_0001` | الأطباء (لكل 10,000) |
| `HWF_0006` | التمريض والقبالة (لكل 10,000) |
| `WHS7_104` | أسرّة المستشفيات (لكل 10,000) |
| `GHED_CHE_pc_US_SHA2011` | الإنفاق الصحي للفرد (USD) |
| `UHC_INDEX_REPORTED` | مؤشر التغطية الصحية الشاملة |

### الصحة البيئية
| الرمز | الوصف |
|------|-------|
| `SDGPM25` | تلوث PM2.5، متوسط سنوي (ug/m3) |
| `WSH_SANITATION_SAFELY_MANAGED` | صرف صحي مُدار بأمان (%) |
| `WSH_WATER_SAFELY_MANAGED` | مياه شرب مُدارة بأمان (%) |

---

## رموز الدول (ISO 3166-1 alpha-3)
`DEU` (ألمانيا)، `SYR` (سوريا)، `USA`، `GBR`، `FRA`، `JPN`، `CHN`، `IND`، `BRA`، `ZAF`، `NGA`،
`AUS`، `CAN`، `KOR`، `MEX`، `RUS`.
أقاليم WHO: `AFR`، `AMR`، `SEAR`، `EUR`، `EMR` (شرق المتوسط)، `WPR`، `GLOBAL`.

## ملاحظات
- عوامل OData: `eq`، `ne`، `gt`، `ge`، `lt`، `le`، `and`، `or`، `not`؛ النصوص بين علامتي اقتباس مفردة.
- ليس كل مؤشر متاحاً لكل دولة/سنة؛ تحقّق قبل البناء عليه.
- `NumericValue` مفضّل للتحليل؛ `Value` نص قد يحمل مؤهّلات.
- كثير من المؤشرات مقسّمة حسب الجنس (`Dim1`) و/أو العمر (`Dim2`).
- تأخّر لسنوات ممكن. `Low`/`High` فترات عدم يقين من تقديرات WHO (ليست لكل المؤشرات).
- للاستكشاف: https://www.who.int/data/gho
