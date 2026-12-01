"""Dynamic Antigravity workflow for Proyek Pamungkas Individual (Stage 2).

Dijalankan melalui tool `run_workflow` dengan `ScriptPath` menunjuk ke berkas ini.
Mengorkestrasi Tahap 2 (v0.1 + Prompt & Skill Khusus CI -> draft-v0.2.qmd) lintas
6 tema secara terstruktur tanpa menyentuh Tahap 3 (ranah Personal Intelligence).

Opsional `Args`:
- capstone_dir (str): path relatif dari akar repo (default: "personal/capstone")
- context_dir (str): path relatif konteks pribadi (default: "personal/00-personal-context")
- model (str): tier model agen ("inherit", "flash", "pro"; default: "inherit")
- themes (list[str]): subset tema yang dijalankan, mis. ["06","01","02","04","05","03"]
"""
from pathlib import Path

capstone_dir = args.get("capstone_dir", "personal/capstone")
context_dir = args.get("context_dir", "personal/00-personal-context")
model_tier = args.get("model", "inherit")
selected_themes = set(args.get("themes", ["06", "01", "02", "04", "05", "03"]))

root = Path(WORKSPACES[0]) if WORKSPACES else Path.cwd()
cpath = root / capstone_dir
brief_path = f"{capstone_dir}/brief-pudal.md"
outline_path = f"{capstone_dir}/stage-1-draft-awal/outline-v0.0.md"
v01_path = f"{capstone_dir}/stage-1-draft-awal/draft-v0.1.qmd"
s1_log_path = f"{capstone_dir}/stage-1-draft-awal/stage-1-log.md"
stage2_dir = f"{capstone_dir}/stage-2-draft-khusus"
ledger_path = f"{capstone_dir}/evidence/ai-ledger.md"

for required in [brief_path, v01_path, s1_log_path]:
    if not (root / required).is_file():
        raise FileNotFoundError(
            f"Prasyarat Tahap 2 belum tersedia: {required}. Selesaikan Fase 0 dan Fase 1 terlebih dahulu."
        )

SUMMARY_SCHEMA = {
    "type": "object",
    "properties": {
        "theme": {"type": "string"},
        "output_path": {"type": "string"},
        "ci_artifacts_used": {"type": "array", "items": {"type": "string"}},
        "key_enhancements": {"type": "array", "items": {"type": "string"}},
        "verification_needed_in_stage3": {"type": "array", "items": {"type": "string"}},
    },
    "required": [
        "theme",
        "output_path",
        "ci_artifacts_used",
        "key_enhancements",
        "verification_needed_in_stage3",
    ],
}

CORE_THEMES = [
    {
        "code": "06",
        "name": "Academic Problem Solving",
        "role": "Tema 06 Problem Solving",
        "output": f"{stage2_dir}/t06-problem-decision.md",
        "artifacts": [
            "topics/06-academic-problem-solving/02-skills/06-02-01-s-p01.qmd",
            "topics/06-academic-problem-solving/02-skills/06-02-02-s-p02.qmd",
            "topics/06-academic-problem-solving/03-ai-prompts/06-03-01-p-p01.qmd",
            "topics/06-academic-problem-solving/03-ai-prompts/06-03-02-p-p02.qmd",
        ],
        "instructions": (
            "Pertajam problem framing (kondisi A -> target B), analisis akar masalah, "
            "minimal 3 alternatif solusi, weighted decision matrix dengan uji sensitivitas "
            "bobot, serta analisis risiko/premortem. Tulis hasil lengkap ke berkas target."
        ),
    },
    {
        "code": "01",
        "name": "AI for Learning",
        "role": "Tema 01 AI for Learning",
        "output": f"{stage2_dir}/t01-concept-mastery.md",
        "artifacts": [
            "topics/01-ai-learning/02-skills/01-02-01-s-l01.qmd",
            "topics/01-ai-learning/02-skills/01-02-02-s-l02.qmd",
            "topics/01-ai-learning/03-ai-prompts/01-03-01-p-l01.qmd",
            "topics/01-ai-learning/03-ai-prompts/01-03-02-p-l02.qmd",
        ],
        "instructions": (
            "Terapkan pendekatan Socratic AI Tutor & Penguji Pemahaman untuk membedah "
            "konsep-konsep inti topik, membuat peta konsep Mermaid, merumuskan minimal 2 "
            "miskonsepsi umum beserta koreksinya, dan menyusun 3-5 pertanyaan uji mandiri "
            "tanpa AI (O_L) yang akan dijawab mahasiswa di Tahap 3."
        ),
    },
    {
        "code": "02",
        "name": "Literature Research",
        "role": "Tema 02 Literature Research",
        "output": f"{stage2_dir}/t02-literature-matrix.md",
        "artifacts": [
            "topics/02-literature-research/02-skills/02-02-01-s-r01.qmd",
            "topics/02-literature-research/02-skills/02-02-02-s-r02.qmd",
            "topics/02-literature-research/03-ai-prompts/02-03-01-p-r01.qmd",
            "topics/02-literature-research/03-ai-prompts/02-03-02-p-r02.qmd",
        ],
        "instructions": (
            "Susun strategi penelusuran (kata kunci, basis data, kriteria inklusi/eksklusi), "
            "matriks perbandingan >=5 paper, dan identifikasi research gap yang tajam. "
            "ATURAN ZERO FABRICATION: gunakan hanya paper nyata yang tersedia di konteks lokal "
            "atau terverifikasi lewat pencarian web resmi; jika ada paper kandidat yang PDF/DOI-nya "
            "belum diverifikasi langsung oleh mahasiswa, tandai eksplisit [PERLU VERIFIKASI PRIMER]."
        ),
    },
    {
        "code": "04",
        "name": "Coding & Data Analysis",
        "role": "Tema 04 Coding & Data",
        "output": f"{stage2_dir}/t04-analysis.ipynb",
        "artifacts": [
            "topics/04-coding-data/02-skills/04-02-01-s-c01.qmd",
            "topics/04-coding-data/02-skills/04-02-02-s-c02.qmd",
            "topics/04-coding-data/03-ai-prompts/04-03-01-p-c01.qmd",
            "topics/04-coding-data/03-ai-prompts/04-03-02-p-c02.qmd",
        ],
        "instructions": (
            "Bangun dan perbaiki notebook Python (Pandas/Matplotlib) yang reproduksibel di "
            "berkas target menggunakan dataset terbuka/sintetis berizin sesuai brief-pudal.md "
            "(atau datasets/ / personal/00-personal-context/). Sertakan pernyataan asal/izin data, "
            "pembersihan data, assert/uji kewajaran hasil, dan simpan grafik bersih ke "
            f"{stage2_dir}/t05-visuals-taida/ bila relevan. Jalankan kode Python untuk memverifikasi "
            "bahwa tidak ada error; jangan pernah mengarang angka output."
        ),
    },
]

def build_theme_prompt(spec: dict, extra_context: str = "") -> str:
    artifact_list = "\n".join(f"- {a}" for a in spec["artifacts"])
    return f"""Peran: Spesialis Enhancemen Tahap 2 (Tema {spec['code']} — {spec['name']}) pada proyek KIPP Triune Academic Commons.

Berkas yang WAJIB dibaca terlebih dahulu:
- docs/uas.qmd
- {brief_path}
- {outline_path} (bila ada)
- {v01_path}
- {s1_log_path}
- Konteks pribadi yang relevan di {context_dir}/ (bila ada)
- Artefak Collective Intelligence Tema {spec['code']}:
{artifact_list}

{extra_context}
Tugas spesifik Anda:
{spec['instructions']}

Berkas keluaran yang harus ditulis/diperbarui:
- {spec['output']}

Batasan wajib:
1. Jangan menyentuh berkas di luar {stage2_dir}/.
2. Zero Fabrication: jangan mengarang DOI, sitasi, atau angka eksperimen. Tandai bagian yang wajib dicek manusia di Tahap 3 dengan [PERLU VERIFIKASI MANUSIA].
3. Akhiri dengan memanggil tool `finish` sesuai schema JSON.
"""

phase("Fase 2A: Enhancemen Paralel 4 Tema Fondasi (06, 01, 02, 04)")
active_core = [t for t in CORE_THEMES if t["code"] in selected_themes]
core_results = []
if active_core:
    log(f"Menjalankan {len(active_core)} agen tema secara paralel: {[t['code'] for t in active_core]}")
    core_results = await parallel(
        active_core,
        lambda t: agent(
            build_theme_prompt(t),
            schema=SUMMARY_SCHEMA,
            role=t["role"],
            model=model_tier,
        ),
    )
    for res in core_results:
        log(f"Selesai Tema {res['theme']} -> {res['output_path']}")

phase("Fase 2B: Visualisasi TAIDA (05) & Penulisan Argumen (03)")
downstream_results = []
if "05" in selected_themes:
    t05_spec = {
        "code": "05",
        "name": "Visualization & Presentation",
        "role": "Tema 05 Visual & TAIDA",
        "output": f"{stage2_dir}/t05-visuals-taida/README.md",
        "artifacts": [
            "topics/05-visualization-presentation/02-skills/05-02-01-s-v01.qmd",
            "topics/05-visualization-presentation/02-skills/05-02-02-s-v02.qmd",
            "topics/05-visualization-presentation/03-ai-prompts/05-03-01-p-v01.qmd",
            "topics/05-visualization-presentation/03-ai-prompts/05-03-02-p-v02.qmd",
        ],
        "instructions": (
            f"Baca hasil Tema 06 ({stage2_dir}/t06-problem-decision.md) dan Tema 04 "
            f"({stage2_dir}/t04-analysis.ipynb). Rancang spesifikasi visual ilmiah (caption, "
            "satuan, skala sumbu jujur, sumber data), diagram konseptual, dan rancangan "
            f"storyline presentasi 5 menit berbasis TAIDA di {stage2_dir}/t05-visuals-taida/README.md "
            "(serta hasilkan aset grafik PNG/SVG bila data nyata tersedia dari notebook)."
        ),
    }
    res05 = await agent(
        build_theme_prompt(t05_spec),
        schema=SUMMARY_SCHEMA,
        role=t05_spec["role"],
        model=model_tier,
    )
    downstream_results.append(res05)
    log(f"Selesai Tema {res05['theme']} -> {res05['output_path']}")

if "03" in selected_themes:
    t03_spec = {
        "code": "03",
        "name": "Academic Writing",
        "role": "Tema 03 Academic Writing",
        "output": f"{stage2_dir}/t03-argument-outline.md",
        "artifacts": [
            "topics/03-academic-writing/02-skills/03-02-01-s-w01.qmd",
            "topics/03-academic-writing/02-skills/03-02-02-s-w02.qmd",
            "topics/03-academic-writing/03-ai-prompts/03-03-01-p-w01.qmd",
            "topics/03-academic-writing/03-ai-prompts/03-03-02-p-w02.qmd",
        ],
        "instructions": (
            f"Baca {outline_path} (bila ada) dan seluruh hasil pengayaan yang sudah terbentuk di {stage2_dir}/ "
            "(t06, t01, t02, t04, t05). Periksa kesesuaian draf terhadap outline TAIDA 6 langkah dan struktur "
            "5 bagian ilmiah pada docs/uas.qmd (Pendahuluan, Studi Literatur & Fondasi Konsep, Metoda, "
            "Hasil & Diskusi, Kesimpulan & Saran), audit koherensi klaim-vs-bukti, tandai klaim berlebihan "
            "atau sitasi yang belum terverifikasi, dan siapkan rencana revisi serta draf atribusi AI di berkas target."
        ),
    }
    res03 = await agent(
        build_theme_prompt(t03_spec),
        schema=SUMMARY_SCHEMA,
        role=t03_spec["role"],
        model=model_tier,
    )
    downstream_results.append(res03)
    log(f"Selesai Tema {res03['theme']} -> {res03['output_path']}")

all_results = core_results + downstream_results

phase("Fase 2C: Sintesis draft-v0.2.qmd & Pembaruan Log Tahap 2")
synthesis_prompt = f"""Peran: Integrator Tahap 2 Proyek Pamungkas Individual.

Tugas Anda:
1. Baca {brief_path}, {v01_path}, dan seluruh keluaran Tahap 2 di {stage2_dir}/:
   - t06-problem-decision.md
   - t01-concept-mastery.md
   - t02-literature-matrix.md
   - t04-analysis.ipynb
   - t05-visuals-taida/README.md
   - t03-argument-outline.md
2. Gabungkan seluruh pengayaan tersebut menjadi naskah terpadu di {stage2_dir}/draft-v0.2.qmd:
   - Pastikan YAML frontmatter memakai `version: "v0.2-enhanced"`.
   - Pertahankan struktur 5 bagian ilmiah (Pendahuluan, Studi Literatur & Fondasi Konsep, Metoda, Hasil & Diskusi, Kesimpulan & Saran) dan alur 6 langkah TAIDA sesuai templates/capstone/karya-final.qmd dan docs/uas.qmd.
   - Jangan menghilangkan penanda `[PERLU VERIFIKASI MANUSIA]` atau `[PERLU VERIFIKASI PRIMER]` yang masih wajib dicek di Tahap 3.
3. Lengkapi {stage2_dir}/stage-2-enhancement.md dengan ringkasan peningkatan nyata dari v0.1 ke v0.2 untuk tiap tema dan daftar hal yang harus diverifikasi Personal Intelligence di Tahap 3.
4. Tambahkan baris log Tahap 2 pada tabel AI Assistance Ledger di {ledger_path} tanpa menghapus catatan sebelumnya dan tanpa mengisi refleksi pribadi mahasiswa (bagian 3).
5. JANGAN mengubah berkas di {capstone_dir}/stage-3-final-result/ (itu ranah Personal Intelligence Tahap 3).

Ringkasan dari agen-agen tema sebelumnya:
{all_results}
"""

final_summary = await agent(
    synthesis_prompt,
    schema={
        "type": "object",
        "properties": {
            "draft_v02_path": {"type": "string"},
            "log_path": {"type": "string"},
            "stage3_checklist": {"type": "array", "items": {"type": "string"}},
        },
        "required": ["draft_v02_path", "log_path", "stage3_checklist"],
    },
    role="Sintesis Draft v0.2",
    model=model_tier,
)

log(f"Tahap 2 selesai: {final_summary['draft_v02_path']}")
print("Checklist verifikasi Personal Intelligence (Tahap 3):")
for item in final_summary["stage3_checklist"]:
    print(f"- {item}")
