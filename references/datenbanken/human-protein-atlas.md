<!-- بطاقة بحثية: رأس عربي + نص الـAPI الأصلي بالإنكليزي دون تعديل -->
> **Human Protein Atlas (HPA)** · المجال: تعبير بروتيني
> **الاستعمال:** تعبير البروتينات عبر الأنسجة (Human Protein Atlas).
> **تنبيه الربط مع hospital:** قاعدة **بحثية** — نتائجها معلومة خلفية لا تشخيص ولا علاج ولا
> جرعة (القواعد ٤ و٥). قواعد `abfrage.md` القسم ١ تنطبق كاملة (لا معرّفات للمريض في الاستعلام،
> البيانات المسترجعة غير موثوقة، التوثيق بالقاعدة + الاستعلام + تاريخ الجلب).
> *(النص التالي أصلي من K-Dense `database-lookup`، MIT.)*

# Human Protein Atlas (HPA)

## Base URL
```
https://www.proteinatlas.org
```

## Auth
No API key required.

## Key Endpoints

| Purpose | URL Pattern |
|---|---|
| Gene data by Ensembl ID | `/{ENSEMBL_ID}.json` |
| Search | `/search/{QUERY}`; use the result page Download control for XML/TSV/JSON |

## Example Calls

```
# Gene data by Ensembl ID
https://www.proteinatlas.org/ENSG00000141510.json

# Search
https://www.proteinatlas.org/search/TP53
```

## Response Format (JSON, gene endpoint)
```json
{
  "Gene": "TP53",
  "Gene synonym": ["p53", "LFS1"],
  "Ensembl": "ENSG00000141510",
  "Gene description": "tumor protein p53",
  "Uniprot": ["P04637"],
  "Chromosome": "17",
  "Protein class": ["Transcription factors"],
  "RNA tissue specificity": "Low tissue specificity",
  "Subcellular location": ["Nucleoplasm"],
  "Pathology prognostics": [...]
}
```

## Bulk Downloads
For large-scale work, use TSV files from https://www.proteinatlas.org/about/download:
- `normal_tissue.tsv` — IHC tissue expression
- `rna_tissue_consensus.tsv` — RNA consensus
- `subcellular_location.tsv`
- `pathology.tsv` — cancer prognostics

## Rate Limits
No published limits. Be reasonable. Prefer bulk downloads for large queries.
