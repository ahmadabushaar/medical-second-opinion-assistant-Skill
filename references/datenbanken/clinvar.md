# ClinVar — التصنيف السريري للمتغيّرات

> **تنبيه الربط:** التصنيف (Pathogenic / Likely pathogenic / VUS / Benign) **ليس تشخيصاً للشخص**
> (القاعدة ٤). اذكر دائماً review status وتاريخ التقييم والتعارضات، ووجّه لـHumangenetische Beratung.

## Base URLs
- **NCBI E-utilities:** `https://eutils.ncbi.nlm.nih.gov/entrez/eutils`
- **ClinVar web (VCV):** `https://www.ncbi.nlm.nih.gov/clinvar`
- **NCBI Variation Services:** `https://api.ncbi.nlm.nih.gov/variation/v0`

## المصادقة وحدود المعدّل
E-utilities بلا مفتاح لكنه **موصى به بشدة** (https://www.ncbi.nlm.nih.gov/account/). بلا مفتاح:
3 طلبات/ثانية؛ مع مفتاح: 10. أضف `&api_key=YOUR_KEY`.

## نقاط النهاية

### 1. البحث (esearch)
```
GET https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term={query}&retmode=json
```
مثال — متغيّرات BRCA1 الممرضة:
```
GET https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=BRCA1[gene]+AND+pathogenic[clinical_significance]&retmode=json&retmax=10
```
يرجع `idlist` بمعرّفات ClinVar Variation.

### 2. الملخّص (esummary)
```
GET https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id={id_list}&retmode=json
```
مثال: `...esummary.fcgi?db=clinvar&id=37088,37087&retmode=json` — الأهمية السريرية، اسم
المتغيّر، الجين، الحالات، review status.

### 3. السجل الكامل (efetch)
```
GET https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=clinvar&id={id}&rettype=vcv&is_variationid&retmode=xml
```
efetch لـClinVar يرجع **XML فقط**.

### 4. حل HGVS/SPDI قبل البحث
Variation Services توحّد المتغيّرات ولا تملك لاحقة `/clinvar`. استعمل
`GET https://api.ncbi.nlm.nih.gov/variation/v0/hgvs/{hgvs}/contextuals` ثم `/spdi/{spdi}/rsids`،
وابحث ClinVar بالـrsID المحلول (أو HGVS متحقَّق) عبر ESearch. الـrsID قد يمثّل عدة أليلات:
قارن الـaccession والـassembly والموضع والأليلات. مواضع SPDI صفرية؛ مواضع HGVS الجينومية تبدأ من 1.

### 5. الوصول المباشر VCV/RCV
`GET https://www.ncbi.nlm.nih.gov/clinvar/variation/{variation_id}/?redir=vcv` يرجع HTML؛ برمجياً
استعمل E-utilities أو Variation Services.

## مؤهّلات البحث
- `[gene]` — رمز الجين (`BRCA1[gene]`)
- `[clinical_significance]` — pathogenic، likely_pathogenic، benign، uncertain_significance
- `[molecular_consequence]` — missense، nonsense، frameshift…
- `[review_status]` — criteria_provided_single_submitter، reviewed_by_expert_panel…
- `[condition]` — اسم المرض

## صيغ الاستجابة
esearch/esummary: JSON (`retmode=json`) · efetch: XML فقط · Variation Services: JSON.

## حقول esummary الأساسية
```json
{
  "result": {
    "37088": {
      "uid": "37088",
      "title": "NM_003238.6(TGFB2):c.687C>A (p.Cys229Ter)",
      "germline_classification": {
        "description": "Pathogenic",
        "last_evaluated": "2025/09/08 00:00",
        "review_status": "criteria provided, single submitter",
        "fda_recognized_database": "",
        "trait_set": [
          {
            "trait_xrefs": [
              {"db_source": "MedGen", "db_id": "C3553762"},
              {"db_source": "MONDO", "db_id": "MONDO:0013897"},
              {"db_source": "OMIM", "db_id": "614816"}
            ],
            "trait_name": "Loeys-Dietz syndrome 4"
          }
        ]
      },
      "genes": [
        {"symbol": "TGFB2", "geneid": "7042", "strand": "+", "source": "submitted"}
      ]
    }
  }
}
```

التصنيف الجسدي (`somatic_clinical_impact`) والـ`oncogenicity` **منفصلان** عن الـgermline؛ لا
تخلطهما ولا تُسقط التقديمات المتعارضة.

## ملاحظات
- ادمج esearch + esummary لمسار بحث-ثم-جلب.
- التنزيل الجماعي: https://ftp.ncbi.nlm.nih.gov/pub/clinvar/
