#!/usr/bin/env python3
"""Export finished Individual UAS (Paper + Presentation, HTML & PDF) from
`personal/capstone/` in Academic Commons to `portfolio/UAS/` in a student's
weekly portal repository (`kipp-students`).

Uses only Python standard library modules (+ Quarto CLI for PDF rendering).
Preserves existing team-evidence pages (`01`..`04`) in `portfolio/UAS/`.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PLACEHOLDER_RE = re.compile(r"\[ISI[^\]]*\]|\{\{[A-Z_]+\}\}")
UNVERIFIED_RE = re.compile(r"\[PERLU VERIFIKASI[^\]]*\]", re.IGNORECASE)
SECRET_PATTERNS = [
    ("OpenAI/API key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("GitHub PAT", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Private Key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]

INDIVIDUAL_MARKER_START = "<!-- BEGIN KARYA INDIVIDUAL UAS -->"
INDIVIDUAL_MARKER_END = "<!-- END KARYA INDIVIDUAL UAS -->"


def validate_source(path: Path, label: str) -> list[str]:
    errors: list[str] = []
    if not path.is_file():
        return [f"{label}: berkas tidak ditemukan ({path})"]
    text = path.read_text(encoding="utf-8")
    if len(text.strip()) < 80:
        errors.append(f"{label}: isi terlalu singkat/kosong")
    unverified = UNVERIFIED_RE.findall(text)
    if unverified:
        errors.append(
            f"{label}: masih terdapat {len(unverified)} penanda [PERLU VERIFIKASI ...]"
        )
    placeholders = PLACEHOLDER_RE.findall(text)
    if placeholders:
        errors.append(
            f"{label}: masih terdapat {len(placeholders)} placeholder ([ISI...] / {{{{...}}}})"
        )
    for secret_name, pat in SECRET_PATTERNS:
        if pat.search(text):
            errors.append(f"{label}: terdeteksi potensi kredensial/rahasia ({secret_name})")
    return errors


def rewrite_for_portal(text: str, *, mode: str) -> str:
    """Adapt exported QMD for the student's Quarto HTML/Reveal.js portal.

    - Rewrites relative figure paths from `../stage-2-draft-khusus/t05-visuals-taida/`
      to `figures/`.
    - Strips the `typst:` format sub-block so `quarto render` in `kipp-students`
      renders only HTML (paper) or Reveal.js (presentation), while PDFs live in `bukti/`.
    """
    text = text.replace("../stage-2-draft-khusus/t05-visuals-taida/", "figures/")
    text = text.replace("stage-2-draft-khusus/t05-visuals-taida/", "figures/")

    # Split YAML front matter and body
    if not text.startswith("---"):
        return text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return text
    yaml_lines = parts[1].splitlines()
    body = parts[2]

    # Remove `typst:` sub-block inside `format:` (indented by 2 spaces)
    cleaned_yaml: list[str] = []
    skipping_typst = False
    for line in yaml_lines:
        if re.match(r"^  typst\s*:", line):
            skipping_typst = True
            continue
        if skipping_typst:
            # Stop skipping when indentation returns to <= 2 spaces (non-blank)
            if line.strip() and not line.startswith("    "):
                skipping_typst = False
            else:
                continue
        cleaned_yaml.append(line)

    # Ensure mode-appropriate format is present if front matter had no format block
    yaml_block = "\n".join(cleaned_yaml).strip("\n")
    if not re.search(r"^format\s*:", yaml_block, re.M):
        if mode == "paper":
            yaml_block += "\nformat:\n  html:\n    toc: true\n    number-sections: true"
        elif mode == "presentasi":
            yaml_block += "\nformat:\n  revealjs:\n    slide-number: true\n    transition: fade"

    return f"---\n{yaml_block}\n---{body}"


def render_typst_pdf(src_qmd: Path, out_pdf: Path, dry_run: bool) -> bool:
    if dry_run:
        print(f"  [dry-run] quarto render {src_qmd} --to typst -> {out_pdf}")
        return True

    quarto_bin = shutil.which("quarto")
    if not quarto_bin:
        print(
            "  PERINGATAN: `quarto` tidak ditemukan di PATH; render PDF dilewati.",
            file=sys.stderr,
        )
        return False

    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="kipp_uas_pdf_") as tmpdir:
        tmp_dir = Path(tmpdir)
        cmd = [
            quarto_bin,
            "render",
            str(src_qmd),
            "--to",
            "typst",
            "--output-dir",
            str(tmp_dir),
            "--output",
            out_pdf.name,
        ]
        result = subprocess.run(
            cmd,
            cwd=str(src_qmd.parent),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if result.returncode != 0:
            print(f"  ERROR render PDF ({src_qmd.name}):", file=sys.stderr)
            if result.stderr:
                print(result.stderr.strip(), file=sys.stderr)
            elif result.stdout:
                print(result.stdout.strip(), file=sys.stderr)
            return False

        generated = tmp_dir / out_pdf.name
        if not generated.is_file():
            # Quarto occasionally writes to src_qmd.parent when --output-dir is ignored
            fallback = src_qmd.parent / out_pdf.name
            if fallback.is_file():
                generated = fallback
            else:
                print(
                    f"  ERROR: PDF tidak ditemukan setelah render ({out_pdf.name}).",
                    file=sys.stderr,
                )
                return False

        shutil.copy2(generated, out_pdf)
        if generated.parent == src_qmd.parent:
            generated.unlink(missing_ok=True)
        print(f"  PDF berhasil dirender: {out_pdf}")
        return True


def build_individual_section(include_lampiran: bool) -> str:
    lines = [
        INDIVIDUAL_MARKER_START,
        "## Karya Individual — Proyek Pamungkas UAS",
        "",
        "| Keluaran | Format HTML (Web) | Format PDF (Unduh) |",
        "|---|---|---|",
        "| **Paper Ilmiah (5 Bagian TAIDA)** | [Buka paper.qmd](paper.qmd) | [Unduh paper.pdf](bukti/paper.pdf) |",
        "| **Presentasi 5 Menit (TAIDA)** | [Buka presentasi.qmd](presentasi.qmd) | [Unduh presentasi.pdf](bukti/presentasi.pdf) |",
    ]
    if include_lampiran:
        lines.extend(
            [
                "",
                "**Lampiran proses opsional:** "
                "[delta-triune.md](bukti/delta-triune.md) · "
                "[ai-ledger.md](bukti/ai-ledger.md) · "
                "[t04-analysis.ipynb](bukti/t04-analysis.ipynb)",
            ]
        )
    lines.append(INDIVIDUAL_MARKER_END)
    return "\n".join(lines)


def update_portal_index(index_path: Path, include_lampiran: bool, dry_run: bool) -> None:
    section = build_individual_section(include_lampiran)
    if not index_path.is_file():
        content = (
            '---\n'
            'title: "Portfolio UAS — KIPP Triune Academic Commons"\n'
            'status: "Draft"\n'
            '---\n\n'
            f"{section}\n\n"
            "## Bukti Proyek Tim (Collective Intelligence)\n\n"
            "- [Penugasan dan Kontribusi](01-penugasan-kontribusi.qmd)\n"
            "- [Review, Uji Pengguna, dan Revisi](02-review-dan-uji.qmd)\n"
            "- [Showcase dan Hasil](03-showcase.qmd)\n"
            "- [Refleksi Individual](04-refleksi-individual.qmd)\n"
        )
        if dry_run:
            print(f"  [dry-run] buat {index_path}")
        else:
            index_path.write_text(content, encoding="utf-8")
            print(f"  Dibuat: {index_path}")
        return

    existing = index_path.read_text(encoding="utf-8")
    if INDIVIDUAL_MARKER_START in existing and INDIVIDUAL_MARKER_END in existing:
        updated = re.sub(
            re.escape(INDIVIDUAL_MARKER_START) + r".*?" + re.escape(INDIVIDUAL_MARKER_END),
            section,
            existing,
            flags=re.S,
        )
    elif "paper.qmd" in existing and "presentasi.qmd" in existing:
        # Portal already uses the updated template layout; leave student edits untouched
        print(f"  Dilewati (sudah memuat tautan karya individual): {index_path}")
        return
    else:
        # Legacy portal index.qmd: insert Individual section right after YAML front matter
        if existing.startswith("---"):
            parts = existing.split("---", 2)
            if len(parts) == 3:
                updated = f"---{parts[1]}---\n\n{section}\n\n---\n{parts[2].lstrip()}"
            else:
                updated = f"{section}\n\n{existing}"
        else:
            updated = f"{section}\n\n{existing}"

    if dry_run:
        print(f"  [dry-run] perbarui {index_path} (tetap menjaga tautan bukti proyek tim)")
    else:
        index_path.write_text(updated, encoding="utf-8")
        print(f"  Diperbarui (bukti proyek tim tetap terjaga): {index_path}")


def copy_figures(capstone_dir: Path, target_figures: Path, dry_run: bool) -> int:
    sources = [
        capstone_dir / "stage-2-draft-khusus" / "t05-visuals-taida",
        capstone_dir / "stage-3-final-result" / "figures",
    ]
    copied = 0
    for src_dir in sources:
        if not src_dir.is_dir():
            continue
        for item in src_dir.iterdir():
            if not item.is_file() or item.name.lower() == "readme.md":
                continue
            dest = target_figures / item.name
            if dry_run:
                print(f"  [dry-run] salin visual {item} -> {dest}")
            else:
                target_figures.mkdir(parents=True, exist_ok=True)
                shutil.copy2(item, dest)
            copied += 1
    return copied


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Ekspor hasil akhir Proyek Pamungkas UAS (HTML & PDF) ke portfolio/UAS/ pada portal mingguan mahasiswa."
    )
    parser.add_argument(
        "--portal",
        required=True,
        help="Path ke folder akar repositori portal mingguan mahasiswa (mis. ../kipp-students)",
    )
    parser.add_argument(
        "--capstone-dir",
        default="personal/capstone",
        help="Path ruang kerja capstone relatif dari akar repo commons (default: personal/capstone)",
    )
    parser.add_argument(
        "--include-lampiran",
        action="store_true",
        help="(Opsional) Ikut menyalin delta-triune.md, ai-ledger.md, dan t04-analysis.ipynb ke portfolio/UAS/bukti/",
    )
    parser.add_argument(
        "--skip-pdf",
        action="store_true",
        help="Lewati render PDF via Quarto/Typst (hanya salin berkas QMD dan visual)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Tetap ekspor meskipun masih ada placeholder atau penanda verifikasi",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Simulasikan proses ekspor tanpa menulis berkas ke portal",
    )
    args = parser.parse_args()

    capstone_dir = Path(args.capstone_dir)
    if not capstone_dir.is_absolute():
        capstone_dir = ROOT / capstone_dir

    portal_root = Path(args.portal).expanduser().resolve()
    if not portal_root.is_dir():
        print(f"ERROR: Folder portal tidak ditemukan: {portal_root}", file=sys.stderr)
        return 1

    stage3 = capstone_dir / "stage-3-final-result"
    src_paper = stage3 / "karya-final-v1.0.qmd"
    src_slides = stage3 / "presentasi-taida.qmd"

    print("1. Memeriksa kesiapan berkas final Tahap 3...")
    errors = validate_source(src_paper, "karya-final-v1.0.qmd")
    errors.extend(validate_source(src_slides, "presentasi-taida.qmd"))
    if errors:
        for err in errors:
            print(f"  ERROR: {err}", file=sys.stderr)
        if not args.force:
            print(
                "\nEkspor dibatalkan. Selesaikan pemeriksaan di atas terlebih dahulu "
                "(atau jalankan dengan --force hanya untuk uji coba).",
                file=sys.stderr,
            )
            return 1
        print("  PERINGATAN: Melanjutkan ekspor karena --force aktif.", file=sys.stderr)
    else:
        print("  PASS: Paper dan presentasi bebas placeholder, penanda verifikasi, dan kredensial.")

    target_uas = portal_root / "portfolio" / "UAS"
    target_bukti = target_uas / "bukti"
    target_figures = target_uas / "figures"

    if not args.dry_run:
        target_uas.mkdir(parents=True, exist_ok=True)
        target_bukti.mkdir(parents=True, exist_ok=True)

    print(f"\n2. Menyalin berkas HTML/Reveal.js ke {target_uas}...")
    paper_portal_txt = rewrite_for_portal(src_paper.read_text(encoding="utf-8"), mode="paper")
    slides_portal_txt = rewrite_for_portal(src_slides.read_text(encoding="utf-8"), mode="presentasi")

    if args.dry_run:
        print(f"  [dry-run] tulis {target_uas / 'paper.qmd'}")
        print(f"  [dry-run] tulis {target_uas / 'presentasi.qmd'}")
    else:
        (target_uas / "paper.qmd").write_text(paper_portal_txt, encoding="utf-8")
        (target_uas / "presentasi.qmd").write_text(slides_portal_txt, encoding="utf-8")
        print(f"  Disalin: {target_uas / 'paper.qmd'}")
        print(f"  Disalin: {target_uas / 'presentasi.qmd'}")

    fig_count = copy_figures(capstone_dir, target_figures, args.dry_run)
    print(f"  Aset visual disalin ke figures/: {fig_count} berkas")

    if not args.skip_pdf:
        print(f"\n3. Merender PDF (Quarto/Typst) ke {target_bukti}...")
        ok_paper = render_typst_pdf(src_paper, target_bukti / "paper.pdf", args.dry_run)
        ok_slides = render_typst_pdf(src_slides, target_bukti / "presentasi.pdf", args.dry_run)
        if not (ok_paper and ok_slides):
            print(
                "  PERINGATAN: Salah satu PDF gagal dirender. Periksa pesan error Quarto di atas.",
                file=sys.stderr,
            )
    else:
        print("\n3. Render PDF dilewati (--skip-pdf).")

    if args.include_lampiran:
        print(f"\n4. Menyalin lampiran proses opsional ke {target_bukti}...")
        lampiran_files = [
            stage3 / "delta-triune.md",
            capstone_dir / "evidence" / "ai-ledger.md",
            capstone_dir / "stage-2-draft-khusus" / "t04-analysis.ipynb",
        ]
        for lf in lampiran_files:
            if lf.is_file():
                dest = target_bukti / lf.name
                if args.dry_run:
                    print(f"  [dry-run] salin {lf} -> {dest}")
                else:
                    shutil.copy2(lf, dest)
                    print(f"  Disalin: {dest}")
            else:
                print(f"  Dilewati (tidak ditemukan): {lf}")

    print("\n5. Memperbarui portfolio/UAS/index.qmd...")
    update_portal_index(target_uas / "index.qmd", args.include_lampiran, args.dry_run)

    print("\nSelesai! Langkah selanjutnya di portal mingguan Anda:")
    print(f"  1. cd \"{portal_root}\"")
    print("  2. quarto render")
    print("  3. Periksa tampilan HTML (paper & presentasi) dan tautan PDF di portfolio/UAS/")
    print('  4. Ubah `status: "Siap dinilai"` di portfolio/UAS/index.qmd')
    print("  5. git add portfolio/UAS docs && git commit -m \"Submit UAS\" && git push")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
