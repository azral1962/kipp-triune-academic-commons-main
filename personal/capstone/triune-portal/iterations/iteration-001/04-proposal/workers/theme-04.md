# Tema04 — rancangan evaluasi prospektif Triune Portal

Status pekerja **complete untuk rancangan proposal**; belum ada pilot, peserta, data, rubrik tervalidasi atau persetujuan lapangan. Seluruh N, jadwal, ambang dan resource berikut adalah **usulan baru koordinator**, belum diuji/disetujui penulis atau diturunkan sebagai angka literatur. Mengikuti plan/prompt Fase04 aktual, review Fase02 serta fondasi Fase03. Tidak mengambil parameter proyek sebelumnya. Enam CI coding-data digunakan untuk definisi kontrak/skema, missing/duplikat/domain, raw read-only, debugging teruji, reproducibility dan pembatasan klaim; tidak memakai angka latihan CI sebagai data.

## Pertanyaan, unit, dan estimand

Prioritas: penawaran paket regulasi/evaluasi eksplisit A4 dibanding penggunaan biasa B3, keduanya dengan CI+AI yang sama. PI tetap hadir pada keduanya. Ini efek penawaran **paket prosedur**, bukan efek murni PI, CI, AI, Portal, peer atau tiap komponennya. Empat alternatif tetap kerangka argumen; pilot hanya menguji3vs4 pada mini-paper600–800kata, bukan presentasi atau keunggulan global alternatif4.

Target desain20 sukarelawan tingkatduaSTI,10/arm; unit alokasi, analisis dan bootstrap adalah individu. Target estimand konseptual: mean skor delayed unaided0–12 bila seluruh kohort acak ditawari A4 dibanding bila ditawari B3, sesuai alokasi awal terlepas dari uptake. Ini target ITT penawaran pada kohort pilot, bukan populasi seluruh mahasiswa. **Estimator utama yang dapat dihitung** ialah mean delayed valid, masih berizin dan teramati per allocated arm, lalu Δ=meanA4−meanB3. Laporkan n perarm bersama Nacak; jika ada missing/deletion, estimator menjadi observed-permitted subset contrast, tidak otomatis mengidentifikasi target ITT. Jangan menyebutnya recovered ITT atau mengganti missing menjadi0. Sampel sukarela dan kecil juga membatasi transfer konteks.

Baseline parallel0–12 hanya deskripsi dan sensitivity, bukan outcome utama tambahan. Laporkan mean/range tiaparm, urutan bentuk dan n; sensitivity perubahan delayed−baseline hanya pada pasangan valid lengkap, dengan n tersendiri. Tidak memakai baseline untuk mengganti delayed hilang. Artifact secondary0–16, beban, fidelity dan keluhan dilaporkan terpisah; tidak ada skor gabungan atau pemilihan outcome sesudah melihat mana yang positif.

## Alokasi, pembanding dan jadwal

Rekrutmenwindow14hari; target20. Jika tidak tercapai, revisi prospektif sebelum alokasi, bukan menerima Nbaru diam-diam. Tetapkan urutan tes A→B/B→A seimbang masing-masing10 sebelum baseline. Setelah baseline, randomisasi5A4+5B3 dalam tiapstratum urutan sehingga10/arm. Simpan algoritme, hash manifest, seedalokasi privat dan pelaksana; seedanalisis4101 bukan seedalokasi. Jangan menukar alokasi untuk memperbaiki imbalance. Tidak ada subgroup perstratum yang diberi klaim efek.

D0 baseline15menit tanpaCI/AI; sesi praktik90menit; delayed D7±1 selama25menit tanpaCI/AI dengan kasus baru dan bahan kasus self-contained. Jadwal130menit, toleransi burden total150menit. Bentuk paralel tidak boleh sekadar pertanyaan metadata/nama file; expertcheck sebelum pelaksanaan menguji kesetaraan tuntutan konsep, beban baca, tingkat kesulitan dan rubric coverage. Baseline lebih singkat daripada delayed, sehingga skor perubahan bukan kalibrasi bentuk yang sudah terbukti. Satu delayedtask tidak membuktikan kompetensi permanen.

Praktik90menit: orientasi10+sumber10+draf25+feedback/evaluasi15+revisi20+pemeriksaan10. Di dalam waktu tersebut A4 menuliskan goal/qualityjudgment sebelum feedback, alasan penggunaan/penolakan masukan dan revisi; B3 mendapat aktivitas/log netral dengan akses/rubrik/waktu/feedback/dukungan sebanding. B3 tidak dilarang melakukan regulasi sendiri. Catat spontaneousuptake, penggunaan sumber/AI, kegagalan akses, deviasi, paparan tambahan antaraD0–D7 dan kontak fasilitator. Jangan mewajibkan praktik tambahan atau koordinasi peer hanya untukA4. Kontribusi CI opsional **sesudah** delayedmeasurement, tidak menjadi outcome/perlakuan pilot, dan bukan izin posting publik.

AI/model/interface/settings serta paket CI empat artefak kandidat K-W01,S-W02,P-R01,K-L02 dibekukan versi/hash sebelumfield; keduaarm memakai snapshot yang sama. Kurasi sumber/status/kebenaran/contoh wajib; labeldraft tidak menjamin kualitas. Portal pintu akses dan AI alat eksternal, bukan klaim fiturLLMembedded atau akun tersedia. Catat actual usage dan offersupport, bukan hanya rancangan instruksi. Waktu/log dapat menunjukkan perbedaan delivery; perbedaan internal cognitive effort tetap tidak sepenuhnya terisolasi.

## Rubrik kandidat dan penilai

Delayed primary empatdimensi0–3, tanpa bobot tambahan, dijumlah hanya bila respons dapat dinilai penuh. Jangkar awal berikut **usulan**, belum validasi instrumen:

|Dimensi|0|1|2|3|
|---|---|---|---|---|
|Konsep|Tidak menunjukkan konsep/keliru mendasar pada respons teramati|Fragmen konsep, kekeliruan besar|Konsep utama benar dengan kekurangan terbatas|Konsep akurat, batas penerapan jelas|
|Alasan dan bukti|Klaim tanpa dukungan/relevansi salah|Mengutip bahan tetapi hubungan lemah|Menghubungkan bukti relevan dengan alasan yang umumnya tepat|Menimbang dukungan/batas dan menarik kesimpulan proporsional|
|Penerapan/transfer|Tidak menerapkan pada kasus baru|Meniru contoh tanpa adaptasi memadai|Adaptasi relevan dengan sebagian alasan|Adaptasi beralasan serta memperhitungkan kondisi kasus baru|
|Diagnosis/revisi|Tidak mengenali kesalahan yang diminta|Menandai masalah tetapi perbaikan tidak memadai|Mendiagnosis dan memperbaiki masalah pokok|Perbaikan beralasan, memeriksa konsekuensi dan batasnya|

Artefak empatdimensi0–4: klaim/sumber, argumen, organisasi, ketepatan penggunaan bukti. Masing-masing memakai contoh tugas yang dibekukan:0 tidak ada/keliru mendasar pada respons yang benar-benar diterima;1 lemah/kesalahan besar;2 sebagian memadai dengan celah material;3 memadai dan konsisten dengan kekurangan kecil;4 kuat, teliti, koheren serta batas klaim tepat. Expertcheck harus membedakan klaim/sumber (keterlacakan/atribusi) dari penggunaan bukti (ketepatan representasi/inferensi), menghindari hitung ganda tanpa kejelasan. Jumlah kata dicatat sebagai deviation, tidak otomatis menjadi skor0. Jangan menilai kepatuhan menulis log sebagai penguasaan konsep.

Dua penilai independen menilai **seluruh respons eligible baseline, artifact, delayed**, sebelum diskusi/adjudikasi. Packet pseudonim menyembunyikan arm, prompt/log A4/B3 dan identitas; jawaban dapat mengungkap arm sehingga blinding bersifat upaya, bukan jaminan. Catat tebakan/breakblind tanpa mengubah skor. Kalibrasi pada contoh nonpeserta berizin atau contoh instrumen rekaan yang dilabeli, bukan respons manusia rekaan. Simpan dua vektor skor asli, waktu, versi rubrik dan keputusan adjudikasi beralasan; consensus total dipakai untuk estimasi, agreement memakai skor **sebelum** adjudikasi.

Agreement exact per dimension: jumlah pasangan skor tepat sama / jumlah pasangan dimensi yang diwajibkan, perarm dan pertype baseline/artifact/delayed, tidak digabung agar skor tinggi satujenis menutupi yang lain. Pertama syarat dua rating lengkap bagi semua respons eligible; missingrating membuat kelengkapan gagal, tidak dihapus agar persentase tampak baik. Laporkan expected, jointlyrated, matched, proportion; denominator0 berarti unassessable, tidakpass. Gate usulan exactagreement≥80% pada tiaparm/type setelah coverage lengkap. Jika gagal, tinjau/kalibrasi instrumen; jangan mengganti skor asli atau threshold sesudah hasil terlihat. Belum ada reliabilitas/validitas yang diukur.

## Missingness, consent dan denominator

Bedakan received-valid-unaided, noresponse, technical-loss/unscorable, aided/protocol-invalid, withdrawal/deletion dan observed blank/explicit tidak tahu. Respons teramati yang tidak menunjukkan unsur rubrik dapat0 pada unsur tersebut; absen/rusak/izin hilang **bukan0**. Untuk task yang takdapat diskor penuh, totalprimary missing; jangan prorata skor diam-diam. Catat jumlah dimensi teramati dan alasan missing bila masih berizin. Aided delayedtask tidak menjadi primary unaided valid; simpan sebagai deviasi hanya bila diizinkan. Completion untukgate berarti delayed yang hadir **dan valid-unaided-dapatdiskor** dalam jendela; kedatangan saja tidak cukup.

Gunakan tiga denominator yang ditulis eksplisit:

1. **Nacak perarm**:10usulan, hanya boleh dipertahankan sebagai angka agregat jika consent/governance mengizinkan. Menjadi denominator completion dan sensitivity bounded targetkohort.
2. **npermitted perarm**: individu yang datanya masih boleh dipakai, termasuk delayedmissing. Menjadi denominator burden gate, dengan waktu yang hilang tidakpass.
3. **nobserved perarm/type**: respons valid/permitted untuk estimasi mean, dan expected-rating dimensions untuk agreement. Pairedchange memakai pasangan baseline-delayed lengkap tersendiri.

Withdrawal yang mengharuskan penghapusan: hapus observasi, log, skor dan mapping/ID sesuai kebijakan; jangan mempertahankan record individu withdrawn semu atau memasukkannya sebagai0. Pisahkan operational recruitment ledger dari data analisis dengan izin/hakakses/jadwalhapus yang jelas. Jika aggregate counts juga tidak diizinkan, Nacak tidak dipertahankan/direkonstruksi: completion8/10, retention-to-randomized dan bounds fullcohort menjadi **unassessable**, bukan diganti denominatorretained dan diklaimpass. Real analysis harus dapat menerima roster permitted-only jika angka agregat diizinkan; bukan mewajibkan20 individu setelah deletion.

Bounds 0..12 kandidat: pada tiaparm, S=sum delayedvalid/permitted, n=nobserved, N=Nacak berizin, M=N−n. Mean cohort berada dalam[S/N,(S+12M)/N]; contrast bounds=[L_A−U_B,U_A−L_B]. M mencakup missing/deletion tanpa memakai nilai yang dihapus; tidak menebak alasan individu bila tidak boleh disimpan. Laporkan juga komposisi missing yang masih berizin. Bounds bukan imputasi0 dan bukan confidence interval; asumsi outcome terbatas0..12 harus sesuai rubrik. Tanpa Natau izinaggregate: tidak dihitung. Artifactmissing terpisah; jangan memakai skorartifact untuk mengisi delayed.

## Analisis kecil dan reproduksibilitas

Rencana utama setelah data valid: tabel alokasi/akses/missing perarm; n, mean, median, range delayed; Δ dalam **poin skor0–12**, bukan SD/persen; descriptiveartifact0–16 dan baseline serta burden/fidelity terpisah. Seed4101,10000 participant-resamples **withinarm**, percentile95% dari distribusi selisihmeans. Satu resample memindahkan seluruh bundleindividu, bukan empatdimension sebagai kasus independen. Laporkan algoritme quantile/versiPython/hash data dan kode; tidak memakai seedalokasi sebagai seedanalisis. Usulan safeguard: bootstrap tidak dihitung bila salah satu arm<2 observedvalid, laporkan alasan; beberapa individu saja tetap tidak membuat interval stabil/representatif. Tidak pooling, subgroup, p-value confirmatory, per-protocol superiority atau klaim ekuivalensi.

CIbootstrap pada observedsubset menggambarkan resampling subset, bukan menyembuhkan selective missing atau mengembalikan ITT. Bandingkan dengan bounded sensitivity0..12; laporkan interval/bounds yang meliputi nol/kerugian dan missingfraction. Primary analysis tetap allocated arm, bukan reassign berdasarkan yang mengikuti A4. Uptake/log adalah deskripsi proses, bukan causalmediation tervalidasi. Penanganan deviasi dan instrumen harus dibekukan sebelum data, perubahan berikutnya diberi waktu/alasan.

Rencana perangkat Fase05 (belum dibuat/dijalankan pada faseini): skema ID/arm/consentpermits/timepoint/formversion/condition-validity/scores-rater1-rater2/adjudication/sourcehash/time; validasi ID/duplikat/domain0–3/0–4, missing, urutan baseline-delayed/jendelaD7±1, versi dan provenance; immutable raw, derivasi terpisah, stdlib bila mungkin, negative/edge tests serta log actualcommands/hash/environment. Synthetic checks hanya menguji perangkat, tidak memenuhi gate manusia. Tidak ada analisis atau dataset manusia pada laporan ini.

## Gates, resources, dan prasyarat

Semua gate berikut bersifat **usulan feasibility/diagnostic**, bukan ambang manfaat tervalidasi atau persetujuan go/no-go otomatis:

|Gate|Aturan prospektif|Bila gagal/tidakdapatdinilai|
|Rekrutmen|20/14hari sebelum alokasi|Revisi desain prospektif sebelum alokasi|
|Delayedcompletion|≥80% Nacak tiaparm=8/10 valid-unaided dalamjendela|Investigasi akses/burden/missing; jika Ntidakberizin: unassessable|
|Ratingcoverage|2rating lengkap semuarespons eligible, tiaptype|Tidak lolos dari subsetrating saja|
|Agreement|Exactdimension≥80% tiaparm/type, coverage lengkap|Kalibrasi/tinjau; denominator0 unassessable|
|Burden|≥80% allpermitted participants total≤150min; missingduration tidakpass|Laporkan perarm juga agar imbalance tidak tersembunyi; tinjau beban|
|Delivery/support|abs(median actual90min-session A4−B3)≤10min dan offersupport sebanding|Periksa fidelity/confounding; supportlog hilang bukan bukti sebanding|
|Exploratorysignal|Δ≥+1 **poin pada skala0–12**, bukan +1/12poin|Angka kandidat, bukan minimalimportantdifference; interval/bounds nol/kerugian memicu investigate/revise|

Plan menyebut burden≥80% allpermitted tanpa membatasi perarm; di sini gate tetap **pooled permitted**, dengan tabel perarm wajib sebagai diagnosis. Mengubahnya menjadi wajib80% tiaparm memerlukan keputusan koordinator transparan sebelumdata. Angka oranglulus=ceil(.8×npermitted); n=0 atau denominator takberizin tidakpass. Sessiondelivery mengacu90menit, bukan baseline+delayed130; catat ketigaepisode dan totalactual untuk burden. Keluhan atau penurunanartifact memicu peninjauan sebab/bukti; tidak ada margin noninferiority baru. Nilai Δpositif dan gatepass tidak membuktikan keunggulan/optimalitas.

Usulan resourcecap30staffhours: fasilitator10, dua rater masing7, analis6; cashmaksRp400000, tidak diasumsikan tersedia, termasuk preparation/expertreview/admin/analysis/archive. Dua penilai seluruh3type×20 berarti60respons/penilai,240dimensionratings/penilai; tujuhjam hanya rata-rata7menit/respons **sebelum** kalibrasi/admin jika semua jam dipakai rating. Karena persiapan juga harus tercakup, kapasitas ini belum terbukti cukup. Perlu timing instrumen/nonparticipantcheck sebelumfield dan pembagian tugas yang tercatat; jika tidak cukup, revisi prospektif scope/resource, bukan overspend atau mengurangi rating diam-diam. Expertcheck perlu petugas kompeten dalam cap atau revisi terpisah, bukan reviewer fiktif. Tidak ada paidservice requirement; actual akses AI/biaya/akun harus diperiksa, bukan diasumsikan gratis.

Prasyarat sebelumfield: kebutuhan lokal dan tugas yang relevan diperiksa; izin akses/rekrutmen/kelas/penelitian yang sesuai; consent sukarela tanpa tekanan nilai, withdrawal/data governance dan izinaggregatecounts jelas; lokasi/jadwal/proktor tes mandiri;20volunteers dan staf/penilai kompeten; kurasi/snapshot empatCI; AI/model/akses setara; kasus/bentuk/rubrik dan expertcheck/kalibrasi; allocationconcealment/private seed; logging yang minim data, penyimpanan/hakakses/retention/deletion; resource riil dan mekanisme keluhan. Semuanya **belum dikonfirmasi**. Human-learning exercises Fase03 masih belum dijawab/dinilai; penyelesaian proposal tidak mengesahkan penguasaan pengguna.

Jika prasyarat/resource belum ada, Fase05 terbatas persiapan instrumen/software dan synthetic checks berlabel. Tidak merekrut, menjalankan hipotesis manusia atau membuat data agar receipt tampak lengkap. Pilot tetap not_ready; proposal ini dapat selesai tanpa izin field. Tidak mengubah state/proposal/evaluation-plan bersama, input, protokol review atau fase lain.
