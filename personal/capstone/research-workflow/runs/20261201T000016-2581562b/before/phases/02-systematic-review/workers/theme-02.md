# Laporan Tema 02 — Review bukti terstruktur terbatas

## Pelaksanaan dan sumber kerja

Fase 02, iterasi 001. Worker membaca plan dan prompt fase, brief/handoff Fase 01, perspektif penulis, serta enam artefak CI: `K-R01`, `K-R02`, `S-R01`, `S-R02`, `P-R01`, dan `P-R02`, masing-masing pada `topics/02-literature-research/01-knowledge/`, `02-skills/`, dan `03-ai-prompts/`. Artefak CI memandu validasi, kartu bukti, sintesis konsep, dan pencatatan kekurangan; bukan bukti efektivitas solusi penulis.

Enam query terencana dijalankan melalui web search, kemudian diulang satu per satu untuk memperoleh rekaman URL per query setelah reconnaissance berbentuk batch. Delapan query follow-up mencari teks asli atau memverifikasi judul/penulis. Query, URL yang benar-benar muncul, sumber yang diinspeksi, jenis akses, dan kandidat dicatat dalam `evidence/theme-02/searches.json`. Tidak dilakukan ekspor Scopus/PsycINFO/Web of Science, penelusuran Google Scholar langsung, atau klaim saturasi. Tanggal pencarian dan cutoff menggunakan 1 Desember 2026, Asia/Jakarta; jam tepat tidak direkam.

`studies.json` merekam 17 kandidat: enam masuk ekstraksi inti, tujuh menunggu teks/metadatanya memadai, dan empat konteks/review. Jumlah itu adalah kandidat yang dipilih dan direkam dari pencarian terbatas, bukan seluruh hasil indeks. Tidak ada artikel yang dihitung dua kali karena muncul di PubMed, penerbit, dan repositori. Seri beberapa eksperimen dalam satu artikel tetap satu artikel; jumlah studi individual tidak ditambahkan ke jumlah artikel.

## Bukti inti dan batas interpretasi

Kartu singkat serta lokasi asli tersimpan pada `sources/theme-02/N01.md`, `N02.md`, `N03.md`, `N04.md`, `N05.md`, dan `N11.md`. Angka, satuan, ketidakpastian, desain, pembanding, sampel, kelemahan, serta perbedaan rekomendasi penulis dan inferensi penelaah berada pada `evidence/theme-02/studies.json`.

| Rumpun konsep | Studi inti | Apa yang harus dibedakan |
|---|---|---|
| Kerangka hero’s journey dan makna | N01 Rogers dkk. | Makna subjektif jangka pendek, manfaat di atas kontrol pasif/tugas kontrol, dan perbandingan aktif bukan hasil yang identik |
| Agency/komunion dan penyesuaian | N02 Guðmundsdóttir dkk. | Asosiasi narasi berbeda dari pelatihan; hasil preregistrasi berbeda dari eksplorasi |
| Tujuan/rencana dan performa | N03 Dekker dkk.; N11 Dobronyi dkk. | Bukti manfaat pada suatu konteks hidup berdampingan dengan hasil nol pada konteks lain |
| Feedback, monitoring, dan refleksi | N04 Bellhäuser dkk. | Proses harian yang dilaporkan berbeda dari penguasaan objektif atau trait umum |
| Perumusan tujuan dalam konteks Asia | N05 Thian dkk. | Produk kalimat yang lengkap berbeda dari perubahan perilaku atau prestasi |

Konvergensi terbatas: praktik refleksi dapat dijabarkan menjadi kegiatan dan outcome tertentu; hasil perlu dinilai pada tingkat, jangka waktu, dan populasi yang benar. Ketegangan utama ialah bukti performa yang tidak seragam dan ketidakselarasan antara outcome narasi/psikologis serta outcome tindakan/akademik. Tidak ada dasar untuk menggabungkan d makna hidup, koefisien proses diary, persen kelengkapan kalimat, kredit ECTS, dan perbedaan nilai menjadi satu skor performa atau meta-analisis sederhana.

## Implikasi untuk hipotesis penulis

Inferensi penelaah: pertahankan agency, redemption, dan komunion sebagai orientasi nilai penulis, lalu pisahkan mekanisme intervensinya. Kandidat desain yang layak diselidiki adalah struktur tujuan → tindakan → monitoring/feedback → revisi, dengan lapisan kisah hidup sebagai tambahan yang nilai gunanya perlu dibandingkan. Ini usulan berbasis pola bukti terbatas, belum proposal final atau penetapan pemenang.

Kandidat celah dalam himpunan ini: keteralihan ke mahasiswa tingkat dua STI ITB; manfaat tambahan narasi dibanding refleksi/perencanaan aktif; hubungan perubahan cerita dengan hasil belajar/tindakan; dan perbedaan penerimaan lintas budaya. Ini bukan klaim bahwa belum ada penelitian tersebut di seluruh bidang. AI belum terbukti sebagai penyebab urgensi khusus pada sasaran lokal; sumber konseptual tentang chatbot tidak dihitung sebagai uji efektivitas AI.

## Keterbatasan akses dan koreksi

DOI APA untuk N01/N07 terhalang redirect; N01 diverifikasi lewat PDF artikel asli, N07 tetap terbatas abstrak karena salinan institusi juga404. N08 penerbit403. N09 hanya abstrak/referensi. N10 Nature gagal redirect. N13 PDF institusi403. N12/N15 belum diverifikasi mendalam dalam follow-up terbatas. Artikel review/proposal N06/N14/N16/N17 dicatat sebagai konteks, tidak dihitung memenuhi syarat studi primer.

Perbedaan tahun online/volume dicatat, tidak dihitung sebagai artikel terpisah. Inkonstistensi denominator N05 dan N11 dipertahankan dalam record. Tidak dilakukan pemeriksaan database retraksi menyeluruh; tidak ada klaim semua sumber telah lolos clearance retraksi. Sumber berbayar yang tidak terbaca tidak diisi dari ingatan atau ringkasan pihak ketiga. Tidak ada PDF/teks artikel penuh disalin ke workspace; hanya metadata, lokasi, angka faktual, dan kartu ringkas tanpa kutipan langsung.

## Pemeriksaan aktual dan handoff

Worker membaca bagian metode, hasil/tabel, dan diskusi/keterbatasan pada sumber asli enam artikel inti yang tersedia. Ekstraksi mendalam tidak dilakukan dari abstrak saja. Log membedakan URL hasil search, inspeksi excerpt, dan pembukaan teks asli; jumlah tersebut tidak disamakan dengan jumlah hasil semesta pencarian. Pemeriksaan otomatis berikutnya memeriksa validitas JSON, keunikan ID, field wajib, kaitan record log–studi, keberadaan kartu, dan ketiadaan placeholder.

Handoff Tema04: audit outcome terhadap lokasi asli, angka sampel/denominator, perbedaan tahun, dan kesebandingan; deduplikasi artikel dengan temuan Tema06. Handoff koordinator: konsolidasikan protokol aktual dan keterbatasan, gunakan studi berlawanan sebagai bahan keputusan, dan jangan menaikkan hasil ini menjadi pembuktian solusi penulis atau kebutuhan lokal. Fase03 tidak dijalankan oleh worker ini.
