# دليل اختيار القاعدة (Datenbank-Auswahl) — سريري + بحثي

القاعدة: **مصدر أساسي واحد** للسؤال، والباقي للتحقق أو سد فجوة. للأدوية المتداولة في ألمانيا،
المصادر الألمانية (بحث ويب) تسبق كل ما في هذا الجدول — انظر `abfrage.md` القسم ١.
*(مقتطع ومكيّف من `database_selection_guide.md` في مهارة database-lookup لـK-Dense، MIT.)*

## الأدوية (Arzneimittel)

| السؤال عن… | الأساسي | اعتبر أيضاً |
|---|---|---|
| النشرة الرسمية، Kontraindikationen، Warnhinweise، Wechselwirkungen كما في الـLabel | Fachinformation (بحث) → DailyMed | openFDA `/drug/label.json` |
| الأعراض الجانبية المبلَّغ عنها (Pharmakovigilanz) | openFDA FAERS `/drug/event.json` | — (ليس معدّل حدوث) |
| سحب دواء من السوق (Rückruf) | openFDA `/drug/enforcement.json` | BfArM (بحث) |
| تاريخ الموافقة (Zulassung) بأمريكا | openFDA `/drug/drugsfda.json` | EMA/BfArM (بحث) لأوروبا |
| أهداف الدواء والـDDI المرخّصة | DrugBank (مدفوع) | openFDA + DailyMed + ClinPGx |
| الحمل والإرضاع | **Embryotox** (بحث) | DailyMed قسم Pregnancy |
| كبار السن (أدوية غير مناسبة) | **PRISCUS** (بحث) | Beers (بحث) |

## الفارماكوجينيات

| السؤال عن… | الأساسي | اعتبر أيضاً |
|---|---|---|
| جين–دواء (CYP2C19–Clopidogrel، CYP2D6…) وإرشادات CPIC | ClinPGx | DailyMed/FDA labels |

## التجارب السريرية

| السؤال عن… | الأساسي | اعتبر أيضاً |
|---|---|---|
| تجارب لدواء/مرض، حالة التجنيد، الطور، معايير الأهلية | ClinicalTrials.gov | EU CTR / DRKS (بحث) للتجارب بألمانيا |

## الجينات والأمراض النادرة

| السؤال عن… | الأساسي | اعتبر أيضاً |
|---|---|---|
| التصنيف السريري لمتغيّر (pathogen / benign / VUS) | ClinVar | OMIM |
| علاقة مرض مندلي–جين | OMIM (مفتاح) | NCBI Gene، Monarch |
| مرض–نمط ظاهري–جين | Monarch | HPO |
| مصطلحات الأعراض (HP terms) | HPO | Monarch |
| ارتباطات جين/متغيّر–مرض | DisGeNET (مرخّص جزئياً) | Monarch |
| تكرار الأليل في السكان (هل المتغيّر نادر؟) | gnomAD | MyVariant |
| تجميع تعليقات متغيّر (CADD، dbSNP…) | MyVariant | ClinVar |
| هوية الجين، الموقع، الأسماء البديلة | NCBI Gene | — |
| ارتباط SNP–صفة (GWAS) | GWAS Catalog | — |

## الصحة العامة

| السؤال عن… | الأساسي | اعتبر أيضاً |
|---|---|---|
| مؤشرات صحية لبلد (Lebenserwartung، تطعيم، انتشار أمراض) | WHO GHO | RKI (بحث) لألمانيا |

---

# القواعد البحثية (خلفية علمية — لا تشخيص ولا علاج)

## الكيمياء والمواد الدوائية

| السؤال عن… | الأساسي | اعتبر أيضاً |
|---|---|---|
| هوية مادة، صيغة، وزن، SMILES | PubChem | ChEMBL |
| مرادفات دواء/مكمّل، أرقام CAS | PubChem (synonyms) | DrugBank |
| النشاط الحيوي، IC50، اختبارات الارتباط | ChEMBL | BindingDB، PubChem |
| ألفة ارتباط الدواء (Ki، IC50، Kd) | ChEMBL، BindingDB | PubChem |
| دواء–هدف (Target) | ChEMBL، DrugBank | BindingDB، Open Targets |
| روابط مرجعية كيميائية | PubChem (xrefs) | ChEMBL |
| مركّبات متاحة تجارياً، مكتبات، بنى الأدوية المعتمدة | ZINC | PubChem |
| كيانات كيميائية حيوية | ChEBI | PubChem |

## المسارات والإنزيمات والأيض

| السؤال عن… | الأساسي | اعتبر أيضاً |
|---|---|---|
| المسارات الحيوية، في أي مسار يقع الجين | Reactome، KEGG | — |
| حركية الإنزيمات | BRENDA | KEGG |
| دراسات الأيض، بحث m/z أو الكتلة الدقيقة | Metabolomics Workbench | PubChem |

## البروتينات والبنى والتفاعلات

| السؤال عن… | الأساسي | اعتبر أيضاً |
|---|---|---|
| تسلسل البروتين ووظيفته | UniProt | Ensembl، NCBI Protein |
| عائلات ومجالات البروتين | InterPro | UniProt |
| بنية ثلاثية تجريبية / متوقّعة / cryo-EM | PDB / AlphaFold DB / EMDB | — |
| تفاعلات بروتين–بروتين | STRING | BioGRID |
| وظائف الجينات (GO) | QuickGO | Gene Ontology |
| بيانات البروتيوميات | PRIDE | — |

## الجينوميات والمتغيّرات والتنظيم

| السؤال عن… | الأساسي | اعتبر أيضاً |
|---|---|---|
| جينومات، Transcripts، أثر المتغيّر (VEP + CADD) | Ensembl | NCBI Gene، dbSNP |
| حل rsID وبيانات SNP | dbSNP | ClinVar، gnomAD |
| تعليقات الجينوم والمسارات | UCSC Genome Browser | Ensembl |
| أدلة تنظيمية لمتغيّر غير مشفّر | RegulomeDB | ENCODE، JASPAR |
| عناصر تنظيمية، ChIP-seq، ATAC-seq | ENCODE | — |
| ملفات ارتباط عوامل النسخ | JASPAR | ENCODE |

## التعبير الجيني والخلايا

| السؤال عن… | الأساسي | اعتبر أيضاً |
|---|---|---|
| مجموعات بيانات التعبير | GEO | — |
| التعبير عبر الأنسجة الطبيعية | GTEx | Human Protein Atlas |
| أطلس الخلايا المفردة | Human Cell Atlas | — |
| بصمات التعبير بعد اضطراب دوائي (CMap) | LINCS L1000 | GEO |
| إثراء مجموعة جينات مقابل GEO | RummaGEO | GEO |

## التسلسلات والتصنيف والنماذج

| السؤال عن… | الأساسي | اعتبر أيضاً |
|---|---|---|
| تسلسلات نيوكليوتيدية، تجميعات، قراءات (أوروبا) | ENA | SRA، NCBI Gene |
| metadata جولات التسلسل | SRA | ENA، GEO |
| تصنيف الكائن (جرثوم، فيروس) | NCBI Taxonomy | — |
| جينات الفأر | MouseMine | NCBI Gene |
| بلازميدات | Addgene | — |

## الأورام وأهداف الأمراض

| السؤال عن… | الأساسي | اعتبر أيضاً |
|---|---|---|
| الطفرات الجسدية في السرطان | COSMIC | Open Targets، cBioPortal |
| جينوميات السرطان (TCGA) | GDC (TCGA) | COSMIC، cBioPortal |
| طفرات/CNA/تعبير/بيانات سريرية لدراسات سرطانية | cBioPortal | GDC، COSMIC |
| دواء–هدف–مرض | Open Targets | ChEMBL |

**الكائن مهم:** معظم قواعد البيولوجيا متعددة الكائنات — مرّر الإنسان صراحةً (Ensembl
`homo_sapiens`، STRING/BioGRID/QuickGO taxon `9606` بأسماء معاملات مختلفة: `species`/`taxId`/
`taxonId`، UniProt `organism_id:9606`، KEGG `hsa`). GTEx وHuman Protein Atlas للإنسان فقط.

**استرجاع تسلسلات الفيروسات عالي الخطر:** مع مرشّحات المضيف/الجغرافيا/التاريخ/الاكتمال عبر
SRA/ENA/NCBI، وثّق أي المرشّحات طبّقها الخادم وأيها محلياً، وسوِّ الأعداد النهائية.

## أسئلة عابرة للمجالات

- **"هل هذا المتغيّر بتقرير الجينات خطير؟"** → ClinVar (تصنيف + review status) + gnomAD (التكرار)
  → عرض كاحتمالات للنقاش مع **Humangenetische Beratung** (القاعدة ٤).
- **"هل في تجربة لدوائي/مرضي؟"** → ClinicalTrials.gov بمرشّح `RECRUITING` + بحث DRKS.
- **"شو بيقول الـLabel عن هالتفاعل؟"** → Fachinformation أولاً، ثم DailyMed، والشدّة كما في المصدر.
- **"كل شي عن مادة"** → PubChem + ChEMBL + DrugBank (اعتبر BindingDB، ZINC، Reactome، FDA).
- **"كل شي عن جين"** → NCBI Gene + UniProt + Ensembl (اعتبر Reactome، STRING، COSMIC، cBioPortal).
- **"كل شي عن متغيّر"** → dbSNP + ClinVar + gnomAD (اعتبر GWAS Catalog، COSMIC، cBioPortal).
- **"مسارات هدف الدواء"** → ChEMBL + Reactome (اعتبر Open Targets، GEO).

رتّب المصادر حسب السلطة وابدأ بـ٢–٣ قواعد الأرجح أن تجيب؛ أضف فقط حين تبقى فجوة محدّدة؛
حتى ٥ طلبات مستقلة متزامنة.
