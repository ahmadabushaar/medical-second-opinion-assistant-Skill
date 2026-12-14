# MyVariant.info — تجميع تعليقات المتغيّرات

خدمة تجميع عامة: `https://myvariant.info/v1`.
[عقد التعليقات](https://docs.myvariant.info/en/latest/doc/variant_annotation_service.html) و
[عقد الاستعلام](https://docs.myvariant.info/en/latest/doc/variant_query_service.html).

```text
GET /query?q=rs28934578&fields=cadd.phred,dbsnp.rsid&size=5
GET /variant/chr17:g.7578406C%3EG?fields=cadd.phred,dbsnp.rsid
```

`/variant/{id}` يستعمل معرّفات HGVS جينومية على **hg19** كما هو موثّق؛ وجود حقل إحداثيات `hg38`
في الاستجابة لا يغيّر عرف المدخل. الـrsID قد يعطي عدة نتائج لأليلات بديلة — قارن الأليلات
والـassembly قبل الاختيار. `fields` يقبل حقولاً مفصولة بفواصل ومسارات نقطية. POST `/variant`
الجماعي يقبل حتى 1,000 `ids`؛ الأكبر قد يُحذف. نتائج الاستعلام في `hits` و`total` وصفحات بـ`size`/`from`.

الدرجات مجمّعة من إصدارات مصادر محدّدة. سجّل إصدارات المصدر والنموذج، الـassembly، الأليلات،
الـTranscript، وتاريخ الجلب. اختلاف درجة CADD مخزّنة عن درجة Ensembl VEP قد يعكس فرق إصدار/
assembly/نموذج؛ **لا عتبة PHRED عامة مبرّرة**. للتصنيف السريري اجلب سجل ClinVar الكامل مع
review status والحالة والتقديمات المتعارضة.
