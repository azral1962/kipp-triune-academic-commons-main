# Rencana koordinasi Fase 01 — Brief hipotesis awal

## Tujuan dan batas fase

Mengubah perspektif penulis menjadi brief yang jelas dan dapat diselidiki: pembaca, masalah A → B, tindakan yang diusulkan, alternatif, alasan preferensi, asumsi, dan kebutuhan bukti. Fase ini merupakan framing awal pada workflow sembilan fase; bukan penulisan paper penuh atau pelaksanaan review sistematis. Tidak ada pencarian literatur, pengumpulan responden, atau eksperimen pada fase ini.

## Input dan sumber koordinasi

- `input/perspective.md`: sumber utama, termasuk agency, redemption, komunion, dan hero’s journey yang ditambahkan penulis.
- `input/myidea.txt`: tulisan awal untuk pemeriksaan kesetiaan terhadap gagasan penulis.
- `workflow.json` dan `workflow-spec.json`: iterasi 001 dan kontrak fase/tugas.
- `.agents/skills/proyek-pamungkas/references/theme-agent-capabilities.md`: fungsi koordinator, worker, dan batas prompt CI.
- `.agents/skills/proyek-pamungkas/references/research-workflow.md`: prosedur receipt, urutan tugas, dan handoff.
- `docs/uas.qmd`: keterkaitan dengan kebutuhan pembaca, aksi, bukti, dan struktur karya akhir.

Salinan input serta hash sumber disimpan pada `evidence/` sebelum pembagian tugas. Perspektif asli tidak diubah oleh Fase 01.

## Pembagian tugas dan dependensi

1. **Koordinator / plan:** menetapkan rencana ini, merekam input dan pemeriksaan awal melalui runner.
2. **Worker Tema 06 / theme-06:** baca enam artefak K/S/P Tema 06, input, dan rencana; periksa solution-in-disguise, bedakan nilai penulis dari klaim empiris, buat dua framing netral dan pohon sebab hipotetis. Susun alternatif yang adil, kebutuhan bukti, pertanyaan lapangan, dan kandidat indikator B tanpa bobot atau ambang yang dikarang. Keluaran: `workers/theme-06.md`.
3. **Worker Tema 03 / theme-03:** baca enam artefak K/S/P Tema 03, input, dan rencana; rumuskan pertanyaan utama/subpertanyaan, tesis sementara, dua opsi alur argumen, peta klaim–bukti, sanggahan, dan penajaman istilah. Pisahkan posisi filosofis dari hipotesis dampak; jangan mengarang sitasi atau menulis paper penuh. Keluaran: `workers/theme-03.md`.
4. **Koordinator / integrate:** setelah kedua worker selesai, periksa kesetiaan terhadap sumber, selesaikan perbedaan framing, dan susun `brief.md` serta `coordination/handoff.md`; rekam receipt integrasi.

Kedua worker independen setelah plan diterima. Keduanya memakai sumber yang sama dan menulis hanya keluaran masing-masing. Koordinator mengelola `state.json` melalui API runner; worker tidak mengubah state, input, atau fase berikutnya.

## Kriteria penerimaan

- Sasaran tetap mahasiswa tingkat dua STI ITB; kemampuan bertindak dan batas kewenangan dijelaskan.
- Masalah tidak didefinisikan sebagai ketiadaan jurnal hero’s journey atau keharusan memakai solusi pilihan penulis.
- Agency, redemption, komunion, dan hero’s journey dipertahankan sebagai perspektif nilai serta kandidat mekanisme yang dapat diteliti.
- Klaim tentang mahasiswa, prodi, industri, dan AI tidak dinaikkan menjadi fakta tanpa bukti. Hipotesis sebab dan keunggulan solusi diberi status belum terverifikasi.
- Ada minimal dua framing, alternatif sejati, pertanyaan penelitian, kebutuhan bukti, dan kondisi yang dapat mengubah gagasan awal.
- Indikator usulan dibedakan dari target yang sudah disepakati; tidak ada skor, bobot, responden, atau hasil buatan.
- Seluruh output dapat dibaca, tanpa placeholder, dengan daftar sumber CI yang benar-benar dibaca, lokasi bukti input, dan pemeriksaan aktual.
- Receipt complete berarti tugas framing selesai; bukan validasi ilmiah atau persetujuan personal penulis terhadap seluruh elaborasi.

## Sumber daya, catatan proses, dan handoff

Sumber daya fase ini dibatasi pada analisis dokumen lokal dengan satu koordinator dan dua worker tema. Tidak diperlukan layanan eksternal, data pribadi mahasiswa, atau pengeluaran untuk penelitian. Prompt aktual disimpan pada `prompts/`; laporan worker dan receipt digunakan sebagai jejak penugasan. Koordinator mencatat perbedaan usulan worker dan pilihan sintesisnya.

Handoff yang dituju adalah Fase 02: pertanyaan review, istilah yang perlu didefinisikan, kelompok alternatif untuk dicari, kebutuhan bukti komparatif, dan celah konteks lokal yang tidak dapat dijawab literatur saja. Memulai Fase 02 merupakan penugasan berikutnya, di luar lingkup eksekusi saat ini.
