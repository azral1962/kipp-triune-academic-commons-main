---
title: "Fase 5 Triune Portal — persiapan perangkat pilot"
date: "2026-12-01"
lang: id
format:
  html:
    toc: true
    embed-resources: true
execute:
  enabled: false
---

## Apa yang dikerjakan dan statusnya

Pengguna mengonfirmasi bahwa akses peserta, proses izin/persetujuan, fasilitator dan dua penilai **belum tersedia**, lalu meminta melanjutkan persiapan perangkat. Implementasi dibatasi pada dokumen operasional, paket sumber, instrumen draf, kontrak data dan perangkat analisis yang diuji dengan fixtures sintetis. Tidak ada rekrutmen, data/jawaban/skor manusia, pemanggilan layanan AI eksternal atau uji hipotesis Triune Portal.

**Persiapan perangkat berbeda dari pelaksanaan pilot.** Status lapangan tetap belum siap, dan Fase5 penuh belum selesai sebagai eksperimen. Tidak ada hasil manusia untuk menyatakan gate manfaat/kelayakan lulus atau gagal. Jumlah peserta aktual yang dikumpulkan nol berarti belum ada data, bukan skor performa nol. H1/H2 belum diuji; belajar manusia Fase3 tetap belum dimulai/dinilai.

## Proposal dan versi implementasi

Dasar tetap [evaluation-plan Fase4](../04-proposal/evaluation-plan.json) dan [proposal](../04-proposal/proposal.qmd), tanpa perubahan angka atau outcome. Rancangan prospektif20peserta A4/B3, baseline15menit, praktik90menit, delayed25menit D7±1; skor mandiri0–12 dan paper terbantu0–16 tetap terpisah. Empat alternatif penulis tetap konteks argumen, pilot hanya tambahan penawaran prosedur A4 di atas CI+AI B3 yang sama. PI tetap hadir di kedua lengan.

Perangkat persiapan v0.1 mencakup:

- [README operator](README.md), [runbook fasilitator](sources/theme-06/runbook.md), [lembar A4](sources/theme-06/arm-A4.md), [lembar B3](sources/theme-06/arm-B3.md), [aturan dan prompt AI bersama](sources/theme-06/shared-ai-rules.md), [rubrik paper peserta](sources/theme-06/rubric-M2.md), serta [form catatan minimal](sources/theme-06/minimal-logs.md).
- [Panduan CI bersama](sources/shared/ci-guide.md), empat snapshot byte-identik materi draft K-W01/S-W02/P-R01/K-L02, dan [kartu sumber empiris praktik](sources/shared/practice-paper.md) A01/A04/R01. Manifest/provenance mempertahankan status sumber; kurasi ahli dan uji navigasi manusia belum dilakukan.
- [Form A](sources/theme-06/case-A.md), [Form B](sources/theme-06/case-B.md) dan [jangkar/catatan administrator](sources/theme-06/admin-only-scoring.md) terpisah dari paket praktik. Form dan kunci hanya untuk distribusi terbatas saat tes/penilaian; nama admin-only bukan pengamanan teknis.
- [Kontrak pipeline](code/theme-04/CONTRACT.md), kode validasi/analisis, unit tests, template intake kosong dan fixtures sintetis. Mode real ditolak oleh versi persiapan; CSV manual tidak otomatis menjadi input JSON pipeline.
- [Readiness terstruktur](coordination/readiness.json) serta [template consent/governance dan kapasitas](sources/theme-06/readiness-and-capacity.md), seluruh penanggung jawab/izin/tanggal nyata masih pending.

Instruksi menjaga akses, waktu, rubrik, prosedur AI dan tawaran dukungan sebanding. Judgement A4 mendahului ronde feedback terjadwal; B3 tidak dipaksa menggunakan scaffold atau dilarang meregulasi diri. Kontribusi CI opsional sesudah pengukuran, bukan perlakuan/outcome pilot. Empat materi bersama sendiri sudah mengandung scaffold; efek yang kelak dapat dinilai adalah tambahan penawaran instruksi, bukan kehadiran/ketiadaan PI atau SRL.

## Provenance dan jenis bahan

Tiga jenis bahan tidak dipertukarkan: (1) CI dan ringkasan sumber penelitian nyata dari review terdahulu; (2) dossier kasus asesmen **fiktif** berlabel, bukan studi empiris; (3) fixture software ber-ID SYN-, waktu/skor rekaan untuk menguji perhitungan, bukan jawaban peserta. Parafrase kartu praktik bukan teks paper primer lengkap; P-R01 tidak boleh diberi kartu lalu mengaku mengekstrak full paper. Metadata/lokasi bacaan diwarisi dari registry Fase2 dan tidak diklaim diperiksa ulang seluruhnya pada Fase5.

Form A/B menyediakan definisi dan data kasus untuk menilai penerapan penalaran bukti, bukan ingatan spontan atas definisi. Bentuknya sangat sejajar dan dapat memberi isyarat pada tes berikutnya. Counterbalance tidak membuktikan bentuk setara; baseline15 versus delayed25menit juga membatasi penafsiran perubahan skor. Expert review, uji keterbacaan, kalibrasi dan timing manusia tetap diperlukan. Tidak ada reliabilitas/validitas empiris yang dihasilkan dari penulisan jangkar.

Raw manusia tidak diisi. Simpan identitas/consent/alokasi nyata kelak terpisah dengan hak akses yang ditetapkan; jangan menaruh percakapan pribadi atau rahasia pada CI. Tanggal retensi/penghapusan, kebijakan layanan AI, kontak nyata serta izin mempertahankan Nacak agregat harus diputuskan sebelum data. Menulis template bukan memperoleh persetujuan.

## Perangkat analisis dan bukti eksekusi aktual

[Run-records](run-records.json) menyimpan command, timestamp UTC aktual, exit code, data-kind dan path artefak; log stdout/stderr/environment berada di evidence/. Hasil uji worker dan pengulangan koordinator dibedakan. [Pemeriksaan integrasi](evidence/integration-checks.json) mencakup tautan, hash input, snapshot CI, label sintetis/fiktif, status manusia dan batas kesiapan. Perintah manual/Python dijelaskan di README dan kontrak; tidak ada paket statistik atau API berbayar yang diperlukan untuk perhitungan versi ini.

Hasil aktual perangkat: **29 tests lulus**, lalu lulus kembali pada pengulangan independen koordinator; bukan58 pengujian berbeda. Lima command worker dan delapan command pipeline koordinator dicatat sebagai13 software runs sintetis. Validasi/analisis normal exit0; penolakan mode real, mixed-label, denominator tanpa izin dan skor untuk missing exit2 sesuai ekspektasi. Fixture utama berisi empat ID SYN- dan12baris manifest; bukan20peserta atau hasil pilot. Tiga template CSV tetap0baris data. Tidak ada temuan efikasi yang diturunkan dari angka fixture.

Pipeline memeriksa domain skor, duplikat/ID, urutan form, waktu/kondisi tes, label data, roster permitted-only dan izin denominator agregat. Missing tidak0; jawaban teramati blank yang memenuhi rubrik dapat0. Rating independen disimpan sebelum adjudikasi; agreement memakai semua pasangan yang diwajibkan per lengan/jenis, sehingga missing rating tidak menaikkan persentase. Completion, pooled burden dan delivery dilaporkan sebagai **diagnostik kalkulasi sintetis**, bukan gate lapangan yang telah terpenuhi.

Selisih utama adalah rerata delayed teramati yang boleh digunakan menurut lengan alokasi; missing/deletion tidak diubah menjadi efek penuh semua peserta acak. Bootstrap10.000, seed4101, percentile95% dengan interpolasi linear dilakukan hanya bila minimal dua skor per lengan; bounds0–12 membutuhkan Nacak agregat berizin. Tidak ada denominator asal berarti completion/full-cohort bounds tidak dapat dinilai. Unit bootstrap peserta, bukan empat dimensi sebagai empat orang. CI dan bounds menjawab pertanyaan berbeda; interval subset tidak menyembuhkan selective missing.

OLS sensitivity yang opsional pada proposal **belum diimplementasikan**; tidak diganti dengan analisis change score. G1 rekrutmen, autentikasi consent/isi respons, proktor, alokasi lapangan, validitas instrumen, kualitas sumber, kapasitas waktu/biaya dan keputusan efikasi tidak diotomatisasi. Catatan offerID sama tidak membuktikan kontak fasilitator nyata setara; manifest received/readable merupakan pernyataan data yang kelak harus didukung prosedur manusia.

## Deviasi, kegagalan dan pekerjaan belum dijalankan

Deviasi utama yang diminta pengguna adalah menunda pelaksanaan manusia dan menyelesaikan persiapan. Fixture kecil sengaja tidak meniru sampel20 untuk menguji kasus tepi; jumlah/angka fiktif tidak menggantikan target pilot. Log exit nonzero yang disengaja untuk input salah/mode real merupakan keberhasilan penolakan jika sesuai ekspektasi, bukan pelaksanaan penelitian gagal. Kegagalan pengembangan dan koreksi yang benar-benar terjadi dipertahankan dalam log worker/koordinator; tidak diklaim sebagai koreksi pribadi mahasiswa.

Belum ada bukti bahwa30jam staf/Rp400.000 cukup. Setiap penilai dapat menghadapi60respons/240dimensi;7jam belum tentu mencakup kalibrasi/admin. Belum ada orang/ruang/model/akun, izin, penelaahan ahli, timing atau release lapangan yang dibekukan. Snapshot dan hash sekarang adalah rekaman persiapan, bukan sertifikasi lapangan. Bahan terbatas dalam folder privat tetap memerlukan distribusi dan kontrol akses nyata sebelum digunakan.

[Handoff](coordination/handoff.md) mengarahkan kelanjutan pada pemenuhan readiness dan penelaahan perangkat, lalu pelaksanaan nyata atau revisi prospektif bila rencana tidak layak. Fase6 tidak boleh menggunakan output sintetis sebagai laporan performa mahasiswa. Fase7 tidak dijalankan dan tidak ada keputusan proceed/optimalitas otomatis. Tidak ada publikasi, push atau ekspor dari pekerjaan ini.
