# Handoff Fase04 → Fase05, iterasi001

## Status dan keluaran

Proposal v0.1 serta evaluation-plan.json selesai disusun secara prospektif. Tidak ada pilot, peserta, alokasi nyata, data lapangan, simulasi, atau hasil efektivitas. Selesainya artefak bukan persetujuan pelaksanaan atau kesiapan lapangan. Jawaban/manusia Fase03 tetap belum tersedia.

Kontras final: A narasi + siklus belajar + dukungan melawan B refleksi netral + komponen lain sebanding. Target24 (12/lengan), dua minggu/dua siklus, empat slot tindakan mikro/orang. Hasil utama ialah V/4 per peserta, bukan jumlah peserta dikalikan slot; mastery memerlukan transfer terpisah. Semua angka berikut pilihan desain koordinator, bukan angka yang divalidasi literatur.

## Keputusan integrasi dan audit Tema03

| Isu/rekomendasi | Keputusan final dan alasan |
|---|---|
| Tema06: pertahankan nilai, uji tambahan narasi | Diadopsi. Nilai penulis bukan outcome yang dinilai benar-salah; narasi bisa dilepas jika pembanding lebih sederhana memadai. |
| Tema04: ambang manfaat +0,15; guardrail −0,10 dan transfer−1 | Tidak diadopsi sebagai ambang final. Dipilih +0,10 sebagai sinyal awal perencanaan; bukan minimal manfaat tervalidasi. Semua interval/sensitivitas dan setiap arah transfer negatif ditinjau. Toleransi final tidak boleh ditukar setelah hasil. |
| Tema04: blok acak4; koordinator awal permutasi12A/12B | Final memakai dua strata urutan bentuk transfer yang ditetapkan sebelum baseline, masing-masing 12 peserta; setelah baseline, permutasi6A/6B dalam tiap strata. Ini menghasilkan12/lengan dan 6/orang per urutan bentuk/lengan. Mengatasi urutan baseline yang sudah terjadi sebelum alokasi. Seed alokasi privat, terpisah dari seed analisis20261201. Tidak ada alokasi yang sudah dijalankan. |
| Tema04:60menit memasukkan tindakan; draft awal4×15 hanya kegiatan pendukung | Diadopsi jadwal60menit lengkap: refleksi+rencana10, tindakan1=15, feedback10, tindakan2=15, revisi/unggah10. Tugas mikro termasuk dosis, tidak ada homework pilot tersembunyi. Ini adaptasi lingkup, bukan janji efek semester. |
| Beban180total vs90/minggu | Blok1 meliputi Hari0 dan 1–7, blok2 meliputi8–15. Masing-masing60siklus+10konteks+20transfer= 90. Waktu aktual termasuk kelebihan dicatat. |
| Transfer empat dimensi berbeda pada worker04 | Final mengikuti JSON: ketepatan konsep, alasan berbukti, transfer strategi, diagnosis/revisi, masing-masing 0–2. Jangkar khusus tugas belum disusun/ditinjau. |
| Agreement biner V/nonV pada worker04 | Final lebih ketat: exactstatus dan exactdimensi transfer, masing-masing per lengan sebelum adjudikasi, minimal 80%. Semua artefak yang memenuhi syarat harus dinilai dua penilai; penilaian wajib hilang atau denominator kosong tidak lulus. |
| Beban denominator hanya pelapor pada worker04 | Final semua peserta berizin per lengan; missing laporan tidak memenuhi gate90menit untuk individu. Tidak meluluskan beban dengan menghapus nonpelapor. |
| Fidelity80% dan coveragegap20pp tambahan worker04 | Tidak ditambahkan sebagai gate numerik. Fidelity/kontaminasi tetap dicatat dan ditinjau. Gate ascertainment≥80% tiap lengan sudah dipilih; tambahan gap bukan ukuran manfaat. |
| Tema03: satuan Δ ambigu | Diperbaiki: Δprop=mean(A)−mean(B), Δpp=100×Δprop. Ambang+0,10prop=+10pp. |
| Tema03: consent mengubah denominator | Final menyatakan aggregate N tidak boleh disimpan → gate terkait tidak dapat dinilai/tidak lulus. Data berizin tidak mengidentifikasi estimand semua randomisasi. Tidak memakai data terhapus atau nol rekaan. |
| Tema03: agreement bisa tampak tinggi hanya pada sedikit pasangan | Tambahkan pelaporan wajib eligible/jointlyrated/missing dan prasyarat seluruh penilaian wajib tersedia. Adjudikasi tidak menggantikan agreement awal. |
| Tema03: budget cukup secara aritmetika belum berarti layak | Cap36jam staf/Rp500.000 mencakup seluruh persiapan sampai arsip. Tiap penilai menerima maksimal144paket (96slot+48transfer); dry-run diperlukan sebelum lapangan. |

Laporan worker disimpan apa adanya untuk memperlihatkan rekomendasi dan snapshot saat audit. Proposal.qmd dan evaluation-plan.json adalah rancangan final koordinator bila rekomendasi worker berbeda. Tidak ada bobot skor pilihan manusia atau persetujuan yang dikarang.

## Urutan penugasan Fase05

1. Koordinator memeriksa readiness terkini, versi proposal/hashes, dan resource cap sebelum bekerja. Fase05 belum dimulai.
2. Tema04 dapat menyiapkan formulir, katalog tugas mikro, dua tugas transfer, jangkar rubrik, skema data, validator dan pipeline hitungan. Gunakan contoh rekaan berlabel synthetic untuk kasus kosong, duplikat, rentang salah, missing evidence, withdrawal dan empat-slot; hasilnya hanya menguji perangkat.
3. Tema06 meninjau kecocokan tindakan, akses bantuan dan skenario gagal berdasarkan kebutuhan yang benar-benar diperoleh. Jangan menganggap tulisan opini sebagai observasi kebutuhan.
4. Sebelum kontak/pengumpulan lapangan: pastikan izin/consent yang berlaku, akses peserta, fasilitator/allocator/dua penilai yang nyata, penyimpanan dan masa simpan/penghapusan, keluarga tugas yang sesuai, jangkar ditinjau pakar, aturan AI, dan kelayakan budget. Semua masih belum dikonfirmasi. Bila kebutuhan tidak cocok, kembali ke framing/proposal sebelum alokasi.
5. Pilot manusia hanya sesudah prasyarat terpenuhi dan protokol dibekukan. Rekrutmen24 dalam 14hari; kekurangan target memerlukan revisi prospektif, bukan N lebih kecil tanpa catatan. Tidak menjanjikan hasil manusia ketika yang tersedia hanya perangkat.
6. Catat setiap perintah nyata, waktu, exitcode, data_kind dan artefak pada run-records.json Fase05; bedakan real/synthetic/simulation. Simpan raw data berizin, log, versi dan penyimpangan; jangan menulis run yang belum terjadi.
7. Fase06 kelak menilai angka nyata mengikuti rencana; Fase07 memilih proceed/revise/investigate/stop. Pilot kecil dan data sintetis tidak memberi izin menyatakan solusi terbaik.

## Readiness dan batas yang diwariskan

Field execution: not_ready. Tidak ada klaim N terekrut, dana tersedia, penilai tersedia, rubrik tervalidasi atau mastery penulis. Kebutuhan lokal dan novelty global belum terbukti. Empat sumber fondasi tetap dua teks lengkap dan dua abstrak; sumber empiris mengikuti review terbatas Fase02 dengan isu akses/denominatornya. Tidak ada pencarian baru atau fakta eksternal baru pada Fase04.

Metrik utama mengukur dokumentasi tindakan terverifikasi. Kelengkapan bukti, kemauan mendokumentasikan, dan pilihan kesulitan dapat memengaruhi skor; pilot tidak memisahkan seluruh mekanisme itu. Perbandingan offered-package tidak boleh disebut efek langsung narasi pada tugas identik. Keterbatasan ini harus dipertahankan pada laporan kinerja.

## Provenance dan verifikasi

Tanggal kerja 1Desember2026. Plan dan tiga worker Tema06/04/03 dibaca serta direkonsiliasi oleh koordinator Codex. Sumber CI draft memandu kompetensi dan tidak menjadi bukti efektivitas. Hash tujuh input/sumber fase terdahulu diperiksa terhadap evidence/input-hashes.json. Pemeriksaan integrasi, satuan/aritmetika, JSON, tautan lokal, status no-experiment, render dan QA dicatat pada evidence/integration-checks.json. Receipt melacak penyelesaian artefak; tidak menyatakan persetujuan ilmiah atau verifikasi primer manusia.
