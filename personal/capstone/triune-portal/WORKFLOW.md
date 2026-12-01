# Proyek capstone: Triune Intelligence melalui Portal

Workspace proyek baru: personal/capstone/triune-portal/. Proyek sebelumnya tetap berada di personal/capstone/research-workflow/ dan tidak diubah. Semua perintah proyek ini harus menyertakan --workspace agar tidak memakai proyek lama yang menjadi default runner.

## Masukan yang siap ditinjau

- [Perspektif awal](input/perspective.md): pembaca, masalah/peluang, aksi bergabung dalam ekosistem, empat alternatif, alasan preferensi dan ketidakpastian.
- [Tulisan sumber](input/myidea.txt): uraian asli pengguna, ejaan dipertahankan.
- [Template ide](input/perspective-template.md): pola kosong untuk ide lain.
- project.json: identitas dan status proyek.

Klaim “paling optimal” dan “kualitas minimal tercapai” masih hipotesis. PI tetap terlibat pada semua bentuk belajar; pembeda alternatif 3 dan4 perlu ditetapkan secara operasional. Usulan awal pembeda Triune adalah tujuan/verifikasi/penguasaan pribadi eksplisit ditambah pemanfaatan dan kontribusi CI serta dukungan AI. Mutu artefak dan kompetensi mandiri dinilai terpisah. Fase4 kini mengusulkan sampel, durasi, instrumen dan ambang prospektif; belum divalidasi/disetujui atau dilaksanakan. Belum ada hasil manusia.

## Mulai dan periksa

Jalankan dari akar repositori:

```powershell
python scripts/research_workflow.py --workspace personal/capstone/triune-portal status
python scripts/research_workflow.py --workspace personal/capstone/triune-portal prompt --phase 01 --task plan
```

Untuk agentic execution ketika hendak menjalankan satu fase:

```powershell
python scripts/research_workflow.py --workspace personal/capstone/triune-portal run --phase 01
```

Perintah run di atas contoh pemakaian, belum dijalankan. Cara Python:

```python
from scripts.research_workflow import Workflow

workflow = Workflow("personal/capstone/triune-portal")
# Jalankan hanya fase yang dimaksud setelah memeriksa input dan scope:
# result = workflow.run_phase("01", backend="codex")
```

Manual atau prompt menggunakan urutan plan → worker sesuai prompt → integrate, lalu receipt yang benar-benar didukung bukti. Fase 1–3 selesai sebagai artefak pada 1 Desember 2026 (4/4,5/5,4/4 tugas); jawaban/mastery manusia Fase 3 belum dinilai. Fase 4 selesai sebagai proposal prospektif (5/5 tugas setelah pencatatan receipt); Fase 5 kini disiapkan dan diuji dengan fixtures sintetis; pilot manusia belum dijalankan. [Baca proposal](iterations/iteration-001/04-proposal/proposal.html), [rencana evaluasi](iterations/iteration-001/04-proposal/evaluation-plan.json) dan [handoff](iterations/iteration-001/04-proposal/coordination/handoff.md). Akses/izin/staf proyek ini belum dikonfirmasi. Periksa status runner untuk kemajuan terbaru. Batas 3 iterasi merupakan default awal yang dapat ditinjau sebelum eksekusi; bukan desain eksperimen atau janji hasil.

## Struktur dan kelanjutan

Fase 01–03: phases/. Proposal, eksekusi, kinerja dan keputusan: iterations/iteration-001/. Paper serta slide: phases/08-final-paper/ dan09-presentation/. Setiap fase memiliki coordination/, workers/, prompts/, sources/, data/, code/, figures/ dan evidence/. Log eksekusi berada di runs/.

Fase 1–3 telah mempertajam perspektif, menelaah literatur dan menyiapkan fondasi konsep. Fase4 mengusulkan pilot A4 versus B3 (20 peserta), belum dilaksanakan. Berikutnya Fase5 menyiapkan perangkat dan memeriksa kesiapan sebelum lapangan; data sintetis untuk uji perangkat tidak membuktikan manfaat. Bukti proyek sebelumnya tidak dipindahkan sebagai data proyek ini.

[Panduan capstone umum](../panduan-pengerjaan-capstone.html) menjelaskan sembilan fase serta pengumpulan resmi. Bagian snapshot proyek pada panduan itu masih menggambarkan proyek sebelumnya; gunakan status workspace ini untuk proyek Portal. Jangan menganggap ekspor/publikasi atau gate tugas resmi telah selesai karena folder tersedia.

## Checkpoint Fase 5 — 1 Desember 2026

Pengguna mengonfirmasi akses peserta/izin/staf belum tersedia dan meminta persiapan perangkat. [README perangkat](iterations/iteration-001/05-execution/README.md), [laporan](iterations/iteration-001/05-execution/execution-report.html), [readiness](iterations/iteration-001/05-execution/coordination/readiness.json) dan [handoff](iterations/iteration-001/05-execution/coordination/handoff.md) tersedia. Sebanyak29tests software lulus dan pengulangan independen lulus; tidak ada uji hipotesis manusia. Runner mencatat3/4tugas complete, integrasi needs_input untuk pilot penuh. Lanjutkan readiness/review/timing/perangkat nyata sebelum field; jangan memperlakukan synthetic sebagai hasil mahasiswa atau otomatis melompat Fase6.

## Evaluasi awal Fase 6 — 1 Desember 2026

Atas permintaan melanjutkan dengan catatan kekurangan data, [laporan awal Fase6](iterations/iteration-001/06-performance/performance.html), [metrics](iterations/iteration-001/06-performance/metrics.csv), [sembilan kelompok data gaps](iterations/iteration-001/06-performance/data-gaps.csv) dan [handoff](iterations/iteration-001/06-performance/coordination/handoff.md) disiapkan. Bukti software ditelaah terpisah; seluruh outcome/gate manusia belum dapat dinilai. Fase5 penuh tetap needs_input; runner tidak dipintas dan Fase6 tidak ditandai complete. Langkah operasional berikutnya memenuhi readiness05, melaksanakan pilot berizin atau merevisi proposal prospektif sebelum analisis efektivitas. Tidak menjalankan Fase7 pada permintaan ini.

## Rekomendasi Fase 7 — 1 Desember 2026

[Laporan keputusan](iterations/iteration-001/07-decision/decision.html), [decision.json](iterations/iteration-001/07-decision/decision.json) dan [action-plan](iterations/iteration-001/07-decision/action-plan.csv) tersedia. Rekomendasi koordinator investigate, bukan keputusan akhir pemilik proyek atau proceed. next_phase04 berarti review kelayakan/protokol sebelum readiness05, pilot nyata dan pembaruan06; tidak otomatis membuat iterasi baru atau mengubah sampel/ambang. Lima paket tindakan masihpending dan mencakup sembilan kelompok gap. Gate runner tetap terjaga; fase8/9 tidak dibuka sebagai hasil efektif yang telah terbukti.
