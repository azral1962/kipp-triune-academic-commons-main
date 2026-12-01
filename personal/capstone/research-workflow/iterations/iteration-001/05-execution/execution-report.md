# Execution report — Fase05, iterasi001

## Proposal and implementation version

**Persiapan perangkat selesai; pilot manusia belum dijalankan.** Pengguna menyatakan akses peserta, izin/persetujuan serta pelaksana belum tersedia dan meminta melanjutkan persiapan perangkat. Karena itu hasil fase ini terbatas pada cabang software-only yang diizinkan handoff04. Status integrasi keseluruhan tetap **needs_input**, bukan kegagalan uji manusia atau bukti solusi tidak efektif.

Basis tetap proposal-iteration-001-v0.1 dan [evaluation-plan.json Fase04](../04-proposal/evaluation-plan.json). Protokol dan input tidak diubah. Implementasi lokal terdiri dari [pipeline Python](code/theme-04/pilot_pipeline.py), [25 tes](code/theme-04/test_pilot_pipeline.py), [kontrak JSON/API](sources/theme-04/pipeline-contract.md), [pilot kit](sources/theme-06/pilot-kit.md), serta11 formulir CSV kosong pada sources/theme-06/forms/. Kit dan jangkar merupakan draf belum ditinjau pakar, bukan instrumen tervalidasi atau lembar persetujuan siap tanda tangan.

[Buka RUNBOOK](RUNBOOK.md) untuk memulai secara manual, melalui prompt, atau CLI/Python. Formulir dapat dipakai untuk menyiapkan catatan; belum ada adapter imporCSV. Konversi ke JSON memerlukan pemeriksaan tipe, status, izin, array skor serta bukti menurut kontrak; jangan menganggap CSV langsung diterima pipeline.

## Data provenance, permission, and data kind

Seluruh data uji adalah **synthetic**: empat kasus rekaan berkode SYN,16 slot,8 record transfer dan11 packet artefak. Ini bukan24 peserta rekaan yang diklaim telah direkrut. Timestamp tindakan, rating, skor dan izin dalam fixture adalah nilai uji, bukan peristiwa manusia. Waktu eksekusi perintah di log merupakan waktu komputer yang benar-benar diamati.

Fixture pembuat kode berada di data/raw/theme-04/; uji ulang koordinator memakai [fixture terpisah](data/raw/coordinator/synthetic-fixture.json), artefak pada subfoldernya, dan input duplikat negatif yang terpisah. Input asli tidak diperbaiki/ditimpa. Hash raw sebelum/sesudah sesuai; output tersimpan di luar raw. Tidak ada data mahasiswa, nama/NIM, cerita pribadi atau bukti persetujuan peserta yang dikumpulkan.

Validator memerlukan roster hanya untuk individu yang datanya masih boleh digunakan. Individu deleted/withdrawn tidak dipertahankan sebagai placeholder; agregat alokasi memerlukan izin terpisah dan boleh melampaui jumlah record tersisa untuk sensitivitas kehilangan. Tanpa izin agregat, bounds withdrawal tidak dihitung; real analysis versi ini belum mendukung hilangnya izin aggregate N. Jangan menyimpan ulang data demi memenuhi kode.

## Environment, commands, tests, and actual outputs

Lingkungan aktual: Python3.14.3 pada Windows, stdlib tanpa instalasi paket atau layanan berbayar baru. Versi/argv/cwd/waktuUTC/exitcode/stdout/stderr tersimpan pada [run-records.json](run-records.json): **19 perintah aktual**, terdiri dari 9 oleh pembuat kode dan 10 oleh koordinator. Semua memenuhi hasil yang diharapkan; exit2 pada penolakan input atau mode belum siap sengaja dipertahankan sebagai uji negatif.

| Pemeriksaan aktual | Hasil dan arti |
|---|---|
| Unittest akhir pada kode beku |25/25 lulus pada uji ulang koordinator. Run24 tes sebelumnya tetap tersimpan; guard skema tambahan memicu run25 yang baru. |
| Fixture dan validasi positif |4 kasus/16 slot diterima dengan label synthetic; bukan retensi atau kelayakan manusia. |
| Oracle hitungan independen |V/4 dan bounds sesuai nilai uji yang ditetapkan; satuan proporsi dan poin persentase dibedakan. |
| Bootstrap per peserta |10.000 resampling per lengan sesuai seed/protokol; hasil contoh konsisten setelah guard defensif. Bukan bukti efek intervensi. |
| Validasi artefak |File/hash/identitas, komponen dan commitment≤started≤completed≤deadline diperiksa. Assertion JSON bukan verifikasi independen bahwa manusia benar-benar bertindak. |
| Input negatif |Duplikat, domain/skema tidak sah, artefak/hash/waktu salah, path keluar, rating tidak memadai, dan data deleted ditolak dalam tes. |
| Mode real saat belum siap |Ditolak exit2; tidak ada pilot atau hasil real yang dibuat. Flag kesiapan tidak memverifikasi dokumen eksternal. |
| Integritas/keaslian batas |Hash raw tidak berubah; enam status dibedakan; transfer tanpa bantuan terpisah; missing tidak diimputasi menjadi penguasaan nol. |
| Materi manual |11 CSV hanya header; dua bentuk transfer dengan jangkar empat dimensi0–2 siap untuk peninjauan, belum tervalidasi. |

Keluaran akhir uji ulang ada pada [coordinator-synthetic-summary-v2.json](data/processed/coordinator-synthetic-summary-v2.json). Ringkasan sebelum guard terakhir dipertahankan, bukan ditimpa. Kedua versi menandai empirical_effect_assessed:false, human_mastery_assessed:false, dan field_feasibility.assessed:false. [Pemeriksaan oracle dan raw](evidence/coordinator/output-checks.json) dapat diulang lewat code/coordinator/check_outputs.py. Nilai kontras contoh sengaja berasal dari fixture, tidak dinilai terhadap gate manfaat manusia.

Tes mencakup normal/batas/invalid, izin agregat/deletion, baris transfer hilang, determinisme bootstrap, minimum dua record per lengan, larangan overwrite raw dan mode yang belum siap. Root membaca kode, kit dan kedua laporan worker; audit statis Tema06 dipisahkan dari runtime. Tidak ada pengukuran agreement penilai manusia, lama sesi, beban peserta, pengeluaran tunai, atau jam kerja staf lapangan. Detik runtime bukan bukti cap36jam/Rp500.000 layak.

## Deviations, failures, and unexecuted steps

**Penyimpangan terencana dari pilot:** eksekusi hanya persiapan perangkat sesuai pilihan pengguna. Tidak ada rekrutmen24orang, alokasi6A/6B tiap strata, dua minggu kegiatan, pengumpulan bukti nyata atau pemeriksaan hipotesis H-F/H-A/H-T. Target tersebut belum gagal dalam eksperimen; eksperimennya belum dilakukan.

Review kode memperbaiki form_order malformed yang dapat menyebabkan crash, pemisahan individu deleted dari agregat, pemeriksaan waktu mulai terhadap komitmen, denominator baris transfer yang hilang, serta struktur status/ID yang tidak sesuai. Sesudah guard terakhir,25 tes dan analisis sintetis dijalankan ulang pada hash baru. Histori log dan ringkasan sebelumnya tetap ada.

Fitur yang belum tersedia atau belum disahkan:

- Adapter imporCSV dan workflow produksi yang diverifikasi untuk data manusia.
- Verifikasi semantik/keaslian artefak, izin, staf, dan kesiapan eksternal; kode hanya memeriksa kontrak yang dinyatakan.
- Validitas/kesetaraan bentuk transfer, kalibrasi penilai dan kapasitas penilaian manusia144paket per penilai.
- Batas skor numerik untuk transfer yang hilang; keluaran menampilkan missing dan denominator, belum menjalankan seluruh sensitivitas transfer pada proposal.
- Otomatisasi keputusan gate kelayakan/manfaat, pengukuran waktu/dukungan/AI/kontaminasi, atau pengesahan lanjut studi.

Karena batas itu, perangkat disebut **prototipe persiapan yang telah diuji**, bukan sistem lapangan lengkap. Instrumen dan perangkat perlu ditinjau serta dilengkapi sebelum uji peserta. Tidak ada klaim perbaikan penguasaan penulis; latihan Fase03 belum dikerjakan manusia.

## Handoff

[Kesiapan lapangan](evidence/field-readiness.json) tetap not_ready. [Handoff koordinator](coordination/handoff.md) menguraikan urutan melengkapi perangkat, bukti prasyarat, dan cara melanjutkan tanpa menimpa protokol. Tidak menjalankan Fase06/07 otomatis atau mengubah receipt menjadi bukti empiris. Persiapan yang selesai dapat dipakai sekarang; pelaksanaan pilot menunggu kesiapan nyata.
