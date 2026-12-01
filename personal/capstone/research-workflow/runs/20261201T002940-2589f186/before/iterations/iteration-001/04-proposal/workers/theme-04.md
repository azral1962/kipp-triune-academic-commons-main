# Tema 04 — Rancangan evaluasi prospektif pilot

**Status:** usulan desain untuk Fase 04, iterasi 001. Tidak ada perekrutan, randomisasi aktual, pilot, data peserta, atau estimasi efek yang dijalankan. Semua ukuran sampel, durasi, budget, dan ambang berikut adalah pilihan desain prospektif yang perlu ditetapkan pada versi protokol sebelum data, bukan angka hasil literatur atau persetujuan penulis yang sudah diberikan.

## 1. Dasar bukti dan batas pertanyaan

Worker membaca plan/prompt Fase 04, perspektif, brief Fase 01, review/matriks/handoff Fase 02, foundation-study/learning-check/handoff Fase 03, dan sumber CI K-C01, K-C02, S-C01, S-C02, P-C01, P-C02 pada `topics/04-coding-data/`. Kompetensi yang diterapkan: spesifikasi sebelum kode, data read-only, validasi lima pilar, uji batas, reproduksibilitas, serta kehati-hatian klaim. Tidak ada sumber baru yang ditambahkan.

Review belum membuktikan manfaat tambahan hero’s journey untuk tindakan akademik; hasil makna, self-report, tindakan, dan prestasi tidak dipertukarkan. Fondasi membenarkan pemeriksaan konseptual makna → tujuan → tindakan → bukti/umpan balik → revisi dengan dukungan sepanjang proses, bukan efektivitas paket. Karena itu pilot menguji **kelayakan pelaksanaan dan sinyal eksploratori tambahan narasi** di atas siklus belajar serta dukungan sebanding. Pilot tidak dimaksudkan membuktikan teori nilai, prevalensi masalah lokal, efektivitas klinis, atau solusi terbaik.

## 2. Desain dan estimand

Usulan final koordinator yang dipakai worker: **24 sukarelawan mahasiswa tingkat dua STI ITB, 12 per kelompok**, dua kelompok paralel acak, dua minggu/dua siklus, dua slot tindakan per minggu sehingga **empat slot per peserta**. Rekrutmen memiliki jendela maksimum 14 hari; apabila target tidak tercapai, lakukan revisi protokol prospektif dan keputusan koordinator sebelum randomisasi. Tidak diam-diam menganalisis ukuran sampel lebih kecil sebagai pilot yang sama. Belum ada akses populasi atau persetujuan yang tersedia.

- **N:** siklus belajar, dukungan, feedback, dan refleksi dengan lapisan kisah hidup agency–redemption–komunion.
- **C:** siklus, dukungan, feedback, dan topik refleksi yang sama, disajikan sebagai poin/pertanyaan netral tanpa hero’s journey.

Lapisan naratif **mengganti** format refleksi, bukan menambah waktu. Tugas, sumber, tingkat kesulitan, waktu, kesempatan meminta bantuan, kontak fasilitator, serta instruksi AI disetarakan. Narasi boleh memakai arah masa depan atau tujuan umum; pengalaman sensitif tidak wajib diungkap dan keheroikan/akhir positif tidak dinilai. Tidak memakai praktik biasa tanpa kontak sebagai kontrol utama karena pertanyaannya adalah manfaat tambahan narasi.

**Estimand sasaran:** selisih rerata proporsi slot tindakan dengan bukti terverifikasi per mahasiswa jika ditugaskan N dibanding C pada populasi pilot yang dirandomisasi, dengan strategi mengikuti penugasan awal meskipun peserta tidak memakai format sepenuhnya. Ini estimand penugasan, bukan efek hanya pada pemakai yang patuh. Empat slot merupakan pengamatan berulang dalam satu orang; unit analisis utama tetap mahasiswa.

Untuk peserta i, `Y_i = jumlah slot berstatus V / 4`, rentang 0–1. Estimator utama yang direncanakan ialah `rerata(Y | N) − rerata(Y | C)`, dilaporkan juga dalam poin persentase. Denominator tidak dikurangi menjadi hanya tugas yang dikirim, hanya minggu yang diikuti, atau hanya peserta lengkap. Keputusan tentang penarikan izin data dibahas pada bagian missingness.

## 3. Jadwal dan kesetaraan dosis

Untuk menyelaraskan budget terbaru koordinator, usulan konteks 20 menit dibagi 10 menit per minggu:

| Komponen | Minggu 1 | Minggu 2 |
|---|---|---|
| Konteks/orientasi singkat yang sama | 10 menit | 10 menit |
| Transfer mandiri tanpa AI | Baseline, 20 menit | Post, 20 menit |
| Siklus praktik | 60 menit | 60 menit |
| Total tambahan terjadwal | 90 menit | 90 menit |

Total terjadwal adalah **180 menit per peserta**. Siklus 60 menit dapat dibagi: refleksi/perencanaan 10; tindakan pertama 15; feedback/akses bantuan 10; tindakan kedua 15; peninjauan dan unggah bukti 10 menit. Ini alokasi awal yang harus diuji kelayakan perangkatnya sebelum pelaksanaan, bukan hasil pengukuran durasi aktual. Uploader, pencatatan, dan bantuan termasuk waktu tersebut; tidak ada tugas tambahan tersembunyi.

Satu set tugas akademik ringkas beserta rubrik ditetapkan sebelum pilot, sebanding untuk kedua arm. Dua tindakan tiap minggu didaftarkan **sebelum** pelaksanaan siklus: ID slot, tindakan, hasil minimum yang diharapkan, sumber, kriteria proses, deadline, dan bukti yang dapat diterima. Pergantian tujuan/strategi diperbolehkan secara berversi sebelum tindakan pengganti dikerjakan; jangan mengganti tugas dengan tugas lebih mudah sesudah hasil diketahui lalu menyebutnya rencana awal. Jumlah peluang tetap empat; tidak menambah slot untuk menaikkan skor.

## 4. Rubrik bukti dan status data

Slot **V, verified**, memerlukan paket bukti yang: (a) terkait slot/rencana yang tercatat sebelum pekerjaan; (b) memuat artefak minimum yang sesuai tindakan; (c) memiliki waktu/provenance yang dapat ditelusuri; dan (d) memperlihatkan langkah yang diwajibkan rubrik, termasuk jejak feedback/revisi jika slot itu memang tugas revisi. Rubrik menilai penyelesaian proses yang teramati. Upaya yang menghasilkan jawaban salah dapat tetap V bila tindakan yang direncanakan benar-benar dilaksanakan; ketepatan/penguasaan dinilai terpisah.

| Status | Makna | Perlakuan pada dokumentasi utama |
|---|---|---|
| V | Bukti cukup bahwa tindakan memenuhi kriteria proses | Satu keberhasilan terverifikasi |
| X | Bukti tersedia tetapi tidak memenuhi kriteria proses | Tidak masuk pembilang; alasan terdokumentasi |
| S | Hanya pengakuan peserta, tanpa bukti memadai | Tidak masuk pembilang; perilaku sebenarnya belum terverifikasi |
| M | Bukti tidak diserahkan/tidak tersedia | Tidak masuk pembilang; bukan bukti tindakan tidak terjadi |
| U | Bukti tak dapat dibaca atau dinilai | Tidak masuk pembilang; catat kendala teknis/adjudikasi |
| W | Izin penggunaan data ditarik | Ikuti ketentuan consent; jangan menganggapnya nol perilaku |

Jadi `V/4` adalah **proporsi tindakan terdokumentasi terverifikasi**, bukan perkiraan tanpa syarat atas semua perilaku aktual. Laporkan distribusi X/S/M/U per arm, proporsi bukti yang dapat diadjudikasi `(V+X)/(4n)`, serta kelengkapan rencana. Penilai boleh memberi satu kesempatan klarifikasi teknis dengan aturan/waktu sama, tanpa coaching isi setelah deadline; simpan status awal dan final.

Untuk sensitivitas, laporkan batas dokumentasi terhadap slot S/M/U: batas bawah memakai hanya V; batas atas menambahkan slot yang masih mungkin berhasil di antara S/M/U, tetap dibagi empat. X tidak ditambahkan sebagai keberhasilan kecuali adjudikasi mengubahnya dengan bukti. Batas selisih antarkelompok dihitung dengan memasangkan bawah N–atas C dan atas N–bawah C. Ini rentang ketidaktahuan, bukan interval confidence atau imputasi bahwa semua missing berhasil/gagal.

Penarikan consent dapat mengharuskan penghapusan data. Sasaran tetap seluruh peserta yang dirandomisasi, tetapi tidak menjanjikan kelengkapan ITT dengan data yang tidak boleh disimpan. Jika ketentuan consent mengizinkan hitungan agregat anonim, laporkan denominator penugasan serta banyaknya data yang tidak dapat digunakan. Jika tidak mengizinkan, sajikan analisis data yang sah tersedia dan nyatakan bahwa estimand seluruh randomisasi tidak teridentifikasi; gate manfaat tidak boleh diluluskan dari complete-case yang tampak lebih baik. Aturan retensi/penghapusan harus jelas sebelum kontak peserta.

## 5. Transfer mandiri dan hasil lain

**Transfer mandiri** adalah hasil pendukung terpisah: satu tugas baseline dan satu tugas post pada kasus paralel, 20 menit masing-masing, tanpa AI/catatan bantuan. Semua arm memakai prosedur yang sama; mode pengawasan dan cara memeriksa aturan tanpa-AI harus siap, bukan diasumsikan terpenuhi. Gunakan rubrik proyek 0–8: empat dimensi masing-masing 0–2, yaitu ketepatan klaim, penalaran yang menghubungkan klaim–bukti, pengenalan batas/ketidakpastian, dan koreksi atau penerapan konsep pada kasus baru. Rubrik dan contoh jangkar harus dikalibrasi sebelum randomisasi; belum disebut instrumen psikometrik tervalidasi.

Laporkan skor post dan baseline terpisah, lalu selisih rerata post antarkelompok dan perubahan pre–post sebagai deskripsi tambahan. Nilai transfer yang tidak tersedia tidak diberi nol. Tidak meluluskan mastery UAS atau mengklaim kenaikan prestasi akademik dari tugas pilot tersebut. Indikator sekunder lain dapat berupa kualitas revisi, penggunaan bantuan, pengalaman makna/relasi, kontaminasi antararm, serta beban; pilih instrumen atau pertanyaan eksploratorinya sebelum data dan jangan gabungkan semuanya menjadi satu indeks pemenang.

## 6. Randomisasi, penilaian, dan reproduksibilitas

Setelah 24 consent dan baseline lengkap serta eligibility ditetapkan, petugas alokasi yang belum dinamai membuat urutan 1:1 menggunakan blok acak berukuran empat; enam blok menghasilkan 12 peserta tiap arm. Seed contoh usulan `20261201` dan versi algoritma disimpan pada berkas alokasi privat sebelum pelaksanaan, tidak dipublikasikan kepada perekrut/peserta sebelum alokasi. Jangan memilih seed yang menghasilkan keseimbangan atau efek yang disukai. Catat penyimpangan, perpindahan arm, serta paparan prompt kelompok lain; analisis utama mengikuti penugasan awal.

**Dua penilai menilai seluruh paket bukti dan transfer secara independen sebelum adjudikasi.** Hapus label arm, narasi/refleksi, serta identitas dari paket tindakan; penilai menerima artefak tugas dan rubrik proses. Pembutaan mungkin tidak sempurna jika konten mengungkap arm; catat kebocoran yang diketahui tanpa menjanjikan double-blind penuh. Simpan skor kedua penilai, agreement awal, alasan selisih, dan keputusan konsensus; fasilitator bukan satu-satunya pemutus semua hasil. Tidak mengasumsikan penilai atau fasilitator sudah tersedia.

Skema rencana data: peserta ber-ID anonim; tabel alokasi terpisah; empat baris slot per orang; tabel dua penilaian per paket; dua transfer per orang; log durasi, dukungan, fidelity, consent, dan deviasi. Kolom minimum slot: participant_id, arm berakses terbatas, week, slot_id, plan_version, registered_at, deadline, submitted_at, evidence_path/hash, status_rater1/2, consensus_status, reason, dan data_kind. Data mentah dibekukan; pembersihan dan derivasi dilakukan ke keluaran baru.

Fase 05 kelak menyiapkan skrip pemeriksaan ID unik, tepat empat slot, rentang minggu/status/skor, waktu rencana, jalur bukti, duplikat, missingness dan konsistensi kategori; hitungan utama diuji pada kasus normal, data kosong/duplikat, serta skor tidak valid. Catat versi Python/paket, seed analisis, hash, command, stdout, dan output aktual. Belum ada skrip pilot atau dataset partisipan yang dijalankan pada Fase 04.

## 7. Analisis ketidakpastian yang direncanakan

Laporkan ukuran kelompok, status kelengkapan, mean/median/rentang Y, perbedaan rerata, serta interval eksploratori. Usulan algoritma adalah bootstrap pada **peserta** secara terpisah dalam arm, 10.000 replikasi dengan seed analisis tetap, interval persentil 95%; ulangi pada analisis sensitivitas yang dinyatakan. Jangan menganggap 96 slot sebagai 96 peserta independen. Sampel kecil, skor diskret, dan missingness membatasi stabilitas interval; interval tidak mengatasi bias pengukuran atau hilangnya data.

Tidak ada power analysis yang menunjukkan pilot mampu mengonfirmasi efek, kesetaraan, atau noninferiority. Tidak menggunakan hasil tidak signifikan sebagai bukti sama efektif. Tidak melakukan pencarian subgroup, pemilihan outcome, atau perubahan ambang setelah melihat hasil. Jika metode bootstrap tidak layak pada data ekstrem/kosong, laporkan keterbatasan dan statistik deskriptif; jangan mengarang interval.

## 8. Gate kelayakan dan sinyal manfaat — usulan prospektif

Gate berikut merupakan rekomendasi worker untuk koordinator, bukan keputusan pelaksanaan yang sudah disetujui manusia:

- **Prasyarat wajib:** 24 peserta sesuai eligibility/consent dalam jendela 14 hari; prosedur/rubrik, izin, dukungan, randomisasi, dua penilai, dan pengelolaan data siap. Jika tidak terpenuhi, jangan mulai pilot lapangan atau mengganti ukuran sampel diam-diam.
- **Kelengkapan:** ≥80% dari seluruh slot dapat diadjudikasi V/X dan ≥80% peserta memiliki post-transfer; laporkan masing-masing arm. Perbedaan cakupan V/X lebih dari 20 poin persentase antarkelompok memerlukan revisi sistem bukti sebelum membaca selisih utama sebagai sinyal manfaat.
- **Fidelity:** seluruh peserta ditawari sesi sesuai arm; ≥80% sesi mingguan mengikuti skrip/topik/waktu yang ditetapkan. Penolakan narasi atau kebutuhan format alternatif dicatat sebagai uptake, bukan dipaksa agar fidelity tampak tinggi.
- **Penilaian:** agreement mentah awal ≥80% pada keputusan V vs bukan-V di seluruh slot yang dapat dinilai kedua penilai; denominator dan pasangan tidak dapat dinilai dilaporkan. Tidak mengklaim angka ini sebagai kappa atau validitas rubrik.
- **Beban dan kelayakan:** ≥80% peserta yang melaporkan durasi berada pada ≤90 menit tambahan tiap minggu, cap sumber daya tidak terlampaui, serta tidak ada kewajiban membuka kisah sensitif. Jika batas waktu akan terlampaui, hentikan tambahan tugas dan catat penyimpangan/missingness.

**Ambang manfaat eksploratori yang diusulkan:** selisih titik Y ≥0,15 (15 poin persentase, setara 0,6 tindakan terverifikasi dari empat pada rerata) dengan semua gate kelayakan terpenuhi, tanpa penurunan titik transfer yang bermakna secara operasional atau sinyal beban yang tidak diterima. Guardrail awal untuk transfer: selisih titik ≤−1 dari skala 0–8 memicu peninjauan, bukan diagnosis penurunan penguasaan umum. Interval dan rentang missingness tetap dilaporkan; bila mencakup kerugian substantif, nyatakan sinyal belum cukup jelas.

Jika titik ≥0,15 tetapi interval mencakup nol, sebut **kandidat untuk studi lanjutan yang masih tidak pasti**, bukan manfaat terbukti. Jika hanya pemaknaan berubah, jangan meluluskan manfaat tindakan. Jika gate gagal, prioritaskan revisi pelaksanaan/ukuran; jika selisih ≤−0,10 atau guardrail transfer terpicu, pertimbangkan mengganti/menghapus lapisan naratif. Angka 0,15, −0,10, −1 dan batas kelengkapan merupakan toleransi desain usulan, bukan minimal clinically/educationally important difference tervalidasi. Koordinator perlu memilih versi final sebelum data; setiap iterasi baru mempertahankan laporan negatif dan perubahan prospektifnya.

## 9. Budget, prasyarat, dan fallback

Keputusan budget terbaru koordinator: **maksimum 36 jam staf** — fasilitator 12 jam, dua penilai masing-masing 8 jam, analis 8 jam — dan **maksimum Rp500.000 biaya langsung**. Ketersediaan orang/dana belum dikonfirmasi. Biaya ini cap usulan, bukan pengeluaran aktual atau janji kompensasi. Semua kerja persiapan, kalibrasi, scoring penuh, adjudikasi, komunikasi, analisis, dan arsip harus masuk cap; apabila dry-run memperlihatkan cap tak layak, revisi sebelum pilot. Pada ukuran maksimum terdapat 96 slot dan 48 paket transfer; masing-masing penilai menerima seluruh 144 paket. Kelayakan kecepatan/ketelitian penilaian belum dibuktikan.

Prasyarat lapangan meliputi akses populasi yang sah, persetujuan sukarela tanpa kaitan nilai kuliah, izin institusi/etik bila diperlukan, tugas yang relevan dan sumber berizin, perangkat privat, aturan AI, serta peran pelaksana dan penilai. Tidak mengarang persetujuan, nama staf, atau kesiapan peserta. Masalah lokal, pilihan nilai pribadi, dan penguasaan manusia juga belum dinilai.

Jika belum tersedia, jalur **software-only** menyiapkan instruksi, formulir, rubrik, skema dan skrip, lalu menguji kasus sintetis berlabel nyata sebagai sintetis. Keluaran tersebut menguji perangkat/validasi hitungan, bukan manusia; tidak menghasilkan estimasi efek intervensi, memenuhi gate pilot manusia, atau menjadi alasan menyebut solusi promising secara empiris.

## 10. Pemeriksaan aktual worker dan handoff

Worker memeriksa konsistensi rencana dengan review/fondasi, memisahkan konstruk, merinci denominator/missingness, dan menyesuaikan angka mengikuti keputusan koordinator terbaru. Hitungan kapasitas serta alokasi waktu diperiksa secara deterministik pada catatan desain pendukung. Tidak ada data pilot yang diciptakan atau dianalisis. Koordinator dapat mengintegrasikan rekomendasi ini ke proposal dan evaluation-plan.json, merekonsiliasi ambang secara eksplisit, lalu menyerahkan prasyarat belum siap pada handoff Fase 05.
