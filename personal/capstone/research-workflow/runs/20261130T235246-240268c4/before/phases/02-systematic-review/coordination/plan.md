# Rencana Fase 02 — Review bukti pengarahan diri dan kisah hidup

## Tujuan dan input

Menjawab pertanyaan brief Fase 01 dengan pencarian yang terdokumentasi, verifikasi paper asli, ekstraksi bukti, perbandingan alternatif, dan paper review. Input: `phases/01-initial-perspective/brief.md`, `coordination/handoff.md` pada fase tersebut, serta `input/perspective.md`. Tidak mengubah asumsi awal menjadi fakta lokal.

## Desain dan batas operasional sebelum pencarian

Dilaksanakan sebagai tinjauan bukti terstruktur dengan pencarian sistematis terbatas melalui mesin pencari web dan verifikasi pada penerbit, repositori institusi/penulis, DOI, serta indeks ilmiah yang dapat diakses. Tidak mengklaim ekspor menyeluruh Scopus/PsycINFO/Web of Science atau pencarian Google Scholar bila tidak dijalankan. Unit alur seleksi adalah kandidat artikel yang benar-benar direkam, bukan perkiraan jumlah seluruh hasil mesin pencari. Semua batas akses serta sumber yang hanya dapat dibaca abstraknya dicatat.

Rentang tahun rencana: 2000–1 Desember 2026; bahasa Inggris atau Indonesia; publikasi empiris peer-reviewed. Populasi mahasiswa diprioritaskan. Studi dewasa umum tentang narasi dan mekanisme dapat menjadi bukti tidak langsung dengan label terpisah; jangan menganggapnya langsung membuktikan hasil akademik. Sumber konseptual/review dipakai hanya sebagai konteks terpisah dari inti studi primer. Tidak berhenti pada lima paper; kumpulkan seluruh kandidat layak yang muncul pada pencarian terencana dan follow-up terbatas yang terdokumentasi.

Inti ekstraksi memerlukan teks asli yang cukup untuk memeriksa desain dan klaim. Bila hanya abstrak tersedia, simpan sebagai sumber terbatas/menunggu teks dan jangan gunakan untuk ekstraksi mendalam. Tidak menyatakan pencarian jenuh atau gap global dari himpunan terbatas ini. Protokol final harus membedakan rencana awal, pelaksanaan aktual, dan amendemen.

## Rumpun pencarian terencana

Worker Tema 02 menjalankan enam query awal berikut melalui tool pencarian web, lalu follow-up judul/DOI dan penelusuran sumber yang memang diperlukan:

1. `"hero's journey" "meaning in life" study`
2. `"narrative identity" agency communion redemption university students empirical`
3. `"redemptive" "life stories" "well-being" students`
4. `"goal setting" university students randomized academic performance Morisano`
5. `"self-regulated learning" university students randomized intervention reflection`
6. `"life crafting" university students intervention goal setting academic`

Worker Tema 06 menjalankan enam query awal berikut, ditambah follow-up untuk teks asli:

7. `"social belonging" college randomized trial 2023`
8. `"mentoring" university students randomized trial academic outcomes`
9. `"self compassion" "self improvement" failure experiments Breines Chen`
10. `"learning from failure" university students randomized reflection`
11. `"life story" "hero journey" replication intervention students`
12. `"goal setting" "university" "null" randomized trial`

Query dapat disesuaikan untuk akses teks atau memperjelas temuan; catat string aktual dan alasan, jangan mengganti rekam jejak query awal. Jangan menjadikan media populer, blog, atau ringkasan AI sebagai bukti utama.

## Pembagian kerja

- **Koordinator / plan:** rekam rencana dan snapshot input; terima plan melalui runner sebelum worker.
- **Tema 02:** baca enam artefak CI tema; jalankan query 1–6; verifikasi sumber naratif, identitas, pengarahan belajar, serta tujuan; tulis kartu studi dan log terstruktur di `sources/theme-02/` dan `evidence/theme-02/`, serta `workers/theme-02.md`. Catat DOI/URL, judul, penulis/tahun, tingkat akses, lokasi bukti, desain, sampel, pembanding, hasil, keterbatasan, penilaian kualitas, dan rekomendasi yang benar-benar dinyatakan penulis.
- **Tema 06:** baca enam artefak CI tema; jalankan query 7–12 untuk alternatif, dukungan relasional, respons kegagalan, dan hasil tandingan; simpan struktur setara pada subfolder tema; tulis `workers/theme-06.md`. Tidak memberi bobot atau pemenang mutlak.
- **Tema 04:** setelah kartu tersedia, baca enam artefak CI tema; audit angka dan kesebandingan dengan meninjau sumber asli, cek duplikat, pisahkan asosiasi dan kausalitas, hitung hanya statistik alur seleksi dari rekaman aktual. Tulis skrip audit dan `workers/theme-04.md`; tidak melakukan meta-analisis metrik yang tidak kompatibel.
- **Koordinator / integrate:** periksa hasil dan sumber penting, deduplikasi kandidat, konsolidasikan CSV dan protokol, tulis `review.qmd` dan handoff. Render HTML/PDF jika tersedia, lalu verifikasi keluaran.

Theme-02 dan theme-06 mencari rumpun berbeda setelah plan; Theme-04 dan integrasi memakai ekstraksi yang sudah tersedia. Worker tidak mengubah state, input, atau fase lain. Supporting files dipisah menurut tema.

## Kriteria mutu dan selesai

Minimal lima studi primer nyata yang teks aslinya cukup untuk memeriksa klaim; lebih banyak bila pencarian menghasilkan kandidat layak. Setiap angka berasal dari lokasi eksplisit pada sumber asli atau kode hitung transparan atas rekaman review. Bedakan korelasi, eksperimen, dan generalisasi populasi. Nilai kelemahan melalui domain desain, pembanding, pengukuran, attrition/follow-up, dan transfer; jangan mengklaim penilaian risiko bias formal atau verifikasi manusia independen yang tidak dilakukan.

Output standar: `review-protocol.md`, `search-log.csv`, `screening.csv`, `evidence-matrix.csv`, `review.qmd`, laporan tiga worker dan handoff. Sumber hanya abstrak atau tidak terakses dicatat sebagai keterbatasan/eksklusi, bukan diisi dari ingatan. Pencarian terbatas tidak boleh diberi label systematic review komprehensif. Kekurangan bukti tentang STI ITB, manfaat tambahan hero’s journey, dan urgensi AI harus tetap terlihat.
