# Handoff Fase05 — persiapan selesai, pilot menunggu kesiapan

## Status iterasi001

Persiapan manual/prompt/Python dan pemeriksaan perangkat dengan data sintetis selesai. Pengguna menyatakan: “Belum tersedia; lanjutkan persiapan perangkat.” Field execution tetap not_ready; status keseluruhan Fase05 adalah needs_input terhadap pilot manusia. Tidak ada pertanyaan izin berulang atau jadwal rekrutmen yang diasumsikan. Fase06 dan 07 belum dijalankan.

Keluaran utama: execution-report.md, run-records.json, RUNBOOK.md; kit dua lengan dan dua bentuk transfer berjangkar;11 CSV header-only; pipeline stdlib/kontrak JSON dan 25 tes. Gunakan [RUNBOOK](../RUNBOOK.md) sebagai pintu masuk, [laporan](../execution-report.md) untuk hasil, dan [run inventory](../run-records.json) untuk bukti eksekusi.

## Hasil yang sah digunakan

- 19 perintah nyata tercatat:9 dari Tema04 dan 10 koordinator, seluruh expected outcome terpenuhi. Exit2 pada penolakan invalid/real mode merupakan uji negatif sukses, bukan kegagalan yang disembunyikan.
- 25 tes akhir lulus; run24 sebelumnya tetap ada. Perbaikan defensif terakhir memicu rerun25 serta summary-v2 pada hash kode final.
- Fixture kecil 4 kasus rekaan/16 slot/8 transfer dipakai untuk oracle, bounds dan bootstrap10.000 per peserta, bukan untuk menguji intervensi atau menyatakan24 mahasiswa telah direkrut.
- Raw fixture/artefak koordinator tidak berubah. Formulir tidak berisi jawaban, consent atau rating manusia.
- Manual menempatkan narasi sebagai pengganti refleksi netral dengan dosis sama; dua tindakan 15 menit/siklus berada dalam total 60 menit, total terjadwal180 menit.

Angka hasil fixture tidak dibawa ke paper sebagai kinerja intervensi. Agreement, retensi, beban, dukungan, kebutuhan lokal, validitas transfer dan penguasaan manusia belum dinilai. Semua sumber04 dipertahankan; tidak ada review/pencarian baru atau fakta eksternal baru.

## Batas perangkat yang perlu dilengkapi sebelum data manusia

1. Kit dan dua bentuk transfer masih draf. Peninjauan pakar, kalibrasi penilai, kesetaraan bentuk serta ketepatan domain perlu bukti nyata. Pernyataan “paralel” hanya rancangan.
2. CSV adalah intake manual. Belum ada adapter otomatis CSV→JSON; kontrak pemetaan tersedia. Jika dibuat, uji data kosong/missing/rating/deletion tanpa menebak tipe atau mengisi0.
3. Pipeline memeriksa packet/hash/identitas/urutan waktu dan kategori, bukan keaslian isi manusia atau legalitas izin. Flag ready tidak menggantikan dokumen/prasyarat.
4. Sensitivitas numerik skor transfer hilang belum diimplementasi. Lengkapi menurut protokol sebelum analisis manusia, atau buat perubahan prospektif berversi dengan alasan sebelum outcome.
5. Pipeline belum mengotomatiskan gate manusia atau mengukur delivery/durasi/bantuan/AI/kontaminasi. Form tersedia; pengisian dan review nyata tetap diperlukan.
6. Analisis real prototype membutuhkan izin menyimpan aggregate N12/12; jika izin tidak mengizinkan itu, jangan menyimpan data demi perangkat. Protokol dan analisis perlu ditinjau agar tidak melanggar penghapusan atau meluluskan gate dengan N tersisa.
7. Cap 36 jam staf/Rp500.000 belum menjadi ketersediaan atau biaya terukur.144 paket per penilai memerlukan dry-run kapasitas manusia; waktu komputer bukan substitusi.

## Urutan resume pilot

- Kumpulkan bukti kesiapan: kebutuhan lokal yang sesuai, akses sukarelawan, proses izin/persetujuan yang berlaku, peran fasilitator/allocator/dua penilai, peninjauan materi, serta akses/masa simpan/penghapusan data. Bukti sekarang belum tersedia; lihat evidence/field-readiness.json.
- Lengkapi keterbatasan perangkat di atas dan jalankan tes yang relevan. Jangan merevisi ambang berdasarkan fixture yang sengaja dipilih atau hasil manusia yang sudah terlihat.
- Bekukan versi protokol, materi, kode dan aturan analisis sebelum data. Simpan versi lama dan keputusan prospektif; perubahan substantif perlu review proposal, tidak sekadar mengganti flag.
- Ikuti target24/12 per lengan, dua strata urutan bentuk, rekrutmen 14 hari dan dua minggu kegiatan jika tetap sesuai protokol. Jika tidak layak, revisi sebelum alokasi; jangan mengecilkan N secara diam-diam.
- Jalankan kegiatan nyata hanya setelah kesiapan terpenuhi. Simpan raw berizin, bukti/timestamp, dua rating awal, adjudikasi, log waktu/bantuan/AI/deviasi dan penarikan. Ganti data_kind ke real hanya untuk data yang benar-benar nyata dan sah dipakai, bukan salinan fixture.
- Tambahkan perintah/run/artifact nyata dan laporan penyimpangan. Registrasi ulang integrasi Fase05 hanya bila hasil dan cakupan memadai; jangan menandai pilot selesai dengan bukti sintetis.

## Handoff ke evaluasi

Fase06 empiris menunggu eksekusi nyata. Jika kelak pengguna meminta audit teknis software-only, cakupan tersebut harus diberi label eksplisit dan tidak meluluskan H-F/H-A/H-T atau keputusan empiris promising. Fase07 tetap memerlukan bukti sesuai keputusan dan tidak boleh proceed dari fixture demi membuka paper/slide.

## Provenance

Koordinator membaca kedua worker, kit, kontrak, implementasi dan hasil uji. Perubahan kode terakhir adalah guard skema defensif; ulang25 tes dan summary-v2 memakai hash final. Audit statis Tema06 merupakan snapshot berhash, bukan pengakuan menjalankan tes root; bila snapshot mendahului guard defensif, log final root dan source hash pada integration-checks.json menentukan versi yang dijalankan. Input/protokol04 dan fase terdahulu tidak diubah. Artefak persiapan tetap privat dalam personal/.
