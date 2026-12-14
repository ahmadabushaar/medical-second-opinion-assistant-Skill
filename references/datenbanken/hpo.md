# Human Phenotype Ontology (HPO) — مصطلحات الأعراض

> **استعمال في السكل:** توحيد وصف الأعراض بمصطلحات HP لربطها بـMonarch/OMIM عند الاشتباه
> بمرض نادر (القسم ٩) — ليس أداة تشخيص.

API المصطلحات العام: `https://ontology.jax.org/api/hp` (بلا مفتاح).

| GET path | الاستعمال |
|---|---|
| `/search?q=seizure&page=0&limit=5` | بحث المصطلحات؛ الاستجابة `terms`، `totalCount` |
| `/terms/HP%3A0001250` | تفاصيل مصطلح |
| `/terms/HP%3A0001250/parents` | الآباء المباشرون |
| `/terms/HP%3A0001250/children` | الأبناء المباشرون |
| `/terms/HP%3A0001250/ancestors` | كل الأسلاف |
| `/terms/HP%3A0001250/descendants` | كل الأحفاد |
| `/terms?filter=HP%3A0001250,HP%3A0001249` | مصطلحات مختارة |

البحث صفري ويحتاج `q` و`page` و`limit`؛ رمّز القيم. السجلات فيها `id`، `name`، `definition`،
`synonyms`، `xrefs`. نقاط الهرمية ترجع مصفوفات؛ المصطلح الغائب قد يرجع null.

التعليقات (Annotations) خدمة منفصلة:
`GET https://ontology.jax.org/api/network/annotation/HP%3A0001250`.
افحص استجابتها الخاصة بالكيان؛ **لا** توجد مسارات موثّقة `/hpo/term/.../genes` أو `/hpo/gene/...`
في API المصطلحات الحالي. للتحليلات الجماعية جين/مرض استعمل تنزيلات HPO المؤرّخة واحفظ الدليل والنفي.

المخططات الرسمية: [terms](https://ontology.jax.org/api/hp/docs/)،
[annotation network](https://ontology.jax.org/api/network/docs).
