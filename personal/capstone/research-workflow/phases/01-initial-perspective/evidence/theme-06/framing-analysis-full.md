# Worker Tema 06 — Framing masalah dan keputusan awal

**Fase:** 01 / initial-perspective. **Iterasi:** 001. **Status keluaran:** Analisis framing selesai; kondisi mahasiswa, akar penyebab, dan keunggulan solusi belum diverifikasi. Tidak dilakukan pencarian literatur, wawancara, atau eksperimen.

## 1. Ringkasan hasil

Masalah yang layak diselidiki adalah kemungkinan kesenjangan antara aspirasi mahasiswa, kegiatan belajar yang dijalani, dan kemampuan mengarahkan perkembangan dirinya. Kesenjangan tersebut masih merupakan dugaan penulis, bukan diagnosis terhadap mahasiswa tingkat dua STI ITB. Solusi pilihan penulis adalah menjadi guru dan pemimpin bagi diri sendiri, disertai pemaknaan hidup sebagai kisah melalui agency, redemption, dan komunion dalam kerangka hero’s journey.

Framing masalah perlu tetap terbuka terhadap berbagai cara mencapai arah hidup, penguasaan, dan relasi yang diinginkan. Ketiadaan praktik hero’s journey bukan bukti adanya masalah; keberhasilan penyusunan narasi juga belum membuktikan perubahan perilaku atau hasil belajar. Kerangka penulis dipertahankan sebagai kandidat pendekatan dan landasan nilai yang akan diperiksa, dibandingkan, dan dikembangkan.

## 2. Sumber dan cara penerapan CI

Path pada daftar ini relatif terhadap akar repositori. Sumber berikut benar-benar dibaca melalui operasi baca berkas lokal:

- `topics/06-academic-problem-solving/01-knowledge/06-01-01-k-p01.qmd` (`K-P01`): pemisahan gejala, sebab, solusi; A → B; kebutuhan stakeholder; fakta, pendapat, asumsi.
- `topics/06-academic-problem-solving/01-knowledge/06-01-02-k-p02.qmd` (`K-P02`): alternatif sejati, kriteria nilai, trade-off, kendali manusia, premortem.
- `topics/06-academic-problem-solving/02-skills/06-02-01-s-p01.qmd` (`S-P01`): pertanyaan pengalaman non-menggiring, pemeriksaan akar masalah, batas ruang lingkup, sanity check.
- `topics/06-academic-problem-solving/02-skills/06-02-02-s-p02.qmd` (`S-P02`): persyaratan alasan skor, bobot sebelum skoring, sensitivitas, dan dokumentasi risiko.
- `topics/06-academic-problem-solving/03-ai-prompts/06-03-01-p-p01.qmd` (`P-P01`): deteksi solusi terselubung, dua reframing, label hipotesis pada sebab yang belum terbukti.
- `topics/06-academic-problem-solving/03-ai-prompts/06-03-02-p-p02.qmd` (`P-P02`): menantang opsi favorit, menghindari opsi boneka, premortem, serta larangan memilih bobot demi memenangkan solusi.
- `.agents/skills/proyek-pamungkas/references/theme-agent-capabilities.md`: kontrak worker dan batas adaptasi prompt pada workflow sembilan fase.
- `docs/uas.qmd`: hubungan pembaca–masalah–aksi, pembandingan alternatif, dan kebutuhan bukti nyata pada karya akhir.

Input workspace yang dibaca: `input/perspective.md`, `input/myidea.txt`, `workflow.json`, `phases/01-initial-perspective/coordination/plan.md`, dan prompt aktual `phases/01-initial-perspective/prompts/theme-06.md`.

Artefak CI berstatus draft. Membacanya tidak sama dengan memverifikasi seluruh referensi primer yang dicantumkan di dalamnya. Rubrik praktikum S-P01 yang mensyaratkan wawancara nyata belum dipenuhi; keluaran ini merupakan adaptasi framing hipotesis awal, bukan sertifikasi akar masalah terverifikasi. Belum ada data dan bobot manusia untuk menjalankan matriks kuantitatif S-P02.

## 3. Pemisahan status pernyataan

Lokasi berikut mengacu pada bagian dalam `input/perspective.md`.

| Pernyataan | Lokasi sumber | Status yang tepat | Bukti yang dibutuhkan |
|---|---|---|---|
| Pembaca yang dipilih adalah mahasiswa tingkat dua STI ITB | Target readers and their decision authority | Fakta tentang penetapan sasaran oleh penulis; bukan bukti bahwa seluruh sasaran mengalami masalah | Tidak perlu dibuktikan untuk menetapkan scope; karakteristik dan kebutuhan populasi tetap perlu dipetakan |
| Hidup adalah kisah dan manusia menjadi penulis kisah hidupnya | Proposed actions and why they might work | Posisi filosofis/nilai penulis | Klarifikasi konseptual dan batas makna; jangan diperlakukan sebagai hasil eksperimen |
| Agency, redemption, dan komunion bernilai bagi arah hidup | Proposed actions; Why I currently prefer this solution | Preferensi nilai penulis | Pemeriksaan penerimaan dan relevansi bagi pembaca; bukan nilai yang otomatis dimiliki semua mahasiswa |
| Mahasiswa cenderung mengikuti tuntutan eksternal tanpa kaitan dengan aspirasi | Perceived problem: current A and desired B | Hipotesis kondisi A | Pengalaman konkret mahasiswa, dokumen/perilaku belajar yang diizinkan, distribusi masalah, dan contoh pengecualian |
| Prodi dan industri tidak cukup selaras dengan aspirasi mahasiswa | Perceived problem; myidea.txt | Penilaian awal dan hipotesis institusional | Analisis kurikulum, pengalaman mahasiswa, serta keterangan pendidik dan pelaku industri; jangan menyimpulkan motif institusi |
| Dosen dan industri dapat dipelajari sebagai model pencipta nilai | Proposed actions, tindakan 4–5 | Usulan praktik serta hipotesis mekanisme | Contoh praktik, akses pengamatan, jenis kemampuan yang dipelajari, dan bukti transfer |
| Hero’s journey dapat memperkuat pengarahan diri | Proposed actions, hipotesis mekanisme | Hipotesis efektivitas | Studi intervensi, pembanding aktif, perubahan perilaku dan hasil, serta keterbatasan |
| Semua kegagalan dimaknai sebagai perjalanan menuju kebenaran | Proposed actions, redemption | Sikap pemaknaan penulis; bukan jaminan bahwa setiap kegagalan secara otomatis menghasilkan kemajuan | Definisi refleksi, koreksi berbasis umpan balik, dan kondisi ketika mengubah atau menghentikan langkah lebih tepat |
| Era AI membuat persoalan mendesak | Perceived problem | Klaim konteks yang belum dijelaskan mekanismenya | Bukti perubahan kebutuhan, praktik belajar atau kerja yang relevan; pisahkan efek AI dari masalah yang sudah ada sebelumnya |

Fakta lapangan tentang mahasiswa belum tersedia. Tidak ada pendapat responden nyata untuk dikutip. Teks opini penulis hanya menjadi bukti mengenai pandangannya sendiri.

## 4. Audit solution-in-disguise dan dua framing netral

Rumusan yang perlu dihindari adalah “mahasiswa bermasalah karena belum menulis kisah hero’s journey”. Kalimat tersebut memasukkan solusi ke dalam definisi masalah dan mengasumsikan penyebab sebelum ada pemeriksaan.

**Framing A — sudut mahasiswa:** Bagaimana membantu mahasiswa tingkat dua STI ITB menghubungkan aspirasi yang dipilihnya dengan tindakan belajar yang dapat ditinjau ulang, merespons kegagalan dengan pembelajaran yang berguna, dan memanfaatkan relasi penting, sambil memenuhi kewajiban akademik serta batas sumber dayanya?

**A hipotetis:** Hubungan antara tujuan pribadi, tindakan, umpan balik, dan dukungan mungkin belum jelas atau belum berkelanjutan. **B yang dituju:** Hubungan tersebut menjadi lebih jelas dan terlihat dalam keputusan serta tindakan yang dapat diamati. Tidak ada klaim baseline maupun target numerik saat ini.

**Framing B — sudut pendidik/pendamping:** Bagaimana menyediakan atau memperbaiki dukungan yang membantu mahasiswa mengembangkan arah dan kemampuan belajar mandiri, dengan menggunakan sumber belajar dan umpan balik yang tersedia serta tetap menghargai pilihan dan kondisi mahasiswa yang beragam?

**A hipotetis:** Dukungan yang ada mungkin belum diketahui, belum terhubung dengan kebutuhan individual, atau sulit diakses. **B yang dituju:** Dukungan menjadi relevan, dapat digunakan, dan memberi ruang pengambilan keputusan mahasiswa. Ini tidak mengasumsikan dosen/prodi sudah gagal mendukung mahasiswa.

Framing A paling dekat dengan kewenangan mahasiswa yang menjadi sasaran tulisan. Framing B membuka pemeriksaan terhadap dukungan dan hambatan sistemik sehingga pengarahan diri tidak diperlakukan sebagai urusan individu saja. Keduanya tidak mensyaratkan jurnal, aplikasi AI, atau hero’s journey sebagai satu-satunya jalan.

## 5. Peta sebab sementara — seluruh simpul masih hipotesis

**[HIPOTESIS — PERLU VERIFIKASI LAPANGAN]** Kegiatan belajar tidak selalu menghasilkan kemajuan yang disadari menuju aspirasi mahasiswa.

- **Proses:** Aspirasi mungkin belum diterjemahkan menjadi pilihan aktivitas → peninjauan hasil dan umpan balik mungkin jarang dilakukan → kegiatan harian mungkin lebih banyak mengikuti tenggat. Tiap hubungan ini bersifat dugaan, bukan hasil 5 Whys dari responden nyata.
- **Informasi:** Mahasiswa mungkin belum mengetahui cara mempelajari proses berpikir dosen, cara organisasi menciptakan nilai, atau jalur dukungan yang ada → peluang belajar mungkin tidak dikenali atau digunakan.
- **Alat/praktik:** Cara mencatat tujuan dan menilai kemajuan mungkin tidak cocok atau belum konsisten → mahasiswa mungkin sulit mengenali perubahan yang sudah terjadi. Tidak adanya alat tertentu bukan sebab yang telah terbukti.
- **Lingkungan:** Beban studi, waktu, biaya, akses mentoring, atau tuntutan relasional mungkin membatasi pilihan → niat pengarahan diri mungkin sulit dijalankan. Kehadiran dan tingkat hambatan ini belum diamati.
- **Cabang hipotesis alternatif:** Mahasiswa mungkin sudah mempunyai pengarahan diri yang baik; persoalan utama justru kesempatan, sumber daya, atau ketidakpastian pilihan → intervensi naratif mungkin memberi manfaat tambahan kecil.

Pertanyaan penelusuran bertahap yang dapat digunakan kemudian: kejadian apa yang menunjukkan masalah, tindakan apa yang telah dicoba, apa yang menghambatnya, faktor apa yang dapat diubah, dan dukungan apa yang sudah efektif? Belum ada jawaban empiris untuk menggambar akar sebab final.

## 6. Stakeholder, kewenangan, dan nilai yang ingin dicapai

| Pihak | Kebutuhan yang perlu diverifikasi | Kewenangan/keterbatasan |
|---|---|---|
| Mahasiswa sasaran | Arah personal, penguasaan nyata, kemajuan karya, dukungan, dan kelayakan beban | Dapat mengubah pilihan praktik belajar; tidak otomatis dapat mengubah aturan kurikulum atau sumber daya yang tersedia |
| Dosen dan pendamping akademik | Informasi kebutuhan mahasiswa, ruang mentoring, kewajiban belajar yang terpenuhi | Dapat memberi umpan balik dan keteladanan sesuai perannya; waktu dan akses belum diketahui |
| Orang-orang penting bagi mahasiswa | Bentuk berbagi, dukungan, dan kontribusi timbal balik yang dikehendaki | Keterlibatan perlu bersifat sukarela; rincian kisah pribadi tidak perlu diumumkan |
| Prodi dan pelaku industri yang relevan | Keterkaitan kompetensi, kesempatan, dan kebutuhan organisasi | Memberikan konteks dan peluang; keterwakilan pandangannya belum tersedia |

Nilai penulis dipertahankan: agency sebagai sikap bertanggung jawab dan bertindak; redemption sebagai pencarian pelajaran dan kebenaran melalui kegagalan; komunion sebagai kehidupan bersama orang-orang penting. Penjabaran operasional harus diperiksa bersama pembaca: tanggung jawab atas respons tidak otomatis berarti kendali kausal atas setiap kejadian; belajar dari kegagalan perlu memberi ruang untuk mengubah arah; komunion perlu menghormati pilihan pihak lain. Ini merupakan batas analitis worker, bukan penggantian nilai penulis.

## 7. Alternatif sejati dan pembanding yang adil

Tabel ini mengusulkan keluarga alternatif untuk diperiksa pada Fase 02; bukan rekomendasi yang sudah terbukti atau paket intervensi final.

| Alternatif | Mekanisme yang diusulkan | Pertanyaan perbandingan |
|---|---|---|
| Praktik dan dukungan yang sudah dijalani mahasiswa | Kurikulum, tugas, mentoring atau praktik pribadi yang benar-benar tersedia | Apa yang sudah efektif, apa yang kurang, dan bagi siapa? Baseline harus dideskripsikan, bukan direduksi menjadi “tidak berbuat apa-apa”. |
| Perencanaan dan refleksi tujuan yang netral naratif | Menentukan tujuan, tindakan, umpan balik, dan revisi tanpa kerangka kisah/hero’s journey | Apakah manfaat berasal dari struktur refleksi umum, bukan tambahan narasi? Ini pembanding aktif utama untuk menguji nilai tambah kerangka penulis. |
| Mentoring atau kelompok refleksi sebaya | Percakapan, keteladanan, umpan balik, dan dukungan relasional | Apakah pendampingan sosial lebih penting daripada kerja refleksi individual? Bagaimana akses dan beban pendampingannya? |
| Eksplorasi berbasis proyek dan kesempatan karier | Mencoba pekerjaan/karya, memperoleh umpan balik dari hasil, dan memperbaiki pemahaman aspirasi | Apakah pengalaman konkret lebih membantu pembentukan arah dibanding refleksi saja? |
| Pendekatan pilihan penulis: pengarahan diri dengan kisah hidup | Menghubungkan tujuan, tindakan, kegagalan, serta relasi melalui agency–redemption–komunion, sambil belajar dari dosen dan dunia usaha | Apakah kombinasi ini memberi manfaat tambahan yang bermakna dan layak, dan komponen mana yang berkontribusi? |

Belum ada dasar untuk memberi peringkat, skor, bobot, atau pemenang. Kriteria kandidat adalah kemajuan penguasaan dan tindakan, kesesuaian dengan aspirasi, biaya/waktu, penerimaan, manfaat relasional, serta privasi dan keberlanjutan. Bobot dan trade-off yang dapat diterima tetap milik manusia dan perlu ditetapkan sebelum skoring.

## 8. Kandidat indikator B dan bukti yang diperlukan

| Dimensi kandidat | Contoh jejak yang dapat diperiksa kemudian | Batas interpretasi |
|---|---|---|
| Kejelasan arah | Penjelasan tujuan dan alasan pilihan; perubahan penjelasan setelah pengalaman | Cerita yang lancar bukan bukti tujuan lebih baik atau hasil belajar meningkat |
| Pengarahan tindakan | Kesesuaian rencana dengan tindakan yang benar-benar dijalankan; alasan revisi | Banyaknya catatan atau aktivitas tidak otomatis menunjukkan mutu |
| Penguasaan mandiri | Penjelasan/hasil tugas transfer tanpa AI pada kemampuan yang dipilih | Instrumen dan pembanding harus ditetapkan; belum ada hasil belajar yang diukur |
| Pembelajaran dari kegagalan | Kaitan antara umpan balik, koreksi tindakan, dan hasil percobaan berikutnya | Reinterpretasi positif saja tidak membuktikan koreksi yang efektif |
| Komunion | Pengalaman dukungan, berbagi atau kontribusi yang disepakati pihak terkait | Jumlah kontak tidak mengukur kualitas relasi; pencatatan harus menjaga privasi |
| Kelayakan dan efek tidak diinginkan | Waktu/tenaga, kelanjutan praktik, konflik dengan kewajiban, kenyamanan peserta | Perlu dikumpulkan secara jujur, termasuk ketidakcocokan dan penghentian |

Definisi operasional, metode penilaian, baseline, lama pengamatan, ambang kemajuan, dan batas beban belum disepakati. Istilah “menuju kebenaran” perlu diperjelas pada studi konsep agar tidak dipaksakan menjadi skor numerik tanpa makna.

## 9. Pertanyaan pemeriksaan lapangan yang belum dijalankan

1. Ceritakan satu kegiatan belajar terakhir yang terasa mendekatkan atau menjauhkan Anda dari tujuan pribadi. Apa yang terjadi dan apa yang Anda lakukan berikutnya?
2. Saat mengalami kegagalan terakhir, bagaimana Anda memahami penyebabnya, menerima umpan balik, dan memilih tindakan berikutnya? Apa yang berubah, jika ada?
3. Siapa yang penting dalam keputusan dan proses belajar Anda, dukungan apa yang benar-benar membantu, dan dukungan apa yang belum tersedia?
4. Dukungan kuliah, dosen, mentoring, atau pengalaman kerja apa yang sudah membantu Anda menentukan arah? Dalam situasi apa dukungan tersebut kurang cocok?
5. Bagaimana Anda biasanya menilai kemajuan dan memutuskan mengganti tujuan atau strategi?

Pertanyaan awal menanyakan pengalaman, bukan meminta persetujuan terhadap solusi. Penerimaan terhadap metafora hero’s journey dapat ditanyakan sesudah pengalaman dipahami. Belum ada wawancara atau responden yang dilibatkan.

## 10. Premortem awal untuk mengkritisi pilihan penulis

Tiga skenario berikut bersifat hipotetis, tanpa penetapan kemungkinan atau skor dampak:

| Skenario gagal | Mitigasi yang dapat dipertimbangkan | Tanda yang perlu diamati |
|---|---|---|
| Praktik menghasilkan cerita menarik, tetapi tindakan dan penguasaan tidak berubah | Bandingkan dengan refleksi netral naratif dan lacak tindakan serta tugas transfer | Narasi semakin rapi, sementara bukti tindakan/koreksi tidak tersedia |
| Agency dan redemption dipahami sebagai keharusan menanggung semua kejadian dan terus bertahan pada arah yang tidak layak | Perjelas ruang kendali, peran bantuan, dan legitimasi mengubah atau menghentikan strategi | Peserta enggan mencari bantuan, mengakui kendala, atau mengganti langkah meski ada bukti masalah |
| Praktik terasa tidak sesuai dengan nilai mahasiswa atau memerlukan pengungkapan relasi/kisah pribadi yang tidak diinginkan | Beri ruang format alternatif, partisipasi relasional sukarela, dan refleksi privat | Peserta merasa perlu membentuk kisah sesuai harapan atau tidak nyaman dengan informasi yang diminta |

## 11. Handoff yang disarankan

Koordinator dapat memakai Framing A sebagai pertanyaan utama sementara dan Framing B sebagai pemeriksaan konteks pendukung. Simpan pendekatan naratif sebagai kandidat, sertakan refleksi netral naratif sebagai pembanding aktif, serta perlakukan manfaat dukungan sosial dan pengalaman konkret sebagai mekanisme pesaing yang perlu dipelajari.

Untuk Fase 02, telusuri bukti mengenai pengarahan/pengaturan belajar mandiri, refleksi terstruktur dan penetapan tujuan, pendekatan identitas/narasi hidup dan hero’s journey, pembelajaran dari kegagalan, serta mentoring/dukungan relasional pada mahasiswa. Istilah-istilah ini adalah kandidat ruang penelusuran, bukan klaim ada atau kuatnya literatur tertentu. Literatur umum tidak dapat dengan sendirinya menetapkan prevalensi masalah di STI ITB; pemeriksaan konteks lokal tetap diperlukan sebelum klaim spesifik institusi atau evaluasi intervensi.

Gagasan awal harus berubah bila masalah lokal tidak ditemukan, pembanding yang lebih sederhana memadai, manfaat hanya berupa pelaporan diri, atau beban/ketidakcocokan lebih besar dari manfaat. Tidak perlu memutuskan bentuk intervensi dan bobot sekarang untuk menyelesaikan brief hipotesis.

## 12. Pemeriksaan aktual dan batas pekerjaan

- Memeriksa kesesuaian pembaca dan tindakan terhadap input: sasaran tetap mahasiswa tingkat dua STI ITB; wirausaha dipertahankan sebagai kemungkinan, bukan kewajiban.
- Memeriksa pembedaan sumber: myidea.txt merupakan opini awal; tambahan naratif terdapat pada perspective.md; tidak ada wawancara yang diklaim.
- Memeriksa setiap cabang kausal: seluruhnya diberi status hipotesis yang perlu pemeriksaan lapangan; tidak ada akar masalah yang dinyatakan sudah terbukti.
- Menyusun dua framing tanpa memasukkan jurnal, hero’s journey, atau aplikasi sebagai definisi kebutuhan.
- Memeriksa alternatif: baseline yang sebenarnya belum diketahui; refleksi netral naratif, mentoring, pengalaman proyek, dan pendekatan penulis memiliki mekanisme berbeda.
- Menjaga nilai penulis sambil membedakannya dari hipotesis efektivitas; tidak menambahkan DOI, sitasi primer, skor, bobot, ambang, atau hasil eksperimen.
- Menulis hanya laporan worker ini. Input dan state tidak diedit. Pemeriksaan hash terhadap input dilaporkan melalui bukti pemeriksaan berkas sesudah penulisan.

Pekerjaan yang belum dilakukan: verifikasi sumber primer, kajian sistematis, pemeriksaan populasi lokal, penetapan kriteria oleh pembaca, wawancara, eksperimen, perhitungan matriks, dan uji penerimaan kerangka. Ketiadaan pekerjaan tersebut adalah batas brief awal, bukan penghalang menyelesaikan tugas framing.
