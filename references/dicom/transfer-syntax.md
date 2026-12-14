# Transfer Syntax، الـplugins، والتغليف (Encapsulation)

`Transfer Syntax UID (0002,0010)` يحدّد قواعد ترميز الـDataset: ترميز الـVR، ترتيب البايتات،
وضغط البكسلات. الدليل يستهدف pydicom 3.0.2. لقرارات التوافق ارجع لـPS3.5/PS3.6 ولـConformance
Statements. المقتطفات توضيحية.
*(مترجم ومكثّف من `references/transfer_syntaxes.md` في مهارة pydicom لـK-Dense، MIT.)*

**لماذا يهمّ هنا:** سيديات الأشعة كثيراً ما تكون مضغوطة (JPEG Lossless أو JPEG 2000). إذا فشل
التحويل لـPNG فالسبب غالباً plugin ناقص، لا ملف تالف.

## افحص قبل فك الضغط

```python
from pydicom import dcmread

ds = dcmread("authorized/image.dcm", stop_before_pixels=True,
             specific_tags=["Rows", "Columns", "NumberOfFrames", "SamplesPerPixel",
                            "BitsAllocated", "BitsStored", "PhotometricInterpretation"])
ts = ds.file_meta.TransferSyntaxUID
technical = {"uid": str(ts), "name": ts.name, "compressed": ts.is_compressed,
             "implicit_vr": ts.is_implicit_VR, "little_endian": ts.is_little_endian}
```

لا تستنتج دعم الـdecoder من اسم الـUID. شغّل:

```bash
python3 scripts/dicom/transfer_syntax_inspector.py --input authorized/image.dcm
python3 scripts/dicom/pixel_frame_planner.py authorized/image.dcm --frames 0
```

توفّر الـplugin **ليس دليلاً** على صحة معالجة codestream أو عمق بت أو لون أو منصة معيّنة.

## Transfer Syntaxes أصلية (بلا ضغط بكسلات)

| الاسم | UID | الترميز | ثابت pydicom |
|---|---|---|---|
| Implicit VR Little Endian | 1.2.840.10008.1.2 | VR ضمني، little endian | `ImplicitVRLittleEndian` |
| Explicit VR Little Endian | 1.2.840.10008.1.2.1 | VR صريح، little endian | `ExplicitVRLittleEndian` |
| Deflated Explicit VR Little Endian | 1.2.840.10008.1.2.1.99 | Dataset مضغوط deflate | `DeflatedExplicitVRLittleEndian` |
| Explicit VR Big Endian | 1.2.840.10008.1.2.2 | big endian؛ متقاعد 2006 | `ExplicitVRBigEndian` |

## Transfer Syntaxes مغلّفة (صور مضغوطة)

| العائلة | الاسم | UID | الفقد |
|---|---|---|---|
| JPEG | JPEG Baseline 8-bit | 1.2.840.10008.1.2.4.50 | lossy |
| JPEG | JPEG Extended 12-bit | 1.2.840.10008.1.2.4.51 | lossy |
| JPEG | JPEG Lossless Process 14 | 1.2.840.10008.1.2.4.57 | lossless |
| JPEG | JPEG Lossless Process 14 SV1 | 1.2.840.10008.1.2.4.70 | lossless |
| JPEG-LS | JPEG-LS Lossless | 1.2.840.10008.1.2.4.80 | lossless |
| JPEG-LS | JPEG-LS Near-Lossless | 1.2.840.10008.1.2.4.81 | near-lossless |
| JPEG 2000 | JPEG 2000 Lossless Only | 1.2.840.10008.1.2.4.90 | lossless |
| JPEG 2000 | JPEG 2000 | 1.2.840.10008.1.2.4.91 | lossless أو lossy؛ pydicom تعامله كـlossy عند الترميز |
| HTJ2K | HTJ2K Lossless | 1.2.840.10008.1.2.4.201 | lossless |
| HTJ2K | HTJ2K RPCL Lossless | 1.2.840.10008.1.2.4.202 | lossless |
| HTJ2K | HTJ2K | 1.2.840.10008.1.2.4.203 | حسب قواعد الـsyntax |
| RLE | RLE Lossless | 1.2.840.10008.1.2.5 | lossless |

Video وJPIP وJPEG XL وغيرها موجودة بالمعيار لكن ليست كلها مدعومة بـpixel API؛ راجع
`get_decoder()` المثبّت بدل الافتراض.

## plugins فك الضغط في 3.0.2

| العائلة | تبعيات pydicom النموذجية |
|---|---|
| Native/Deflated | pydicom + NumPy |
| RLE Lossless | مدمج؛ `pylibjpeg-rle` |
| JPEG Baseline/Extended | `pylibjpeg-libjpeg`؛ GDCM؛ Pillow مع JPEG |
| JPEG Lossless | `pylibjpeg-libjpeg`؛ GDCM |
| JPEG-LS | `pyjpegls`؛ `pylibjpeg-libjpeg`؛ GDCM |
| JPEG 2000 | `pylibjpeg-openjpeg`؛ GDCM؛ Pillow مع OpenJPEG |
| HTJ2K | `pylibjpeg-openjpeg` |

تثبيت مُثبَّت الإصدارات (Python 3.12+ لـNumPy 2.5.3)، **ثبّت فقط ما يلزم**:

```bash
pip install "pydicom==3.0.2" "numpy==2.5.3"
pip install "pylibjpeg==2.1.0" "pylibjpeg-libjpeg==2.4.0" "pylibjpeg-openjpeg==2.6.0" "pylibjpeg-rle==2.2.0"
pip install "pyjpegls==1.5.1"
pip install "Pillow==12.3.0"
pip install "python-gdcm==3.2.6"
```

قيود موثّقة: Pillow تجري تحويلات ليست دائماً عكوسة وليست الـdecoder المفضّل · JPEG Extended
عبر Pillow يحتاج 8 Bits Allocated · JPEG 2000 متعدد العيّنات عبر Pillow مقيّد بعمق البت ·
GDCM لها حدود syntax/بت، وpydicom ترفض تركيبات JPEG-LS معروفة الخطأ لإصدارات GDCM القديمة ·
لكل plugin حد أقصى لعمق البت · RLE المدمج أبطأ.
**نتيجة اختبار محدودة (K-Dense):** على macOS arm64/Python 3.13 مع GDCM 3.2.6، `pixel_array(...,
decoding_plugin="gdcm")` فكّ JPEG-LS موقّع 12-bit صحيحاً، لكن `Dataset.decompress(decoding_plugin=
"gdcm")` فشل بخطأ مصفوفة للقراءة فقط؛ استعمل `decoding_plugin="pyjpegls"` لتلك الحالة.

**لا تسقط لـplugin آخر بصمت:** ثبّت `decoding_plugin=...` صراحةً، سجّل الإصدارات، وقارن مع
متجهات اختبار مستقلة.

## فك ضغط Frame محدّد

```python
from pydicom.pixels import iter_pixels, pixel_array

first = pixel_array("authorized/multiframe.dcm", index=0)
for frame in iter_pixels("authorized/multiframe.dcm", indices=[0, 2, 4]):
    process_bounded_frame(frame)
```

احسب الحدود من: Rows وColumns وSamples per Pixel وBits Allocated وحجم عنصر NumPy وعدد
الـFrames والمصفوفات الوسيطة. **حجم الملف المضغوط ليس مؤشراً آمناً للذاكرة**، والـmetadata قد
تخالف الـcodestream. `raw=True` يكبت تحويل اللون الاختياري فقط، لا فكّ البتات الإلزامي.

## فحص الـdecoder والـencoder

```python
from pydicom.pixels import get_decoder, get_encoder
from pydicom.uid import JPEG2000Lossless

decoder = get_decoder(JPEG2000Lossless)
report = {"available": decoder.is_available, "plugins": decoder.available_plugins,
          "missing": decoder.missing_dependencies}
try:
    encoder = get_encoder(JPEG2000Lossless)
except NotImplementedError:
    encoder = None
```

`is_available` يعني أن تطبيقاً واحداً على الأقل قابل للاستيراد، لا أكثر.

## فك الضغط والضغط في المكان (تعديل دلالي)

`Dataset.decompress()`: يستبدل Pixel Data، يحدّث الـmetadata، يضع Explicit VR Little Endian،
يولّد SOP Instance UID جديداً افتراضياً، وقد يحوّل YCbCr لـRGB (`as_rgb=False` يتحكم).
`Dataset.compress(uid)`: يستبدل Pixel Data بـcodestream مغلّف، يحدّث Transfer Syntax، ويولّد UID
جديداً؛ في 3.0.2 مدعوم لـRLE Lossless وJPEG-LS (`pyjpegls`) وJPEG 2000 (`pylibjpeg-openjpeg`).
**في الحالتين: اكتب ملفاً جديداً** بـ`enforce_file_format=True, overwrite=False` واحفظ المصدر.
قرار الضغط الفاقد وقبوله السريري خارج pydicom.

## قواعد التغليف (للمطوّرين — باختصار)

كل Frame يُضغط منفرداً ثم يُغلَّف بـFragments؛ VR الـPixel Data = `OB`؛ Basic Offset Table قد
يكون فارغاً؛ Extended Offset Table يتطلب Fragment واحداً لكل Frame وBOT فارغاً.
للقراءة: `pydicom.encaps.generate_frames()` و`get_frame()`؛ للإنشاء: `encapsulate()` أو
`encapsulate_extended()`. الدوال القديمة (`get_frame_offsets()`، `generate_pixel_data_frame()`)
ستُحذف في v4.

## الكتابة وتحويل الـTransfer Syntax

ترتيب أولوية الترميز في 3.0: Transfer Syntax UID في File Meta → وسيطات `implicit_vr`/
`little_endian` الصريحة → أعلام الـDataset المهجورة → الترميز الأصلي.
تغيير `TransferSyntaxUID` وحده **لا** يضغط ولا يفكّ البكسلات، و`save_as()` لا يحوّل endianness
تلقائياً. `LossyImageCompression` يستعمل `00`/`01` لا YES/NO؛ ملف مفكوك الضغط قد يحمل تاريخاً
فاقداً — لا تستنتجه من الـTransfer Syntax الحالي ولا تعِد `01` لـ`00`.

## قائمة التحقق

- Transfer Syntax UID موجود وصالح ويطابق الترميز.
- SOP Class/Instance UIDs تطابق File Meta.
- Rows/Columns/Samples/Bits Allocated/Stored/High Bit/Pixel Representation/Photometric/
  Planar Configuration/Number of Frames تطابق الـcodestream.
- الـplugin وإصداره مسجّلان؛ عدد الـFrames والذاكرة محدودة قبل الفك.
- حالة الفقد وصفات الاشتقاق صحيحة؛ سلوك UID المشتق مقصود.
- قيم البكسل وترتيب الـFrames واللون والإشارة والـModality Transform والـVOI متحقَّقة مستقلاً.
- **لا استنتاج تشخيصي أو مطابقة بناءً على نجاح pydicom وحده.**

## المصادر (تحقّق K-Dense 2026-10-01)

مصفوفة plugins في pydicom 3.0.2 · RLE decoder/encoder plugins · Pixel Data API · Dataset و
dcmwrite reference · دروس البكسلات والضغط · release notes 3.0 · DICOM PS3.3 (Image Pixel Module،
Lossy compression history) · PS3.5 (الترميز، Annex A.4 التغليف) · PS3.6 (قاموس وUID registry) ·
صفحات PyPI لكل الحزم المذكورة.
