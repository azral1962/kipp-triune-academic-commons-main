#!/usr/bin/env python3
"""Validate student progress across Stages 0-3 of Triune Academic Capstone.

Uses Python standard library only. Checks privacy (.gitignore), required files,
unfilled placeholders, YAML version tags, Jupyter notebook integrity, and
Stage 3 academic-integrity minimums without modifying any student file.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PLACEHOLDER_RE = re.compile(r"\[ISI[^\]]*\]|\{\{[A-Z_]+\}\}")


def count_placeholders(text: str) -> int:
    return len(PLACEHOLDER_RE.findall(text))


def check_gitignore(root: Path) -> bool:
    gi = root / ".gitignore"
    if not gi.is_file():
        return False
    lines = [ln.strip() for ln in gi.read_text(encoding="utf-8").splitlines()]
    return any(ln in {"personal/", "personal", "/personal/", "/personal"} for ln in lines)


def check_file(
    base: Path,
    rel: str,
    errors: list[str],
    warnings: list[str],
    *,
    strict_placeholders: bool = True,
    expected_version: str | None = None,
) -> str | None:
    path = base / rel
    if not path.is_file():
        errors.append(f"Berkas tidak ditemukan: {rel}")
        return None
    text = path.read_text(encoding="utf-8")
    if len(text.strip()) < 40:
        errors.append(f"Berkas terlalu singkat/kosong: {rel}")
    ph = count_placeholders(text)
    if ph > 0:
        msg = f"{rel}: masih terdapat {ph} placeholder ([ISI...] / {{{{...}}}})"
        if strict_placeholders:
            errors.append(msg)
        else:
            warnings.append(msg)
    if expected_version:
        if not re.search(
            r'^version:\s*["\']?' + re.escape(expected_version) + r'["\']?\s*$',
            text,
            re.M,
        ):
            warnings.append(
                f'{rel}: field YAML `version` disarankan bernilai "{expected_version}"'
            )
    return text


def check_notebook(base: Path, rel: str, errors: list[str], warnings: list[str]) -> None:
    path = base / rel
    if not path.is_file():
        errors.append(f"Notebook tidak ditemukan: {rel}")
        return
    try:
        nb = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{rel}: format JSON notebook tidak valid ({exc})")
        return
    cells = nb.get("cells", [])
    code_cells = [c for c in cells if c.get("cell_type") == "code"]
    if not code_cells:
        errors.append(f"{rel}: tidak memiliki sel kode Python")
        return
    executed = [c for c in code_cells if c.get("execution_count") is not None]
    if not executed:
        warnings.append(
            f"{rel}: belum ada sel kode yang dieksekusi (jalankan Restart & Run All)"
        )
    all_src = "\n".join("".join(c.get("source", [])) for c in code_cells)
    if "placeholder data" in all_src.lower():
        warnings.append(f"{rel}: masih berisi kode template awal placeholder")


def run_stage_checks(base: Path, stage: int) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    if stage == 0:
        if not check_gitignore(ROOT):
            errors.append(".gitignore belum mengecualikan folder `personal/`")
        check_file(base, "brief-pudal.md", errors, warnings, strict_placeholders=True)
        ctx_dir = base.parent / "00-personal-context"
        if not ctx_dir.is_dir():
            warnings.append("Folder `personal/00-personal-context/` belum dibuat")

    elif stage == 1:
        outline_txt = check_file(
            base,
            "stage-1-draft-awal/outline-v0.0.md",
            errors,
            warnings,
            strict_placeholders=True,
        )
        if outline_txt and not re.search(r"\[[xX]\]\s*Disetujui", outline_txt):
            warnings.append(
                "stage-1-draft-awal/outline-v0.0.md: centang status persetujuan mahasiswa (`[x] Disetujui`) sebelum menyusun draft-v0.1.qmd"
            )
        check_file(
            base,
            "stage-1-draft-awal/draft-v0.1.qmd",
            errors,
            warnings,
            strict_placeholders=False,
            expected_version="v0.1-draft",
        )
        check_file(
            base,
            "stage-1-draft-awal/stage-1-log.md",
            errors,
            warnings,
            strict_placeholders=True,
        )

    elif stage == 2:
        for rel in [
            "stage-2-draft-khusus/t06-problem-decision.md",
            "stage-2-draft-khusus/t01-concept-mastery.md",
            "stage-2-draft-khusus/t02-literature-matrix.md",
            "stage-2-draft-khusus/t03-argument-outline.md",
            "stage-2-draft-khusus/stage-2-enhancement.md",
        ]:
            check_file(base, rel, errors, warnings, strict_placeholders=True)
        check_notebook(base, "stage-2-draft-khusus/t04-analysis.ipynb", errors, warnings)
        vis_dir = base / "stage-2-draft-khusus" / "t05-visuals-taida"
        if not vis_dir.is_dir():
            errors.append("Folder tidak ditemukan: stage-2-draft-khusus/t05-visuals-taida/")
        else:
            assets = [p for p in vis_dir.iterdir() if p.is_file() and p.name != "README.md"]
            if not assets:
                warnings.append(
                    "stage-2-draft-khusus/t05-visuals-taida/: belum ada file visual/grafik selain README.md"
                )
        check_file(
            base,
            "stage-2-draft-khusus/draft-v0.2.qmd",
            errors,
            warnings,
            strict_placeholders=False,
            expected_version="v0.2-enhanced",
        )

    elif stage == 3:
        final_txt = check_file(
            base,
            "stage-3-final-result/karya-final-v1.0.qmd",
            errors,
            warnings,
            strict_placeholders=True,
            expected_version="v1.0-final",
        )
        if final_txt and "[PERLU VERIFIKASI" in final_txt:
            errors.append(
                "stage-3-final-result/karya-final-v1.0.qmd: masih ada penanda [PERLU VERIFIKASI...]"
            )
        check_file(
            base,
            "stage-3-final-result/presentasi-taida.qmd",
            errors,
            warnings,
            strict_placeholders=True,
        )
        delta_txt = check_file(
            base,
            "stage-3-final-result/delta-triune.md",
            errors,
            warnings,
            strict_placeholders=True,
        )
        if delta_txt:
            findings = re.findall(r"Temuan\s*#\d+", delta_txt)
            if len(findings) < 3:
                warnings.append(
                    "stage-3-final-result/delta-triune.md: pastikan minimal 3 koreksi kesalahan AI terdokumentasi"
                )
        ledger_txt = check_file(
            base,
            "evidence/ai-ledger.md",
            errors,
            warnings,
            strict_placeholders=True,
        )
        if ledger_txt:
            verified_count = len(re.findall(r"\[[xX]\]\s*Terverifikasi", ledger_txt))
            if verified_count < 5:
                warnings.append(
                    f"evidence/ai-ledger.md: baru {verified_count}/5 sumber primer berstatus `[x] Terverifikasi`"
                )
            # Estimate reflection word count after heading section 3
            m = re.search(r"##\s*3\..*?\n(.*)", ledger_txt, re.S)
            if m:
                words = re.findall(r"\b\w+\b", m.group(1))
                if len(words) < 350:
                    warnings.append(
                        f"evidence/ai-ledger.md: bagian refleksi mandiri (Bagian 3) baru ~{len(words)} kata (target 400-600 kata)"
                    )

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Periksa kelengkapan dan kualitas Proyek Pamungkas Individual (Tahap 0-3)."
    )
    parser.add_argument(
        "--base-dir",
        default="personal/capstone",
        help="Path folder capstone relatif dari akar repo (default: personal/capstone)",
    )
    parser.add_argument(
        "--stage",
        choices=["all", "0", "1", "2", "3"],
        default="all",
        help="Tahap yang diperiksa (default: all)",
    )
    args = parser.parse_args()

    base = Path(args.base_dir)
    if not base.is_absolute():
        base = ROOT / base

    if not base.is_dir():
        print(f"BELUM DIINISIALISASI: folder {base} tidak ditemukan.")
        print(
            'Jalankan terlebih dahulu:\n'
            '  python scripts/init_personal_capstone.py --name "Nama" --nim "NIM" --topic "Topik"'
        )
        return 1

    stages = [0, 1, 2, 3] if args.stage == "all" else [int(args.stage)]
    total_errors = 0
    total_warnings = 0

    print(f"Audit Proyek Pamungkas: {base}")
    print("=" * 60)
    for st in stages:
        errs, warns = run_stage_checks(base, st)
        total_errors += len(errs)
        total_warnings += len(warns)
        status = "PASS" if not errs else "BELUM LENGKAP"
        print(f"[Tahap {st}] {status} ({len(errs)} error, {len(warns)} peringatan)")
        for e in errs:
            print(f"  ERROR   : {e}")
        for w in warns:
            print(f"  CATATAN : {w}")

    print("=" * 60)
    if total_errors == 0:
        print(f"RINGKASAN: Lulus pemeriksaan tahap terpilih ({total_warnings} catatan penyempurnaan).")
        return 0
    print(f"RINGKASAN: Ditemukan {total_errors} error dan {total_warnings} catatan.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
