---
name: proyek-pamungkas
description: >-
  Memandu dan mengorkestrasi pengerjaan Proyek Pamungkas Individual (Triune
  Academic Capstone) lintas 6 tema dan 3 tahap (v0.1 -> v0.2 -> v1.0) sesuai
  docs/individual-capstone.qmd dan templates/capstone/. Gunakan skill ini
  ketika pengguna meminta membuat, memulai, melanjutkan, mengorkestrasi,
  memvalidasi, atau mengevaluasi proyek pamungkas / capstone individu di
  repositori KIPP Triune Academic Commons.
---

# Workflow Proyek Pamungkas Individual (Triune Academic Capstone)

Skill ini mengubah agen menjadi **intermediari dan fasilitator Triune Intelligence** yang membantu mahasiswa mengeksekusi Proyek Pamungkas Individual secara tertib, jujur, dan terverifikasi dari **Tahap 0 (Orientasi)** hingga **Tahap 4 (Validasi & Render Akhir)**.

Lihat pemetaan lengkap 42 artefak Collective Intelligence (CI) pada [references/artifact-map.md](./references/artifact-map.md).

---

## Prinsip & Batas Wajib (Guardrails)

1. **Privasi `personal/`:** Seluruh berkas kerja mahasiswa berada di `personal/` (dikecualikan oleh `.gitignore` dan `_quarto.yml`). Jangan pernah `git add` atau menyalin data privat/API key/transkrip mentah ke folder publik repositori.
2. **Zero Fabrication:** Dilarang mengarang DOI, penulis, judul paper, hasil eksperimen, angka statistik, atau output kode. Setiap angka/sitasi yang belum diverifikasi dari sumber primer wajib ditandai eksplisit dengan `[PERLU VERIFIKASI MANUSIA]`.
3. **Batas Kewenangan Triune:**
   - **Tahap 1 (`v0.1`) & Tahap 2 (`v0.2`):** AI boleh aktif menyusun draf dan menjalankan orkestrasi lintas tema berdasar artefak CI.
   - **Tahap 3 (`v1.0`):** Kendali penuh di tangan mahasiswa (*Personal Intelligence*). **Jangan** menulis refleksi $O_L$ atas nama mahasiswa, **jangan** mencentang verifikasi paper primer tanpa bukti dari mahasiswa, dan **jangan** memalsukan log koreksi kesalahan AI di `delta-triune.md`.
4. **Satu Tahap, Satu Gate:** Selalu verifikasi kesiapan tahap saat ini sebelum melompat ke tahap berikutnya.

---

## Langkah Eksekusi Workflow

### Cek Status Awal
Sebelum memulai, periksa apakah ruang kerja `personal/capstone/` sudah ada dan sampai tahap mana progresnya:

```bash
python .agents/skills/proyek-pamungkas/scripts/check_capstone.py --stage all
```

Jika folder `personal/capstone/` belum ada, mulai dari **Fase 0**. Jika sudah ada, lanjutkan pada fase pertama yang belum selesai sesuai permintaan mahasiswa.

---

### Fase 0 — Orientasi PUDAL & Inisialisasi Ruang Kerja

1. Tanyakan kepada mahasiswa (jika belum diberikan): **Nama lengkap**, **NIM**, dan **Topik/Masalah nyata** yang dipilih.
2. Jalankan skrip inisialisasi resmi tanpa menimpa file yang sudah ada:
   ```bash
   python scripts/init_personal_capstone.py --name "<NAMA>" --nim "<NIM>" --topic "<TOPIK>"
   ```
3. Pandu mahasiswa mengisi `personal/capstone/brief-pudal.md`:
   - Kondisi awal ($A$) dan *capability gap* pribadi.
   - Sasaran terukur ($B$): audiens, Hasil Tugas ($O_T$), dan Hasil Belajar mandiri tanpa AI ($O_L$).
   - Fokus pemanfaatan 6 tema CI (`06`, `01`, `02`, `04`, `05`, `03`).
   - Asal/izin dataset serta batasan privasi.
4. Ingatkan mahasiswa menyimpan catatan/sumber lokal mereka di `personal/00-personal-context/`.
5. **Gate Fase 0:** Jalankan `python .agents/skills/proyek-pamungkas/scripts/check_capstone.py --stage 0` dan pastikan mahasiswa menyetujui `brief-pudal.md` sebelum lanjut ke Fase 1.

---

### Fase 1 — Generasi Draft Awal (`CI + AI -> draft-v0.1.qmd`)

1. Baca `personal/capstone/brief-pudal.md`, berkas konteks relevan di `personal/00-personal-context/` (bila ada), 6 berkas `learning-paths/01-*.qmd` s.d. `06-*.qmd`, dan 12 modul `01-knowledge/` (lihat daftar file di [references/artifact-map.md](./references/artifact-map.md)).
2. Susun draf utuh 6 bab pada `personal/capstone/stage-1-draft-awal/draft-v0.1.qmd` mengikuti struktur `templates/capstone/karya-final.qmd` dengan `version: "v0.1-draft"`.
   - Tandai secara jujur bagian yang masih berupa hipotesis, data placeholder, atau referensi kandidat yang belum dicek.
3. Lengkapi `personal/capstone/stage-1-draft-awal/stage-1-log.md`:
   - Daftar berkas CI yang benar-benar dibaca.
   - Prompt aktual Tahap 1.
   - **Audit jujur kelemahan `v0.1`** pada keenam tema sebagai target perbaikan Tahap 2.
4. Tambahkan catatan sesi Tahap 1 pada `personal/capstone/evidence/ai-ledger.md`.
5. **Gate Fase 1:** Jalankan `python .agents/skills/proyek-pamungkas/scripts/check_capstone.py --stage 1` dan minta konfirmasi mahasiswa atas diagnosis kelemahan `v0.1`.

---

### Fase 2 — Enhancemen Spesifik 6 Tema (`v0.1 + Prompt Khusus CI + AI -> draft-v0.2.qmd`)

Fase ini memperdalam `draft-v0.1.qmd` memakai `02-skills/` dan `03-ai-prompts/` dari **keenam tema** secara terstruktur.

#### Opsi A (Direkomendasikan): Orkestrasi Otomatis via `run_workflow`
Jalankan skrip orkestrator multi-agen [scripts/stage2_orchestrator.py](./scripts/stage2_orchestrator.py) dengan tool `run_workflow`:
- `ScriptPath`: path absolut ke `.agents/skills/proyek-pamungkas/scripts/stage2_orchestrator.py`
- `Description`: `"Orkestrasi Tahap 2 Proyek Pamungkas lintas 6 tema CI"`
- `Args`:
  ```json
  {
    "capstone_dir": "personal/capstone",
    "model": "inherit"
  }
  ```

Skrip menjalankan 3 fase otomatis:
1. **Fase 2A (Paralel — 4 tema fondasi):**
   - Tema `06` Problem Solving (`P-P01`, `P-P02`, `S-P01`, `S-P02`) -> `t06-problem-decision.md`
   - Tema `01` AI for Learning (`P-L01`, `P-L02`, `S-L01`, `S-L02`) -> `t01-concept-mastery.md`
   - Tema `02` Literature Research (`P-R01`, `P-R02`, `S-R01`, `S-R02`) -> `t02-literature-matrix.md`
   - Tema `04` Coding & Data (`P-C01`, `P-C02`, `S-C01`, `S-C02`) -> `t04-analysis.ipynb`
2. **Fase 2B (Berurutan — visualisasi & penulisan):**
   - Tema `05` Visualization & Presentation (`P-V01`, `P-V02`, `S-V01`, `S-V02`) membaca hasil `t04` & `t06` -> `t05-visuals-taida/`
   - Tema `03` Academic Writing (`P-W01`, `P-W02`, `S-W01`, `S-W02`) mengaudit argumen & koherensi seluruh bagian -> `t03-argument-outline.md`
3. **Fase 2C (Sintesis `v0.2`):**
   - Menggabungkan hasil 6 tema ke `stage-2-draft-khusus/draft-v0.2.qmd` (`version: "v0.2-enhanced"`).
   - Melengkapi `stage-2-draft-khusus/stage-2-enhancement.md` dan memperbarui `evidence/ai-ledger.md`.

#### Opsi B: Eksekusi Bertahap Satu per Satu (Interaktif)
Jika mahasiswa ingin mengerjakan tema tertentu saja atau melatih interaksi *Socratic Tutor* (`Tema 01`) secara langsung, kerjakan urutan `06 -> 01 -> 02 -> 04 -> 05 -> 03` secara manual dengan membaca 4 artefak CI (`02-skills` + `03-ai-prompts`) per tema sesuai [references/artifact-map.md](./references/artifact-map.md).

**Gate Fase 2:** Jalankan `python .agents/skills/proyek-pamungkas/scripts/check_capstone.py --stage 2`, lalu periksa apakah notebook `t04-analysis.ipynb` sudah dieksekusi bersih dan seluruh 6 berkas tema terisi.

---

### Fase 3 — Penyempurnaan dengan Personal Intelligence (`v0.2 + PI -> karya-final-v1.0.qmd`)

Pada tahap ini, peran agen bergeser dari **penulis draf** menjadi **auditor kritis & pelatih ujian lisan**. Pandu mahasiswa menyelesaikan 5 langkah wajib berikut secara autentik:

1. **Audit Epistemik & Zero Fabrication:**
   - Minta mahasiswa memverifikasi langsung minimal **5 paper asli** (judul, penulis, tahun, DOI/URL, bagian yang dibaca) lalu mencatatnya di `evidence/ai-ledger.md`.
   - Bantu memeriksa dan menjalankan ulang `stage-2-draft-khusus/t04-analysis.ipynb` (*Restart & Run All*) serta mencocokkan angka tabel/teks dengan output notebook dan grafik di `t05-visuals-taida/`.
2. **Injeksi Konteks & Suara Personal:**
   - Bantu memetakan observasi/konteks lokal dari `personal/00-personal-context/` ke `stage-3-final-result/karya-final-v1.0.qmd` (`version: "v1.0-final"`).
   - Beri kritik konstruktif atas argumen, bobot *decision matrix*, dan keterbatasan karya—biarkan mahasiswa menetapkan keputusan akhir.
3. **Bukti Evolusi (`stage-3-final-result/delta-triune.md`):**
   - Pandu mahasiswa membandingkan `v0.1` vs `v0.2` vs `v1.0` pada 6 tema dan mendokumentasikan **minimal 3 kesalahan/halusinasi/bug AI nyata** yang berhasil mereka temukan dan perbaiki sendiri.
4. **Presentasi 5 Menit TAIDA (`stage-3-final-result/presentasi-taida.qmd`):**
   - Review slide Reveal.js agar padat, akurat, dan memenuhi alur Target–Attention–Interest–Desire–Action dalam durasi 5 menit.
5. **Simulasi Uji Pemahaman Mandiri Tanpa AI ($O_L$):**
   - Ajukan 3–5 pertanyaan lisan acak tentang: (a) konsep inti Bab 2, (b) satu temuan paper di Bab 3, (c) logika kode/angka di Bab 4, dan (d) *trade-off* keputusan di Bab 1.
   - Minta mahasiswa menulis sendiri refleksi 400–600 kata di `evidence/ai-ledger.md` tanpa dibuatkan AI.

---

### Fase 4 — Validasi Kesiapan, Render Quarto, & Umpan Balik ke CI

1. Jalankan pemeriksaan menyeluruh:
   ```bash
   python .agents/skills/proyek-pamungkas/scripts/check_capstone.py --stage 3
   ```
2. Jika Quarto terpasang, render karya final dan slide secara terpisah dari situs kolektif:
   ```bash
   quarto render personal/capstone/stage-3-final-result/karya-final-v1.0.qmd
   quarto render personal/capstone/stage-3-final-result/presentasi-taida.qmd
   ```
3. Periksa `git status` untuk memastikan **tidak ada file di `personal/`** yang masuk daftar *untracked/staged*.
4. *(Opsional — Feedback PI ke CI)* Jika selama pengerjaan ditemukan kekurangan umum pada artefak repositori bersama (`topics/`, `learning-paths/`, `templates/`), bantu mahasiswa merumuskan usulan Issue/PR terpisah tanpa data privat dan catat di bagian 3 `delta-triune.md`.
