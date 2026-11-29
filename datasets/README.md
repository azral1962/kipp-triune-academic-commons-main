# Dataset

Hanya data terbuka, data sintetis, atau data dengan izin distribusi. Cantumkan sumber, lisensi, skema variabel, dan batas penggunaan. Jangan unggah data mahasiswa yang dapat mengidentifikasi orang.

## Daftar Dataset Latihan

### `synthetic-quiz-scores.csv`
- **Sumber & sifat:** 100% **data sintetis** yang dibuat khusus untuk praktikum Tema 04 (`K-C02`, `S-C01`, `S-C02`, `C-C01`); tidak mewakili nilai mahasiswa nyata mana pun.
- **Lisensi / penggunaan:** Bebas digunakan untuk latihan validasi, analisis Pandas/Matplotlib, dan uji reproduksibilitas dalam proyek KIPP Triune Academic Commons.
- **Skema variabel (25 baris mentah, 6 kolom):**
  - `student_code`: kode anonim sintetis (`S01`–`S24`).
  - `study_mode`: mode belajar (`guardrail_tutor`, `base_ai_direct`, `self_study`).
  - `study_hours`: durasi belajar (jam, numerik `>= 0`).
  - `pre_quiz`: skor kuis awal (rentang valid `0–100`).
  - `post_quiz`: skor kuis akhir tanpa AI (rentang valid `0–100`).
  - `ai_guardrail`: penanda pagar AI (`yes`, `no`, `none`).
- **Anomali yang sengaja disisipkan untuk latihan *Data Quality Gate*:**
  1. 1 baris duplikat persis (`S01` muncul dua kali),
  2. 1 nilai hilang (`S23`, `pre_quiz` kosong),
  3. 1 nilai di luar rentang (`S24`, `post_quiz = 105`).
  Setelah pembersihan terprogram, tersisa **22 baris bersih**.
- **Batas penggunaan:** Jangan dipakai untuk membuat klaim empiris atau generalisasi ilmiah tentang efektivitas AI pada populasi mahasiswa nyata.
