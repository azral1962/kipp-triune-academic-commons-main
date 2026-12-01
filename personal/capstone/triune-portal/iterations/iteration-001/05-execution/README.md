# Fase 5 — perangkat pilot Triune Portal

**Mode saat ini: persiapan saja.** Pada1Desember2026 pengguna mengonfirmasi peserta/izin/fasilitator/penilai belum tersedia dan meminta persiapan perangkat. Tidak ada pengumpulan data manusia atau panggilan layanan AI eksternal. Folder sintetis untuk pengujian perangkat, bukan bukti efek belajar.

## Membuka dan mengerjakan secara manual

1. Baca [laporan pelaksanaan perangkat](execution-report.md), [rencana asli](../04-proposal/evaluation-plan.json) dan [handoff](coordination/handoff.md).
2. Gunakan [panduan CI bersama](sources/shared/ci-guide.md) dan [tugas/kartu sumber praktik](sources/shared/practice-paper.md) sebagai bahan sama untuk A4/B3. Empat snapshot CI tetap draft; kurasi dan validasi manusia belum selesai.
3. Siapkan penelaahan instrumen/SOP pada sources/theme-06/. Form A/B dan catatan penilai adalah bahan terbatas pelaksana, **jangan** masukkan dalam folder bersama peserta, konteks chatbot praktik, atau laman publik. Distribusikan hanya form sesuai jadwal; kedua form tidak dibuka saat praktik. Status expert review, kesetaraan dan timing tetap pending.
4. Penuhi [readiness](coordination/readiness.json), tentukan tanggal retensi/penghapusan, penanggung jawab, izin agregat Nacak, sumber daya dan konfigurasi AI sebelum lapangan. Nilai null/unconfirmed bukan jawaban peserta atau persetujuan. Perubahan proposal substantif dicatat prospektif; jangan mengubah ambang berdasarkan hasil.

## Menjalankan perangkat dengan Python

Jalankan dari akar repositori. Gunakan subperintah dan file yang dijelaskan pada code/theme-04/ dan workers/theme-04.md. Fixture harus dihasilkan pada data/synthetic/; dataset asli kelak terpisah dan memerlukan prosedur pengamanan serta validasi yang belum dipenuhi. Pipeline persiapan sengaja menolak mode real; mengubah satu flag tidak mengotorisasi eksekusi pilot. Tidak menjalankan randomisasi peserta nyata pada tahap ini.

```powershell
python -m unittest discover -s personal/capstone/triune-portal/iterations/iteration-001/05-execution/code/theme-04 -p "test_*.py" -v
python personal/capstone/triune-portal/iterations/iteration-001/05-execution/code/theme-04/pilot_pipeline.py validate --input personal/capstone/triune-portal/iterations/iteration-001/05-execution/data/synthetic/theme-04/fixture.json
python personal/capstone/triune-portal/iterations/iteration-001/05-execution/code/theme-04/pilot_pipeline.py analyze --input personal/capstone/triune-portal/iterations/iteration-001/05-execution/data/synthetic/theme-04/fixture.json --output personal/capstone/triune-portal/iterations/iteration-001/05-execution/evidence/my-run-001.json
python scripts/research_workflow.py --workspace personal/capstone/triune-portal status
```

Hasil uji aktual dan perintah CLI fixture/validate/analyze disimpan dalam [run-records](run-records.json). Ulangi di path output baru agar bukti run terdahulu tidak tertimpa. Pengujian sintetis memeriksa aturan/aritmetika/validasi; tidak meluluskan gate manusia atau menguji H1/H2. Analisis confirmatory, OLS sensitivity dan kesiapan lapangan tidak boleh diasumsikan tersedia hanya karena source file ada.

Pada pelaksanaan persiapan ini,29 pengujian lulus di worker dan lulus kembali pada pengulangan independen koordinator. Contoh di atas memakai fixture yang sudah ada, tidak merekrut atau menilai siapa pun. Tiga CSV di data/templates/ hanya header kosong; belum ada adapter CSV-ke-JSON otomatis.

## Menggunakan prompt dan orkestrator

[Plan](coordination/plan.md) membagi tugas; prompts/ menyimpan prompt standar. Tambahkan batas scope eksplisit: *hanya persiapan dan synthetic checks sesuai jawaban pengguna; jangan membuat data, izin, hasil atau mastery manusia*. Worker Tema04 mengimplementasikan/menguji, Tema06 memeriksa fidelity dan instrumen; koordinator memeriksa bukti dan merekam receipt. API runner hanya mencatat provenance tugas, bukan persetujuan ilmiah.

```python
from scripts.research_workflow import Workflow
w = Workflow("personal/capstone/triune-portal")
print(w.prompt("05", "theme-04"))
# Jangan otomatis menjalankan semua fase atau mengulang worker selesai.
```

Raw manusia tetap kosong. Identitas, consent dan jadwal alokasi kelak disimpan terpisah dengan hak akses; jangan memasukkan credentials/chat pribadi ke CI. Fase6 tidak boleh membaca fixtures sebagai hasil manusia. Penyelesaian persiapan dibedakan dari penyelesaian pilot penuh pada status workflow.
