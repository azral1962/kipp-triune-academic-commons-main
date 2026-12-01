# Tema06 — fidelity perangkat dan batas kesiapan

Persiapan manual/instrumen selesai sebagai **draf belum tervalidasi**. Eksekusi lapangan belum dilakukan: peserta, izin, fasilitator dan dua penilai belum tersedia. Pengguna mengizinkan persiapan perangkat saja. Tidak ada jawaban manusia, durasi aktual manusia, bukti mastery atau pengujian hipotesis yang dihasilkan.

## Perangkat yang ditulis

Sepuluh berkas pada sources/theme-06/:

- [Runbook fasilitator](../sources/theme-06/runbook.md).
- [A4](../sources/theme-06/arm-A4.md) dan [B3](../sources/theme-06/arm-B3.md).
- [Aturan AI/prompt bersama](../sources/theme-06/shared-ai-rules.md).
- [Rubrik M2 peserta](../sources/theme-06/rubric-M2.md).
- [Catatan minimal manual](../sources/theme-06/minimal-logs.md).
- [Form A](../sources/theme-06/case-A.md) dan [Form B](../sources/theme-06/case-B.md), dibuka hanya pada sesi tes.
- [Catatan/jangkar penilai](../sources/theme-06/admin-only-scoring.md), distribusi khusus petugas.
- [Readiness/consent/governance/capacity worksheet](../sources/theme-06/readiness-and-capacity.md).

Lembar peserta mengarah ke panduan CI dan paket empiris bersama koordinator. Catatan kunci hanya berada di berkas petugas. Rubrik M2 dipisahkan sehingga peserta/AI tidak perlu menerima catatan administrator. Nama admin-only tidak menerapkan pembatasan akses; distribusi dan akses teknis harus ditetapkan sebelum field.

## Fidelity terhadap proposal04

Rencana90 menit tetap10+10+25+15+20+10. A4 menulis tujuan/kriteria dan judgement sendiri sebelum ronde feedback menit45; B3 aktivitas biasa dengan catatan netral dan tetap boleh meregulasi diri. Sumber, rubrik, model/settings/prompt/prosedur/kesempatan feedback dan tawaran support sama. Respons AI tidak harus identik.

Sebelum ronde feedback hanya bantuan konsep/navigasi/outline, tanpa kritik kualitas draf atau penulisan ulang penuh. Setelah ronde, revisi oleh peserta; klarifikasi konsep/lokasi boleh, tanpa ronde kritik tambahan. Paparan awal atau gangguan dicatat sebagai deviasi; tidak dijadikan alasan menghapus hasil rendah. Judgement A4 yang belum selesai dicatat jujur, tanpa timestamp mundur atau tambahan waktu khusus tersembunyi.

Baseline 15 menit D0 sebelum alokasi dan delayed 25 menit D7±1 tanpaCI/AI memakai form yang berbeda menurut urutan; waktu total terjadwal130 menit, gate burden150 menit. Materi tes menyediakan definisi, sehingga mengukur applied evidence judgement berdasarkan kasus self-contained, bukan recall tanpa petunjuk. Bentuk hampir paralel dapat memberi cue pada delayed; counterbalance tidak membuktikan equating atau bebas efek latihan. Tidak ada feedback/kunci baseline sebelum delayed selesai.

M1/baseline empat dimensi0–3 total0–12; M2 empat dimensi0–4 total0–16. Klaim/keterlacakan sumber dibedakan dari ketepatan inferensi bukti pada M2. Dua rating independen mendahului adjudikasi; missing bukan0, skor rendah tidak dieksklusi. Kontribusi CI opsional sesudah delayed; tidak ada kewajiban peer real-time atau klaim shared regulation.

Semua angka kasus A/B adalah **fiksi stimulus asesmen**, bukan hasil empiris atau data pilot. Tidak dimasukkan ke paket sumber praktik. Angka rekrutmen, waktu, biaya dan gate tetap usulan prospektif koordinator. Capacity worksheet memperjelas maksimum60 respons/penilai dan240 dimension ratings;7 jam memberi7 menit/respons hanya bila seluruh waktu untuk scoring, padahal persiapan/admin/adjudikasi juga harus masuk cap. Ini hitungan rencana, bukan timing teramati.

## Pemeriksaan aktual dan koreksi

[fidelity-checks.json](../evidence/theme-06/fidelity-checks.json) merekam pemeriksaan Python dan hash 10 berkas sumber. Pemeriksaan akhir lolos:

- 17 tautan Markdown lokal pada kit menunjuk berkas yang ada.
- Empat berkas peserta/praktik tidak memuat tautan kasus/kunci penilai atau nama kasus fiksi.
- Kedua form berlabel fiktif, empat bagian tugas dan 15/25 menit.
- Penjumlahan90/130 menit, denominator kasus fiksi dan kapasitas60/240 benar secara aritmetika.
- Rentang M1/M2 dan total jadwal cocok evaluation-plan.json.
- Tidak ada penanda templat pekerjaan yang belum diisi.

Pemeriksaan pertama menangkap spasi delayed25; diperbaiki lalu pemeriksaan diulang dan lolos. Root meminta pemisahan rubrik M2, penjelasan konstruk berpetunjuk, perjelasan sinyal +1 poin pada skala 0–12 dan kapasitas penilai; semuanya diterapkan. Tidak mengubah proposal04 atau parameter bersama. Pemeriksaan ini bukan uji validitas, timing, privasi layananAI atau software analisis Tema04.

## Readiness, risiko dan handoff

Dua belas slot consent/governance wajib diberi nama jelas dan tetap pending: petugas/kontak, referensi izin, assignment staf, kesukarelaan tanpa dampak nilai, penyimpanan/akses, review providerAI, tanggal retensi/penghapusan, prosedur/batas withdrawal, izin agregatN, proses keluhan dan versi/tanggal consent. Tidak dibuat consent fiktif atau klaim kepatuhan hukum.

Risiko tersisa: materi CI draf, model/akun belum dipilih, forms/rubrik belum expert-checked/equated, beban belum diukur, kebocoran kunci melalui akses folder, serta dokumentasi ritual atau kontaminasi B3. Form manual belum mempunyai adapter otomatis CSV/JSON; transkripsi harus mengikuti kontrak mesin Tema04 dan divalidasi kelak. Tidak ada roster/respons manusia yang dibuat.

Plan05, prompt05, proposal04/evaluation-plan dan bagian relevan enam CI problem-solving diperiksa; enam modul telah dibaca pada rangkaian tugas sebelumnya, pembacaan ulang terarah sebagian output terpotong. Prinsip dipakai: pisahkan hipotesis dari fakta, kendali manusia, alternatif adil, premortem dan penelusuran deviasi. Tidak mengklaim menjalankan uji kompetensi modul CI.

Worker selesai untuk persiapan; keseluruhan Fase05 tetap **needs_input untuk field execution**. Penuhi readiness dan telaah/revisi perangkat secara prospektif sebelum memakai manusia. Sintetik dari worker lain hanya menguji software; tidak memenuhi gate lapangan atau menjadi data Fase06.

