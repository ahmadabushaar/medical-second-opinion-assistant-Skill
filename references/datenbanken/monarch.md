# Monarch Initiative API — مرض / نمط ظاهري / جين

## Base URL
```
https://api.monarchinitiative.org/v3/api
```

## المصادقة
بلا مفتاح.

## نقاط النهاية

| Endpoint | الوصف |
|----------|-------|
| `/search?q={query}` | بحث نصي في كل الكيانات |
| `/autocomplete?q={prefix}` | إكمال الأسماء |
| `/entity/{id}` | تفاصيل الكيان (جين، مرض، نمط ظاهري) |
| `/association?entity={id}` | ارتباطات الكيان |
| `/association?entity={id}&category={cat}` | ارتباطات مرشّحة |

## بادئات المعرّفات
- `MONDO:` — أمراض (`MONDO:0007947`)
- `HP:` — أنماط ظاهرية (`HP:0001250`)
- `HGNC:` — جينات (`HGNC:3603`)
- `NCBIGene:` — جينات (`NCBIGene:7157`)

## فئات الارتباط
`biolink:GeneToPhenotypicFeatureAssociation`، `biolink:DiseaseToPhenotypicFeatureAssociation`،
`biolink:GeneToDiseaseAssociation`

## أمثلة
```
# بحث Marfan-Syndrom
https://api.monarchinitiative.org/v3/api/search?q=Marfan+syndrome&limit=5

# تفاصيل مرض
https://api.monarchinitiative.org/v3/api/entity/MONDO:0007947

# جين→نمط ظاهري لـFBN1
https://api.monarchinitiative.org/v3/api/association?entity=HGNC%3A3603&category=biolink:GeneToPhenotypicFeatureAssociation&limit=10
```

## صيغة الاستجابة
صفحات بـ`limit` و`offset` صفري. JSON. البحث: `items[]` بـ`id`، `name`، `category`.
الارتباطات: `items[]` بـ`subject`، `predicate`، `object`، `publications`.

## حدود المعدّل
غير منشورة. كن معتدلاً.
