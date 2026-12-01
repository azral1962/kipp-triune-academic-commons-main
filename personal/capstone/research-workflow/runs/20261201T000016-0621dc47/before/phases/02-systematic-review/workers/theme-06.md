# Worker Tema 06 — Alternatif, kegagalan, dan hasil tandingan

**Fase 02, iterasi 001.** Pencarian web aktual dilaksanakan mengikuti rumpun Q07–Q12. Sumber asli menjadi dasar; berita dan Wikipedia tidak menjadi bukti. Log JSON dan kartu sumber berada pada subfolder tema. Tidak ada riset lapangan atau klaim keadaan STI ITB.

## Pelaksanaan dan cakupan

Dilaksanakan 6 query terencana dan 13 query tindak lanjut, total **19 pemanggilan query** (termasuk satu pengulangan Q11), melalui `web.run search_query`. Enam query awal dikirim dalam dua batch; log menyimpan setiap string, tanggal lokal, dan URL relevan yang benar-benar ditinjau. Log ini bukan ekspor hasil lengkap basis data.

Sebanyak **15 kandidat artikel** dinilai dan direkam: **5 include**, **2 context**, **7 awaiting_fulltext**, dan **1 exclude**. Ini jumlah kandidat yang benar-benar dipertimbangkan worker, bukan perkiraan seluruh hasil internet. Lima include adalah artikel A01–A05. A02 dan A07 berasal dari kohort mentoring yang sama; hanya A02 digunakan pada inti. Abstrak saja tidak dipakai untuk ekstraksi mendalam.

Akses A05 terbatas: bagian asli Methods/Results/Conclusion terbaca melalui indeks pencarian penerbit, sementara direct open403 dan PMC menampilkan challenge. Manuskrip asli Ifo2021 dibaca sebagai triangulasi; efek numerik spesifik versi lama tidak dipindahkan ke versi jurnal2022. Jika protokol koordinator memerlukan direct fulltext tanpa batas akses, ubah A05 menjadi awaiting_fulltext.

## Sintesis alternatif dan batas klaim

- **Dukungan relasional bukan satu mekanisme universal.** A01 menunjukkan pentingnya kesempatan kontekstual untuk merasa menjadi bagian komunitas; A02 mendukung relasi mentoring nyata pada populasi tertentu. A05 mengingatkan bahwa perubahan motivasi tidak otomatis menjadi kredit akademik. Komunion dapat diturunkan menjadi akses dan kualitas dukungan; tidak cukup diwakili tulisan tentang relasi.
- **Respons terhadap kegagalan perlu menghasilkan tindakan yang diperiksa.** A03 membedakan usaha dari hasil langsung. A06 memberi sinyal tandingan yang belum peer-reviewed; jangan menjadikannya bukti final bahwa semua reframing merugikan. Prinsip redemption penulis dapat dipertahankan sebagai nilai, sementara jaminan otomatis kemajuan ditolak sebagai klaim ilmiah.
- **Agency perlu mengizinkan revisi tujuan.** A04 merupakan bukti tandingan terhadap asumsi bahwa meminta mahasiswa menetapkan tujuan selalu memperbaiki prestasi. Desain berikutnya perlu menguji tindakan spesifik, memberikan umpan balik, dan membolehkan koreksi arah.
- **Tidak ada peringkat lintas studi.** Hasil berupa usaha detik, nilai terstandar, trajectory keyakinan, penyelesaian tahun pertama, dan kredit semester tidak dapat dijumlahkan atau dibandingkan sebagai satu skor. Konteks AS, Belanda, Jerman, waktu pandemi, dan perbedaan populasi membatasi transfer.

Ini merupakan inferensi lintas sumber oleh worker. Tidak ada bobot keputusan atau pemenang mutlak yang ditetapkan. Perbandingan yang menjanjikan untuk diperiksa lebih lanjut adalah refleksi netral naratif, narasi hidup, mentoring nyata, serta kombinasi; bukti yang ditemukan belum menetapkan manfaat tambahan hero’s journey pada mahasiswa STI ITB.

## Koreksi, duplikat, dan kandidat terbatas

A01 memiliki erratum yang terindeks PubMed pada2024. Teks jurnal erratum tidak dapat dibaca karena403; koordinator telah memperoleh tautan sumber penulis dan suplemen terkoreksi untuk pemeriksaan lanjutan. Ini bukan bukti retraksi. CI hasil ekstraksi interval dari PDF tampak ambigu, sehingga tidak ditranskripsikan. Status koreksi/retraksi artikel lain tidak diperiksa secara universal.

A06 adalah preprint2024, bukan studi peer-reviewed inti. Abstraknya menonjolkan n389, tetapi metode membedakan705awal,611rekaman nilai, dan389survei; jangan menukar denominator atau menyebutnya satu sampel analisis389. A07 adalah publikasi awal kohort A02, bukan replikasi independen. A08–A13 dan A15 tetap menunggu teks yang cukup. A14 dikeluarkan karena outcome perilaku kesehatan bukan fokus akademik/pengembangan pada review ini. Query replikasi hero’s journey tidak menemukan studi independen baru yang layak pada pencarian terbatas ini; tidak menyimpulkan ketiadaan global.

## Sumber CI dan pemeriksaan aktual

Enam modul Tema06 K-P01/K-P02, S-P01/S-P02, P-P01/P-P02 yang dibaca pada Fase01 tetap berada pada path standar `topics/06-academic-problem-solving/`. Penerapannya: alternatif yang adil, pembedaan nilai–hipotesis, kritik asumsi, dan kendali manusia atas bobot. Input yang dibaca pada penugasan ini adalah rencana Fase02, prompt theme-06, dan brief Fase01; isi rencana mengonfirmasi tema06 untuk Q07–Q12.

Pemeriksaan aktual meliputi pencocokan judul/DOI dengan halaman asli pada A01–A05, pembacaan lokasi metode/hasil yang dicatat, penandaan akses403/challenge, pemisahan publikasi kohort sama, pemisahan preprint, dan pencatatan hasil null. Tidak ada screening manusia independen, meta-analisis, eksperimen, atau persetujuan peserta yang diklaim.

## Berkas handoff

- `evidence/theme-06/searches.json`:19 query, exact strings, URL dan batas cakupan.
- `evidence/theme-06/studies.json`:15 kandidat beserta bidang null jika belum tersedia.
- `evidence/theme-06/access-log.json`:12 pemeriksaan akses sumber.
- `sources/theme-06/A01.md` sampai `A15.md`:kartu ringkas dengan lokasi dan tautan asli.

Koordinator dan auditor Tema04 perlu memeriksa denominator per outcome, mempertahankan CI yang belum ditranskripsikan sebagai belum tersedia, dan menggabungkan kandidat dengan sumber Tema02 berdasarkan DOI/kohort. Kesiapan laporan worker ini tidak berarti review komprehensif, validitas solusi akhir, atau bukti lokal.
