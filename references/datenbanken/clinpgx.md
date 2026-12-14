# ClinPGx (PharmGKB) API — الفارماكوجينيات

> **تنبيه الربط:** الارتباط الفارماكوجيني **ليس توصية جرعة فردية** (القسم ١٢). يُعرض كمعلومة
> لمناقشتها مع الطبيب/Humangenetiker.

الأساس: `https://api.clinpgx.org/v1`. قراءة عامة، JSON، **حد أقصى طلبان/ثانية**.
اسم المضيف القديم `api.pharmgkb.org` أُغلق في 20 تموز 2026.
انظر [إشعار الخدمة](https://api.clinpgx.org/) و[مخطط OpenAPI الحالي](https://api.clinpgx.org/openapi.json).

| GET path | الغرض |
|---|---|
| `/data/gene?symbol=CYP2D6` | حل الجين لـPA accession |
| `/data/chemical?name=warfarin` | حل الدواء/المادة |
| `/data/summaryAnnotation?location.genes.symbol=CYP2C19&relatedChemicals.name=clopidogrel&levelOfEvidence.term=1A` | ملخّصات سريرية |
| `/data/guidelineAnnotation?source=CPIC&relatedGenes.accessionId={PA_ID}` | تعليقات إرشادات الوصف |
| `/data/pathway?name={name}` | المسارات بالاسم |
| `/data/label?relatedChemicals.name=warfarin&source=FDA` | تعليقات نشرات الأدوية |

كل مورد يدعم أيضاً `/{id}`. `view` يتحكم بالتفاصيل (استعمل الـenum لذلك المورد من المخطط).
افحص غلاف JSON وحقل `data`؛ هذه النقاط **لا** تشارك API بحث `page`/`size` موثّقاً.
**لا تخترع** مسارات `/drug` أو `/clinicalAnnotation` أو `/guideline` أو `/drugLabel` أو `/search` عامة.

حلّ معرّفات PA قبل الربط بين الموارد. احفظ مستوى الدليل، الجين، الأليل/الـDiplotype، النمط
الظاهري، السكان، ومصدر الإرشاد وإصداره. التصدير الجماعي وإعادة الاستعمال تحكمهما سياسة
ClinPGx (CC BY-SA 4.0).
