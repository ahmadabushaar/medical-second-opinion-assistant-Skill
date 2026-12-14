# NCBI Gene (E-utilities) — هوية الجين

## Base URL
```
https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
```

## المصادقة
مفتاح اختياري موصى به. بلا مفتاح: 3 طلبات/ثانية؛ مع مفتاح: 10.
مجاني من: https://www.ncbi.nlm.nih.gov/account/settings/ · يُمرَّر `&api_key=YOUR_KEY`

## نقاط النهاية

### eSearch — بحث معرّفات الجينات
```
GET /esearch.fcgi?db=gene&term={query}&retmode=json&retmax={n}
```
- `db=gene` (إلزامي)
- `term` — مثلاً `BRCA1[gene]+AND+human[orgn]`
- `retmode=json`
- `retmax` — حد النتائج (افتراضي 20)
- `retstart` — إزاحة الصفحات

مثال: `/esearch.fcgi?db=gene&term=BRCA1[gene]+AND+human[orgn]&retmode=json&retmax=5`

### eSummary — metadata الجين
```
GET /esummary.fcgi?db=gene&id={gene_ids}&retmode=json
```
الحقول: `name`، `description`، `chromosome`، `maplocation`، `otheraliases`،
`nomenclaturesymbol`، `organism`. مثال: `/esummary.fcgi?db=gene&id=672&retmode=json`

### eFetch — السجل الكامل (XML/نص فقط)
```
GET /efetch.fcgi?db=gene&id={gene_ids}&rettype=gene_table&retmode=text
```

### eLink — روابط بين القواعد (جين → PubMed، OMIM، تسلسلات)
```
GET /elink.fcgi?dbfrom=gene&db={target_db}&id={gene_id}&retmode=json
```
الأهداف تشمل `pubmed`، `omim`، `nuccore`، `protein`؛ اكتشف المدعوم بـEInfo. BioSystems متقاعدة.
مثال جين → PubMed: `/elink.fcgi?dbfrom=gene&db=pubmed&id=672&retmode=json`
(مفيد لاستخراج PMIDs قابلة للتحقق — القسم ٩.٨.)

## حدود المعدّل
3/ثانية بلا مفتاح · 10/ثانية مع مفتاح · للجماعي: `usehistory=y` مع eSearch ثم `query_key` و`WebEnv`.
