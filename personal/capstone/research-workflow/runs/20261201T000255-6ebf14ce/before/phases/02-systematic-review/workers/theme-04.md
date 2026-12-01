# Tema 04 — Audit ekstraksi, angka, dan kesebandingan bukti

**Fase:** 02 / systematic-review, iterasi 001. **Status:** audit berkas dan spot-check sumber selesai. Keluaran ini tidak merupakan replikasi data studi, meta-analisis, penilaian risiko bias formal, atau verifikasi manusia independen.

## Sumber dan penerapan kompetensi

Worker membaca plan, prompt tugas, brief Fase 01, perspektif penulis, panduan kapabilitas, serta ketentuan UAS. Enam artefak CI yang dibaca adalah `K-C01` (`topics/04-coding-data/01-knowledge/04-01-01-k-c01.qmd`), `K-C02` (`04-01-02-k-c02.qmd` pada folder yang sama), `S-C01` dan `S-C02` (`topics/04-coding-data/02-skills/04-02-01-s-c01.qmd`, `04-02-02-s-c02.qmd`), serta `P-C01` dan `P-C02` (`topics/04-coding-data/03-ai-prompts/04-03-01-p-c01.qmd`, `04-03-02-p-c02.qmd`). Modul berstatus draft dipakai sebagai prosedur, bukan sumber bukti efektivitas intervensi.

Adaptasi aktual: spesifikasi sebelum kode, pemeriksaan skema/kelengkapan, normalisasi DOI dan judul, deteksi duplikat, uji normal/batas/invalid, input read-only, hashing, serta pemisahan observasi dari kesimpulan kausal. Referensi primer komputasi yang tercantum dalam modul tidak diverifikasi ulang pada tugas ini.

## Audit terprogram atas data aktual

Skrip standar-library [audit_evidence.py](../code/theme-04/audit_evidence.py) benar-benar dijalankan. Audit awal atas dua JSON peneliti menghasilkan **32 kandidat tercatat dan 11 paper usulan inklusi**, tanpa DOI, judul, atau ID duplikat dan tanpa bidang wajib/lokasi hasil yang hilang menurut pemeriksaan struktur.

Setelah adjudikasi koordinator, audit final memakai `evidence/coordinator/consolidated-studies.json`, bukan menimpa hasil peneliti asli. Hasil final adalah **34 kandidat unik: 10 inti, 7 konteks, 16 menunggu teks penuh, dan 1 eksklusi**. A05 dipindahkan dari usulan inklusi menjadi menunggu teks jurnal memadai karena keterbatasan akses/versi; keputusan konservatif ini dipertahankan. Dua kandidat tambahan koordinator menjelaskan perbedaan total 32 dan 34.

[final-reconciliation.json](../evidence/theme-04/final-reconciliation.json) merekam hash input dan CSV serta sepuluh pemeriksaan final yang seluruhnya lulus: keputusan screening cocok dengan JSON; ID unik; ID inti sama dengan summary dan matriks; setiap hasil memiliki lokasi sumber; serta jumlah baris dan eksekusi cocok. CSV final memuat **39 rekaman query dengan 45 eksekusi termasuk pengulangan, 34 baris kandidat, dan 21 baris outcome**. Ini hitungan rekaman review, bukan jumlah seluruh hasil mesin pencari; URL yang tercatat juga tidak semuanya dibuka. Tahun yang belum diverifikasi pada kandidat non-inti tetap boleh tidak diketahui, sedangkan inklusi inti memerlukan metadata tahun dan penulis.

Satu paper multi-eksperimen dihitung sekali. Paper A02 dan konteks A07 berasal dari kohort mentoring yang sama sehingga tidak menjadi dua replikasi independen. Jumlah partisipan tidak dijumlahkan lintas paper, subkelompok, gelombang, maupun outcome.

## Pemeriksaan sumber asli dan koreksi interpretasi

Worker membuka sumber primer asli untuk sembilan dari sepuluh paper inti: N01, N03, N04, N05, N11, A01, A02, A03, dan A04. Lokasi serta angka yang diperiksa tersimpan di [source-checks.json](../evidence/theme-04/source-checks.json). N02 ditelaah melalui ekstraksi peneliti sebagai studi observasional; audit ini tidak mengklaim pembacaan primer independen untuk paper tersebut.

| Area | Implikasi audit untuk sintesis |
|---|---|
| Narasi hero’s journey | Bedakan ukuran makna hidup dari manipulation check. Perbandingan aktif dan outcome coping berkode yang nonsignifikan harus tetap terlihat; rencana coping bukan perilaku lanjutan yang diamati. |
| Belonging | Efek bersyarat pada kelompok dengan affordance bukan manfaat universal. Interval hasil parsing yang tidak memuat estimasi titik tidak boleh diperbaiki dengan tebakan; koreksi/suplemen diperiksa koordinator secara terpisah. |
| Mentoring | Kelulusan STEM, kelulusan engineering, dan confidence merupakan endpoint berbeda. Temuan pada salah satunya tidak boleh dipindahkan ke yang lain. |
| Respons kegagalan | Waktu belajar yang diamati dan nilai tes merupakan hasil berbeda. Kontras terhadap kontrol pasif tidak membuktikan keunggulan terhadap pembanding aktif. |
| Goal setting | Kredit, nilai ujian, final grade, dropout, dan pendaftaran tahun berikutnya harus dibedakan. Pengurangan risiko relatif tidak sama dengan percentage-point reduction. |
| Diary dan feedback | Analisis pada peserta yang memenuhi syarat keterlibatan berbeda dari semua yang dirandomisasi; pengukuran harian tetap self-report. Grade yang tidak digunakan karena ketidakbandingan tidak menjadi bukti prestasi meningkat. |
| Deskripsi purpose statement | Kualitas pernyataan bukan perubahan perilaku. Ketidakkonsistenan denominator abstrak dan metode dipertahankan sebagai keterbatasan. |

N03 secara eksplisit menyatakan tidak ada preregistrasi dan data/kode/material tidak tersedia publik. N04 memerlukan perhatian pada eksklusi setelah randomisasi. N11 memuat perbedaan baseline peserta dan denominator tabel; jumlah observasi nilai tersusun tidak sama dengan jumlah mahasiswa. Catatan ini memperkuat appraisal berbasis domain tanpa memberi skor kualitas buatan.

## Kesebandingan dan batas kausalitas

Tidak ada estimasi gabungan atau ranking antarbesar efek. Cohen d makna hidup, koefisien skala proses belajar, detik belajar, kredit, grade-scale points, dan probabilitas retensi berbeda konstruk, pembanding, periode, dan populasi. Angka yang lebih besar secara numerik tidak menunjukkan solusi lebih baik. Temuan observasional tentang agency/communion tidak menjadi efek pelatihan kausal; desain deskriptif tidak membuktikan peningkatan. Hasil tidak signifikan bukan bukti kesetaraan dan tetap dilaporkan sebagai ketidakpastian.

Peta bukti mendukung pengujian terpisah antara pemaknaan, tindakan belajar, penguasaan, dan dukungan. Belum ada bukti langsung tentang mahasiswa tingkat dua STI ITB atau paket gabungan penulis. Pilihan hasil utama, pembanding aktif, dan adaptasi budaya memerlukan rancangan fase berikutnya. Literatur ini tidak membuktikan kritik institusional atau urgensi AI yang disebut dalam perspektif awal.

## Jejak eksekusi dan handoff

Perintah final yang dijalankan dari akar repositori:

```powershell
python personal/capstone/research-workflow/phases/02-systematic-review/code/theme-04/audit_evidence.py --input personal/capstone/research-workflow/phases/02-systematic-review/evidence/coordinator/consolidated-studies.json --output personal/capstone/research-workflow/phases/02-systematic-review/evidence/theme-04/final-reconciliation.json --check-csv
```

Self-check dan klasifikasi metrik normal/kosong/invalid lulus. Percobaan awal CLI dengan jalur relatif menyingkap kesalahan `relative_to`; diperbaiki dengan `resolve()` dan dijalankan ulang pada input aktual. Tidak ada data sumber yang diubah oleh worker. Laporan diserahkan kepada koordinator untuk integrasi; bukti keterbatasan dan hasil tandingan tidak boleh dihapus demi mempertahankan solusi awal.
