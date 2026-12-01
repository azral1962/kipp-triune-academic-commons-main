# Pendekatan audit Tema 04

Audit menunggu ekstraksi asli dua worker peneliti. Sumber CI yang dibaca adalah K-C01, K-C02, S-C01, S-C02, P-C01, dan P-C02 dalam `topics/04-coding-data/`, bersama plan Fase 02, prompt tugas, dan brief Fase 01. Adaptasinya ialah spesifikasi sebelum kode, uji normal/batas/invalid, data mentah tidak ditimpa, validasi skema dan duplikat, serta pembatasan interpretasi.

Skrip `code/theme-04/audit_evidence.py` menghitung hanya kandidat yang tercatat, mengelompokkan duplikat DOI/judul, dan memeriksa kelengkapan lokasi sumber untuk angka. Paper multi-eksperimen tetap satu paper. Perbedaan makna hidup, GPA, retensi, niat, serta perilaku tidak diubah menjadi satu peringkat atau efek gabungan.

Setelah ekstraksi tersedia, worker akan membuka sumber primer utama untuk memeriksa angka dan denominator, terutama beda sampel direkrut/dianalisis, follow-up, hasil subgroup, null effects, serta apakah perilaku benar-benar diamati atau hanya dilaporkan/direncanakan. Audit berkas dan audit sumber dilaporkan terpisah. Tidak ada hasil penelitian yang dibuat untuk mengisi bidang kosong. Tidak ada klaim audit ilmiah selesai sebelum langkah tersebut dijalankan.
