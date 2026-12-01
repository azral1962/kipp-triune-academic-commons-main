# Tema04 — audit pendahuluan Fase06, belum evaluasi manusia

Scope hanya menelaah bukti persiapan Fase05 dan memperjelas gap sebelum analisis. **Gate runner Fase05 tetap needs_input**; laporan ini tidak memintas gate, mengubah state atau menyatakan Fase06 empiris selesai. Fase05/proposal04 dipertahankan. Tidak menjalankan ulang tes, membuat dataset/statistik baru, atau menghitung efek belajar dari synthetic fixtures.

## Bukti yang benar-benar tersedia

[Run-records Fase05](../../05-execution/run-records.json) mencatat13 command pengujian pipeline:8koordinator dan5worker. Seluruh expected_exit_matched=true: delapan exit0 dan lima **expected exit2** untuk penolakan input/mode. Exit2 yang sesuai rencana adalah keberhasilan pemeriksaan negatif, bukan kegagalan tersembunyi. Operasi penyiapan sourcepack dicatat terpisah, tidak menjadi run eksperimen peserta.

Log unittest worker dan koordinator masing-masing menunjukkan **29tes yang sama lulus**; ini rerun independen terhadap suite yang sama, **bukan58tes berbeda**,58peserta atau58observasi belajar. Evidence meliputi validasi skema/domain/duplikat, permission denominator, deletion, missing/blank, eligibilityD6–8/unaided, ratingcoverage/adjudikasi, bootstrap/bounds, pooledburden, penjagaan raw dan real-mode refusal. Runtime test worker2.817detik bukan durasi peserta atau kapasitas staf. Laporan/log/hash Fase05 adalah bukti operasi perangkat pada fixture fiksi, bukan validitas instrumen atau kesiapan lapangan.

N manusia **belum dikumpulkan**. Field human_participants_observed:0 pada run-records menandai tidak ada observasi manusia, bukan hasil skor0, nol manfaat, nolcompletion atau efeknull. SampelSYN- dan angka diagnostic tidak boleh menjadi estimasi M1/M2 atau meluluskan gate manusia. research_hypothesis_tested:false tetap berlaku.

## Gap data dan status penilaian

|Ukuran/gate usulan04|Bukti manusia yang belum tersedia|Status sekarang dan syarat analisis|
|---|---|---|
|M1 delayed unaided0–12|Respons D6–8, alokasi, kondisi tanpaalat, skor dua penilai/adjudikasi dan missingreason berizin|Tidak diestimasi, bukan0. Perlu respons valid/permitted dan nscored tiaparm; emptyarm berarti contrast tidak tersedia.|
|M2 paper terbantu0–16|Mini-paper awal/final nyata, provenance bantuan dan rating asli|Tidak diestimasi. Nilai terpisah dariM1; missingpaper tidak0 dan tidak mengganti delayed.|
|M3 proses|Actual uptake, paparan tambahan, durasi, deviasi/keluhan|Belum diobservasi. Logtemplate/offerID tidak membuktikan perilaku atau penguasaan.|
|G1 target20/14hari|Ledger rekrutmen berizin dengan tanggal aktual dan target sebelum alokasi|Belum dapat dinilai; tidak menganggap belumdimulai sebagai observed recruitment failure. Jika target/cap taklayak, revisi prospektif sebelum alokasi.|
|G2 delayedcompletion≥80% Nacak tiaparm|Nacakagregat yang boleh disimpan dan jumlah respons eligible nyata|Unassessable. Tanpa izinNacak, jangan menggantinya dengan retained dan mengklaim8/10pass.|
|G3 dua rating semua eligible|Manifest respons valid dan kedua vektor independen sebelum adjudikasi|Belum dapat dinilai. Tunjukkan eligible, jointlyrated dan unscored/pending; coverage subset tidak cukup.|
|G4 exactagreement≥80% tiaparm/type|Pasangan dimensi asli baseline/paper/delayed|Unassessable, bukan0%/100%. Denominator expected=4×eligible; missingrating menggagalkan coverage, denominator0 tidakpass.|
|G5 pooledburden≥80% permitted≤150min|Total waktu aktual termasuk tambahan bagi semua permitted, termasuk delayedmissing|Belum dapat dinilai. Waktu hilang tidakpass individu; denominator0 unassessable; tampilkan perarm sebagai diagnosis.|
|G6 absmedian practice difference≤10min+same offersupport|Durasi praktik dan bukti tawaran fasilitasi aktual keduaarm|Belum dapat dinilai. Missingdeliverylog bukan kesetaraan; uptime/uptake sendiri bukan bukti tawaran sama.|
|S1 Δ≥+1poin0–12|M1contrast nyata, interval dan sensitivitymissing|Tidak diuji. Ambang usulan bukan MCID/keunggulan tervalidasi; interval/bounds nol/kerugian memicu investigate/revise.|
|Resource30jam/Rp400000|Actual preparation, expertcheck, rating/admin dan biaya|Belum diukur/tersedia; capprospektif bukan pengeluaran atau kapasitas terbukti.|

Dasar aturan: [evaluation-plan04](../../04-proposal/evaluation-plan.json); gapkesiapan: [readiness05](../../05-execution/coordination/readiness.json) dan [handoff05](../../05-execution/coordination/handoff.md). Seluruh parameter tetap pilihan prospektif; tabel tidak menambah ambang baru.

## Kondisi untuk analisis yang sah

Pertama, penuhi bukti akses/izin/consent sukarela, staf/proktor/dua penilai, tanggalretention/deletion dan pilihanNacakagregat, source/modelrelease, expertreview instrumen/CI serta timing kapasitas dalamcap. Jangan mengisi readiness sebagai confirmed tanpa bukti. Bentuk/rubrik draf belum equated/validated; alasan penggunaan istilah transfer dan batas konstruk tetap harus diperiksa.

Kedua, selesaikan atau revisi prospektif implementasi realfield intake yang saat ini sengaja ditolak software; CSV masih manualheader-only tanpa adapter. Tetapkan keputusan OLS delayed~arm+baseline+formorder yang deferred sebelum melihat hasil, tanpa diam-diam mengganti estimator. Jangan mengubah mode/label fixture agar tampak data nyata. Jalankan pilot Fase05 yang sungguh berizin lalu bekukan versi/provenance data permitted-only.

Ketiga, baru hitung M1 observed-permitted assigned-arm contrast, jelaskan perbedaan targetestimand seluruhrandomized dan subsetteramati. Nacak, npermitted, neligible dan nscored tetap terpisah; missing/withdrawn bukan0. Bootstrap10000/seed4101 hanya bila≥2scored tiaparm, tetap exploratory/unpowered; emptyarm tidakcontrast. Bounds0..12 hanya bila Nacakagregat berizin; tanpaN keduanya unassessable. Nilai/rating yang harus dihapus tidak dipakai kembali atau disimpan sebagai placeholder individu. G2 dapat memuat eligible yang adjudikasinya pending, sehingga G3/pendingcount serta nscored harus tetap tampak sebelum interpretasi.

Kesimpulan yang tersedia saat ini hanya bahwa perangkat melewati pemeriksaan yang terdokumentasi pada scope synthetic. H1 manfaat belajar dan H2 feasibility manusia **belum diuji**. Analisis empiris serta keputusan Fase07 menunggu data/prasyarat nyata; audit pendahuluan ini tidak memberi alasan berbasis hasil untuk proceed, stop karena efeknull, atau menyatakan solusi optimal.
