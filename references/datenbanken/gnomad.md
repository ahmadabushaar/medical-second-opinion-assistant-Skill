# gnomAD (Genome Aggregation Database) — تكرار الأليلات في السكان

> **تنبيه الربط:** تكرار السكان وحده **لا يصنّف** الإمراضية. النتيجة null = بيانات غير متاحة،
> **ليست** تكراراً صفرياً.

## نظرة عامة
gnomAD تجمع بيانات Exome وGenome لتعطي تكرار الأليلات وتعليقات المتغيّرات عبر سكان متنوّعين.

## نوع الـAPI: GraphQL
- **Endpoint:** `https://gnomad.broadinstitute.org/api`
- **Method:** POST بجسم JSON فيه استعلام GraphQL
- **Auth:** لا يلزم (عام)
- **الاستجابة:** JSON (غلاف `data`)

## الاستعلامات

### متغيّر بالمعرّف
الصيغة `{chrom}-{pos}-{ref}-{alt}` بمواضع **تبدأ من 1 في build البيانات المختارة**. الـrsID قد
يعني عدة أليلات؛ حدّد ref/alt بدقة قبل الاستعلام. المثال: الأليل G>A في rs11591147 على GRCh38،
لا G>T الأشيع.

```
POST https://gnomad.broadinstitute.org/api
Content-Type: application/json

{
  "query": "{ variant(variantId: \"1-55039974-G-A\", dataset: gnomad_r4) { variant_id rsids chrom pos ref alt exome { ac an af } genome { ac an af } } }"
}
```

### جين
```json
{
  "query": "{ gene(gene_symbol: \"BRCA1\", reference_genome: GRCh38) { gene_id symbol chrom start stop strand } }"
}
```

### المتغيّرات في جين
```json
{
  "query": "{ gene(gene_symbol: \"PCSK9\", reference_genome: GRCh38) { variants(dataset: gnomad_r4) { variant_id consequence rsids exome { ac an af } genome { ac an af } } } }"
}
```

### المتغيّرات في منطقة
```json
{
  "query": "{ region(chrom: \"1\", start: 55039447, stop: 55064852, reference_genome: GRCh38) { variants(dataset: gnomad_r4) { variant_id rsids consequence exome { ac af } genome { ac af } } } }"
}
```

### Transcript
```json
{
  "query": "{ transcript(transcript_id: \"ENST00000357654\", reference_genome: GRCh38) { transcript_id gene_id chrom start stop strand } }"
}
```

## قيم الـdataset
- `gnomad_r4` — gnomAD v4 (GRCh38، أحدث إصدار رئيسي)
- `gnomad_r3` — gnomAD v3.1.2 (GRCh38، Genomes فقط)
- `gnomad_r2_1` — gnomAD v2.1.1 (GRCh37، Exomes + Genomes)

## تكرار السكان
داخل `exome` أو `genome`: `populations { id ac an }` (احسب AF = AC/AN فقط إن AN موجب). معرّفات
المجموعات وتوفّرها تختلف حسب الإصدار؛ اقرأ المعرّفات العائدة بدل قائمة ثابتة.

## مثال استجابة (أعداد توضيحية، ليست تقديراً حالياً)
```json
{
  "data": {
    "variant": {
      "variant_id": "1-55039974-G-A",
      "rsids": ["rs11591147"],
      "chrom": "1",
      "pos": 55039974,
      "ref": "G",
      "alt": "A",
      "exome": { "ac": 1234, "an": 250000, "af": 0.004936 },
      "genome": { "ac": 456, "an": 150000, "af": 0.00304 }
    }
  }
}
```

## حدود المعدّل
غير منشورة لكن الاستعلام العنيف يُبطَّأ. ~1 طلب/ثانية. للجماعي: Hail tables على Google Cloud أو VCFs.

## ملاحظات
- مخطط GraphQL غير مُصدَّر منفصلاً؛ يتبع واجهة الموقع.
- اكتشف حقولاً إضافية عبر network inspector على gnomad.broadinstitute.org.
- المتغيّرات البنيوية لها استعلام منفصل (`structural_variant`).
- مقاييس القيد (pLI، LOEUF) عبر `gnomad_constraint` في استعلامات الجين.
- حتى AC=0 يُفسَّر مع AN والتغطية والمرشّحات والإصدار والسكان.
