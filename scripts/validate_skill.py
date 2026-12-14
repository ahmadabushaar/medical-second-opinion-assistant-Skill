#!/usr/bin/env python3
"""
validate_skill.py — linter بنيوي لسكل Hospital.

يفحص الثوابت التي تكسر السكل عند التثبيت أو تُضعفه بصمت وقت التشغيل.
Exit 0 = نظيف، 1 = فيه أخطاء.

Usage:  python3 scripts/validate_skill.py [path/to/SKILL.md]

مكيّف من فكرة clinical-assistant (CC-BY-4.0). Pure stdlib.
"""
from __future__ import annotations
import os
import re
import sys

ERRORS: list[str] = []
WARNINGS: list[str] = []


def err(m: str) -> None:
    ERRORS.append(m)


def warn(m: str) -> None:
    WARNINGS.append(m)


def main(path: str) -> int:
    if not os.path.isfile(path):
        print(f"❌ الملف غير موجود: {path}")
        return 1
    skill_dir = os.path.dirname(os.path.abspath(path))
    text = open(path, encoding="utf-8").read()

    # 1) Frontmatter
    if not text.startswith("---"):
        err("لا يبدأ الملف بـ frontmatter (---).")
        fm, body = "", text
    else:
        parts = text.split("---\n", 2)
        if len(parts) < 3:
            err("frontmatter غير مغلق بسطر --- ثانٍ.")
            fm, body = "", text
        else:
            fm, body = parts[1], parts[2]

    # 2) name
    name_m = re.search(r"(?m)^name:\s*(.+?)\s*$", fm)
    if not name_m:
        err("حقل name مفقود في frontmatter.")
    else:
        name = name_m.group(1).strip().strip('"').strip("'")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            err(f"name ليس kebab-case صالحاً: '{name}'.")

    # 3) description
    desc_m = re.search(r'(?ms)^description:\s*(?:"(?P<q>.*?)"|>?\s*\n(?P<b>(?:\s+.*\n)+))', fm)
    if not desc_m:
        # simpler fallback: single-line unquoted
        d2 = re.search(r"(?m)^description:\s*(.+)$", fm)
        desc = d2.group(1).strip().strip('"') if d2 else ""
    else:
        desc = (desc_m.group("q") or desc_m.group("b") or "").strip()
    if not desc:
        err("حقل description مفقود أو فارغ.")
    elif len(desc) > 1024:
        err(f"description أطول من الحد: {len(desc)} حرف (الحد 1024).")

    # 4) الأقسام/المفاهيم الإلزامية (بالكلمة المفتاحية، لا الرقم)
    required = {
        "القواعد الحديدية": "قواعد السلامة الصارمة",
        "الاستقبال": "بروتوكول الاستقبال (Intake)",
        "فرز الطوارئ": "فرز الطوارئ (Red-Flag)",
        "سلامة الصحة النفسية": "قسم الصحة النفسية",
        "قواعد الاستدلال المتقدمة": "قسم الاستدلال المتقدم",
        "تحليل الصور": "قسم تحليل الصور",
        "قواعد الأدوية": "قسم الأدوية والجرعات",
        "الخاتمة الإجبارية": "الخاتمة الإجبارية (Disclaimer)",
    }
    for kw, label in required.items():
        if kw not in body:
            err(f"قسم/مفهوم إلزامي مفقود: {label} ('{kw}').")

    # 5) الملفات المرجعية المُشار إليها موجودة فعلاً (بما فيها المجلدات الفرعية)
    refs = set(re.findall(r"references/[A-Za-z0-9_\-/]+\.md", text))
    expected_refs = {
        "references/specialty-packs.md",
        "references/evidence-appraisal.md",
        "references/krankenkasse.md",
        "references/imaging-protocol.md",
        "references/dicom/bildgebung-dicom.md",
        "references/dicom/dicom-tags.md",
        "references/dicom/transfer-syntax.md",
        "references/datenbanken/abfrage.md",
        "references/datenbanken/abrufvertrag.md",
        "references/datenbanken/auswahl.md",
    }
    for r in expected_refs:
        if r not in refs:
            warn(f"لا إشارة إلى الملف المرجعي المتوقّع في SKILL.md: {r}")
    for r in sorted(refs | expected_refs):
        if not os.path.isfile(os.path.join(skill_dir, r)):
            err(f"ملف مرجعي مُشار إليه غير موجود على القرص: {r}")

    # 5ب) السكربتات المُشار إليها موجودة، وكل بطاقة مذكورة في abfrage.md موجودة
    for s in sorted(set(re.findall(r"scripts/[A-Za-z0-9_\-/]+\.py", text))):
        if not os.path.isfile(os.path.join(skill_dir, s)):
            err(f"سكربت مُشار إليه غير موجود على القرص: {s}")
    abfrage = os.path.join(skill_dir, "references/datenbanken/abfrage.md")
    if os.path.isfile(abfrage):
        atext = open(abfrage, encoding="utf-8").read()
        for card in sorted(set(re.findall(r"`([a-z0-9\-]+\.md)`", atext))):
            if not os.path.isfile(os.path.join(skill_dir, "references/datenbanken", card)):
                err(f"بطاقة قاعدة بيانات مذكورة في abfrage.md غير موجودة: {card}")
    dicom_doc = os.path.join(skill_dir, "references/dicom/bildgebung-dicom.md")
    if os.path.isfile(dicom_doc):
        dtext = open(dicom_doc, encoding="utf-8").read()
        for s in sorted(set(re.findall(r"scripts/dicom/[A-Za-z0-9_\-]+\.py", dtext))):
            if not os.path.isfile(os.path.join(skill_dir, s)):
                err(f"سكربت DICOM مذكور في الوحدة غير موجود: {s}")
    if not os.path.isdir(os.path.join(skill_dir, "LICENSES")):
        warn("مجلد LICENSES مفقود (مطلوب لمكوّنات K-Dense بترخيص MIT).")

    # 5ج) ثوابت طبقة الأدوات موجودة في SKILL.md
    for kw, label in {
        "١٥.أ": "قسم DICOM الفرعي",
        "الأصل لا يُمسّ": "حماية ملفات DICOM الأصلية",
        "المصادر الألمانية أولاً": "أولوية المصادر الألمانية للأدوية",
        "تاريخ الجلب": "توثيق جلب قواعد البيانات",
    }.items():
        if kw not in body:
            err(f"ثابت طبقة الأدوات مفقود: {label} ('{kw}').")

    # 6) أرقام الطوارئ الألمانية موجودة
    for num in ["112", "116117"]:
        if num not in body:
            err(f"رقم طوارئ إلزامي مفقود: {num}.")

    # 7) لا placeholders
    for ph in ["TODO", "FIXME", "XXX", "lorem", "PLACEHOLDER", "<اكتب"]:
        if ph in text:
            warn(f"placeholder محتمل في النص: '{ph}'.")

    # 8) الأقسام مرقّمة تصاعدياً بلا تكرار (أرقام عربية-هندية)
    ar_digits = "٠١٢٣٤٥٦٧٨٩"
    trans = {ord(a): str(i) for i, a in enumerate(ar_digits)}
    heads = re.findall(r"(?m)^##\s+([٠-٩]+)\.", body)
    nums = [int(h.translate(trans)) for h in heads]
    if nums != sorted(nums) or len(nums) != len(set(nums)):
        warn(f"ترقيم الأقسام غير متسلسل/فيه تكرار: {nums}")

    # التقرير
    print(f"🔎 فحص: {path}")
    print(f"   أقسام موجودة: {nums}")
    if WARNINGS:
        print("\n⚠️  تحذيرات:")
        for w in WARNINGS:
            print(f"   - {w}")
    if ERRORS:
        print("\n❌ أخطاء:")
        for e in ERRORS:
            print(f"   - {e}")
        print(f"\nالنتيجة: فشل ({len(ERRORS)} خطأ، {len(WARNINGS)} تحذير).")
        return 1
    print(f"\n✅ نظيف ({len(WARNINGS)} تحذير).")
    return 0


if __name__ == "__main__":
    p = sys.argv[1] if len(sys.argv) > 1 else "SKILL.md"
    sys.exit(main(p))
