# Tema02 — Bukti AI, produk terbantu, dan belajar mandiri

Proyek aktif: **Triune Portal**, Fase02. Ini penelusuran baru dengan pembacaan sumber asli untuk pertanyaan proyek ini. Tidak mengimpor temuan atau parameter proyek sebelumnya. Protokol dan plan dibaca sebelum pencarian; tidak ada eksperimen, peserta proyek, penguasaan manusia atau persetujuan yang diklaim.

## Cakupan dan jejak pencarian

Enam exact query terencana serta dua follow-up akses selesai melalui web search. [searches.json](../evidence/theme-02/searches.json) menyimpan string, tanggal kerja1Desember2026, tujuan, dan judul/URL yang muncul. Tiga query pertama dijalankan dalam satu request sehingga hasilnya berupa daftar gabungan; daftar itu diulang dengan penjelasan pada tiga record, bukan dianggap tiga penemuan independen. Query4–6 dan follow-up7–8 mempunyai daftar tersendiri. Tidak ada jumlah total hits, Scopus/WoS, pencarian seluruh basis data atau saturation yang diklaim.

Penilaian diprioritaskan pada seed yang diberikan dan kandidat relevan yang benar-benar dipilih, termasuk kontra-bukti. Registry bukan seluruh hasil search. Open/click/find untuk membaca sumber dan versi tidak dihitung sebagai query discovery tambahan. Stopping berdasarkan selesainya batch berbatas, bukan setelah menemukan hasil positif tertentu.

[studies.json](../evidence/theme-02/studies.json) mencatat **11 kandidat:5core terbit,2core_preprint,1awaiting_fulltext,1context,2exclude**. Dua preprint tetap terpisah dari artikel terbit. Kartu [sources/theme-02](../sources/theme-02/) adalah indeks ke record terstruktur agar fakta tidak disalin berulang. Semua outcome numerik mempunyai unit, waktu, hasil, ketidakpastian dan lokasi. Nilai yang tidak terbaca ditulis `not_available`.

## Peta bukti yang dapat dipakai

| ID | Jenis kontribusi pada pertanyaan | Pembatas penggunaan |
|---|---|---|
|A01 — Bastani |Kontras hasil latihan terbantu dengan ujian mandiri; dua desain tutor. |Sekolah/matematika; hasil langsung dan near-transfer. |
|A03 — Noy–Zhang |Produktivitas artefak tulisan profesional. |Versi preprint yang diekstrak, bukan bukti penguasaan mandiri. |
|A04 — Fan |Perubahan esai, pengetahuan, transfer dan proses belajar dipisahkan. |Audit denominator serta kondisi tes diperlukan. |
|A05 — Lee |Paket bantuan terpandu dibanding ChatGPT standar. |Pengukuran pengetahuan berbeda dari self-report; timing tidak konsisten. |
|A06 — Barcaui |Retensi setelah tugas persiapan presentasi. |Kehilangan peserta dan kepatuhan kontrol membatasi inferensi. |
|A07 — Contractor–Reyes |Tes dan esai tanpa bantuan setelah akses AI. |Preprint; hasil tertunda masih tidak pasti; versi harus tetap tunggal. |
|A08 — Fütterer |Kontra-bukti terhadap anggapan scaffolding eksplisit selalu menambah manfaat. |Populasi sekolah; pembanding mempunyai komponen dasar yang sama. |

Tautan primer serta lokasi rinci berada pada setiap record, bukan kutipan dari ringkasan pihak ketiga. Sumber berstatus core dibaca minimal metode, hasil relevan dan batasnya. Tidak semua full-text tersedia berarti seluruh lampiran/data mentah dianalisis. Reviewer tidak menjalankan ulang eksperimen atau menghitung efek baru.

## Sintesis berbasis konsep — interpretasi reviewer

**Produk dan penguasaan adalah pertanyaan berbeda.** A01/A03/A04 membenarkan pencatatan kondisi bantuan ketika menilai artefak, sementara A06/A07 memperlihatkan pentingnya waktu dan situasi asesmen berikutnya. Review tidak boleh mengubah hasil produk menjadi klaim kompetensi individual. Tidak adanya hasil penguasaan pada sebuah studi berarti sel bukti kosong, bukan nol efek atau bukti aman.

**Desain bantuan perlu dibedakan.** A01/A05/A08 membandingkan paket yang berbeda dalam isi prompt, materi, log atau aktivitas. Ini alasan meneliti proses PI yang eksplisit, bukan pembuktian bahwa label PI+CI+AI otomatis unggul. A08 dan record koordinatorR03 menjaga ruang bagi hasil tandingan terhadap asumsi “lebih banyak batas atau prompting selalu lebih baik”. PI tetap hadir di semua kondisi; studi tidak mengukur ketiadaan PI secara literal.

**Konteks menjelaskan batas perbandingan.** Pekerja profesional, mahasiswa menulis dalam bahasa kedua, kimia universitas, dan sekolah bukan satu populasi yang dapat dipool untuk menetapkan performa Portal. Persentase relatif, poin skor, proporsi benar, dan SD bukan besaran yang boleh diranking begitu saja. Tidak dihitung pooled effect, skor kualitas atau peringkat solusi terbaik.

**Bukti belajar dapat beragam arah.** Sumber positif, null, merugikan, dan hasil imprecise dipertahankan. Null bukan bukti setara, efek titik bukan kepastian, dan berbeda signifikansi antarsumber belum tentu beda efek yang teruji. Usulan reviewer ialah membedakan pemanfaatan AI untuk memahami dan untuk menggantikan kerja; perbedaan cara penggunaan pascaalokasi tidak otomatis menjadi mekanisme kausal teridentifikasi.

## Appraisal dan peringatan integrasi

- **A01:** 2848 adalah pengamatan student-session pada tabel utama, bukan jumlah mahasiswa. Catatan koreksi afiliasi penerbit diperiksa; tidak disebut koreksi hasil. Tidak ada sertifikat survei retraksi menyeluruh.
- **A03:** MITMarch2 dan Science final memiliki jumlah sampel serta ringkasan angka berbeda. Ekstraksi hanya versi awal, sedangkan versi final tetap metadata/abstrak. Jangan memasangkan sample final dengan efek awal atau menghitung keduanya sebagai kohort independen.
- **A04:** jumlah CN/CL pada Methods dan Appendix berbeda. Test denominators juga bervariasi; jangan menyelesaikan konflik dengan tebakan. Posttask dilakukan segera, tetapi larangan bantuan pada tes tidak diverifikasi secara eksplisit.
- **A05:** Methods menyebut Week15, Results menyebut dua minggu untuk delayed test; pertahankan konflik. Prosa motivasi juga tidak konsisten dengan label/arah nilai yang ditampilkan. Klaim HOTS berbasis skala bukan tes transfer objektif. Skor pengetahuan tetap dapat diekstrak, tetapi kondisi tanpa-AI pada asesmen tidak diasumsikan.
- **A06:** complete-case dan nonuse kontrol yang tidak dimonitor merupakan ancaman bias. Tidak ada penilaian mutu presentasi untuk diisi dengan inferensi; satu titik retensi tidak menetapkan kemiringan kurva lupa.
- **A07:** HTMLAugust mengandung substitusi angka rusak; sumber numerik yang dipakai adalah PDFOctober2026. Jangan menggabungkan hasil kedua versi. Terdapat pelanggaran aturan tes sesi awal; analisis sensitivitas dilaporkan penulis tetapi tidak menghapus seluruh ancaman interpretasi.
- **A08:** semua kondisi mempunyai larangan memberikan jawaban dan materi dasar bersama. Pembanding bukan consumerAI tanpa batas. Attrition perlu terlihat bersama hasil null.

**A02 Kestin** tetap awaiting_fulltext: Nature mengarah ke idp yang gagal dan PMC menampilkan pemeriksaan browser; search snippet/abstrak tidak dipakai sebagai hasil inti. **A09 IZA** dikeluarkan sebagai duplikat lintas-strand yang diintegrasikan koordinator sebagaiR03. **A10** simulasi/reanalisis bukan trial peserta independen. **A11** critical review hanya konteks, bukan efek intervensi baru.

## Implikasi dan kandidat gap untuk proyek

Dalam himpunan yang diperiksa, belum ada uji langsung paket Portal atau empat alternatif penulis sebagai empat kondisi yang persis sama. Ini **batas himpunan/konteks**, bukan pernyataan novelty global. Literatur dapat memberi kandidat mekanisme serta desain pembanding, bukan membuktikan kebutuhan STI atau menjamin kualitas minimum.

Handoff: perjelas kontras tambahan CI di atas AI individual dan tambahan praktik PI eksplisit di atas CI+AI; pilih pertanyaan prioritas sebelum rancangan. Bedakan provenance materi, cara bantuan, mutu artefak, penjelasan/transfer mandiri, retensi, waktu serta akses. Rubrik minimum/optimalitas belum ditetapkan. Temuan ini tidak menetapkan sampel, durasi, ambang atau instrumen proposal.

## CI dan pemeriksaan aktual

Enam CI research dibaca pada bagian konsep, prosedur dan teks prompt: `topics/02-literature-research/01-knowledge/02-01-01-k-r01.qmd`, `02-01-02-k-r02.qmd`; `02-skills/02-02-01-s-r01.qmd`, `02-02-02-s-r02.qmd`; `03-ai-prompts/02-03-01-p-r01.qmd`, `02-03-02-p-r02.qmd`. Penerapan: metadata/akses asli, metode–hasil–batas berlokasi, evidence versus interpretasi, matriks konsep, hasil negatif serta gap terbatas. Modul CI masih draft; sitasi contoh di dalamnya tidak dianggap verifikasi artikel proyek ini.

Prompt/plan/protokol, perspective, workflow dan brief01 turut dibaca. Pemeriksaan struktur JSON, hitungan status, unit/denominator, query count, serta tautan lokal dicatat terpisah. Audit AI bukan verifikasi atau hasil belajar manusia. Worker hanya menulis keluaran tema ini; input, state, protokol dan CSV bersama tidak diubah.
