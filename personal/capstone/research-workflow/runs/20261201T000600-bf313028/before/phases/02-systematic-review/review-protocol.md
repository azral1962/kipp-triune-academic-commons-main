# Protokol review Fase 02

## Research questions and scope

Pertanyaan utama: pendekatan apa yang didukung bukti untuk membantu mahasiswa menghubungkan aspirasi, tindakan belajar, respons terhadap kegagalan, dan relasi bermakna; serta apa dasar dan batas pendekatan kisah hidup dengan agency, redemption, dan komunion dibanding alternatifnya?

Desain: tinjauan bukti terstruktur dengan pencarian sistematis terbatas, sintesis naratif, dan audit angka/sumber. Konteks aplikasi adalah mahasiswa tingkat dua STI ITB; studi pada mahasiswa lain dan dewasa umum dipisahkan menurut kedekatan populasi serta hasil. Tidak menguji keadaan lokal STI ITB melalui inferensi literatur luar negeri.

Protokol operasional awal berada di [rencana koordinator](coordination/plan.md), disimpan sebelum pencarian. Protokol tidak diregistrasi eksternal. Rentang eligibilitas: 2000–1 Desember 2026; bahasa Inggris/Indonesia; topik pengarahan diri, refleksi/narasi, agency, redemption/pembelajaran kegagalan, komunion/mentoring/belonging. Kajian ini bukan systematic review komprehensif yang mengklaim cakupan seluruh basis data.

## Databases, dates, exact queries, and supplementary searches

Sumber penemuan: tool pencarian web; verifikasi pada laman penerbit, DOI/indeks resmi, serta repositori penulis atau institusi. Catatan sumber aktual, tanggal, query persis dan keterbatasan tersedia di `search-log.csv` serta JSON worker. Basis data berlangganan, Google Scholar, atau API ilmiah tidak diklaim dicari bila tidak ada rekaman pelaksanaannya.

Rencana awal memuat dua belas query pada empat rumpun: (1) narasi/hero’s journey dan tema identitas; (2) tujuan serta pengaturan belajar; (3) belonging/mentoring; (4) respons kegagalan dan hasil tandingan. String awal lengkap berada pada plan. Follow-up judul persis, DOI, akses teks, dan pemeriksaan koreksi diperbolehkan dan dibedakan dari query penemuan. Tool web tidak menyediakan ekspor seluruh universe hasil; jumlah yang dicatat adalah URL/kandidat yang benar-benar direkam, bukan estimasi total hit.

Tanggal kerja review: 1 Desember 2026 menurut konteks pengguna Asia/Jakarta. Rekaman bertimestamp lain harus dipertahankan dan dijelaskan jika ada perbedaan waktu sistem. Cutoff artikel tetap tanggal ini.

## Inclusion and exclusion criteria

**Inti empiris:** artikel primer peer-reviewed yang melaporkan desain/metode dan hasil yang relevan, dengan teks asli yang cukup untuk memeriksa klaim. Prioritas mahasiswa; studi dewasa umum dapat disertakan sebagai bukti mekanisme tidak langsung dengan penjelasan batas transfer. Desain eksperimental, kuasi-eksperimental, longitudinal, dan observasional dibedakan; studi deskriptif dapat menunjukkan kelayakan praktik, tidak otomatis menunjukkan efektivitas.

**Konteks terpisah:** teori, review, dan pedoman metode yang diperlukan untuk definisi atau pelaporan, tanpa dihitung sebagai studi primer pembuktian solusi.

**Tidak masuk inti:** preprint tanpa publikasi peer-reviewed yang terverifikasi; opini populer; duplikat laporan yang sama; populasi/topik di luar cakupan tanpa relevansi mekanisme; serta kandidat hanya abstrak atau teks tidak tersedia untuk pemeriksaan mendalam. Kandidat terakhir diberi status awaiting_fulltext, bukan dilengkapi dari ingatan dan bukan dinyatakan tidak relevan.

Tidak ada batas berhenti pada lima paper. Pencarian yang selesai adalah batch query dan verifikasi terbatas yang direkam, bukan klaim kejenuhan bidang. Tidak ada klaim screening terhadap semua hasil yang pernah ditampilkan tool; alur seleksi terbatas pada kandidat dalam registry review.

## Duplicate handling and screening procedure

Normalisasi DOI dan judul untuk mengidentifikasi laporan yang sama; DOI yang sama pada laman penulis/penerbit adalah satu paper. Paper dengan beberapa eksperimen dicatat sebagai satu laporan dan sub-studi di lokasi hasil, bukan beberapa paper independen. Artikel koreksi dikaitkan ke paper asli dan tidak dihitung sebagai trial baru.

Dua worker AI menelusuri rumpun berbeda; ini bukan dua penilai manusia independen yang melakukan screening seluruh rekaman yang sama. Koordinator memeriksa kelayakan dan sumber kunci, sementara Tema 04 mengaudit kesebandingan/angka. Rekam keputusan dan alasannya pada `screening.csv`; pertahankan status include, exclude, context, atau awaiting_fulltext. Jejak duplikasi tetap disimpan dalam registry jika ada, tanpa menggandakan sintesis.

Koreksi/retraksi diperiksa sejauh metadata dan laman yang diakses memperlihatkannya. Tidak adanya tanda pada halaman bukan sertifikat bebas koreksi. Kegagalan akses atau notice yang tidak terbaca dicatat; versi terkoreksi dipakai bila tersedia. Verifikasi AI tidak ditulis sebagai verifikasi primer oleh penulis manusia.

## Extraction fields and study-quality assessment

Catat identitas, judul, penulis/tahun, DOI/URL, tingkat akses, lokasi sumber, populasi, desain, sampel/denominator, intervensi, pembanding, metrik, nilai/satuan/ketidakpastian yang benar-benar dilaporkan, hasil negatif, keterbatasan, dan rekomendasi. Pisahkan rekomendasi penulis studi dari usulan reviewer. Nilai yang tidak tersedia ditandai unreported atau null, tidak ditebak.

Penilaian kualitas deskriptif dilakukan pada domain desain/alokasi, kesetaraan pembanding, jenis pengukuran, attrition/follow-up, analisis/pelaporan, dan keteralihan. Ini bukan penggunaan resmi instrumen RoB2, ROBINS-I, atau GRADE. Ketidakselarasan internal angka atau tanggal publikasi dicatat eksplisit dan tidak diselesaikan dengan memilih angka yang paling mendukung gagasan.

## Synthesis, metric comparability, limitations, and protocol amendments

Sintesis berbasis mekanisme dan jenis hasil: makna/identitas; regulasi/perilaku belajar; hasil akademik; serta dukungan/belonging dan respons kegagalan. Tidak menggabungkan GPA, retensi, makna hidup, waktu belajar, dan kualitas pernyataan tujuan menjadi skor tunggal. Tidak membuat peringkat efektivitas dari besar angka pada skala berbeda atau menyatakan signifikansi pada satu perbandingan berlaku untuk perbandingan lain.

Audit kuantitatif hanya menghitung rekaman pencarian/kandidat dan memeriksa konsistensi ekstraksi. Tidak dilakukan meta-analisis, penjumlahan sampel lintas paper yang mungkin bertumpang tindih, atau konversi effect size tanpa dasar data.

Keterbatasan desain review: pencarian web terbatas dan ranking tidak transparan; bias akses/bahasa; seleksi dan sintesis berbantuan AI; tidak ada pencarian seluruh database berlangganan, double-screening manusia, atau preregistrasi eksternal; batas transfer ke konteks lokal. Jumlah akhir disajikan dari rekaman aktual setelah audit, dengan sumber hitungan lokal yang dapat dijalankan ulang.

Amendemen/keputusan pelaksanaan yang harus dilaporkan pada paper: penggunaan sumber penulis ketika publisher/DOI terhalang; penanganan paper koreksi; pemisahan sumber abstrak-only dan preprint; serta perbedaan tanggal terbit online dan tahun volume. Perubahan ini merupakan transparansi akses dan klasifikasi, bukan alasan menyembunyikan hasil yang melemahkan solusi.

## Pelaksanaan aktual dan adjudikasi akhir

Registry final memuat **39 rekaman query**, dengan **45 eksekusi termasuk pengulangan**. Enam query awal Tema02 dijalankan dalam reconnaissance batch dan diulang individual; metadata execution_count mempertahankan perbedaan tersebut. Query tindak lanjut dan pemeriksaan koordinator dibedakan jenisnya dalam log. Kolom result_count menghitung URL yang direkam sebagai surfaced/selected menurut log masing-masing, bukan semua hasil indeks dan bukan jumlah URL yang seluruhnya dibuka.

Ada **34 laporan kandidat unik yang direkam**, tanpa duplikat DOI/judul yang teridentifikasi pada himpunan ini: **10 inti empiris**, **7 konteks**, **16 menunggu teks/metadata memadai**, dan **1 di luar fokus**. Ini bukan alur PRISMA seluruh hasil penemuan. Kartu beberapa publikasi dari kohort sama dipisahkan secara bibliografis tetapi tidak dihitung sebagai trial independen baru. Ada **21 baris outcome** dalam matriks untuk sepuluh paper inti; jumlah baris bukan jumlah trial atau peserta.

Adjudikasi akses **A05**: worker awal mengusulkan include dari bagian teks asli yang terindeks dan manuskrip lama untuk triangulasi. Koordinator menurunkannya menjadi awaiting_fulltext agar inti hanya memakai versi jurnal yang akses metode/hasilnya cukup dapat diperiksa; keputusan worker asli dipertahankan sebagai provenance. Hasil A05 tidak dipakai sebagai bukti inti atau dirata-ratakan dengan versi manuskrip.

Untuk A01, koordinator membaca sumber penulis yang secara eksplisit menandai suplemen terkoreksi terkait TableS6 (12 September 2024); metadata erratum juga terlihat pada PubMed. Teks penuh notice jurnal403. Interval yang tampak tidak konsisten pada ekstraksi PDF tidak ditebak. Untuk N12, tahun kandidat yang belum terverifikasi dikosongkan pada registry konsolidasi. Ketidakselarasan denominator N05 dan N11 dipertahankan; N/ukuran sampel menurut outcome dibedakan.

Hitungan dapat dijalankan ulang dengan `python personal/capstone/research-workflow/phases/02-systematic-review/code/consolidate_review.py` dari akar repositori. Registry dan ringkasan berada pada `evidence/coordinator/`. Skrip tidak melakukan pencarian atau membuat temuan baru; ia mengonsolidasikan rekaman aktual dan menerapkan adjudikasi yang eksplisit.
