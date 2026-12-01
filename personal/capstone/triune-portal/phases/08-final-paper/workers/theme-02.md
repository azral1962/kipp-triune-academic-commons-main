# Tema02 — Audit rujukan dan batas klaim draf08

Audit ini membandingkan draf substantif paper.qmd dan18baris claim-evidence.csv dengan registry Fase02 serta fondasi03 yang sebelumnya diverifikasi. Tidak ada pencarian, pembukaan ulang sumber primer, atau verifikasi pribadi manusia baru pada tugas ini. Audit terbatas pada11sumber pilihan: A01,A04,R01,C01,C02,C06 danF01–F05; bukan seluruh korpus.

## Hasil metadata dan klaim sumber

Pemeriksaan Python menunjukkan judul, daftar penulis, tahun, DOI dan URL dari11rekaman selected-references.json sama persis dengan record terdahulu. JSON [reference-checks](../evidence/theme-02/reference-checks.json) mempertahankan metadata dan qualifier yang diperlukan. Kesamaan registry bukan pemeriksaan keabsahan ulang penerbit/DOI.

|Sumber|Qualifier yang diperiksa pada draf|Penilaian lokal|
|---|---|---|
|A01|Sekolah menengah/matematika Turki;2.848siswa-sesi, unit0–1; ujian segera; null tutor bukan equivalence.|Sesuai registry; bukan efek paper/retensi lokal.|
|A04|117mahasiswa,1,970poin/p0,037; pengetahuan/transfer nonsignifikan; konflik CN/CL dan no-tool tidak terverifikasi.|Sesuai; draf tidak menyebut tes pasti mandiri.|
|R01|Reflective/hybrid versus directAI; hybrid–reflective nonsignifikan; waktu/pelatihan/beban berbeda.|Sesuai; tanpa angka efek baru atau keunggulan intrinsik paket.|
|C01|PeerWise/proses kualitatif.|Tidak diklaim RCT/efek kausal penguasaan.|
|C02|OER historis dengan confounding.|Desain dibatasi benar; tautan bibliografi perlu koreksi di bawah.|
|C06|Revisi satu kelompok dengan feedback multi-sumber.|Sesuai; bukan isolasi sebab atau bukti novelty global.|
|F01–F05|SiklusSRL,feedback,evaluative judgement,performance–learning dan unit regulasi.|Sesuai ringkasan konsep; bukan trial Portal atau validasi rubrik. F02issue2006/online2007,F03volume2018/online2017,F05paginasi manuskrip dibedakan.|

## Temuan yang disampaikan kepada koordinator

1. **Tautan C02 salah:** bibliografi membentuk https://doi.org/not_available meskipun narasi mengatakan tidak ada DOI. Gunakan URLprimer registry https://www.isetl.org/ijtlhe/pdf/IJTLHE3386.pdf; tidak membuat DOI baru. Metadata selected-references.json sendiri sudah mempertahankan nilai absent dengan benar.
2. **Unit claimmap C16 salah:** tertulis7minutes/rating; hitungan420menit/60respons adalah7menit **per respons**, yang masing-masing memuat empat dimensi. Body paper sudah memakai perrespons. Ganti teks claimmap; jangan menyebut7menit perdimensi.
3. Saran keterbacaan bibliografi: untuk sumber tepat dua penulis, nama keduanya dapat ditulis penuh (C06,F02,F04,F05); metadata lengkap sudah tersedia. Ini penyempurnaan gaya, bukan dugaan penulis tambahan.

[draft-checks.json](../evidence/theme-02/draft-checks.json) merekam hash snapshot yang benar-benar diperiksa dan dua temuan awal. Tidak mengedit paper/CSV bersama. Koordinator perlu mengonfirmasi koreksi sebelum render final snapshot. Tidak menyatakan isu selesai sebelum pembacaan ulang.

## Batas inferensi dan status

Draf sudah berlabel v0.1-synthesis-draft, bukan final uji efektivitas; abstrak/hasil membedakan literature, usulan pilot dan perangkat sintetis. Angka29tes suite/13command/19assertion diatribusikan ke log05, bukan outcome mahasiswa. Worker ini tidak mengaudit ulang perhitungan/software tersebut; cakupan itu Tema04.

Tidak ada efek lokal, CI manusia, reliabilitas penilaian atau feasibility yang diisi dari pustaka/fixture. H1/H2 tetap belum diuji. Decision07 tetap investigate sebagai rekomendasi pendahuluan koordinator, bukan keputusan pemilik, runnerproceed atau gatecomplete. PI tetap hadir diB3; kontribusiCI sesudahukur berarti feedbackloop tidak diuji. Fondasi tidak meniadakan ketidakpastian/null studi terdahulu.

Rencana08/prompt, selectedregistry, paper substantif, claimmap dan decision07 dibaca; template awal v1.0-final ditemukan sebelum diganti koordinator dan tidak diperlakukan sebagai draft substantif. Enam CIresearch telah dibaca pada rangkaian tugas; prinsip yang diterapkan adalah lokasi sumber, metadata tanpa tebakan, sintesis dari record tersedia dan pembatasan generalisasi. Tidak mengklaim seluruh modul/sumber dibaca ulang utuh pada fase08.

Selesainya audit pekerja hanya menambah provenance peninjauan draf. Gate empiris/final ilmiah tetap belum terpenuhi, readiness dan data manusia tetap diperlukan. Identitas penulis, refleksi, confidence, mastery dan izin publikasi tidak dibuat.

