# GWAS Catalog (EBI) — ارتباطات SNP ↔ صفة

> **تنبيه الربط:** ارتباط GWAS على مستوى السكان **ليس خطراً فردياً محسوباً** ولا تشخيصاً؛ اعرض
> الـOdds Ratio/Beta كما في المصدر دون تحويلها لنسبة خطر شخصية.

## Base URL
```
https://www.ebi.ac.uk/gwas/rest/api
```

## المصادقة
بلا مفتاح.

## ملاحظة
الاستجابات بصيغة HAL+JSON مع مفاتيح `_links` و`_embedded`.

## نقاط النهاية

| Endpoint | الوصف |
|----------|-------|
| `/studies/{accession}` | دراسة واحدة (مثلاً GCST001633) |
| `/studies/search/findByPublicationIdPubmedId?pubmedId={id}` | دراسات حسب PMID |
| `/singleNucleotidePolymorphisms/{rsId}` | تفاصيل SNP |
| `/singleNucleotidePolymorphisms/{rsId}/associations` | ارتباطات SNP |
| `/singleNucleotidePolymorphisms/search/findByRsId?rsId={rsId}` | بحث بالـrsID |
| `/associations` | قائمة الارتباطات |
| `/associations/{id}` | ارتباط واحد |
| `/efoTraits` | قائمة صفات EFO |
| `/efoTraits/search/findByEfoTrait?trait={name}` | بحث الصفات |

## الصفحات
`?page=0&size=20` (صفري، حد ~500). تابع `_links.next.href` حتى يغيب، وافحص `_links.search`
لأسماء الـfinders ومعاملاتها الدقيقة.

## أمثلة
```
# دراسة
https://www.ebi.ac.uk/gwas/rest/api/studies/GCST001633

# ارتباطات SNP
https://www.ebi.ac.uk/gwas/rest/api/singleNucleotidePolymorphisms/rs7329174/associations

# بحث صفات
https://www.ebi.ac.uk/gwas/rest/api/efoTraits/search/findByEfoTrait?trait=diabetes&page=0&size=5
```

## صيغة الاستجابة
HAL+JSON. النتائج في `_embedded.studies[]` أو `_embedded.associations[]`. الحقول: `pvalue`،
`riskFrequency`، `orPerCopyNum`، `betaNum`.

## حدود المعدّل
غير منشورة. الجماعي عبر FTP: ftp.ebi.ac.uk/pub/databases/gwas/
الكتالوج الرسمي: https://www.ebi.ac.uk/gwas/rest/documents/api.html
