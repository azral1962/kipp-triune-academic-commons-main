# Proyek capstone: Triune Intelligence melalui Portal

Workspace proyek baru: personal/capstone/triune-portal/. Proyek sebelumnya tetap berada di personal/capstone/research-workflow/ dan tidak diubah. Semua perintah proyek ini harus menyertakan --workspace agar tidak memakai proyek lama yang menjadi default runner.

## Masukan yang siap ditinjau

- [Perspektif awal](input/perspective.md): pembaca, masalah/peluang, aksi bergabung dalam ekosistem, empat alternatif, alasan preferensi dan ketidakpastian.
- [Tulisan sumber](input/myidea.txt): uraian asli pengguna, ejaan dipertahankan.
- [Template ide](input/perspective-template.md): pola kosong untuk ide lain.
- project.json: identitas dan status proyek.

Klaim “paling optimal” dan “kualitas minimal tercapai” masih hipotesis. PI tetap terlibat pada semua bentuk belajar; pembeda alternatif 3 dan4 perlu ditetapkan secara operasional. Usulan awal pembeda Triune adalah tujuan/verifikasi/penguasaan pribadi eksplisit ditambah pemanfaatan dan kontribusi CI serta dukungan AI. Mutu artefak dan kompetensi mandiri dinilai terpisah. Belum ada sampel, durasi, instrumen, ambang, atau hasil yang ditetapkan.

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

Manual atau prompt menggunakan urutan plan → worker sesuai prompt → integrate, lalu receipt yang benar-benar didukung bukti. Fase 1 selesai (4/4 tugas) pada 1 Desember 2026; Fase 2 belum dijalankan. Periksa status runner untuk kemajuan terbaru. Batas 3 iterasi merupakan default awal yang dapat ditinjau sebelum eksekusi; bukan desain eksperimen atau janji hasil.

## Struktur dan kelanjutan

Fase 01–03: phases/. Proposal, eksekusi, kinerja dan keputusan: iterations/iteration-001/. Paper serta slide: phases/08-final-paper/ dan09-presentation/. Setiap fase memiliki coordination/, workers/, prompts/, sources/, data/, code/, figures/ dan evidence/. Log eksekusi berada di runs/.

Fase 1 berikutnya mempertajam masalah, klaim fitur/manfaat Portal, empat alternatif dan definisi hasil. Fase 2 kelak memeriksa literatur. Setup ini belum memulai kajian atau eksperimen, dan tidak memindahkan bukti dari proyek sebelumnya.

[Panduan capstone umum](../panduan-pengerjaan-capstone.html) menjelaskan sembilan fase serta pengumpulan resmi. Bagian snapshot proyek pada panduan itu masih menggambarkan proyek sebelumnya; gunakan status workspace ini untuk proyek Portal. Jangan menganggap ekspor/publikasi atau gate tugas resmi telah selesai karena folder tersedia.
