# عناصر DICOM والـTags ومراجعة الخصوصية

دليل عمل، **ليس** قاموس DICOM كاملاً ولا بروفايل سرية. pydicom 3.0.2 فيها قاموس 2024c؛ ارجع
لـPS3.3/PS3.6 الحالي وللـIOD المعني حين تعتمد الصحة على إصدار أحدث.
*(مترجم من `references/common_tags.md` في مهارة pydicom لـK-Dense، MIT.)*

## حدّ الخصوصية

الـmetadata والبكسلات قد تحمل **Patientendaten**. لا تطبع Dataset كاملاً، لا تسلسله لـJSON كامل،
ولا تنسخ قيماً عشوائية للسجلات. حتى الـTags التي تبدو تقنية قد تعرّف الشخص عبر قيم خاصة بالموقع،
نص حر، بيانات خاصة، UIDs، تواريخ، أجهزة، أو الربط بسجلات خارجية.
PS3.15 Annex E: تطبيق إجراءات العناصر **لا يضمن** إخفاء الهوية؛ العملية الصحيحة تختار
بروفايلاً/خيارات للسياق وتشمل تحققاً خبيراً ومراجعة خطر إعادة التعريف.

## نموذج الوصول في pydicom

```python
from pydicom import dcmread
from pydicom.tag import Tag

ds = dcmread("authorized/input.dcm", stop_before_pixels=True,
             specific_tags=["SOPClassUID", "Modality", "Rows", "Columns"])
modality = ds.get("Modality", "UNSPECIFIED")
element = ds.get_item(Tag(0x0008, 0x0016))
```

- `ds.Modality` يرجع القيمة ويرمي `AttributeError` عند الغياب؛ `ds.get("Modality", default)` أأمن.
- `ds[0x0008, 0x0016]` يرجع `DataElement`؛ اقرأ `.value` فقط عند التفويض.
- الـTag = مجموعة 16-bit + عنصر 16-bit. الـTags المعيارية مجموعات زوجية عادةً؛ الخاصة فردية مع
  Private Creator Blocks.
- القيمة بـVR `SQ` = `Sequence` من Datasets متداخلة.

## allowlist تقنية ضيّقة

مفيدة للجرد التقني المحدود. **لا تجعل السجل كله آمناً للنشر.**

| Tag | Keyword | VR | الاستعمال التقني |
|---|---|---|---|
| (0008,0016) | SOPClassUID | UI | نوع الـSOP Class المعياري |
| (0008,0060) | Modality | CS | رمز الـModalität |
| (0002,0010) | TransferSyntaxUID | UI | الترميز/الضغط |
| (0028,0002) | SamplesPerPixel | US | عيّنات لكل بكسل |
| (0028,0004) | PhotometricInterpretation | CS | تفسير اللون/الأحادي |
| (0028,0006) | PlanarConfiguration | US | ترتيب عيّنات اللون |
| (0028,0008) | NumberOfFrames | IS | الـFrames المعلنة |
| (0028,0010) | Rows | US | صفوف لكل Frame |
| (0028,0011) | Columns | US | أعمدة لكل Frame |
| (0028,0100) | BitsAllocated | US | بتات التخزين لكل عيّنة |
| (0028,0101) | BitsStored | US | البتات ذات المعنى |
| (0028,0102) | HighBit | US | أعلى بت مخزّن |
| (0028,0103) | PixelRepresentation | US | بلا إشارة (0) أو بإشارة (1) |
| (0028,0301) | BurnedInAnnotation | CS | حالة النص المحروق المعلنة |
| (0028,0302) | RecognizableVisualFeatures | CS | حالة الملامح المميِّزة المعلنة |
| (0028,2110) | LossyImageCompression | CS | هل حصل ضغط فاقد |

`BurnedInAnnotation=NO` **إعلان لا دليل**. الغياب أو `YES` أو غيرهما يحتاج مراجعة، وحتى `NO`
لا يعالج ملامح الوجه/التشريح أو المطابقة مع الصور الأصلية.

### حقول مطابقة السلاسل (يستعملها `serien_uebersicht.py`)

| Tag | Keyword | لماذا |
|---|---|---|
| (0008,0020) | StudyDate | Untersuchungsdatum — لترتيب السنوات |
| (0018,0015) | BodyPartExamined | Körperregion |
| (0008,103E) | SeriesDescription | Sequenz (T1/T2/FLAIR…) — **نص حر، يُقصّ ويُنظّف** |
| (0020,0011) | SeriesNumber | ترتيب داخل الدراسة |
| (0018,0050) | SliceThickness | Schichtdicke الاسمية |
| (0018,0088) | SpacingBetweenSlices | Schichtabstand حين يُعرَّف |

هذه **لاختيار ما يُقارَن فقط**، لا لاستخراج قياسات مرضية (القسم ١٥).

## عناصر النسخ والعلاقات والمكان

مهمة تقنياً لكنها قد تتيح الربط أو تكشف سياقاً شخصياً. **لا تُخرجها في التقارير الافتراضية.**

| Tag | Keyword | الخطر/الدلالة |
|---|---|---|
| (0008,0018) | SOPInstanceUID | معرّف نسخة؛ قد يدعم الربط |
| (0020,000D) | StudyInstanceUID | ربط على مستوى الدراسة |
| (0020,000E) | SeriesInstanceUID | ربط على مستوى السلسلة |
| (0020,0052) | FrameOfReferenceUID | ربط مكاني |
| (0008,1155) | ReferencedSOPInstanceUID | علاقة بين نسخ |
| (0020,0032) | ImagePositionPatient | الموضع بإحداثيات المريض |
| (0020,0037) | ImageOrientationPatient | الاتجاه بإحداثيات المريض |
| (0028,0030) | PixelSpacing | التباعد الفيزيائي |
| (0018,0050) | SliceThickness | السماكة الاسمية المعاد بناؤها |
| (0018,0088) | SpacingBetweenSlices | المسافة مركز-مركز حين تُعرَّف |

لا ترتّب سلسلة بـ`SliceLocation` وحده، ولا تفترض `SliceThickness` = المسافة بين المقاطع. أعد بناء
الهندسة من الـIOD والاتجاه والموضع والـFunctional Groups وعضوية السلسلة المتحقَّقة.
في Image Plane Module (BIPED أو بلا Anatomical Orientation Type) تزيد الإحداثيات نحو اليسار
والخلف والرأس (LPS). `PixelSpacing = [row_spacing, column_spacing]` بالـmm. لمؤشرات NumPy
الصفرية `[row, column]` مركز البكسل:

```text
ImagePositionPatient
  + column * PixelSpacing[1] * ImageOrientationPatient[:3]
  + row    * PixelSpacing[0] * ImageOrientationPatient[3:]
```

لكومة متوازية: رتّب المواضع المسقطة على حاصل الضرب الاتجاهي لمتجهي الاتجاه، ثم افحص
التكرار والتباعد والاتجاه والـFrame of Reference. عضوية السلسلة وحدها لا تفصل النقاط الزمنية/
الـEchoes/اتجاهات الانتشار. Enhanced Multi-frame يستعمل Dimension Index Values. **الـPNG لا يحفظ
هندسة المريض.**

## معرّفات مباشرة وشبه مباشرة (أمثلة غير حصرية)

| Tag | Keyword | الخطر |
|---|---|---|
| (0010,0010) | PatientName | معرّف مباشر |
| (0010,0020) | PatientID | معرّف مباشر/محلي |
| (0010,0021) | IssuerOfPatientID | فضاء المعرّف |
| (0010,0030) | PatientBirthDate | تاريخ/شبه معرّف |
| (0010,0032) | PatientBirthTime | وقت/شبه معرّف |
| (0010,0040) | PatientSex | خاصية |
| (0010,1010) | PatientAge | خاصية |
| (0010,1020) | PatientSize | خاصية |
| (0010,1030) | PatientWeight | خاصية |
| (0010,1040) | PatientAddress | معرّف مباشر |
| (0010,2154) | PatientTelephoneNumbers | معرّف مباشر |
| (0010,4000) | PatientComments | نص حر |
| (0008,0050) | AccessionNumber | ربط الطلب/الدراسة |
| (0020,0010) | StudyID | معرّف دراسة محلي |
| (0040,1001) | RequestedProcedureID | ربط الطلب |
| (0040,0009) | ScheduledProcedureStepID | ربط سير العمل |
| (0008,0090) | ReferringPhysicianName | معرّف شخص |
| (0008,1050) | PerformingPhysicianName | معرّف شخص |
| (0008,1070) | OperatorsName | معرّف شخص |
| (0008,0080) | InstitutionName | معرّف مؤسسة |
| (0008,0081) | InstitutionAddress | معرّف مكان |
| (0008,1010) | StationName | معرّف جهاز/موقع |
| (0018,1000) | DeviceSerialNumber | معرّف جهاز |
| (0008,1030) | StudyDescription | نص حر محتمل |
| (0008,103E) | SeriesDescription | نص حر محتمل |
| (0018,1030) | ProtocolName | نص يدخله الموقع/المستخدم |

نوع الـIOD المطلوب مهم. إجراءات PS3.15: حذف (`X`)، تصفير (`Z`)، قيمة وهمية صالحة (`D`)،
استبدال UID متّسق (`U`)، إبقاء (`K`)، تنظيف (`C`)، مع تركيبات شرطية. الحذف الأعمى قد يجعل
النسخة غير مطابقة.

## التواريخ والأوقات

| Tag | Keyword | VR |
|---|---|---|
| (0008,0012) | InstanceCreationDate | DA |
| (0008,0013) | InstanceCreationTime | TM |
| (0008,0020) | StudyDate | DA |
| (0008,0030) | StudyTime | TM |
| (0008,0021) | SeriesDate | DA |
| (0008,0031) | SeriesTime | TM |
| (0008,0022) | AcquisitionDate | DA |
| (0008,0032) | AcquisitionTime | TM |
| (0008,002A) | AcquisitionDateTime | DT |
| (0008,0023) | ContentDate | DA |
| (0008,0033) | ContentTime | TM |

الصيغ: `DA` = `YYYYMMDD` · `TM` = `HHMMSS.FFFFFF` (مع اختصار مسموح) ·
`DT` = `YYYYMMDDHHMMSS.FFFFFF&ZZXX`.
استبدال كل قيمة بثابت **ليس حلاً**. راجع: هل التواريخ الكاملة أو المعدّلة مسموحة بالخيار المختار،
إزاحة واحدة متّسقة عبر النطاق الطولي، السنوات الكبيسة، الدقة الجزئية، المناطق الزمنية، عبور
منتصف الليل، قيم `TM` المستقلة، حفظ الفواصل، الربط بأحداث خارجية، ومتطلبات Type 1/2.
سجّل السياسة دون تسجيل القيم الأصلية.

## الـUIDs: استبدل علاقات النسخ لا الدلالة

**تبقى عادةً (بنيوية):** Transfer Syntax UID · SOP Class UID و Referenced SOP Class UID ·
UIDs الترميز/السياق/القوالب المعيارية · Implementation UID حسب File Meta المعاد بناؤها.

**تحتاج استبدالاً متّسقاً حسب البروفايل:** Study/Series/SOP Instance/Frame of Reference UIDs ·
Device UID (الافتراضي U) · Referenced SOP Instance UIDs داخل الـSequences · UIDs التزامن،
التجميع، التتبّع، العيّنات، والمعاملات.

استبدال واحد-لواحد عبر النطاق المعلن. التخطيط الحتمي بمفتاح يحفظ الاتّساق لكن المفتاح/الخريطة
حساسان. استبدال الـUIDs وحده لا يمنع المطابقة عبر البكسلات أو الـmetadata.

## الـSequences والمرور المتكرر

```python
def visit(dataset):
    for element in dataset:
        if element.VR == "SQ":
            for item in element.value:
                visit(item)
        else:
            review(element.tag, element.keyword, element.VR)
```

حدّد عمق التكرار وعدد العناصر للملفات غير الموثوقة، ولا تطبع القيم من الـcallback.
`Dataset.walk()` و`remove_private_tags()` متكرّرتان افتراضياً.

## البيانات الخاصة (Private)

مجموعات فردية + Private Creator Block؛ دلالتها حسب المصنّع والأسماء قد تكون مجهولة أو مكررة.
اوصل إليها بالـTag أو `PrivateBlock` لا بالاسم الوصفي.

```python
private_count = sum(1 for element in ds.iterall() if element.tag.is_private)
```

`remove_private_tags()` يحذفها بشكل متكرر، لكن: الحذف وحده ليس إخفاء هوية؛ العناصر المعيارية
والـSequences والبكسلات والرسومات والـOverlays تبقى مهمة؛ بعض الخاص قد يلزم علمياً؛ خيار
Retain Safe Private يحتاج دليلاً على الأمان. **الافتراضي: احذف أو ارفض.**

## البكسلات والرسومات والمحتوى المنظّم

المحتوى المعرِّف ليس محصوراً في `(7FE0,0010) PixelData`: Float/Double Float Pixel Data ·
Overlays في مجموعات `60xx` · Curves قديمة `50xx` · رسومات وتعليقات Presentation State ·
نصوص Structured Report · Waveforms ووثائق مغلّفة وأطياف · صور الوجه الكاملة وإعادة بناء
الرأس/الرقبة. خيارات Clean Pixel Data / Recognizable Visual Features / Graphics /
Structured Content تعالج مخاطر مختلفة؛ قد تلزم مراجعة بشرية، والتنظيف قد يضر بالفائدة.

## DICOM JSON

`to_json()`/`to_json_dict()` تحفظ محتوى العناصر؛ الثنائي إما base64 `InlineBinary` أو
`BulkDataURI`. إذن: **JSON ليس ملخصاً آمناً**، قد يحمل نفس PHI، ومعالج BulkData يجب أن يفرض
صلاحيات التخزين والاسترجاع، والدعم **beta** في 3.0.2. للجرد استعمل `extract_metadata.py`.

## المصادر (تحقّق K-Dense 2026-10-01)

pydicom 3.0.2: dataset basics، base elements، private elements، DICOM JSON tutorial ·
DICOM PS3.3 2026d (IODs، Image Pixel Module، Image Plane Module) · PS3.5 (الترميز، العناصر
الخاصة) · PS3.6 (القاموس) · PS3.15 2026d Annex E و Table E.1-1 — كلها على dicom.nema.org و
pydicom.github.io.
