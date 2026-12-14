#!/usr/bin/env python3
"""
serien_uebersicht.py — جدول Serien لسيدي أشعة (أو عدّة سيديات) لاختيار ما يُقارَن ببعض.

مكمّل لسكربتات K-Dense في هذا المجلد: هي تُخفي التاريخ ووصف الـSerie عمداً، وهذا السكربت
يُظهر **فقط** ما يلزم لمطابقة السلاسل عبر السنين:
  Untersuchungsdatum · Modalität · Körperregion · Serienbeschreibung · Seriennummer ·
  Schichtdicke · Schichtabstand · Matrix · Bildanzahl

لا يطبع أبداً: الاسم، تاريخ الميلاد، رقم المريض، العنوان، المؤسسة، الأطباء، أي UID.
لا شبكة، لا كتابة على المصدر، metadata فقط (stop_before_pixels).

Usage:
  python3 scripts/dicom/serien_uebersicht.py <ordner> [<ordner2> ...] [--format text|json] [--max-files N]

Exit: 0 = تم · 1 = لم يُقرأ أي ملف DICOM · 2 = خطأ استخدام
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

try:
    import pydicom
    from pydicom.errors import InvalidDicomError
except ImportError:  # pragma: no cover
    print("pydicom fehlt: pip install 'pydicom==3.0.2'", file=sys.stderr)
    sys.exit(2)

# allowlist ضيّقة — لا شيء غيرها يُقرأ
TAGS = [
    "StudyDate",
    "Modality",
    "BodyPartExamined",
    "SeriesDescription",
    "SeriesNumber",
    "SliceThickness",
    "SpacingBetweenSlices",
    "Rows",
    "Columns",
    "SeriesInstanceUID",  # للتجميع داخلياً فقط، لا يُطبع
    "SOPClassUID",
]
MEDIA_DIRECTORY_SOP = "1.2.840.10008.1.3.10"  # DICOMDIR
_CTRL = re.compile(r"[\x00-\x1f\x7f]")


def clean(value, limit: int = 64) -> str:
    if value is None:
        return ""
    text = _CTRL.sub(" ", str(value)).strip()
    return text[:limit]


def fmt_date(da: str) -> str:
    da = clean(da, 8)
    if re.fullmatch(r"\d{8}", da):
        return f"{da[0:4]}-{da[4:6]}-{da[6:8]}"
    return da or "?"


def fmt_num(value) -> str:
    try:
        return f"{float(value):g}"
    except (TypeError, ValueError):
        return ""


def scan(roots: list[Path], max_files: int) -> tuple[list[dict], int, int]:
    series: dict[str, dict] = {}
    counts: dict[str, int] = defaultdict(int)
    read_ok = failed = seen = 0
    for root in roots:
        files = [root] if root.is_file() else (p for p in root.rglob("*") if p.is_file())
        for path in files:
            if seen >= max_files:
                break
            seen += 1
            try:
                ds = pydicom.dcmread(path, stop_before_pixels=True, specific_tags=TAGS)
            except (InvalidDicomError, OSError, ValueError, TypeError):
                failed += 1
                continue
            if str(ds.get("SOPClassUID", "")) == MEDIA_DIRECTORY_SOP:
                continue
            uid = str(ds.get("SeriesInstanceUID", "")) or f"ohne-uid-{path.parent}"
            read_ok += 1
            counts[uid] += 1
            if uid not in series:
                series[uid] = {
                    "datum": fmt_date(ds.get("StudyDate")),
                    "modalitaet": clean(ds.get("Modality"), 8),
                    "region": clean(ds.get("BodyPartExamined"), 32),
                    "serie": clean(ds.get("SeriesDescription")),
                    "serien_nr": clean(ds.get("SeriesNumber"), 8),
                    "schichtdicke_mm": fmt_num(ds.get("SliceThickness")),
                    "schichtabstand_mm": fmt_num(ds.get("SpacingBetweenSlices")),
                    "matrix": f"{ds.get('Rows', '?')}x{ds.get('Columns', '?')}",
                }
    rows = []
    for i, (uid, info) in enumerate(
        sorted(series.items(), key=lambda kv: (kv[1]["datum"], _num(kv[1]["serien_nr"]))), 1
    ):
        rows.append({"id": f"S{i:03d}", **info, "bilder": counts[uid]})
    return rows, read_ok, failed


def _num(s: str) -> float:
    try:
        return float(s)
    except ValueError:
        return 1e9


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("inputs", nargs="+", help="Ordner oder Datei (CD-Kopie)")
    ap.add_argument("--format", choices=["text", "json"], default="text")
    ap.add_argument("--max-files", type=int, default=20000)
    a = ap.parse_args(argv)

    roots = [Path(p) for p in a.inputs]
    missing = [str(p) for p in roots if not p.exists()]
    if missing:
        print(f"nicht gefunden: {', '.join(missing)}", file=sys.stderr)
        return 2

    rows, ok, failed = scan(roots, a.max_files)
    if a.format == "json":
        print(json.dumps({"serien": rows, "dicom_gelesen": ok, "nicht_dicom_oder_fehler": failed,
                          "phi_ausgegeben": False, "netzwerk": False}, ensure_ascii=False, indent=2))
    else:
        head = ["id", "datum", "modalitaet", "region", "serie", "serien_nr",
                "schichtdicke_mm", "schichtabstand_mm", "matrix", "bilder"]
        print(" | ".join(head))
        for r in rows:
            print(" | ".join(str(r[h]) for h in head))
        print(f"\nDICOM gelesen: {ok} · übersprungen (kein DICOM/Fehler): {failed} · "
              "keine Patientendaten ausgegeben · kein Netzwerk")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
