# Memakai perangkat Fase05

Status: persiapan perangkat dan pemeriksaan software dengan data sintetis. Pengguna mengonfirmasi bahwa akses peserta, izin/persetujuan, serta pelaksana belum tersedia. Tidak ada pilot manusia atau hasil efektivitas. Protokol sumber tetap [rencana Fase04](../04-proposal/evaluation-plan.json).

## Mulai secara manual

1. Baca [pilot kit](sources/theme-06/pilot-kit.md): instruksi A/B, dosis kegiatan, formulir, dua tugas transfer dan jangkar rubrik. Semua merupakan draf untuk ditinjau dan dikalibrasi; jangan menganggap kesetaraan tugas atau validitasnya sudah dibuktikan.
2. Gunakan lembar kosong pada kit untuk menyiapkan tugas dan kriteria tindakan sebelum pekerjaan. Jangan mengisi respons, persetujuan, atau penilaian atas nama peserta.
3. Periksa [kesiapan lapangan](evidence/field-readiness.json). Lengkapi bukti kebutuhan, akses/izin, peran petugas, peninjauan tugas dan tata kelola data sebelum pilot. Mengubah satu flag bukan bukti kesiapan.
4. Ketika siap, bekukan protokol prospektif beserta versi/hash dan keputusan yang nyata. Pertahankan protokol lama serta riwayat perubahan. Belum ada jadwal rekrutmen atau alokasi nyata yang dibuat di fase ini.

## Menjalankan pemeriksaan software

Jalankan dari akar repositori dengan PowerShell dan Python yang tersedia. Semua perintah berikut memakai fixture sintetis yang dibuat khusus untuk menguji perangkat, bukan data mahasiswa.

```powershell
$pilot = "personal/capstone/research-workflow/iterations/iteration-001/05-execution"
$protocol = "personal/capstone/research-workflow/iterations/iteration-001/04-proposal/evaluation-plan.json"

python -m unittest discover -s "$pilot/code/theme-04" -p "test_pilot_pipeline.py" -v

python "$pilot/code/theme-04/pilot_pipeline.py" validate --input "$pilot/data/raw/theme-04/synthetic-fixture.json" --protocol "$protocol" --mode synthetic

python "$pilot/code/theme-04/pilot_pipeline.py" analyze --input "$pilot/data/raw/theme-04/synthetic-fixture.json" --protocol "$protocol" --output "$pilot/data/processed/manual-synthetic-summary.json" --mode synthetic
```

Gunakan nama keluaran baru bila perlu menyimpan versi terdahulu. Untuk fixture baru di lokasi lain, subcommand `fixture --output` membuat contoh kecil berlabel beserta artefaknya dan menolak menimpa input. Jangan mengganti label synthetic menjadi real untuk membuat contoh tampak sebagai pengamatan.

Validasi struktur dan bukti file tidak membuktikan keaslian perilaku, izin, atau ketepatan penilaian manusia. Ringkasan aritmetika serta interval pada contoh sintetis hanya memeriksa hitungan. Bukti hilang bukan bukti perilaku tidak terjadi; nilai tindakan dan transfer tetap terpisah. Fitur yang belum diimplementasi atau belum ditinjau dijelaskan pada [laporan eksekusi](execution-report.md).

## Menjalankan melalui prompt atau Python

Prompt manual yang sesuai:

> Baca protokol Fase04, RUNBOOK dan field-readiness. Jalankan pemeriksaan perangkat pada fixture synthetic; simpan argv/cwd/waktu/exitcode/stdout/stderr dan hash. Jelaskan hasil uji software serta fitur yang belum tercakup. Jangan merekrut atau menghasilkan klaim manfaat manusia. Jangan mengubah protokol atau mengisi respons peserta.

[Kontrak JSON dan pemetaan data](sources/theme-04/pipeline-contract.md) menjelaskan struktur input dan batas implementasi. API Python tersedia dalam `code/theme-04/pilot_pipeline.py`: `validate_dataset(...)` dan `analyze_dataset(...)`; lihat docstring dan pengujian untuk struktur input. CLI yang sama dapat dipanggil menggunakan `subprocess.run` dengan argv list dan `shell=False`. Modul pencatat [record_command.py](code/coordinator/record_command.py) menambahkan log aktual ke subfolder evidence/coordinator, misalnya:

```powershell
python "$pilot/code/coordinator/record_command.py" --label manual-validate -- python "$pilot/code/theme-04/pilot_pipeline.py" validate --input "$pilot/data/raw/theme-04/synthetic-fixture.json" --protocol "$protocol" --mode synthetic
```

Pencatat ini khusus jalur synthetic, bukan adapter untuk mengesahkan data manusia. [run-records.json](run-records.json) menginventarisasi perintah yang benar-benar dijalankan koordinator pada sesi ini; percobaan manual berikutnya memiliki record tersendiri. Simpan rekaman gagal dan penyimpangannya juga.

## Saat melanjutkan

Persiapan software dapat dipakai sekarang. Pilot manusia belum dijalankan, sehingga hipotesis manfaat/kelayakan manusia belum dinilai. Jangan menggunakan contoh sintetis untuk meluluskan gate manusia atau menyebut solusi promising secara empiris. [Handoff](coordination/handoff.md) menjelaskan prasyarat serta langkah yang belum dikerjakan.
