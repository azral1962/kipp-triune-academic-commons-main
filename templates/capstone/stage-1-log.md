# Log Tahap 1 — Generasi Draft Awal (`Outline + CI + AI → v0.1`)

- **Penulis:** {{NAMA}} ({{NIM}})
- **Topik:** {{TOPIK}}
- **Tanggal eksekusi Tahap 1:** {{TANGGAL}}
- **Alat / Model AI yang dipakai:** [ISI nama alat/model & tanggal]
- **Berkas prasyarat Fase 1A:** `stage-1-draft-awal/outline-v0.0.md`
- **Berkas keluaran Fase 1B:** `stage-1-draft-awal/draft-v0.1.qmd`

## 1. Artefak Collective Intelligence yang Dibaca AI
Catat berkas lokal dari `learning-paths/` dan `topics/` yang dijadikan rujukan konteks saat menggenerasi `draft-v0.1.qmd`:
- [ ] `stage-1-draft-awal/outline-v0.0.md` (disetujui mahasiswa)
- [ ] `learning-paths/` : [ISI berkas yang dirujuk]
- [ ] Tema `01`–`06` (`01-knowledge/`): [ISI kode artefak, mis. `K-L01`, `K-R01`, ...]
- [ ] Dokumen panduan lain: [ISI, mis. `docs/uas.qmd`]

## 2. Prompt Orchestrator Tahap 1
Tempelkan prompt aktual yang Anda berikan kepada AI untuk menghasilkan `draft-v0.1.qmd`:

```text
Peran: Intermediari akademik berbasis Collective Intelligence KIPP Triune Academic Commons.
Konteks: Baca brief-pudal.md, outline-v0.0.md, docs/uas.qmd, serta modul learning-paths/ dan 01-knowledge/ dari 6 tema di repositori lokal ini.
Tugas: Susun draft awal utuh (v0.1) untuk topik "{{TOPIK}}" mengikuti struktur 5 bagian ilmiah (Pendahuluan, Studi Literatur & Fondasi Konsep, Metoda, Hasil & Diskusi, Kesimpulan & Saran) dan alur 6 langkah TAIDA pada karya-final.qmd.
Batasan: Tandai secara jujur bagian yang masih berupa hipotesis, data placeholder, atau referensi yang perlu diverifikasi manusia dengan [PERLU VERIFIKASI MANUSIA]. Jangan mengarang DOI atau angka eksperimen.
```

## 3. Diagnosis Jujur Kelemahan `draft-v0.1.qmd`
Sebelum masuk ke Tahap 2, audit kelemahan `v0.1` pada setiap tema agar Anda tahu apa yang harus di-*enhance*:

| Tema | Apa yang Sudah Ada di `v0.1` | Kelemahan / Celah / Risiko di `v0.1` | Target Perbaikan di Tahap 2 |
|---|---|---|---|
| `06` Problem Solving | [ISI] | [ISI: mis. akar masalah terlalu umum] | [ISI] |
| `01` AI for Learning | [ISI] | [ISI: mis. konsep belum diuji pemahaman] | [ISI] |
| `02` Literature Research | [ISI] | [ISI: mis. belum ada 5 paper terverifikasi] | [ISI] |
| `04` Coding & Data | [ISI] | [ISI: mis. belum ada notebook berjalan] | [ISI] |
| `05` Visualization | [ISI] | [ISI: mis. belum ada grafik berbasis data] | [ISI] |
| `03` Academic Writing | [ISI] | [ISI: mis. argumen masih normatif/generik] | [ISI] |
