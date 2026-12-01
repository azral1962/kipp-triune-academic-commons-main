# Handoff Fase 4 → Fase 5 — Triune Portal

## Hasil dan batas penyelesaian

Proposal iterasi001 disiapkan dalam proposal.qmd (salinan baca HTML/PDF) dan evaluation-plan.json. Fase4 selesai sebagai rancangan prospektif, bukan pelaksanaan, izin penelitian, hasil efikasi atau bukti penguasaan pribadi. Proyek lama dan input/fase terdahulu tidak menjadi data atau sumber angka pilot baru.

Pilihan koordinator: uji tambahan penawaran regulasi/evaluasi eksplisit A4 terhadap penggunaan biasa B3 dengan CI+AI sama. Empat alternatif penulis tetap dibahas; PI hadir di semua alternatif. Tidak mengisolasi efek PI/CI/AI atau menentukan pemenang empat alternatif. Kontribusi CI baru opsional setelah pengukuran, sehingga feedback loop koleksi/regulasi kelompok belum diuji. AI eksternal, bukan klaim fitur LLM tertanam di Portal.

## Adjudikasi laporan worker

- Tema06: pertahankan alternatif ringan, tiga premortem, tradeoff tanpa bobot/skor fiktif, serta perbedaan vision ekosistem dengan paket pilot terbatas. Diadopsi; teori bukan bukti paket efektif/novel global.
- Tema04: bedakan target semua peserta acak dari kontras respons permitted-observed; missing tidak0, bounds hanya bila N agregat boleh disimpan. Diadopsi. Burden gate tetap pooled all-permitted dengan diagnosis tiap lengan, bukan diam-diam diubah menjadi80% tiap lengan. Completion memakai Nacak, bukan Nretained. +1 berarti satu poin pada0–12, bukan seperduabelas poin. Dua rating lengkap mendahului agreement; score final adjudicated. Safeguard bootstrap tidak dihitung bila salah satu lengan<2valid diadopsi. Sensitivity koordinator memilih OLS delayed~arm+baseline+form order; usulan worker paired-change tidak menjadi analisis tambahan yang dipilih setelah hasil.
- Tema03: bedakan penetapan urutan form sebelum baseline dari randomisasi arm sesudah baseline; definisikan eligible tanpa memilih berdasarkan skor; bedakan ronde feedback terjadwal dari paparan AI lebih awal. Diadopsi pada QMD/JSON. Model/prompt/prosedur/kesempatan sama tidak berarti teks AI identik. Audit worker menggambarkan draf yang dibaca; perbaikan koordinator terdokumentasi di sini.
- Risiko kapasitas Tema04 diterima:60respons/penilai dan240dimensi/penilai membuat7jam belum tentu cukup setelah persiapan/kalibrasi. Timing instrumen wajib sebelum field; tidak mengarang kapasitas ahli/adjudikator tambahan tersedia.

## Parameter prospektif yang dibawa

Usulan baru koordinator, belum keputusan/persetujuan manusia atau angka literatur:20sukarelawan,10/lengan,14hari rekrutmen; urutan formA→B/B→A masing10, random5+5/urutan sesudah baseline. Baseline15menit D0, praktik90, delayed25 D7±1;130terjadwal,150toleransi burden. Paper600–800kata; presentasi bukan outcome pilot. Konstruk kasus: evaluasi klaim teknologi pendidikan, inferensi bukti, penerapan dan diagnosis/revisi, bukan seluruh kompetensi STI.

Primary delayed0–12 (4dimensi0–3), artifactsecondary0–16 (4dimensi0–4), rubrik lokal belum tervalidasi. Bootstrap10000seed4101 pada peserta dalam lengan; seedalokasi privat tersendiri. Exactagreement≥80% tiaparm/type dengan coverage penuh; delayedcompletion≥80%Nacak/arm=8/10; pooledpermittedburden≥80%≤150menit; deliverymedianbedaabs≤10menit danoffersupportsame. SinyalΔ≥+1poin bukanMCID; interval/bounds memuatnol/kerugian mengarah investigate/revise. Tidak ada hasil diisi untuk gate.

Resource usulan: fasilitator10jam,2rater×7jam,analis6jam=30staffhours,cashcapRp400000,20peserta. Semua mencakup persiapan/expertcheck/admin/scoring/analysis/archive; belum dana/jam/staf tersedia. Bila kurang, revisi sebelum data. Eksperimen tidak boleh dipaksakan untuk memenuhi receipt.

## Tugas Fase5 bila diminta

1. Konfirmasi kebutuhan lokal/tugas, akses mahasiswa, izin/persetujuan yang sesuai, staf kompeten, proktor, perangkat/akun/model, biaya dan waktu nyata. Jangan memakai jawaban tentang akses proyek lama sebagai status proyek ini.
2. Siapkan instruksi dua lengan, aturan bantuan per slot dan ronde feedback terjadwal; K-W01,S-W02,P-R01,K-L02 masih kandidat draf. Kurasi sumber/rujukan, uji navigasi, snapshot/hash dan samakan paparan; bahan CI sendiri sudah memuat scaffold. Siapkan paket sumber kasus praktik terpisah dan bentuk kasus A/B yang aman dari kebocoran, expertcheck kesetaraan/keterbacaan.
3. Siapkan rubrik/jangkar yang membedakan keterlacakan sumber dari inferensi bukti, contoh kalibrasi nonpeserta/rekaan berlabel, dua penilaian awal, adjudikasi dan catatan kemungkinan unmasking. Uji waktu keseluruhan dalam resourcecap; belum ada validasi manusia.
4. Tentukan data governance sebelum data: consent sukarela tanpa tekanan nilai, IDpseudonim, akses/retensi/penghapusan bertanggal, izin Nacakagregat, keluhan/insiden dan kondisi penghentian. Jangan simpan nama, rahasia atau percakapan pribadi di CI/publik.
5. Bangun kamus data/skema dan perangkat analisis sesuai evaluation-plan.json. Bedakan noresponse, invalid-aided/outofwindow, technical-unscorable, observedblank dan withdrawal. Dataset permitted-only harus dapat diproses tanpa merekonstruksi individu dihapus; gate takdapatdinilai jangan dinyatakanpass. Simpan raw terbatas, derivasi terpisah, hash/versi/command aktual.
6. Jika akses/izin/staf belum tersedia: hanya persiapan perangkat dan synthetic checks berlabel. Data sintetis tidak memenuhi gate manusia atau menguji hipotesis. Eksekusi lapangan menunggu prasyarat nyata, tanpa meminta persetujuan proposal ulang untuk pekerjaan persiapan yang sudah diinstruksikan.

Fase6 menghitung kinerja dari data yang benar-benar ada; Fase7 memilih investigate/revise/proceed/stop dengan keterbatasan. Tidak memulai fase itu sekarang. Latihan manusia Fase3 tetap belum dijawab/dinilai. Tidak ada rekrutmen, publikasi atau ekspor.

## Provenance dan pemeriksaan

evidence/input-hashes.json menyimpan enam hash masukan sebelum fase. evidence/ci-candidates.json merekam empat kandidat/status/hash dan batas kurasi, bukan snapshot lapangan final. Worker dibaca koordinator dan koreksi diintegrasikan. evidence/integration-checks.json mencatat pemeriksaan struktur, aritmetika, tautan, hash/status manusia dan render yang benar-benar dijalankan; evidence/render/ memuat log dan gambar QA. Receipt complete hanya menyatakan artefak proposal telah disusun dan diperiksa.
