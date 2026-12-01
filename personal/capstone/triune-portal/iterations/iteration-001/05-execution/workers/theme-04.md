# Tema04 Fase05 — perangkat siap, pilot manusia belum tersedia

Status **complete terbatas persiapan perangkat lunak**. Eksekusi penuh pilot tetap **needs_input**: pengguna menyatakan peserta/izin/staf belum tersedia dan meminta melanjutkan perangkat. Tidak ada perekrutan, layanan/akun AI eksternal, data peserta, pengukuran penguasaan atau pengujian hipotesis manusia. Parameter berasal dari evaluation-plan.json final Triune Portal, bukan proyek sebelumnya. Tidak mengubah protokol04, proposal, state atau final run-records koordinator.

Plan/prompt05, proposal04/evaluation-plan dan enam CI coding-data dibaca. K-C01/P-C01 dipakai untuk debugging bertahap dan regression cases; K-C02/S-C02 untuk skema, missing, domain, duplikat, immutable input, lingkungan dan seed; S-C01 untuk implementasi stdlib yang benar-benar dijalankan; P-C02 untuk memisahkan perhitungan synthetic dari temuan manusia. Tidak membuat referensi baru atau mengimpor dataset latihan CI/proyek terdahulu.

## Berkas dan kontrak

- `code/theme-04/pilot_pipeline.py`: validator dan analisis stdlib.
- `code/theme-04/test_pilot_pipeline.py`:29 meaningful tests.
- `code/theme-04/CONTRACT.md`: CLI/API, semantik field, denominator dan batas implementasi.
- `data/templates/schema.json`, `data-dictionary.json` serta participants/responses/aggregate-permissions CSV **header-only**. Schema struktur disediakan sebagai dokumentasi; tidak mengklaim memasang/menjalankan JSON-schema engine. Validator Python mengerjakan aturan lintasrecord. Tidak ada adapter CSV otomatis.
- `data/synthetic/theme-04/fixture.json`: empat kasus fiksi SYN-,12 baris manifest baseline/paper/delayed; semua skor, waktu dan consent-label rekaan untuk tes perangkat, bukan consent manusia atau hasil riset. Satu paper missing dan satu burden missing sengaja menguji cabang tersebut.
- `evidence/theme-04/run-events.json`, lima pasangan stdout/stderr dan `synthetic-summary.json`: bukti actual run, bukan janji eksekusi.

CLI: `fixture --output FILE`; `validate --input FILE [--protocol FILE]`; `analyze --input FILE --output FILE [--protocol FILE]`. Validate/analyze menerima `--mode synthetic|real`; mode real selalu ditolak pada versi persiapan ini. Mengubah label/flag readiness tidak membuat izin manusia terverifikasi. Exit0 sukses, exit2 penolakan. Output existing/rawinput tidak ditimpa; analyze harus menulis di luar direktori input. API `validate_dataset(data,protocol)` dan `analyze_dataset(data,protocol)` tidak mengubah data yang diberikan. Tidak ada seedalokasi lapangan yang dibuat.

## Cakupan implementasi

Roster hanya permitted, tidak wajib20record. Withdrawn individualized record ditolak; penghapusan upstream sesuai kebijakan nyata tetap tugas operator berizin, bukan operasi otomatis program. Nacakagregat opsional hanya dengan flag izin dan tidak boleh lebih kecil dari retained; tanpa N tidak menghitung completion-to-randomized atau bounds, bukan menganggap retained sebagaiNacak. Label synthetic wajib pada root dan setiap participant/response; mixed/unlabelled/IDnonSYN ditolak.

Tiga manifest eksplisit tiapID termasukmissing; status received berarti respons dapatdibaca/fullyscorable **sebagai assertion operator**, bukan verifikasi isi. Missing/unscorable/aided/out-of-window mempunyai alasan dan score null; tidak menjadi0. Received blank dapat0 sesuai draft rubrik. Baseline/paperD0, delayedD6–8 pada calendar timezone baseline; timestampsebelumbaseline, status/windowkontradiktif, formorder salah dan aidedreceived invalid ditolak. Nilairubrik empatinteger0–3 atau0–4, bukanbool/float; duplikat, unknownID dan rating invalid ditolak. Burden/duration finite nonnegative dan totalburden tidakboleh kurangdaripractice ketika keduanyaada.

Primary meancontrast allocated A4−B3 memakai delayed **observed permitted scored**, unitpoin0–12; baseline dan paper0–16 terpisah. Tidak mengklaim recoveredITT. Bootstrap participantwithinarm10000/seed4101, percentile95% dengan linear quantile; min2observedscore tiaparm, emptyarm tidakmenghasilkancontrast. Bounds0..12 berdasarkan Nacakagregat berizin, termasuk unknown/deleted outcomes tanpa memakai nilai terhapus; bukanimputasi/CI.

G2diagnostic eligible delayed/Nacak jika tersedia. Respons eligible tetapi adjudicationpending dapat masukcompletion sementara n_scored lebihkecil; warning dan `eligible_unscored_responses` menyatakan defisit, tidak menyembunyikannya atau mengisinya. G3/G4 expectedpairs=4×semuaeligible perarm/type, kedua rating independen wajib; matched/expected, bukan subsetpairs. Missingrating gagalcoverage; denominator0 unassessable. Original score differences disimpan sebelum adjudikasi. Consensus tanpa dua rating atau perbedaan tanpa alasan ditolak. Kelengkapan dua rating tidak menggantikan adjudikasi yang belum selesai.

G5 pooledallpermitted, missingburden gagalindividu, perarm diagnostic. G6 hanya jika semua duration/supportoffer records lengkap: absmedian practice difference≤10 dan sama documentedoffer. OfferID dan manifest tidak membuktikan dukungan nyata/proctoring/consent; seluruh hasil gate di sini **diagnostic aritmetika synthetic**, bukan feasibility pass lapangan. Output selalu research_hypothesis_tested:false, field_feasibility_assessed:false, human_mastery_assessed:false.

## Pemeriksaan aktual

Run akhir **29 tests lulus**, Python3.14.3,2.817detik menurut tests.stderr.txt. Lima perintah logged: unittest, fixture generation, validate, analyze masing-masing exit0; negative real exit2 dan tidak membuat forbidden-real.json. Command/cwd/start-stopUTC/exitcode/stdout/stderr, versiPython, hash kode/tes/kontrak/schema/templates/fixture/hasil dan hash input immutable disimpan. Proposal04/evaluation-plan dan fixture sebelum/sesudah sama; semua tiga CSVtemplate mempunyai0datarows. Tes awal27 lulus sebelum tambahan review koordinator; versi akhir29 memasukkan impossible-duration dan adjudicationpending visibility.

Tests meliputi oracleprimary, paperindependen, seedrepeat, missing/bounds, observedblank0, consentaggregate/delete, ratingcoverage/adjudication, empty/minimumarms, D6/D8boundaries/outofwindow/aided, timestamp, pooledburden, support/durationmissing, scoredomain/malformed, duplicate/unknown/missingmanifest/mixeddata, rawread-only/overwrite dan realrefusal. Fixture oracle: delayedA4=[9,7],B3=[6,4] sehinggaΔ3poin, bootstrap[1,5], completecasebounds[3,3]. **Angka rekaan tersebut dipilih untuk menguji kode dan tidak mendukung H1/H2.** Burdenfixture3/4 memenuhi150 sehingga diagnosticfail75%, bukan temuan pengguna.

## Yang belum diimplementasikan/terbukti

G1rekrutmen/14hari, actual readines/resourcecap, semantic source/response authenticity, artefacthash/proctoring, consent authentication, validitas/equating/expertcheck, timing staf dan instrumen belumdinilai. Tidak ada automaticdecision S1, confidence-power/equivalence atau causalmediation. **Optional OLS delayed~arm+baseline+formorder deferred**, tertulis dalam output dan kontrak; tidak diam-diam diganti pairedchange atau model lain. CSVadapter dan realfield runner juga deferred. Tidak ada validasi skor olehpakar atau observasi ratingagreement manusia.

Koordinator sudah menerima path/kontrak dan freeze signal untuk rerun independen. Human pilot baru dapat dibuka setelah prerequisites04, governance/aggregatepermission/retentiondates, sourcepack/modelversions, instrumen/penilai/timing dan kapasitas nyata dipenuhi atau proposal direvisi prospektif. Perangkat synthetic tidak mengatasi kekurangan tersebut, tidak membuka Fase06/07 otomatis, dan tidak mengubah cap30jam/Rp400000 menjadi penggunaan resource aktual.
