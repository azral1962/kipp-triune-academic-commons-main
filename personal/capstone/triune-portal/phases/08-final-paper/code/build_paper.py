"""Build an evidence-bounded draft; no human outcome data are generated."""
import csv,json,shutil,re
from pathlib import Path

WS=Path('personal/capstone/triune-portal')
B=WS/'phases/08-final-paper'
registry=json.loads((WS/'phases/02-systematic-review/evidence/coordinator/registry.json').read_text(encoding='utf-8'))
foundations=json.loads((WS/'phases/03-fundamental-study/evidence/theme-02/foundations.json').read_text(encoding='utf-8'))
byid={s['id']:s for s in registry['studies']+foundations['sources']}
ids=['A01','A04','R01','C01','C02','C06','F01','F02','F03','F04','F05']
refs=[]
for key in ids:
 s=byid[key];author=s['authors'][0]+(' dkk.' if len(s['authors'])>1 else '')
 url=('https://doi.org/'+s['doi']) if str(s.get('doi','')).startswith('10.') else s['url']
 refs.append(f"- **{key} — {author} ({s['year']}).** [{s['title']}]({url}).")
(B/'sources/selected-references.json').write_text(json.dumps({'metadata_origin':'previously verified source registries, not new primary verification in Phase08','sources':[byid[k] for k in ids]},ensure_ascii=False,indent=2),encoding='utf-8')
p=B/'paper.qmd';backup=B/'evidence/original-paper-template.qmd'
if not backup.exists():shutil.copyfile(p,backup)
paper='''---
title: "Triune Portal untuk Pembelajaran Akademik Mahasiswa STI"
subtitle: "Kajian literatur, rancangan pilot dan pengujian perangkat — draf tanpa hasil peserta"
version: "v0.1-synthesis-draft"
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

## Abstrak

Triune Academic Commons menawarkan pemanfaatan Personal Intelligence (PI), Collective Intelligence (CI) dan Artificial Intelligence (AI) melalui Portal bagi mahasiswa tingkat dua Prodi STI. Tulisan ini menyintesis kajian literatur terstruktur terbatas, fondasi konsep, rancangan evaluasi dan bukti persiapan perangkat; **bukan laporan uji efektivitas pada mahasiswa**. Kajian mencatat27kandidat,26laporan unik,9core terbit dan7core preprint yang dipisahkan, dengan33baris outcome. Sintesis menekankan perbedaan mutu produk terbantu dan kemampuan mandiri. Pilot yang diusulkan membandingkan penawaran prosedur tujuan, penilaian kualitas dan revisi beralasan dengan penggunaan CI+AI biasa pada akses yang sama. Sampel20peserta dan ambang evaluasi merupakan pilihan prospektif yang belum divalidasi. Perangkat melewati29kasus uji software dan pengulangan independen suite yang sama;13command pipeline memiliki exit code sesuai ekspektasi. Data manusia belum dikumpulkan karena akses, izin dan staf belum tersedia. Efek belajar, beban, reliabilitas penilaian dan optimalitas tidak dapat disimpulkan. Kontribusi saat ini adalah operasionalisasi yang dapat ditelusuri, perangkat draf, dan agenda pengumpulan bukti; rekomendasi pendahuluan adalah menyelidiki kesiapan serta kelayakan sebelum pilot.

**Kata kunci:** Triune Intelligence; sumber kolektif; regulasi belajar; evaluative judgement; protokol pilot; pengujian perangkat.

## 1. Pendahuluan

Mahasiswa perlu menghasilkan paper dan presentasi sebagai artefak akademik sekaligus menunjukkan kompetensi. Penulis mengusulkan penggunaan Portal agar mahasiswa dapat mengakses pengetahuan bersama dan memanfaatkan AI untuk mengorganisasi serta menerapkannya. Dugaan masalahnya adalah usaha individual belum selalu cukup untuk menemukan dan menggunakan dukungan yang relevan. Besar masalah, kebutuhan spesifik serta preferensi mahasiswa STI belum diperiksa secara lokal; kebutuhan tersebut tidak boleh disimpulkan hanya dari belum digunakannya Portal.

Empat alternatif awal ialah belajar individual dengan PI/sumber biasa, belajar individual bersama AI, CI bersama AI, dan PI+CI+AI yang diintegrasikan secara eksplisit. PI tetap hadir pada semuanya. Alternatif ketiga dan keempat menjadi berbeda secara operasional hanya jika praktik tambahan, akses dan hasilnya didefinisikan. Memiliki lebih banyak komponen tidak dengan sendirinya membuktikan alternatif paling optimal.

Tulisan ini menjawab dua pertanyaan: bagaimana kajian dan fondasi mengubah gagasan awal menjadi paket yang dapat diperiksa; dan bukti implementasi serta kekurangan data apa yang tersedia saat ini? Pertanyaan kausal tentang manfaat A4 dibanding B3 ditetapkan untuk pilot mendatang, bukan dijawab dengan pengujian software. Sasaran pembaca utama tetap mahasiswa tingkat dua STI; fasilitator dan pengelola Commons menjadi pembaca pendukung untuk menilai kelayakan rancangan.

Portal diposisikan sebagai pintu akses, repositori sebagai tempat bahan CI dan AI sebagai alat eksternal. Integrasi LLM tertanam di Portal belum diverifikasi. Akses sumber bersama juga berbeda dari interaksi peer atau pengaturan tujuan kelompok. Klaim kualitas minimum, efektivitas dan kebaruan global masih terbuka.

## 2. Kajian Literatur dan Fondasi Konsep

### 2.1. Korpus dan batas kajian

Kajian Fase2 memakai pencarian web berbatas pada1Desember2026, dengan20query aktual dalam strand AI/belajar, CI/peer/OER dan penajaman koordinator. Tercatat27rekaman kandidat,26laporan unik setelah deduplikasi:9core terbit,7core preprint,2konteks,7menunggu akses teks memadai dan1dikeluarkan; satu rekaman duplikat dipertahankan sebagai jejak. Sebanyak33baris adalah outcome, bukan33studi. Tidak ada penjumlahan peserta atau pooled effect.

Korpus merupakan kandidat yang dinilai, bukan seluruh hit atau sensus literatur. Sebagian output pencarian terpotong; tidak mengklaim ekspor Scopus/WoS, saturation, preregistrasi eksternal atau screening dua manusia. Klarifikasi pascapencarian memasukkan bukti proses kualitatif/kalibrasi; protokol awal dipertahankan dan perluasan dilaporkan. Appraisal deskriptif tidak setara RoB2/GRADE formal. Audit silang agen tidak menjadi verifikasi primer pribadi mahasiswa. [Review lengkap](../02-systematic-review/review.qmd), [log pencarian](../02-systematic-review/search-log.csv) dan [matriks bukti](../02-systematic-review/evidence-matrix.csv) menyimpan metode, versi dan batas akses.

### 2.2. Temuan yang mengubah rancangan

|Tema|Bukti yang dipertahankan|Implikasi dan batas|
|---|---|---|
|Produk versus kemampuan mandiri|A01 Bastani dkk. membedakan latihan terbantu dan ujian tanpa bantuan; A04 Fan dkk. membedakan revisi esai dan tes pengetahuan/transfer.|Nilai produk tidak cukup sebagai bukti kompetensi mandiri; konteks/aturan bantuan berbeda.|
|Tambahan prosedur reflektif|R01 Ates melaporkan manfaat reflective/hybrid dibanding directAI pada transfer tertunda, tetapi hybrid–reflective tidak signifikan dan dosis berbeda.|Pembanding ringan tetap sah; paket lebih lengkap belum intrinsik lebih baik.|
|Akses dan proses kolektif|C01 PeerWise memberi bukti proses kualitatif; C02 OER memakai perbandingan historis; C06 feedback multi-sumber memakai satu kelompok revisi.|Tidak mengisolasi efek CI/kontribusi atau membuktikan Portal. Integrasi multi-sumber sudah memiliki preseden.|

A01 berasal dari matematika sekolah menengah Turki. Koefisien ujian tanpa bantuan GPT dasar−0,054 dan tutor−0,004 memakai skor ternormalisasi0–1; angka kedua tidak signifikan. Sebanyak2.848 adalah observasi siswa-sesi, bukan jumlah orang. Hasil segera itu tidak membuktikan retensi atau efek pada paper mahasiswa (A01).

A04 melibatkan117mahasiswa; keuntungan revisi esai AI dibanding tanpa dukungan berbeda1,970poin rubrik (p terkoreksi0,037), sementara perbandingan pengetahuan/transfer tidak signifikan. Jumlah CN/CL berbeda antara Methods dan Appendix, dan larangan alat pada post-test belum diverifikasi eksplisit. Karena itu hasilnya tidak diberi label tes mandiri pasti atau kesetaraan (A04). R01 mempertahankan confounding waktu/pelatihan/beban; tidak dipakai sebagai estimasi efek lokal A4. C02 mempunyai risiko confounding historis, dan C06 tidak memiliki pembanding untuk efek terisolasi. Label versi/preprint seluruh korpus tetap terpisah meskipun sumber contoh pada tabel adalah laporan terbit.

### 2.3. Fondasi dan mekanisme hipotetis

Zimmerman membahas siklus persiapan, pelaksanaan dan refleksi (F01). Nicol–Macfarlane-Dick menekankan peran aktif mahasiswa dalam menghasilkan/menggunakan feedback serta kesempatan bertindak (F02). Tai dkk. membahas evaluative judgement sebagai pemahaman kualitas yang diterapkan saat menilai karya sendiri/orang lain (F03). Kerangka ini membantu mendefinisikan tindakan, tetapi tidak memvalidasi checklist atau rubrik lokal.

Soderstrom–Bjork membedakan performa selama latihan dari pembelajaran yang ditunjukkan pada retensi/transfer; kesulitan juga tidak otomatis bermanfaat (F04). Järvelä–Hadwin membedakan regulasi individual, dukungan regulasi melalui interaksi dan regulasi bersama kelompok (F05). Folder atau komentar AI tidak otomatis menunjukkan shared regulation, dan konsep interaksi manusia tidak membuktikan AI sebagai regulator setara.

Sintesis proyek adalah tujuan/kriteria→pilihan sumber/bantuan→upaya/monitoring→penilaian feedback→revisi, disertai demonstrasi mandiri dan kontribusi yang ditinjau bila relevan. Ini hipotesis desain koordinator, bukan model utuh seorang penulis atau mekanisme kausal yang telah diuji. [Studi fondasi](../03-fundamental-study/foundation-study.md) mencatat versi dan bagian asli yang dibaca; tidak setiap paragraf atau rujukan sumber diperiksa ulang pada penulisan paper ini.

## 3. Metode

### 3.1. Jenis penelitian dan keterlacakan

Pekerjaan yang terlaksana adalah sintesis bukti serta pengembangan/pengujian artefak perangkat. Pilot manusia masih protokol prospektif. Tahapan01–07 menghasilkan perspektif, review, fondasi, proposal, perangkat persiapan, evaluasi awal dan rekomendasi investigate; hanya satu iterasi proposal001 tersedia. Tidak menciptakan iterasi eksperimen atau riwayat manuskrip final yang tidak terjadi.

Setiap klaim pada [claim-evidence.csv](claim-evidence.csv) ditautkan ke masukan penulis, registry sumber, rancangan atau log aktual. Angka pustaka, parameter prospektif dan output software dibedakan. Tidak mengumpulkan data baru, menelusuri ulang seluruh literatur, atau mererun suite software yang tidak berubah ketika menyusun sintesis ini.

### 3.2. Protokol pilot yang diusulkan

Kontras utama adalah penawaran A4—tujuan, penilaian kualitas sendiri sebelum ronde feedback dan keputusan revisi berbukti—dibanding B3 penggunaan CI+AI biasa. Keduanya mendapat materi, rubrik, contoh, aturan/model/prompt/prosedur AI, waktu dan tawaran dukungan yang sama. B3 boleh meregulasi diri; tidak menghilangkan PI. Empat CI kandidat K-W01,S-W02,P-R01,K-L02 sendiri sudah mengandung scaffold, sehingga kontras hanya tambahan instruksi eksplisit.

Usulan20sukarelawan,10/lengan, direkrut dalam14hari adalah batas sumber daya, bukan sampel teramati atau power konfirmatori. Dua urutan formA→B/B→A masing-masing10ditetapkan sebelum baseline, kemudian randomisasi5A4/5B3 perurutan sesudah baseline. Seed alokasi privat belum dibuat; seed analisis4101 berbeda fungsinya.

Baseline D0 tanpaCI/AI15menit, praktik90menit dan kasus baru mandiri25menit padaD7±1 menghasilkan130menit terjadwal. Praktik memakai mini-paper600–800kata; presentasi bukan outcome pilot. Slot90menit ialah orientasi10,sumber10,draf25,feedback15,revisi20,check10. Sebelum ronde feedback AI dibatasi konsep/navigasi/outline; bukan kritik kualitas draf atau penulisan ulang penuh. Kesetaraan feedback berarti prosedur/kesempatan, bukan teks respons identik. Kontribusi CI opsional setelah delayedmeasure, sehingga manfaat feedback loop koleksi tidak diuji.

### 3.3. Ukuran, analisis dan kesiapan

M1 utama adalah kasus mandiri0–12: konsep, alasan bukti, penerapan dan diagnosis/revisi, masing-masing0–3. M2 paper terbantu0–16 mencakup klaim/keterlacakan, argumen, organisasi dan ketepatan penggunaan bukti, masing-masing0–4. M3 mencatat proses/beban, tanpa klaim mediation. Rubrik lokal belum tervalidasi; dua penilai independen sebelum adjudikasi diperlukan. Form menyediakan definisi dan sangat sejajar; mengukur penerapan pada stimulus, bukan recall spontan. Baseline15versus delayed25menit belum equated.

Rencana membedakan target semua peserta acak dari kontras rerata respons teramati/permitted menurut alokasi. Missing bukan0; jawaban teramati blank dapat0 sesuai rubrik. Bootstrap peserta dalam lengan10.000replikasi,seed4101,percentile95% hanya jika minimal dua skor per lengan. Bounds0–12 memerlukan Nacak agregat berizin. Tanpa kohort nyata, keduanya tidak dihitung untuk manusia. OLS sensitivity opsional belum diimplementasikan; tidak diam-diam diganti estimator lain.

Gate usulan mencakup rekrutmen20/14hari,delayedeligible≥80%Nacak per lengan,dua rating semuaeligible,exactagreement≥80% per lengan/jenis,poolburden≥80%permitted≤150menit,dan beda absolut median praktik≤10menit dengan tawaran dukungan sama. Sinyal≥+1poin M1 bukan MCID tervalidasi. Interval/bounds nol atau kerugian mengarahkan investigasi. Cap30jam staf danRp400.000 belum biaya/kapasitas tersedia. [Rencana evaluasi](../../iterations/iteration-001/04-proposal/evaluation-plan.json) menjadi sumber lengkap, bukan hasil yang telah dicapai.

## 4. Hasil dan Diskusi

### 4.1. Hasil artefak dan pengujian aktual

Perangkat mencakup SOP,lembarA4/B3,aturan AI,rubrik peserta,formA/Bfiktif,kunci administrator,log minimal,template kosong,empat snapshot CI draft,kartu praktik berbasis sumber nyata,serta validator/analisis stdlib. Kunci/form tes dipisahkan dari paket praktik; nama file privat belum menjadi kontrol akses teknis. Persetujuan, review ahli, pengujian manusia dan release lapangan belum tersedia.

|Bukti software yang tercatat|Hasil|Batas|
|---|---|---|
|Suite unit tests|29kasus lulus; pengulangan independen lulus.|Suite sama, bukan58kasus berbeda atau58peserta.|
|Command pipeline|13rekaman:8exit0 dan5expectedexit2.|Penolakan input/mode sengaja merupakan pemeriksaan negatif, bukan eksperimen manusia gagal.|
|Check persiapan|19assertion lulus.|Konsistensi berkas/provenance, bukan validitas instrumen atau feasibility manusia.|

Log,hash,command,environment dan label data tersimpan pada [run-records](../../iterations/iteration-001/05-execution/run-records.json) dan [laporan05](../../iterations/iteration-001/05-execution/execution-report.md). Fixture empat ID SYN- dengan12baris manifest mempunyai skor/waktu rekaan untuk oracle perhitungan. Dossier kasus fiktif berbeda lagi dari sumber empiris praktik. Tidak satu pun dipakai sebagai outcome mahasiswa. Tiga CSV intake tetap header-only; adapterCSV dan real-data runner belum tersedia. Mode real ditolak pada versi persiapan.

Validator memeriksa label/domain/duplikat,eligibility waktu/bantuan,perizinan denominator,missing/blank,ratingcoverage dan adjudikasi. Ia tidak mengautentikasi consent,isi jawaban atau proktor. OfferID sama tidak membuktikan dukungan aktual setara. Lolos tes menunjukkan perilaku pada kasus uji yang didokumentasikan, bukan seluruh keadaan penggunaan.

### 4.2. Hasil manusia yang belum tersedia

M1/M2/M3,baseline,G1–G6 danS1 berstatus belum dikumpulkan/belum dapat dinilai. Tidak ada kohort acak; target20bukan denominator aktual dan tidak ada attrition100%. Belum ada efek lokal,confidence interval,reliabilitas rating,burden atau biaya aktual untuk dibandingkan dengan threshold. Nilai kosong tidak diisi0 atau diambil dari literatur. [Evaluasi awal06](../../iterations/iteration-001/06-performance/performance.qmd) dan [sembilan kelompok gap](../../iterations/iteration-001/06-performance/data-gaps.csv) mempertahankan batas itu.

Keputusan pendahuluan koordinator adalah [investigate](../../iterations/iteration-001/07-decision/decision.json): tinjau kelayakan proposal dan kesiapan sebelum pilot. Ini bukan keputusan akhir pemilik proyek atau penerapan runner. Gate05–07 belumcomplete dan keputusan tidak diubah menjadi proceed untuk menulis draf ini. Manuskrip adalah sintesis desain/perangkat, belum final penelitian efektivitas.

### 4.3. Makna kontribusi, kegagalan yang mungkin dan batas

Kontribusi yang tersedia ialah mengubah ajakan umum menjadi kontras yang lebih jelas, memisahkan produk dari kemampuan mandiri,menyediakan perangkat/provenance dan menyatakan data yang diperlukan. Preseden multi-sumber padaC06membatasi novelty global; perbedaan konteks serta rancanganA01/A04/R01membatasi inferensi langsung keSTI. Tidak ada dasar menyatakan alternatif4optimal atau jaminan mutu minimum terpenuhi.

Kebutuhan lokal belum dibuktikan, korpus terbatas dan appraisal tidak formal. Instrumen draf belum diuji/di-equate; tugas self-contained dan satu tes tertunda tidak menunjukkan kompetensi permanen atau presentasi. PaketA4dapat sekadar menambah dokumentasi, B3dapat menerapkan praktik spontan,dan beban dukungan/waktu dapat berbeda. KurasiCI,model/akun,tata kelola serta distribusi kunci memerlukan bukti nyata.

Kapasitas juga belum established:60respons perpenilai×4dimensi berarti240ratingdimensi;7jam hanya rata-rata7menit/respons bahkan sebelum kalibrasi/admin. Perlu timing sebelum field, bukan menganggap cap cukup. Kekurangan bukti adalah hambatan operasional/epistemik, bukan kegagalan hipotesis. Sebaliknya,softwarepassbukan bukti hipotesis benar. Desain harus dapat direvisi prospektif jika tidak layak tanpa memilih ambang berdasarkan hasil.

## 5. Kesimpulan dan Rekomendasi

Kajian dan fondasi mendukung pemisahan antara mutu pekerjaan terbantu,proses dan kemampuan mandiri,serta perlunya pembanding yang layak. Dalam proyek ini hal tersebut menghasilkan protokolA4versusB3dan perangkat persiapan yang lolos pengujian terdokumentasi. Data yang tersedia belum menjawab apakah paket memperbaiki belajar atau layak diterapkan pada mahasiswa STI.

Prioritas selanjutnya ialah melengkapi readiness/izin/staf,menelaah sumber dan instrumen,memeriksa kapasitas/timing,menetapkan akses/retensi/penghapusan data serta implementasi intake nyata. Setelah itu lakukan pilot dan perbarui evaluasi,atau revisi proposal sebelum data jika sumber daya tidak memadai. Tidak perlu mengulang pencarian umum sebagai pengganti bukti lokal; pencarian terarah baru dilakukan bila muncul pertanyaan konsep/metode yang spesifik.

Ajakan menggunakan Commons denganPI,CI danAI tetap hipotesis yang masuk akal untuk diteliti, bukan rekomendasi superioritas universal. Draf ini dapat ditinjau sebagai laporan kajian/protokol/perangkat; penyelesaian paper efektivitas dan UAS pribadi masih memerlukan bukti serta verifikasi autentik yang relevan.

## Referensi dan Pernyataan Penggunaan AI

Referensi pilihan berikut menggunakan metadata registry yang telah diperiksa pada fase terdahulu, bukan klaim verifikasi primer baru oleh penulis manusia padaFase8. Sumber korpus lain/versi preprint ada dalam review02. Nomor/lokasi klaim,akses dan keterbatasan dicatat di [selected-references.json](sources/selected-references.json) serta claim-evidence.csv.

'''
# Readable spacing in narrative only; leave DOI/URL and metadata untouched.
front,body=paper.split('## Abstrak',1)
body=re.sub(r'(?<=[a-z])(?=\d)', ' ', body)
body=re.sub(r'(?<=\d)(?=[A-Za-z])', ' ', body)
for old,new in {'A4 B3':'A4/B3','versusB3':'versus B3','poolburden':'pooled burden','agarproceed':'agar proceed','×4dimensi':'×4 dimensi','sebesar30':'sebesar 30','Lolos tes':'Lolos tes','fase terdahulu':'fase terdahulu','softwarepassbukan':'software pass bukan'}.items():body=body.replace(old,new)
paper=front+'## Abstrak'+body
paper+='\n\n'.join(refs)
paper+='''

Versi sumber penting: F02 memakai tahunissue2006 meskipun metadata daring2007; F03volume2018 dengan daring2017; F05lokasi konsep mengikuti manuskrip penulis, bukan paginasi jurnal. C02 tidak diberi DOI baru. A04memakaiissue2025/daring2024. Ketiadaan rincian bibliografi pada registry tidak diisi dengan tebakan.

AI membantu pencarian/ekstraksi dan audit fase terdahulu, sintesis rancangan, kode/tests, penulisan serta pemeriksaan dokumen. Sourcechecks adalah audit agen dengan cakupan terlapor, bukan verifikasi pribadi mahasiswa. Belum ada respons latihan,confidence,refleksi,koreksi pribadi atau mastery manusia yang dinyatakan. Identitas penulis,afiliasi dan persetujuan publikasi belum ditambahkan karena belum diberikan. Tidak ada pengumpulan data peserta,publikasi atau ekspor dari penyusunan draf ini.
'''
p.write_text(paper,encoding='utf-8')
claims=[
 ('C01','1','Target STI dan dugaan kebutuhan berasal dari penulis, belum bukti lokal','author_hypothesis','input/perspective.md','target/problem','Local needs unverified','attributed_unverified_local'),
 ('C02','2.1','27candidates26unique9core7preprints33outcomes20queries','review_records','phases/02-systematic-review/evidence/coordinator/selection-summary.json','counts','Bounded candidates not full search universe','checked_prior_registry'),
 ('C03','2.2','Aided performance not equivalent to unaided learning','empirical_literature','phases/02-systematic-review/evidence/coordinator/registry.json','A01,A04','Context and test assistance differ','checked_prior_registry'),
 ('C04','2.2','A01 coefficients -.054/-.004 on0-1 and2848student-sessions','empirical_literature','phases/02-systematic-review/evidence-matrix.csv','A01 Table1 col2','Immediate schoolmath;null not equivalence','checked_prior_extraction'),
 ('C05','2.2','A04N117essaygain1.970p.037 and group-count/tool uncertainty','empirical_literature','phases/02-systematic-review/evidence/coordinator/registry.json','A04','Conflicting group counts and no-tool not verified','checked_prior_registry'),
 ('C06','2.2','Reflective/hybrid results do not prove intrinsic hybrid superiority','empirical_literature','phases/02-systematic-review/evidence/coordinator/registry.json','R01','Unequal time/training/workload','checked_prior_registry'),
 ('C07','2.2','CI access/process and multisource precedents not isolated Portal effects','empirical_literature','phases/02-systematic-review/evidence/coordinator/registry.json','C01,C02,C06','Qualitative/historical/single-group designs','checked_prior_registry'),
 ('C08','2.3','SRL feedback evaluativejudgement learning/performance and regulation levels','conceptual_foundation','phases/03-fundamental-study/evidence/theme-02/foundations.json','F01-F05','Conceptual/overview/review not trial Portal','checked_prior_sources'),
 ('C09','3.2','A4B3pilot20/10 and15+90+25=130','prospective_design','iterations/iteration-001/04-proposal/evaluation-plan.json','sample/allocation/procedure/resource_limit','Coordinator proposal not approved sample or field outcome','prospective_unvalidated'),
 ('C10','3.3','Primary0-12secondary0-16gatesbootstrap10000seed4101','prospective_design','iterations/iteration-001/04-proposal/evaluation-plan.json','metrics/analysis/acceptance_criteria','Unvalidated rubric and exploratory thresholds','prospective_unvalidated'),
 ('C11','4.1','29tests suite passed, not58distinct','observed_software','iterations/iteration-001/05-execution/evidence/theme-04/tests.stderr.txt','Ran29tests OK; independent rerun logged05','Synthetic values not learning evidence','actual_logged_software'),
 ('C12','4.1','13 pipeline commands:8 exit0 and5 expected exit2','observed_software','iterations/iteration-001/05-execution/run-records.json','runs array','Expected refusals not failed experiments','actual_logged_software'),
 ('C13','4.1','19preparationassertions passed','observed_artifact_check','iterations/iteration-001/05-execution/evidence/integration-checks.json','checks','Not expert validity or human feasibility','actual_recorded_checks'),
 ('C14','4.2','Human outcomes/gates not collected or assessed','data_gap','iterations/iteration-001/06-performance/metrics.csv','human rows','No zero effects or sample denominators inferred','explicitly_unassessed'),
 ('C15','4.2','Investigate recommendation nothumanapproval or runnerproceed','coordinator_recommendation','iterations/iteration-001/07-decision/decision.json','decision/status/applied_to_runner','Preliminary not automatically applied','recommendation_only'),
 ('C16','4.3','60 responses,240 dimension ratings;7 minutes/response before preparation','design_arithmetic','iterations/iteration-001/04-proposal/evaluation-plan.json','20participants3responses4dimensions7h/rater','Not measured time or confirmed capacity','prospective_arithmetic'),
 ('C17','5','Feasibility and effect remain untested; readiness thenpilot required','bounded_synthesis','iterations/iteration-001/06-performance/data-gaps.csv','D01-D09','No global optimum or minimum quality established','explicit_uncertainty'),
 ('C18','disclosure','Human learning/mastery unassessed','human_status','phases/03-fundamental-study/evidence/human-learning-status.json','not_started responses empty assessedfalse','No personal verification manufactured','status_preserved')]
with (B/'claim-evidence.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f);w.writerow(['claim_id','paper_section','claim','evidence_type','source_or_run','source_location','limitations','verification_status']);w.writerows(claims)
print('Draft paper,11selected references and18claim records written. No human outcomes generated.')
