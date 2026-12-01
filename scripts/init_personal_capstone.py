#!/usr/bin/env python3
"""Initialize the local Personal Intelligence workspace for the Triune Academic Capstone.

Uses only Python standard library modules. Creates `personal/00-personal-context/`
and `personal/capstone/` (gitignored) from `templates/capstone/` without overwriting
existing student files unless `--force` is passed.
"""
import argparse
import datetime
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = ROOT / "templates" / "capstone"

STAGE2_STUBS = {
    "t06-problem-decision.md": (
        "# Enhancemen Tema 06 — Problem Solving (`v0.2`)\n\n"
        "- **Artefak CI rujukan:** `P-P01`, `P-P02`, `S-P01`, `S-P02`\n"
        "- **Topik:** {{TOPIK}}\n\n"
        "## Problem Framing & Akar Masalah\n[ISI]\n\n"
        "## Alternatif Solusi, Decision Matrix, & Risiko\n[ISI]\n"
    ),
    "t01-concept-mastery.md": (
        "# Enhancemen Tema 01 — AI for Learning (`v0.2`)\n\n"
        "- **Artefak CI rujukan:** `P-L01`, `P-L02`, `S-L01`, `S-L02`\n"
        "- **Topik:** {{TOPIK}}\n\n"
        "## Sesi Socratic Tutor & Konsep Kunci\n[ISI]\n\n"
        "## Uji Pemahaman & Miskonsepsi yang Diperbaiki\n[ISI]\n"
    ),
    "t02-literature-matrix.md": (
        "# Enhancemen Tema 02 — Literature Research (`v0.2`)\n\n"
        "- **Artefak CI rujukan:** `P-R01`, `P-R02`, `S-R01`, `S-R02`\n"
        "- **Topik:** {{TOPIK}}\n\n"
        "## Matriks Perbandingan >=5 Paper\n[ISI]\n\n"
        "## Identifikasi Research Gap\n[ISI]\n"
    ),
    "t03-argument-outline.md": (
        "# Enhancemen Tema 03 — Academic Writing (`v0.2`)\n\n"
        "- **Artefak CI rujukan:** `P-W01`, `P-W02`, `S-W01`, `S-W02`\n"
        "- **Topik:** {{TOPIK}}\n\n"
        "## Outline Terstruktur & Peta Argumen\n[ISI]\n\n"
        "## Kritik Koherensi, Sitasi, & Revisi\n[ISI]\n"
    ),
}


def make_notebook(topic: str, name: str, nim: str) -> str:
    nb = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    f"# Enhancemen Tema 04 — Coding & Data Analysis (`v0.2`)\n\n",
                    f"- **Penulis:** {name} ({nim})\n",
                    f"- **Topik:** {topic}\n",
                    "- **Artefak CI rujukan:** `P-C01`, `P-C02`, `S-C01`, `S-C02`\n\n",
                    "Catat asal/izin dataset, langkah pembersihan data, analisis Pandas/Matplotlib, "
                    "dan uji verifikasi sebelum memasukkan angka/grafik ke `draft-v0.2.qmd` dan `karya-final-v1.0.qmd`.\n",
                ],
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Ganti dengan analisis dataset terbuka/sintetis berizin Anda\n",
                    "import pandas as pd\n",
                    "import matplotlib.pyplot as plt\n\n",
                    "# Contoh pemeriksaan lingkungan & placeholder data\n",
                    "print('Notebook siap digunakan untuk analisis Tema 04.')\n",
                ],
            },
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {
                "name": "python",
                "version": "3.10",
            },
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    return json.dumps(nb, ensure_ascii=False, indent=2) + "\n"


def check_gitignore() -> bool:
    gitignore = ROOT / ".gitignore"
    if not gitignore.is_file():
        return False
    lines = [line.strip() for line in gitignore.read_text(encoding="utf-8").splitlines()]
    return any(line in {"personal/", "personal", "/personal/", "/personal"} for line in lines)


def render_placeholders(text: str, mapping: dict[str, str]) -> str:
    for key, value in mapping.items():
        text = text.replace(key, value)
    return text


def write_safe(path: Path, content: str, force: bool, stats: dict[str, int]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and not force:
        stats["skipped"] += 1
        return
    path.write_text(content, encoding="utf-8")
    stats["written"] += 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Siapkan ruang kerja lokal Personal Intelligence untuk Triune Academic Capstone."
    )
    parser.add_argument("--name", default="[ISI NAMA]", help="Nama lengkap mahasiswa")
    parser.add_argument("--nim", default="[ISI NIM]", help="NIM mahasiswa")
    parser.add_argument("--topic", default="[ISI JUDUL TOPIK CAPSTONE]", help="Topik karya pamungkas")
    parser.add_argument(
        "--base-dir",
        default="personal",
        help="Folder dasar privat relatif dari akar repo (default: personal)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Timpa berkas yang sudah ada (hati-hati: perubahan lama akan tertimpa)",
    )
    args = parser.parse_args()

    if not TEMPLATE_DIR.is_dir():
        print(f"ERROR: folder template tidak ditemukan: {TEMPLATE_DIR}", file=sys.stderr)
        return 1

    base_dir = Path(args.base_dir)
    if not base_dir.is_absolute():
        base_dir = ROOT / base_dir

    if base_dir.resolve() == (ROOT / "personal").resolve() and not check_gitignore():
        print(
            "PERINGATAN: `personal/` tidak ditemukan di `.gitignore`. "
            "Tambahkan `personal/` ke `.gitignore` agar berkas pribadi tidak ikut ter-commit.",
            file=sys.stderr,
        )

    today = datetime.date.today().isoformat()
    mapping = {
        "{{NAMA}}": args.name,
        "{{NIM}}": args.nim,
        "{{TOPIK}}": args.topic,
        "{{TANGGAL}}": today,
    }

    context_dir = base_dir / "00-personal-context"
    capstone_dir = base_dir / "capstone"
    stage1_dir = capstone_dir / "stage-1-draft-awal"
    stage2_dir = capstone_dir / "stage-2-draft-khusus"
    stage3_dir = capstone_dir / "stage-3-final-result"
    evidence_dir = capstone_dir / "evidence"
    visuals_dir = stage2_dir / "t05-visuals-taida"

    stats = {"written": 0, "skipped": 0}

    # Personal context README
    write_safe(
        context_dir / "README.md",
        render_placeholders(
            "# Personal Intelligence Context — {{NAMA}} ({{NIM}})\n\n"
            "Simpan di sini catatan pribadi, profil belajar awal ($A$), ringkasan wawancara teranonimkan, "
            "dan dataset lokal berizin yang menjadi bahan **Personal Intelligence** untuk Tahap 3.\n\n"
            "Folder `personal/` dikecualikan di `.gitignore` sehingga tetap privat di komputer Anda.\n",
            mapping,
        ),
        args.force,
        stats,
    )

    # Local quick-start guide
    write_safe(
        capstone_dir / "README.md",
        render_placeholders(
            "# Ruang Kerja Triune Academic Capstone\n\n"
            "- **Penulis:** {{NAMA}} ({{NIM}})\n"
            "- **Topik:** {{TOPIK}}\n"
            "- **Dibuat:** {{TANGGAL}}\n\n"
            "## Alur Produksi Triune\n"
            "1. **Tahap 0:** Isi `brief-pudal.md` (kondisi awal $A$ → target $B$).\n"
            "2. **Tahap 1 (`stage-1-draft-awal/`):**\n"
            "   - **Fase 1A:** Susun dan setujui `outline-v0.0.md` (target audiens, pertanyaan penelitian, alur 6 langkah TAIDA, rencana grafik).\n"
            "   - **Fase 1B:** Gunakan AI + artefak CI (`topics/`, `learning-paths/`) untuk mengisi `draft-v0.1.qmd` (struktur 5 bagian ilmiah) dan mencatat audit kelemahan di `stage-1-log.md`.\n"
            "3. **Tahap 2 (`stage-2-draft-khusus/`):** Gunakan prompt & skill khusus per tema CI untuk "
            "memperdalam 6 aspek (`t06`, `t01`, `t02`, `t04`, `t05`, `t03`), lalu gabungkan ke `draft-v0.2.qmd`.\n"
            "4. **Tahap 3 (`stage-3-final-result/`):** Sempurnakan secara mandiri dengan Personal Intelligence "
            "menjadi `karya-final-v1.0.qmd` dan `presentasi-taida.qmd`, catat evolusi di `delta-triune.md`, "
            "dan lengkapi `evidence/ai-ledger.md`.\n"
            "5. **Tahap 4 (Ekspor ke Portal Mingguan):** Jalankan `python scripts/export_uas.py --portal \"<path-portal>\"` "
            "untuk merender PDF dan menyalin hasil akhir ke `portfolio/UAS/`.\n\n"
            "Lihat panduan lengkap pada `docs/uas.qmd` dan `docs/individual-capstone.qmd` di akar repositori.\n",
            mapping,
        ),
        args.force,
        stats,
    )

    # Copy and render core templates
    def load_tpl(name: str) -> str:
        return render_placeholders((TEMPLATE_DIR / name).read_text(encoding="utf-8"), mapping)

    write_safe(capstone_dir / "brief-pudal.md", load_tpl("brief-pudal.md"), args.force, stats)

    write_safe(stage1_dir / "outline-v0.0.md", load_tpl("outline.md"), args.force, stats)
    karya_tpl = load_tpl("karya-final.qmd")
    write_safe(stage1_dir / "draft-v0.1.qmd", karya_tpl, args.force, stats)
    write_safe(stage1_dir / "stage-1-log.md", load_tpl("stage-1-log.md"), args.force, stats)

    write_safe(stage2_dir / "stage-2-enhancement.md", load_tpl("stage-2-enhancement.md"), args.force, stats)
    for stub_name, stub_body in STAGE2_STUBS.items():
        write_safe(stage2_dir / stub_name, render_placeholders(stub_body, mapping), args.force, stats)
    write_safe(
        stage2_dir / "t04-analysis.ipynb",
        make_notebook(args.topic, args.name, args.nim),
        args.force,
        stats,
    )
    write_safe(
        visuals_dir / "README.md",
        render_placeholders(
            "# Aset Visual & TAIDA (`v0.2` — Tema 05)\n\n"
            "Simpan di folder ini grafik hasil `t04-analysis.ipynb`, diagram konsep, dan infografik ringkas "
            "untuk topik **{{TOPIK}}**. Pastikan setiap grafik mencantumkan satuan, sumber data, dan skala sumbu yang jujur.\n",
            mapping,
        ),
        args.force,
        stats,
    )
    write_safe(
        stage2_dir / "draft-v0.2.qmd",
        karya_tpl.replace('version: "v0.1-draft"', 'version: "v0.2-enhanced"'),
        args.force,
        stats,
    )

    write_safe(
        stage3_dir / "karya-final-v1.0.qmd",
        karya_tpl.replace('version: "v0.1-draft"', 'version: "v1.0-final"'),
        args.force,
        stats,
    )
    write_safe(stage3_dir / "presentasi-taida.qmd", load_tpl("presentasi-taida.qmd"), args.force, stats)
    write_safe(stage3_dir / "delta-triune.md", load_tpl("delta-triune.md"), args.force, stats)

    write_safe(evidence_dir / "ai-ledger.md", load_tpl("ai-ledger.md"), args.force, stats)

    print(f"Ruang kerja Personal Intelligence siap di: {capstone_dir}")
    print(f"Berkas dibuat: {stats['written']} | Dilewati (sudah ada): {stats['skipped']}")
    if stats["skipped"] > 0 and not args.force:
        print("Gunakan --force hanya jika Anda sengaja ingin menimpa berkas yang sudah ada.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
