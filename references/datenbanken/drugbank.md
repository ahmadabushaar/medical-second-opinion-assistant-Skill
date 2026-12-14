# DrugBank APIs (مدفوع)

> **تنبيه الربط:** يحتاج ترخيص API مدفوعاً؛ حساب الموقع لا يعني اشتراك API. بلا مفتاح: استعمل
> openFDA + DailyMed + ClinPGx وقل ذلك للمستخدم.

استعمل المنتج والحصة المخوّلة لمفتاحك.

لأبحاث الدواء/الهدف: [Discovery API](https://docs.drugbank.com/discovery/v1/)، الأساس
`https://api.drugbank.com/discovery/v1`. المصادقة من الخادم: `Authorization: <DRUGBANK_API_KEY>`
**بلا** بادئة Bearer. الاستجابات JSON.

| GET path | الغرض |
|---|---|
| `/drugs/DB00316` | تفاصيل الدواء |
| `/drugs?q=acetaminophen` | بحث الأدوية |
| `/drugs/DB00316/bonds` | روابط الهدف والإنزيم والناقل |
| `/bonds/targets` | روابط الأهداف |
| `/polypeptides/P49189/bonds` | روابط تشمل بروتين UniProt |

طلب موثّق توضيحي (غير منفّذ):
```bash
curl --fail-with-body 'https://api.drugbank.com/discovery/v1/drugs/DB00316/bonds' \
  -H "Authorization: $DRUGBANK_API_KEY"
```

استجابات الروابط مصفوفات بالنوع والكيان الحيوي والأفعال والمراجع. احفظ الكائن واتجاه الفعل
والدليل؛ وجود رابط **لا يثبت فعالية**.

[Clinical API](https://docs.drugbank.com/v1/) تستعمل `https://api.drugbank.com/v1` وكتالوج نقاط
نهاية مختلفاً (منها `/ddi` للـWechselwirkungen). لا تنقل مسارات Discovery تحت هذا الأساس.
تطبيقات المتصفح تحتاج tokens قصيرة العمر من خادم موثوق؛ لا تضمّن المفتاح السري في متصفح أبداً.
