---
title: "Fase 7 Triune Portal — keputusan pendahuluan"
subtitle: "Rekomendasi: investigate, dengan rencana pemenuhan bukti"
date: "2026-12-01"
lang: id
format:
  html:
    toc: true
    embed-resources: true
execute:
  enabled: false
---

## Rekomendasi dan batas keputusan

**Investigate:** periksa kelayakan proposal dan penuhi bukti kesiapan sebelum pilot manusia. Ini rekomendasi koordinator berbasis bukti yang tersedia, bukan keputusan akhir atau persetujuan yang dibuat atas nama pemilik proyek. [decision.json](decision.json) menyimpan keputusan terstruktur, alasan, sumber dan batas penerapannya.

Fase5 penuh belum dijalankan, dan Fase6 hanya laporan pendahuluan dengan kekurangan data. Karena itu keputusan ini juga pendahuluan: belum diterapkan melalui runner, tidak membuat iterasi baru, serta tidak membuka Fase8/9 sebagai sintesis hasil yang telah terbukti. Permintaan pengguna untuk melanjutkan dipenuhi dengan laporan keputusan dan pekerjaan tindak lanjut yang konkret; status data tidak diubah menjadi lengkap.

## Bukti terhadap kriteria awal

[Evaluasi awal06](../06-performance/performance.qmd) mencatat29tests software,13command pipeline dan19check persiapan yang terdokumentasi. Bukti itu mendukung bahwa perangkat melewati pemeriksaan tersebut; tidak membuktikan kemampuan mahasiswa, validitas instrumen, kelayakan30jam staf/Rp400.000 atau manfaat Triune Portal.

[Metrics06](../06-performance/metrics.csv) menandai M1/M2/M3,baseline,G1–G6 danS1 manusia belum dikumpulkan/belum dapat dinilai. [Data-gaps06](../06-performance/data-gaps.csv) merinci sembilan kelompok kekurangan. [Readiness05](../05-execution/coordination/readiness.json) mempertahankan laporan pengguna bahwa akses peserta, izin dan staf belum tersedia.

Belum ada kohort acak, paper, respons tes, rating atau waktu aktual. Target20/10perarm bukan denominator teramati. Tidak ada alasan menghitung efek, completion, agreement, confidence interval atau bounds manusia dari angka itu. Nilai kosong bukan0 atau hasilnull; fixture sintetis dan dossier fiktif tidak menjadi bukti efikasi.

## Empat pilihan yang dipertimbangkan

|Pilihan|Penilaian sekarang|
|---|---|
|Proceed|Belum didukung: outcome utama dan gate manusia belum dapat dinilai. Menghasilkan paper final yang mengklaim manfaat akan melampaui bukti.|
|Revise|Dapat diperlukan setelah penelaahan, tetapi belum ada dasar memilih perubahan sampel, mekanisme atau threshold tertentu sekarang.|
|Investigate|Disarankan: ketidakpastian readiness, kapasitas dan instrumen dapat ditindaklanjuti dengan pemeriksaan yang terarah.|
|Stop|Belum ada bukti efek negatif atau pembatalan tujuan. Ketidaksediaan data tidak sama dengan ide gagal.|

Diagnosis utama ialah **bukti belum cukup dan kelayakan belum diperiksa**, bukan hipotesis terbantahkan. H1 manfaat belajar danH2 kelayakan manusia tetap belum diuji. Alternatif3/B3 masih sah: PI hadir di kedua lengan, materi bersama sudah memuat scaffold, dan kontras hanya tambahan penawaran instruksi eksplisit. Tidak ada peringkat keempat alternatif atau klaim optimalitas.

## Tindakan berikut dan bukti penyelesaiannya

[action-plan.csv](action-plan.csv) menyediakan lima paket tindakan, seluruhnya pending. Peran yang disebut adalah kebutuhan peran, bukan staf yang telah ditunjuk.

1. Periksa kebutuhan lokal dan bukti akses/izin/peserta/staf melalui readiness yang nyata.
2. Telaah sumberCI,form/rubrik, kebocoran kunci, kalibrasi dan timing; setiap penilai berpotensi menghadapi60respons/240dimensi sehingga7jam belum terbukti cukup.
3. Tetapkan penyimpanan, akses, retensi/penghapusan, izin agregatN serta implementasi intake nyata dan keputusan prospektif tentang OLS opsional yang belum tersedia.
4. Pastikan model/akun/aturanAI, distribusi terpisah bahan latihan versus tes/kunci, dukungan dan resource cap dapat dilaksanakan.
5. Setelah prasyarat terpenuhi, lakukan pilot Fase5 dan perbarui evaluasi06 dengan data aktual, denominator berizin, missingness dan ketidakpastian.

`next_phase: 04` pada kontrak berarti **review kelayakan proposal secara prospektif** sebelum pelaksanaan05 dan evaluasi06; bukan klaim proposal asli sudah direvisi. Sampel, endpoint dan ambang tetap dipertahankan sekarang. Bila kapasitas/desain tidak layak, siapkan revisi beralasan sebelum data. Tidak membuat iteration002 otomatis; catatan iterasi lama dipertahankan.

Pencarian literatur umum ulang belum menjadi prioritas. Literatur tidak dapat menggantikan akses mahasiswa, rating atau waktu lokal. Pencarian02/studi03 terarah baru dipertimbangkan bila review ahli menemukan masalah konsep/ukuran yang spesifik. [Telaah Tema02](workers/theme-02.md) dan [asumsi/pertanyaan Tema01](workers/theme-01.md) merinci batas tersebut; tidak ada jawaban atau penguasaan manusia yang dikarang.

## Risiko dan syarat meninjau ulang

[Kritik Tema06](workers/theme-06.md) memuat tiga premortem hipotetis: administrasi A4 tanpa proses belajar yang berbeda, instrumen/sumber atau distribusi kunci yang bermasalah, serta prasyarat/kapasitas yang tidak terpenuhi. Semuanya risiko untuk diperiksa, bukan kejadian yang dinyatakan telah diamati. Tidak ada bobot/skor keputusan buatan atau biaya aktual yang diisi.

Tinjau ulang rekomendasi setelah tersedia bukti baru: readiness dan review/timing untuk kelayakan, kemudian hasil pilot untuk manfaat. Bila prasyarat tidak dapat dipenuhi, pertimbangkan revisi lingkup atau penghentian berdasarkan kendala nyata. Bila outcome kelak tidak pasti, pertahankan ketidakpastian; jangan menurunkan threshold atau mengisi data agarproceed. [Handoff](coordination/handoff.md) menyimpan urutan kerja dan [rencana fase](coordination/plan.md) menjelaskan scope manual pendahuluan. Pemeriksaan struktur, tautan, hash dan status runner dicatat pada evidence/integration-checks.json.
