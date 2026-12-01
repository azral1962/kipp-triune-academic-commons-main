# Tema06 — Kit manual dan pemeriksaan fidelity Fase05

**Iterasi:** 001. **Lingkup selesai:** persiapan bahan dan audit dokumen/kode statis. **Field execution: not_ready.** Pengguna menyatakan akses/pelaksanaan lapangan belum tersedia dan meminta melanjutkan persiapan perangkat. Tidak ada rekrutmen, pengumpulan respons, persetujuan peserta, sesi manusia, penguasaan, atau penilaian ahli yang diklaim.

## 1. Bahan yang disiapkan

- `sources/theme-06/pilot-kit.md`: manual dua lengan, jadwal operasional, katalog tindakan mikro, dua kasus transfer, jangkar penilaian, status bukti, serta checklist kebutuhan/persetujuan/data governance.
- `sources/theme-06/forms/`: **11 CSV header saja** untuk needs-intake, participants, commitments, action-evidence, delivery, burden, slot-ratings, transfer-ratings, revisions, deviations, dan readiness.
- `sources/theme-06/forms/FORM-CONTRACT.md`: penjelasan konversi manual ke JSON pipeline, empat dimensi final, status canonical, izin/penghapusan dan keterbatasan adapter.
- `evidence/theme-06/fidelity-checks.json`: hasil pemeriksaan parameter, bentuk tugas, formulir kosong, penanda template, dan audit statis kode beserta hash versi yang dibaca.

Semua merupakan **draf lokal belum expert-reviewed/validated**. Manual dapat dipakai sebagai bahan penyiapan nyata kelak, bukan klaim alat ukur telah siap menjalankan pilot. Kasus transfer dan calon katalog adalah bahan instrumen rekaan, terpisah dari fixture sintetis untuk tes perangkat. Tidak ada jawaban manusia atau contoh respons yang dinyatakan nyata.

## 2. Kesetiaan terhadap protokol final

Basis yang dibaca dahulu adalah `coordination/plan.md` Fase05, prompt aktual Theme06, proposal04, `evaluation-plan.json`, serta handoff04. Parameter dipertahankan: 24 sukarelawan/12 tiap lengan; dua minggu/dua siklus; dua tindakan 15 menit tiap siklus; empat slot per peserta. Jadwal tiap siklus tetap **10 + 15 + 10 + 15 + 10 = 60 menit**, mencakup tindakan, bantuan, refleksi, dan unggah. Konteks serta transfer memberi jadwal total 180 menit, dua blok 90 menit. Ini alokasi rencana, bukan waktu manusia terukur.

Narasi A mengganti refleksi netral B, bukan tambahan dosis. Kedua prompt mencakup tujuan, tantangan, bantuan, dua komitmen, bukti dan revisi yang sebanding. Format naratif dapat memakai masa depan/tujuan tanpa pengalaman sensitif. Kualitas keheroikan dan akhir positif tidak dinilai; penghentian atau perubahan strategi dapat menjadi revisi yang sah. Akses bantuan dan kontribusi dibedakan dari catatan cerita relasional. Penggunaan AI mengikuti aturan sama; transfer tanpa bantuan.

Empat slot dipertahankan walau komitmen belum dibuat. Kriteria selesai berupa upaya yang dapat diperiksa, sehingga jawaban salah tidak otomatis observed_not_met. Tidak adanya bukti berbeda dari bukti perilaku tidak terjadi. Penarikan izin dengan penghapusan bukan skor slot nol; agregat memerlukan dasar izin nyata. Aturan denominator tidak diganti menjadi hanya peserta yang melapor.

## 3. Transfer dan rating

Dua kasus paralel secara rancangan memakai konteks analisis kebutuhan serta evaluasi informasi. Masing-masing memiliki empat pertanyaan untuk 20 menit tanpa AI. Struktur data kasus sengaja memerlukan pembedaan dokumentasi tindakan, penguasaan, pembanding yang tidak setara, dan revisi kesimpulan. Keduanya tidak mengajarkan bahwa narasi harus menang atau bahwa individu harus disalahkan. Urutan bentuk mengikuti strata final protokol; tidak ada alokasi yang telah dilakukan.

Dimensi mengikuti JSON final persis secara konstruk: **concept accuracy**, **evidence-based reasoning**, **strategy transfer**, **error diagnosis and revision**. Setiap dimensi memiliki jangkar khusus tugas 0–2, total 0–8. Skor nol untuk respons yang ada tetapi belum memenuhi jangkar; respons tidak tersedia tetap missing. Kit memisahkan dua rating independen sebelum adjudikasi dan alasan perubahan. Adjudikasi tidak menggantikan agreement awal atau memperbaiki cakupan rating yang hilang.

Penilaian ahli, kesetaraan bentuk, sensitivitas terhadap practice/ceiling effects, tingkat kesulitan, dan kapasitas manusia menilai paket belum diuji. Keduanya bukan instrumen umum penguasaan STI, bukan skala agency/redemption/komunion tervalidasi, dan bukan bukti bahwa penulis menguasai bahan.

## 4. Audit kode Tema04 dan batas integrasi

Kode yang benar-benar dibaca adalah `code/theme-04/pilot_pipeline.py`; hash saat baca tersimpan pada fidelity-checks.json. Fitur yang selaras pada versi tersebut: enam status berbeda, V/4 per peserta, identitas/hash/waktu artefak, transfer mandiri terpisah, bootstrap peserta dalam tiap lengan dengan parameter final, label synthetic, dan keluaran field_feasibility yang tidak dianggap telah dinilai. Audit ini **statis**, bukan klaim menjalankan seluruh tes.

Batas yang disampaikan kepada pembuat kode dan koordinator:

- Real-mode guard bukan verifikasi independen dokumen izin, staf dan expert-review; tidak boleh disebut readiness manusia telah lolos.
- Cakupan agreement memerlukan denominator rating yang diharapkan, termasuk baris transfer yang seluruhnya tidak tersedia; jangan menilai cakupan hanya dari baris yang ada.
- Penanganan minimal record withdrawn beserta arm harus tunduk pada izin penyimpanan; jangan mempertahankan data terhapus melalui perhitungan.
- Pre-action commitment harus diperiksa terhadap waktu mulai, bukan hanya waktu selesai; assertion dalam artefak JSON sendiri belum membuktikan tindakan manusia.
- Adapter CSV dan sejumlah penghitungan gate lapangan/sensitivitas transfer belum otomatis tersedia. Formulir merupakan intake manual yang memerlukan pemetaan, bukan file yang dijanjikan langsung dapat diimpor.

Pemeriksaan ulang statis terhadap revisi kode mengonfirmasi guard form_order, roster individu hanya permitted dengan agregat berizin terpisah, hitungan expected/missing transfer, serta rantai commitment_at ≤ action_started_at ≤ action_completed_at ≤ deadline. Mapping CSV action_start_at ke artifact.action_started_at sudah dijelaskan pada FORM-CONTRACT. Kekurangan tersebut tidak lagi dilaporkan sebagai fitur yang hilang pada hash revisi yang dicatat. Real-mode guard tetap bukan verifikasi izin eksternal; perhitungan gate manusia dan sensitivitas transfer yang dinyatakan unsupported tetap tidak diklaim tersedia. Worker ini tidak mengubah kode04. Tes runtime final merupakan pemeriksaan pembuat kode/koordinator; worker tidak mengaku menjalankannya sendiri.

## 5. Pemeriksaan aktual dan sumber CI

Dilakukan pemeriksaan deterministik bahwa 11 CSV memiliki header dan nol baris data; jumlah dosis JSON adalah 60 menit; empat dimensi final terdapat pada jangkar; kedua bentuk transfer tersedia; tidak ada penanda template yang belum diisi pada kit; serta dicatat hash protokol dan kode yang dibaca. Tidak diukur menit manusia, rater agreement manusia, kelayakan rekrutmen, atau biaya lapangan.

Enam CI Tema06 dibaca ulang pada bagian konsep/prosedur/batas prompt: `K-P01`, `K-P02`, `S-P01`, `S-P02`, `P-P01`, `P-P02` di `topics/06-academic-problem-solving/` (dua masing-masing pada `01-knowledge/`, `02-skills/`, `03-ai-prompts/`). Penerapannya meliputi pemeriksaan kebutuhan tanpa menggiring, pemisahan fakta dan asumsi, batas kendali mahasiswa, premortem, serta larangan menetapkan skor/bobot rekaan. Tidak menambahkan fakta atau sumber web baru.

## 6. Handoff dan status

Materi persiapan worker selesai dan dapat diaudit. Kebutuhan lokal, izin/consent yang sesuai, akses 24 peserta, fasilitator/allocator/dua penilai yang nyata, peninjauan ahli jangkar, serta akses/masa simpan/penghapusan data tetap belum dikonfirmasi. Checklist adalah bahan diskusi proses yang berlaku, bukan keputusan hukum atau lembar siap tanda tangan.

Koordinator dapat menggabungkan manual dan pemeriksaan perangkat sintetis beserta log aktual. **Keseluruhan Fase05 tetap needs_input untuk pelaksanaan lapangan**, tidak membuka Fase06/07 sebagai evaluasi empiris lengkap. Bahan persiapan dan output sintetis tidak meluluskan gate manusia atau menyatakan solusi efektif.
