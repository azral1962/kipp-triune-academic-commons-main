"""Generate prospective Phase04 plan; never collects or simulates participant data."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
plan = {
    "version": "0.1-prospective", "date": "2026-12-01", "project": "triune-portal",
    "status": "proposal_prepared_field_not_ready", "parameter_origin": "new coordinator design choices, not approved or validated thresholds",
    "hypotheses": [
        {"id": "H1", "claim": "Offering explicit goal, quality-judgement and reasoned-revision scaffolds may improve delayed unaided performance relative to ordinary CI+AI access.", "refutation": "No positive difference, possible harm, unreliable measurement or excessive burden warrants investigation/revision."},
        {"id": "H2", "claim": "The package may be feasible within the proposed time and resource caps.", "refutation": "Recruitment, completion, measurement, delivery or burden gates fail."}
    ],
    "baselines": [
        {"id": "B3", "description": "Ordinary CI+AI use; same rubric, sources, AI, feedback opportunities, schedule and facilitator contact; spontaneous SRL allowed."},
        {"id": "pretest", "description": "15-minute unaided parallel case, 0–12; descriptive and baseline-adjusted sensitivity only."}
    ],
    "arms": {"B3": "CI+AI with ordinary instructions and neutral activity record", "A4": "same access plus explicit goals, own quality judgement before feedback, evidence-based feedback decision and revision"},
    "sample": {"target": 20, "per_arm": 10, "population": "year-two STI volunteers", "recruitment_days": 14, "confirmatory_power_claim": False},
    "allocation": {"unit": "participant", "form_orders": ["A-to-B", "B-to-A"], "per_order": 10, "per_arm_per_order": 5, "timing": "after baseline", "allocation_seed": "private; set and sealed before allocation; not analysis seed"},
    "metrics": [
        {"id": "M1", "role": "primary", "name": "delayed unaided case total", "range": [0,12], "dimensions": ["concept accuracy", "evidence reasoning", "transfer/application", "error diagnosis/revision"], "dimension_range": [0,3], "time": "D7 +/-1 day", "duration_minutes": 25, "analysis": "A4 minus B3 arm mean"},
        {"id": "M2", "role": "secondary", "name": "assisted mini-paper quality", "range": [0,16], "dimensions": ["claims and source traceability", "argument", "organization", "appropriate use of evidence"], "dimension_range": [0,4], "time": "D0 after practice"},
        {"id": "M3", "role": "process", "name": "observed scaffold use, contamination, delivery and reported burden", "analysis": "descriptive; no causal mediation or self-report mastery claim"}
    ],
    "acceptance_criteria": [
        {"id": "G1", "rule": "20 volunteers recruited within 14 days; otherwise prospective redesign before allocation"},
        {"id": "G2", "rule": "eligible delayed response >=80% of randomized N in each arm", "required_at_target_per_arm": 8},
        {"id": "G3", "rule": "two independent ratings for every eligible baseline, delayed and paper response; retain originals before adjudication"},
        {"id": "G4", "rule": "pre-adjudication exact dimension agreement >=80% separately by arm and response type; show counts and score differences; not validation"},
        {"id": "G5", "rule": ">=80% of all permitted randomized participants report total burden <=150 minutes; missing time fails the individual gate"},
        {"id": "G6", "rule": "absolute between-arm median practice delivery duration difference <=10 minutes and same offered facilitator support"},
        {"id": "S1", "rule": "exploratory M1 mean difference >=+1 point; not MCID or proof; if interval or missingness bounds include zero/harm then investigate/revise"}
    ],
    "analysis": {
        "target_estimand": "mean delayed score difference for all randomized participants under offering A4 vs B3; missing/withdrawn outcomes prevent point identification without assumptions",
        "observed_estimate": "available permitted delayed responses by assigned arm, with denominators; not relabelled full randomized effect",
        "uncertainty": {"method": "participant bootstrap independently within arm, percentile 95%", "resamples": 10000, "seed": 4101, "small_sample_warning": True, "insufficient_arm": "no bootstrap interval if either arm has fewer than two valid observed responses; empty arm also prevents mean contrast"},
        "sensitivity": "report form order and baseline descriptively; optional predeclared OLS delayed~arm+baseline+form order as sensitivity, not primary or powered inference",
        "missing": "never score as zero; list timing, withdrawal and unusable conditions separately; no imputation as primary",
        "bounds": "if authorized randomized aggregate denominators retained: lower=A4 observed sum/N_A4 - (B3 observed sum+12*missing_B3)/N_B3; upper=(A4 observed sum+12*missing_A4)/N_A4 - B3 observed sum/N_B3",
        "withdrawal": "honor consent/deletion. If original randomized denominators cannot lawfully be retained, completion and full-randomized bounds are not assessable; report permitted subset transparently; no feasibility pass by shrinking denominator.",
        "restrictions": "no pooling, confirmatory superiority, equivalence, subgroup efficacy or permanent-mastery claims"
    },
    "data_sources": ["consented pseudonymous enrolment/allocation register", "baseline and delayed case responses", "initial/final 600–800-word mini-paper", "minimal redacted AI/CI usage record and revision decisions", "independent dimension ratings and adjudication record", "actual duration, extra exposure, protocol deviations, burden and complaints"],
    "procedure": [
        "Before recruitment: confirm permissions, staff, voluntary consent, accounts/access and privacy/retention plan; curate and freeze source pack, AI specification, instructions, forms, rubric anchors and analysis version.",
        "Recruit target in 14 days; screen year-two STI and record relevant prior experience without grade coercion; do not allocate until target feasible.",
        "Assign balanced form orders before baseline, 10 each; D0 unaided baseline 15 minutes; randomize 5 A4/5 B3 within each order after baseline, using concealed schedule.",
        "Both arms 90 minutes: orientation10, source browsing10, draft25, feedback/evaluation15, revision20, final check10. A4 scaffold versus ordinary B3 instructions; same AI feedback and contact offer.",
        "D7 +/-1 day: 25-minute new self-contained case without CI/AI; record extra exposure; optional CI contribution only after this measure.",
        "Deidentify and mask condition/time where possible for two independent raters; record possible unmasking; calculate agreement before adjudication. Third adjudicator needed only if two raters cannot resolve; otherwise mark unresolved/investigate.",
        "Phase06 analyze actual permitted data using frozen plan and sensitivity; Phase07 choose investigate/revise/proceed/stop; no result anticipated here."
    ],
    "resource_limit": {"participants": 20, "scheduled_minutes_each": 130, "burden_gate_minutes": 150, "facilitator_hours": 10, "rater_count": 2, "hours_per_rater": 7, "analyst_hours": 6, "staff_hours_total": 30, "cash_cap_idr": 400000, "funds_or_staff_confirmed": False, "scope": "planning caps include preparation, expert check, admin, scoring, analysis and archiving; capacity must be verified; no paid service assumed"},
    "failure_conditions": ["missing field prerequisites: prepare devices/instruments only, no participant execution", "source or answer leakage; privacy breach or coercion: halt affected work and investigate", "recruitment/retention/rating/burden/delivery gate failure: revise before efficacy interpretation", "uncertainty or bounds include zero/harm, negative paper trend or complaints: investigate, do not declare optimal", "resource cap exceeded or instruments not ready: redesign prospectively"],
    "readiness": {"field_execution_authorized_by_this_document": False, "participants_available": "unconfirmed", "permissions": "unconfirmed", "facilitator_and_raters": "unconfirmed", "instruments_validated": False, "human_mastery": "unassessed", "next_phase_scope_if_unready": "instrument preparation and labelled synthetic software checks only"},
    "privacy": "No names, private conversations, credentials or unredacted AI logs in shared CI. Consent must specify access roles, retention/deletion date and permitted aggregates before collection; no public export.",
    "novelty": "local operational integration hypothesis; no globally novel PI-CI-AI combination claimed",
    "measurement_rules": {
        "target_construct": "evaluate educational-technology claims: conceptual accuracy, evidence inference, application and diagnosis/revision of arguments; not all STI competence",
        "case_pack": "shared fixed source excerpts and empirical case materials for practice, separate from the four skills CI; curate and freeze in Phase05; test cases unavailable during practice",
        "eligibility": "permitted response, D6–8 for delayed, unaided, legible and fully scorable; never exclude for low score",
        "observed_blank": "received blank or explicit do-not-know may receive zero by rubric; absence, unreadable/technical loss, aided/out-of-window or withdrawn outcome is missing, never zero",
        "final_score": "adjudicated dimension sum; retain original two ratings for agreement",
        "burden_denominator": "pooled all permitted randomized participants, including those missing delayed; report by-arm diagnosis as well; zero denominator unassessable",
        "agreement": "matched pre-adjudication dimension pairs / expected dimension pairs, separately by arm and type; first require full two-rater coverage; zero denominator unassessable"
    },
    "ai_scope": "Same model/settings/prompt/procedure/opportunity, not identical generated feedback text. Before scheduled feedback: concept explanation, source navigation and outline suggestions only; no draft quality critique or full-paper rewriting. A4 own judgement precedes scheduled feedback round. Record early feedback exposure as deviation, never silently exclude by outcome."
}
(BASE / "evaluation-plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")

proposal = '''---
title: "Proposal Triune Portal: dari bantuan menuju kemampuan mandiri"
subtitle: "Fase 4 — iterasi 001, rancangan pilot eksploratori"
date: "2026-12-01"
lang: id
format:
  html:
    toc: true
    embed-resources: true
  typst:
    papersize: a4
    fontsize: 10pt
    margin: {top: 20mm, bottom: 20mm, left: 22mm, right: 22mm}
execute:
  enabled: false
---

## Masalah, pembaca dan perubahan yang diusulkan

Mahasiswa tingkat dua Prodi STI diajak memakai Portal sebagai pintu masuk Triune Academic Commons: sumber kolektif (CI), bantuan AI dan keputusan pribadi (PI). Dugaan penulis ialah belajar sendiri menyulitkan mahasiswa menemukan serta menggunakan pengetahuan yang sudah tersedia bersama. Kebutuhan lokal ini belum diverifikasi. Jumlah materi tersedia tidak menjamin mutu sumber, kemampuan mahasiswa atau kualitas minimum karya.

Solusi yang diperbaiki ialah **akses sumber yang dapat dilacak, disertai tujuan, penilaian kualitas dan revisi beralasan, lalu pemeriksaan kemampuan mandiri**. Mahasiswa memilih tujuan, menggunakan CI dan AI untuk mengerjakan mini-paper, memeriksa masukan terhadap bukti, serta menjelaskan perubahan. Kontribusi CI bersifat opsional setelah pengukuran. Ini hipotesis paket praktik, bukan hasil uji atau ajakan yang telah terbukti paling optimal.

Semua ukuran sampel, waktu, biaya dan ambang berikut merupakan **pilihan prospektif koordinator untuk ditinjau sebelum pelaksanaan**; bukan parameter tervalidasi, persetujuan pengguna, dana tersedia atau hasil peserta. [Rencana mesin](evaluation-plan.json) menjadi spesifikasi pendamping. Proposal selesai tidak berarti izin eksperimen atau bukti penguasaan manusia.

## Literatur, fondasi dan perubahan terhadap gagasan awal

[Review Fase 2](../../../phases/02-systematic-review/review.qmd) merupakan kajian terstruktur terbatas: 27 rekaman kandidat, 26 laporan unik; 9 core terbit dan 7 core preprint dipisahkan dari konteks/rekaman tertunda. Bukan sensus literatur, penyaringan manusia independen atau meta-analisis. ID di bawah merujuk [matriks bukti](../../../phases/02-systematic-review/evidence-matrix.csv); teori F01–F05 dirinci dalam [studi fondasi](../../../phases/03-fundamental-study/foundation-study.md).

| Dasar | Implikasi rancangan | Batas inferensi |
|---|---|---|
|A01 Bastani; A04 Fan; C03 FeedbackWriter (preprint)|Pisahkan mutu pekerjaan terbantu dari hasil mandiri/transfer.|Konteks dan kondisi bantuan berbeda; mutu paper tidak membuktikan kompetensi.|
|R01 Ates; A08 Fütterer; R03 Fischer (preprint)|Uji nilai tambahan paket eksplisit terhadap akses biasa yang setara.|Guidance tidak selalu unggul; beban/waktu dan paket lain dapat menjelaskan perbedaan.|
|C01 PeerWise; C02 OER; C06 Li–Collins|Pertahankan provenance, akses dan feedback; catat biaya proses.|Akses koleksi, desain historis dan revisi satu kelompok bukan efek kausal Portal atau kontribusi.|
|F01 Zimmerman; F02 Nicol–Macfarlane-Dick; F03 Tai|Tujuan, penilaian sendiri sebelum feedback, keputusan berbukti dan kesempatan revisi.|Kerangka konseptual tidak memvalidasi rubrik lokal atau menjamin checklist menghasilkan regulasi.|
|F04 Soderstrom–Bjork; F05 Järvelä–Hadwin|Tes setelah jeda pada kasus baru; bedakan sumber bersama dari regulasi kelompok.|Satu tes bukan penguasaan permanen; folder bersama bukan socially shared regulation.|

Gagasan awal mengutamakan keunggulan gabungan PI, CI dan AI. Proposal membatasinya menjadi pertanyaan yang dapat diuji: **apakah penawaran langkah regulasi/evaluasi eksplisit di atas akses CI+AI yang sama memberi sinyal kemampuan mandiri lebih baik dengan beban yang layak?** Integrasi manusia/peer/AI sudah muncul dalam literatur; kebaruan global tidak diklaim. Potensi inovasi ialah implementasi lokal yang dapat dilacak dan direplikasi. Penjelasan mekanisme masih hipotesis; log bukan bukti sebab-akibat.

## Alternatif dan solusi operasional

| Alternatif pengguna | Peluang | Biaya atau ketidakpastian |
|---|---|---|
|1. Belajar individual dengan PI dan sumber biasa|Otonomi, sedikit koordinasi.|Penelusuran dan pemeriksaan sumber ditanggung sendiri; besarnya masalah lokal belum diketahui.|
|2. Belajar individual dengan AI|Bantuan responsif dan penyusunan awal.|Kekeliruan, ketergantungan dan verifikasi tetap perlu diperiksa.|
|3. CI bersama AI (B3)|Akses bahan bersama dan bantuan AI.|Materi draf, navigasi dan penggunaan feedback dapat bermasalah. PI tetap hadir.|
|4. PI, CI dan AI eksplisit (A4)|Tujuan, penilaian sendiri, alasan keputusan feedback dan revisi dapat ditelusuri.|Dokumentasi bisa membebani tanpa menambah belajar; keunggulan belum dibuktikan.|

Pilot hanya membandingkan A4 dengan B3; tidak membuat peringkat empat alternatif atau memisahkan efek CI, AI dan PI. Pembanding tetap boleh berpikir, meregulasi diri dan menolak saran. Estimand adalah efek **penawaran paket**, bukan hilangnya PI pada B3. Bila perilaku kedua lengan sama, itu temuan implementasi untuk revisi, bukan alasan mengganti definisi setelah melihat hasil.

Kedua lengan mendapat Portal, sumber, rubrik, contoh, aturan AI, feedback AI dan tawaran kontak fasilitator yang sama. AI merupakan alat eksternal; integrasi LLM di Portal belum diverifikasi. Model/versi, konfigurasi, akun, akses, prompt feedback dan kegagalan layanan harus ditetapkan serta dibekukan sebelum lapangan. Tidak menambah peer group hanya pada A4. Kontribusi CI tidak diwajibkan selama periode ukur, sehingga pilot tidak menguji manfaat kontribusi, feedback loop perbaikan koleksi atau regulasi kelompok.

Paket kandidat empat CI: **K-W01** struktur/argumen, **S-W02** revisi, **P-R01** pembaca kritis, **K-L02** metakognisi/uji pemahaman. File tersedia sebagai bahan draf; perlu kurasi, pemeriksaan kesesuaian dan snapshot versi, bukan sekadar menyalin katalog. Jika materi sudah mengandung scaffold, paparan itu dibuat sama pada kedua lengan dan dicatat; kontras menjadi tambahan instruksi eksplisit, bukan ada/tidaknya konsep. Daftar serta hash kandidat disimpan di evidence/ci-candidates.json.

## Pelaksanaan pilot yang diusulkan

Usulan baru: **20 sukarelawan** tingkat dua STI, 10 per lengan, rekrutmen 14 hari. Ini pilot berbatas sumber daya tanpa klaim power konfirmatori. Bila target tidak tercapai, revisi rencana sebelum alokasi. Keikutsertaan sukarela tanpa konsekuensi nilai harus ditetapkan dalam proses persetujuan yang sesuai; akses mahasiswa, izin dan staf belum dikonfirmasi.

Konstruk tugas dibatasi pada penilaian klaim teknologi pendidikan: konsep, inferensi bukti, penerapan dan diagnosis/revisi argumen. Selain empat CI keterampilan, siapkan paket cuplikan sumber/data kasus yang sama untuk praktik; paket ini belum dibuat dan harus dikurasi pada Fase5. Dua form tes mandiri memakai kasus baru yang tidak dapat diakses selama praktik. Tidak menilai ingatan atas nama file atau menggeneralisasikan ke seluruh kompetensi STI.

Siapkan dua bentuk kasus paralel A/B; masing-masing urutan A→B dan B→A berisi 10 orang. Sesudah baseline, randomisasi 5 A4 dan5 B3 dalam setiap urutan dengan jadwal tersembunyi. Seed alokasi privat disegel sebelum alokasi, berbeda dari seed analisis 4101. Kesetaraan tingkat kesulitan dan kecocokan bentuk belum terbukti; expert check dan uji keterbacaan diperlukan sebelum pembekuan. Tidak memakai form tes sebagai contoh atau membocorkan jawaban melalui CI/AI.

| Waktu | Kegiatan/kondisi | Durasi |
|---|---|---|
|D0 sebelum alokasi|Baseline kasus mandiri, tanpa CI/AI; materi kasus cukup dalam soal.|15 menit|
|D0 praktik|Mini-paper argumentatif 600–800 kata, kedua lengan dengan sumber dan AI sama.|90 menit|
|D7 ±1 hari|Kasus baru untuk transfer mandiri, tanpa CI/AI; materi kasus baru disediakan.|25 menit|

Total jadwal 130 menit; catat seluruh beban tambahan sampai batas toleransi usulan 150 menit. Praktik 90 menit terbagi: orientasi10, penelusuran sumber10, draf25, feedback/evaluasi15, revisi20, pemeriksaan akhir10. A4 menetapkan tujuan/kriteria dan penilaian sendiri sebelum ronde feedback terjadwal, lalu menuliskan keputusan menerima/mengubah/menolak masukan dengan alasan bukti. B3 memakai instruksi biasa dan catatan kegiatan netral pada slot sama. Tawaran dukungan dan durasi aktual dicatat; bukan memaksakan B3 melakukan kegiatan kosong.

Pada kedua lengan, bantuan AI sebelum ronde feedback dibatasi penjelasan konsep, navigasi sumber dan usulan outline; belum untuk kritik kualitas draf atau penulisan ulang paper penuh. Model, konfigurasi, prompt, prosedur dan kesempatan feedback dibuat sama; teks respons AI tidak harus identik. Paparan kritik AI lebih awal dicatat sebagai deviasi, bukan alasan menghapus hasil rendah. Aturan tiap slot dan instruksi yang dapat dilaksanakan perlu diuji sebelum pembekuan.

Tidak ada latihan tambahan yang diwajibkan antara sesi; paparan tambahan, pertukaran instruksi dan penyimpangan kondisi tes dicatat. Eligible delayed berarti respons berizin, diterima D6–8, tanpa CI/AI, terbaca dan dapat dinilai penuh; skor rendah tidak menjadi alasan eksklusi. Respons yang benar-benar diterima kosong atau menjawab tidak tahu dapat memperoleh0 sesuai rubrik. Absen, rusak/tidak terbaca, pelanggaran bantuan, di luar jendela atau dihapus karena withdrawal menjadi missing dengan alasan terpisah; jangan dibuat0 atau diprorata. Laporkan deviasi di luar jendela terpisah, bukan menggantikan hasil utama.

Satu pengukuran D7 adalah kemampuan pada kasus itu setelah jeda, bukan kompetensi permanen atau seluruh keterampilan akademik. Presentasi tidak menjadi outcome pilot; hasilnya tidak digeneralisasikan ke slide. Paper dan slide final capstone tetap berada pada Fase8/9.

## Ukuran, analisis dan keputusan

**Hasil utama:** skor kasus mandiri D7, 0–12: ketepatan konsep, alasan berbasis bukti, penerapan/transfer, diagnosis kesalahan dan revisi; masing-masing0–3. **Sekunder:** mutu mini-paper terbantu, 0–16: klaim/keterlacakan sumber, argumen, organisasi, ketepatan penggunaan bukti; masing-masing0–4. Baseline memakai konstruk paralel0–12. Rubrik/jangkar merupakan rancangan lokal yang belum tervalidasi; siapkan definisi tiap tingkat dan expert check sebelum data, jangan mengisi jangkar berdasarkan hasil yang diinginkan.

Dua penilai memberi skor independen untuk semua respons eligible sebelum adjudikasi. Samarkan lengan/waktu dan acak urutan respons sejauh mungkin; catat bila format mengungkap kondisi. Simpan penilaian awal dan alasan adjudikasi. Jumlah dimensi setelah adjudikasi dipakai untuk estimasi hasil; agreement dihitung dari dua penilaian awal. Bila dua penilai tidak dapat menyelesaikan selisih, cari adjudikator tambahan dengan resource yang direvisi atau tandai belum terselesaikan; jangan diam-diam menambah staf tersedia. Agreement bukan validitas konstruk.

Target estimand ialah selisih rerata skor D7 semua peserta yang diacak pada penawaran A4 dibanding B3. Jika respons hilang/dihapus, target itu tidak teridentifikasi sebagai satu angka tanpa asumsi. Laporkan **selisih rerata respons tersedia yang boleh digunakan menurut lengan alokasi**, N dan alasan kehilangan; jangan menamainya efek penuh seluruh peserta. CI95% memakai bootstrap peserta dalam setiap lengan,10.000 replikasi,seed4101; sampel kecil membuat interval tidak stabil. Bila salah satu lengan memiliki kurang dari dua respons valid, tidak hitung interval; bila kosong, selisih rerata juga tidak dihitung. Urutan form dan baseline ditampilkan deskriptif; regresi delayed~arm+baseline+form order hanya sensitivitas yang ditetapkan sebelum data, bukan hasil utama.

Missing tidak diberi skor0. Jika N acak agregat sah dipertahankan, berikan batas hasil hilang pada0–12: batas bawah selisih = sumA/N_A − (sumB+12m_B)/N_B; batas atas = (sumA+12m_A)/N_A − sumB/N_B. sum berarti jumlah skor tersedia, m jumlah outcome hilang. Ini rentang ekstrem, bukan imputasi aktual. Jika persetujuan/penghapusan melarang denominator asal, tandai completion dan bounds seluruh N tidak dapat dinilai; jangan mengganti denominator dengan penyintas agar lolos gate. Tidak ada pooling studi, uji subkelompok efikasi, klaim ekuivalensi atau superioritas konfirmatori.

Gate usulan sebelum interpretasi manfaat:

- Rekrutmen20/14hari; respons D7 eligible ≥80% N acak tiap lengan (8/10 pada target).
- Dua rating lengkap setiap respons eligible baseline/D7/paper. Exact dimension agreement sebelum adjudikasi ≥80% per lengan dan jenis respons; tampilkan expected, jointly-rated dan matched dimension pairs serta selisih skor. Missing rating menggagalkan kelengkapan, bukan dihapus agar persentase naik; denominator0 tidak dapat dinilai. Ini ambang proses usulan.
- ≥80% seluruh peserta acak yang datanya boleh dipakai melaporkan total beban ≤150menit; gate memakai denominator pooled permitted, dengan diagnosis per lengan juga dilaporkan. Waktu hilang tidak lolos untuk individu; denominator0 tidak dapat dinilai. Paparkan denominator dan kehilangan persetujuan; bila denominator acak asal tidak boleh dipakai gate rekrutmen/completion tidak dapat dinyatakan lolos.
- Selisih absolut median durasi praktik antarlengan ≤10menit, serta tawaran dukungan sama. Kesetaraan tawaran tidak berarti uptake identik.

Sinyal eksploratori yang dicari adalah selisih utama ≥+1 poin pada0–12; **bukan MCID tervalidasi**. Interval atau bounds yang memuat nol/kerugian mengarahkan investigasi/revisi, bukan pernyataan unggul. Tren mutu paper menurun, keluhan atau pelanggaran prosedur memicu pemeriksaan; tidak ada ambang noninferioritas yang dibuat. Walau sinyal positif dan gate terpenuhi, paling jauh pertimbangkan studi lanjutan; Fase7 tetap harus menilai data aktual dan batasnya.

## Sumber daya, risiko dan kesiapan

Usulan plafon: fasilitator10jam, dua penilai masing-masing7jam, analis6jam = **30 jam staf**, biaya tunai maksimal **Rp400.000**,20peserta. Angka mencakup persiapan, expert check, administrasi, penilaian, analisis dan arsip; waktu kerja/biaya aktual belum diuji. Setiap penilai berpotensi menilai60respons atau240skor dimensi; tujuh jam hanya memberi rata-rata tujuh menit per respons bahkan sebelum kalibrasi. Uji waktu pada contoh instrumen berlabel diperlukan; kapasitas ini belum terbukti. Tidak mengasumsikan layanan berbayar atau dana/staf sudah tersedia. Bila kapasitas tidak cukup, revisi cakupan sebelum rekrutmen, bukan mengurangi prosedur diam-diam. Ruangan, perangkat dan akun yang sesuai masih prasyarat.

Risiko utama: CI draf salah, AI mengarang, kontaminasi instruksi, bentuk tes tidak setara, skor membuka lengan, kehilangan peserta, beban dokumentasi dan kebocoran identitas/jawaban. Periksa sumber, redaksi, akses dan versi; pisahkan identitas dari ID analisis; batasi catatan percakapan pada bagian relevan yang disetujui dan disunting. Sebelum pengumpulan, tetapkan pengelola, hak akses, lokasi penyimpanan, tanggal retensi/penghapusan serta agregat yang boleh dipertahankan. Rahasia/percakapan pribadi tidak masuk CI atau publik. Insiden privasi, paksaan atau kebocoran tes menghentikan bagian terdampak untuk investigasi.

**Kesiapan lapangan: belum terkonfirmasi.** Fase5 dapat menyiapkan instruksi, form, rubrik, paket sumber, kamus data dan kode beserta uji sintetis berlabel bila akses/izin/staf belum tersedia. Tidak ada peserta direkrut, hasil diukur atau hipotesis diuji pada fase ini. Belajar manusia Fase3 tetap belum dinilai. [Handoff](coordination/handoff.md) merinci pekerjaan selanjutnya; panduan ini tidak memberi izin publikasi/ekspor.

## Jejak sumber dan klaim

Masukan penulis: [perspective](../../../input/perspective.md). Sumber penelitian/versi/keterbatasan: review Fase2 beserta matriksnya; sumber konsep primer dan lokasi bacaan: studi fondasi Fase3 beserta registry. Angka rancangan di sini tidak diambil sebagai hasil literatur. Laporan Tema06, Tema04 dan Tema03 serta adjudikasi koordinator berada pada workers/ dan coordination/handoff.md. Snapshot hash masukan, kurasi kandidat CI, receipt dan pemeriksaan konsistensi tersimpan di evidence/. Bukti penyelesaian adalah bahan proposal, bukan verifikasi ilmiah independen.
'''
(BASE / "proposal.qmd").write_text(proposal, encoding="utf-8")
print("Wrote prospective proposal and evaluation plan; no data collected.")
