"""Summarize existing software evidence; never estimates missing human outcomes."""
import csv,hashlib,json,re
from pathlib import Path

WS=Path('personal/capstone/triune-portal')
BASE=WS/'iterations/iteration-001/06-performance'
P5=WS/'iterations/iteration-001/05-execution'
plan=json.loads((WS/'iterations/iteration-001/04-proposal/evaluation-plan.json').read_text(encoding='utf-8'))
runs=json.loads((P5/'run-records.json').read_text(encoding='utf-8'))
check=json.loads((P5/'evidence/integration-checks.json').read_text(encoding='utf-8'))
log=(P5/'evidence/theme-04/tests.stderr.txt').read_text(encoding='utf-8')
ntests=int(re.search(r'Ran (\d+) tests',log).group(1))
assert ntests==29 and log.rstrip().endswith('OK')
assert len(runs['runs'])==13 and all(x['exit_code']==x['expected_exit_code'] for x in runs['runs'])
rows=[]
def row(metric,value,unit,threshold,status,kind,evidence):
    rows.append(dict(iteration='001',run_id='phase05-evidence-audit',solution='A4',baseline='B3' if kind=='human' else 'software specification',metric=metric,value=value,unit=unit,uncertainty='not_estimable_without_human_data' if kind=='human' else 'deterministic check; not a confidence interval',acceptance_threshold=threshold,meets_threshold='not_assessable' if kind=='human' else 'passed_software_check_only',evidence_path=evidence,data_kind=kind,assessment_status=status))
row('SW-tests',ntests,'distinct test cases','all implemented tests pass','previously_observed','software','../05-execution/evidence/theme-04/tests.stderr.txt')
row('SW-commands',13,'pipeline command records','exit code matches expectation including deliberate refusals','previously_observed','software','../05-execution/run-records.json')
row('SW-preparation-checks',sum(check['checks'].values()),'preparation assertions','all19 true in recorded preparation check','previously_observed','software','../05-execution/evidence/integration-checks.json')
human=[('M1','points on0–12 delayed scale','A4 minus B3; exploratory signal at least+1point, uncertainty/bounds must be considered'),('M2','points on0–16 assisted paper scale','secondary outcome; no noninferiority margin defined'),('M3','process records and time','descriptive uptake/contamination/delivery; no causal mediation claim'),('baseline','points on0–12 scale','descriptive; no validated change-score criterion')]
human += [(x['id'],'fraction/count/time as defined in original plan',x['rule']) for x in plan['acceptance_criteria']]
for key,unit,threshold in human:row(key,'',unit,threshold,'not_collected','human','../05-execution/coordination/readiness.json')
with (BASE/'metrics.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
gaps=[
 ('D01','M1;baseline;S1','actual randomization, baseline and delayed responses with conditions/timestamps and authorized denominators','No local contrast, CI or bounds identifiable','Fulfil readiness then conduct pilot; no imputation from fixtures'),
 ('D02','M2','actual initial/final papers with source/provenance and two ratings','No observed paper quality or tradeoff with learning','Collect permitted work under frozen protocol'),
 ('D03','G1;G2','recruitment dates/counts, allocation counts and valid delayed manifests','Cannot assess recruitment/completion; target20 is not actualN','Recruit only after prerequisites, preserve aggregates only if permitted'),
 ('D04','G3;G4','two independent ratings, adjudication and possible unmasking','Coverage/reliability diagnostics unavailable; draft anchors not validated','Expert review, calibration and independent scoring'),
 ('D05','M3;G5;G6','actual uptake/contamination, burden, delivery durations, offers/contact, deviations and complaints','Process/burden/support comparability unassessed','Record all permitted participants, missing time not pass'),
 ('D06','readiness;resource','participants, permissions/consent, staff/proctor, devices/model, budget/time evidence and retention/deletion dates','Human pilot cannot start; feasibility not demonstrated','Complete readiness register with real evidence; prospective redesign if caps infeasible'),
 ('D07','measurement;CI','expert source/rubric/form review, navigation, leakage, calibration/equating and timing','Validity and field source quality unestablished','Review and freeze new field release; preserve preparation snapshot'),
 ('D08','implementation','real-data intake/validation and prospective decision on optional OLS sensitivity','Synthetic-only pipeline does not implement whole field analysis','Review real-data implementation and optional analysis before outcomes'),
 ('D09','local_need;generalization','local student needs, broader cohorts/tasks and contribution effects','Cannot claim optimality, minimum quality, community improvement or general presentation skill','Separate later local needs inquiry and appropriately scoped studies')]
with (BASE/'data-gaps.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f);w.writerow(['gap_id','affected_metrics','required_data_or_evidence','consequence','next_action','status'])
    w.writerows([list(r)+['not_available'] for r in gaps])
report='''---
title: "Fase 6 Triune Portal — evaluasi awal dan kekurangan data"
subtitle: "Laporan pendahuluan; efektivitas pilot belum dapat dinilai"
date: "2026-12-01"
lang: id
format:
  html:
    toc: true
    embed-resources: true
execute:
  enabled: false
---

## Pertanyaan evaluasi dan status

Apakah penawaran langkah tujuan, penilaian kualitas dan revisi beralasan A4 memberi kemampuan mandiri tertunda yang lebih baik daripada CI+AI biasa B3, dengan beban yang layak? [Proposal dan ambang Fase4](../04-proposal/evaluation-plan.json) tetap prospektif dan tidak diubah.

**Belum ada data peserta untuk menjawabnya.** Pengguna meminta melanjutkan dengan catatan kekurangan data setelah menyatakan akses peserta/izin/staf belum tersedia. Laporan Fase6 awal ini menilai ketersediaan bukti dan hasil perangkat yang sudah tercatat. Tidak melakukan pilot, mengganti data dengan simulasi, atau menyatakan Fase5/6 ilmiah telah selesai.

Runner tetap menahan Fase6 karena Fase5 belum lengkap. Pekerjaan pendahuluan manual ini memenuhi permintaan menyiapkan fase berikutnya; gate, manifest dan receipt fase sebelumnya tidak dipaksa menjadi complete. [Catatan gate](evidence/runner-readiness.json) serta [rencana lingkup](coordination/plan.md) menjelaskan status tersebut.

## Bukti aktual yang tersedia

|Bukti|Hasil yang tercatat|Apa yang dapat disimpulkan|
|---|---|---|
|Unit tests software|29 kasus lulus; pengulangan koordinator juga lulus.|Implementasi lolos kasus uji itu; bukan58 pengujian berbeda, bukan kemampuan mahasiswa.|
|Command pipeline|13 rekaman:5 worker dan8 koordinator; exit code sesuai harapan, termasuk penolakan sengaja.|Alur software/scope guard benar-benar dijalankan; bukan13 eksperimen.|
|Pemeriksaan persiapan|19 assertion tercatat lulus.|Konsistensi berkas/label/hash/tautan saat persiapan; bukan validasi ahli atau kelayakan lapangan.|
|Bahan/instrumen|Empat snapshot CI draft, sumber praktik, dua form fiktif, rubrik dan SOP.|Bahan untuk ditelaah tersedia; bukan materi tersertifikasi atau instrumen tervalidasi.|
|Hasil manusia|Belum dikumpulkan; tidak ada peserta teramati dalam pilot.|Efektivitas, beban, completion dan reliabilitas penilaian manusia belum dapat dinilai.|

Sumber: [run-records](../05-execution/run-records.json), [log tests](../05-execution/evidence/theme-04/tests.stderr.txt), [checks persiapan](../05-execution/evidence/integration-checks.json), [laporan Fase5](../05-execution/execution-report.md). Tidak mererun pengujian kode yang tidak berubah. Audit Fase6 membaca rekaman dan memeriksa keterlacakan, bukan mengklaim eksperimen baru.

## Hasil terhadap baseline dan ambang asli

|Ukuran|Rencana prospektif|Penilaian sekarang|
|---|---|---|
|M1 utama|Kasus mandiri D7±1,0–12; selisih rerata A4−B3.|Belum ada respons manusia; selisih, bootstrapCI dan bounds tidak dihitung.|
|M2 sekunder|Paper terbantu0–16, terpisah dari M1.|Belum ada paper/rating; tidak dapat menilai peningkatan/penurunan mutu.|
|M3 proses|Uptake scaffold, kontaminasi, delivery dan beban; deskriptif.|Belum ada log manusia; kelengkapan formulir tidak membuktikan proses terjadi.|
|Baseline|Kasus mandiri0–12 sebelum alokasi.|Belum ada skor atau urutan form aktual.|
|G1 rekrutmen|20sukarelawan dalam14hari.|Belum ada rekrutmen; bukan kegagalan target setelah periode rekrutmen.|
|G2 completion|≥80%Nacak tiap lengan;8/10 jika target tercapai.|Nacak aktual belum ada; tidak memakai10 sebagai denominator.|
|G3/G4 penilaian|Dua rating seluruh eligible; agreement≥80% per lengan/jenis.|Tidak ada rating; tidak menghitung agreement atau menganggap0%.|
|G5 burden|≥80% pooled permitted memenuhi≤150menit; missingtime tidak pass.|Belum ada laporan waktu peserta.|
|G6 delivery|Beda absolut median praktik≤10menit dan tawaran dukungan sama.|Belum ada sesi atau catatan dukungan aktual.|
|S1 sinyal eksploratori|≥+1poin pada skala0–12; interval/bounds nol/kerugian memicu investigasi.|Belum dapat dinilai; bukan null, ekuivalen, superior atau gagal.|

[metrics.csv](metrics.csv) membedakan data_kind software/human, unit, threshold dan status. Nilai manusia kosong dengan meets_threshold=not_assessable; angka kosong tidak dikonversi menjadi0. Baris software bukan agregat hasil belajar atau pengganti gate manusia.

## Kekurangan data dan akibatnya

[data-gaps.csv](data-gaps.csv) merinci sembilan kelompok kekurangan: respons/denominator aktual, paper, rekrutmen/completion, rating, waktu/dukungan, prasyarat/sumber daya, validitas materi/instrumen, implementasi data nyata/OLS opsional, serta kebutuhan lokal dan generalisasi. Setiap baris menyertakan konsekuensi dan pekerjaan berikutnya.

Ini **data yang belum dikumpulkan**, bukan attrition100% atau missing outcome dari20peserta yang telah diacak. Karena belum ada kohort acak, bounds0–12 pun tidak dihitung. Target20 adalah rancangan, bukan fakta. Kelak bila sudah ada pilot, bedakan Nacak yang boleh disimpan, Npermitted dan Nscored; pertahankan missing, withdrawal dan tes aided/out-of-window sesuai kontrak, tanpa menghapus skor rendah atau memperkecil denominator agar lolos.

Perangkat persiapan sengaja synthetic-only, belum menyediakan intake lapangan atau OLS sensitivity opsional. Status received/consent/offerID pada manifest kelak memerlukan bukti operasional manusia. Dua form menyediakan definisi dan sangat sejajar, baseline15 versus delayed25menit belum equated; semua itu membatasi interpretasi perubahan. Tidak ada ahli, timing, reliabilitas atau kualitas CI yang dinyatakan selesai hanya karena berkasnya tersedia.

## Ketidakpastian dan perbandingan literatur

Review Fase2 dan fondasi Fase3 memberi alasan memisahkan produk terbantu, transfer mandiri dan rasa paham. A01 membahas matematika sekolah; A04 menulis/revisi laboratorium; R01 paket feedback universitas dengan perbedaan beban/waktu. Temuan tersebut tidak menjadi skor lokal STI atau efek Portal. Tidak menghitung pooled estimate atau memakai besar efek penelitian lain untuk mengisi M1/M2 yang kosong. [Catatan Tema02](workers/theme-02.md) mempertahankan konteks dan batasnya; [review](../../../phases/02-systematic-review/review.qmd) serta [fondasi](../../../phases/03-fundamental-study/foundation-study.md) menyediakan jejak sumber.

Angka positif atau interval dari fixture Fase5 adalah oracle pengujian aritmetika yang dipilih pengembang. Angka itu tidak ditampilkan sebagai estimasi manfaat, disandingkan dengan efek studi nyata, atau dipakai untuk meluluskan S1. Tidak ada confidence interval manusia, inferensi ekuivalensi atau bukti penguasaan permanen yang dapat dilaporkan saat ini.

## Diagnosis dan implikasi untuk keputusan berikutnya

Kesimpulan yang didukung: perangkat telah ditulis dan lolos pengujian yang dicatat; evaluasi manusia belum dapat dilakukan. Tidak ada bukti bahwa ide berhasil atau gagal. Kode yang lolos tes tidak membuktikan validitas instrumen, fidelity aktual, kecukupan30jam staf/Rp400.000 atau mutu belajar. Ketidaksediaan lapangan adalah hambatan operasional, bukan pengujian hipotesis negatif.

Langkah yang disarankan adalah memenuhi readiness Fase5, menelaah instrumen/sumber, menguji kapasitas waktu dan menetapkan tata kelola data, lalu melaksanakan pilot atau merevisi proposal prospektif bila tidak layak. [Handoff](coordination/handoff.md) menyimpan urutannya. Jika Fase7 kelak diminta dengan bukti yang sama, dasar pertimbangannya adalah investigasi/kesiapan lebih lanjut; laporan ini tidak merekam keputusan formal proceed, mengarang hasil, atau otomatis membuka paper/slide final.
'''
(BASE/'performance.qmd').write_text(report,encoding='utf-8')
(BASE/'evidence/metric-audit.json').write_text(json.dumps({'software_tests':ntests,'pipeline_command_records':len(runs['runs']),'all_expected_exits_match':True,'preparation_assertions':sum(check['checks'].values()),'human_metric_rows':sum(x['data_kind']=='human' for x in rows),'human_numeric_values_inserted':False,'research_hypothesis_tested':False,'source_hashes':{str(p.relative_to(WS)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [P5/'run-records.json',P5/'evidence/integration-checks.json',P5/'evidence/theme-04/tests.stderr.txt']}},indent=2),encoding='utf-8')
print('Wrote preliminary report, metric inventory and nine data-gap entries; no human estimates.')
