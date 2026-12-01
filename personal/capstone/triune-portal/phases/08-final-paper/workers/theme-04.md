# Tema04 — audit angka dan reproduksibilitas paper draf

Scope paper saat ini: sintesis review/protokol/perangkat lunak, bukan laporan efektivitas pilot manusia. Audit hanya membaca bukti yang dipertahankan; tidak menjalankan ulang unittest, membuat data manusia, mengganti parameter atau mengubah paper/claimmap/state. Enam CI coding-data mendasari pemeriksaan unit, denominator, missing, provenance, rawread-only dan batas klaim. Tidak mengimpor bukti proyek sebelumnya.

## Angka yang dapat digunakan

Tabel pendukung [numerical-provenance.csv](../data/theme-04/numerical-provenance.csv) berisi25baris angka/status dan lokasi sumber; [numerical-audit.json](../evidence/theme-04/numerical-audit.json) mencatat waktu audit dan hash sumber. Assertions read-only terhadap registry, runrecords, checks dan missingmetrics berhasil. Ini pemeriksaan artefak baru, bukan rerun tes lama atau eksperimen manusia.

|Kelompok|Angka terverifikasi|Batas penulisan|
|---|---|---|
|Review02|20query;27candidate records/26setelahduplikat dikenal;9core,7core_preprint,2context,7awaiting,1exclude,1duplicate|Kategori berjumlah27 karena duplicate tetapregistryrow.26bukan26fulltextverified atau26eksperimen independen;33matrixrows adalahoutcomes, bukanstudi/peserta.|
|Status sumber|9coreterbit dan7core_preprint menurut versi ekstraksi|Sebagian preprint mempunyai versi terbit yang diketahui; jangan menyatakan semuanya belum pernahpeerreviewed. Desain kualitatif/observational/RCT tetapberbeda; tidakpooledN/effect.|
|Proposal04|Target20/10perarm;baseline15+practice90+delayed25=130menit;burden150;staffcap30jam;cashcapRp400000|Parameterusulan, bukan actualN/timing/biaya atau ambangmanfaatvalid.|
|Analisis04|M1skor0–12;M2skor0–16;bootstrap10000seed4101percentile95%,min2scored/arm;S1+1poin|UnitS1satu poin pada0–12, bukan1/12poin/SD. Bootstrap untukdata nyata belumdijalankan; syntheticoutputbukanefikasi.|
|Software05|29distincttests lulus dan direrunkoordinator;13pipelinecommands=8exit0+5expectedexit2|Bukan58tesberbeda atau13trial. Expectedexit2 adalah penolakan yang benar.13tidaktermasuk operasi penyiapansourcepack/check lain yang dicatatterpisah.|
|Preparation05|19assertions pada integration-checks.json, semuanya true|Bukan19outcome/participant atau19commandpipeline. Mereka menguji scope/provenance/file/checklist, bukanexpertvalidity/fieldfeasibility.|
|Performance06|11barismetrikmanusia M1/M2/M3,baseline,G1–G6,S1 kosong/not_collected|Nbelumdikumpulkan tidakmenjadi0skor/0completion/efeknull. TidakadaCI/bounds/meancontrast manusia.|
|Decision07|investigate;preliminary_coordinator_recommendation;humanownerdecisionfalse;appliedtorunnerfalse|Bukan izin/proceed, keputusanfinalpemilik, revisiproposal yangsudahditerapkan atauiteration002.|

Sumber utama adalah screening/search-log/evidence-matrix02, evaluation-plan04, run-records05, integration-checks05, metrics06 dan decision.json07. Tabel pendukung memberikan path langsung untukmasing-masing, tanpa membuat sitasi sumber ilmiah baru atau menyalin ringkasanprimer panjang.

## Batas reproduksibilitas dan klaim hasil

Fixture SYN-, dossierasesmen fiktif, bahanCI dan kartu penelitian nyata merupakan empatjenis bahan yang tidakdipertukarkan. Keberhasilan software menunjukkan keluaran sesuai pemeriksaan pada scope tersebut; tidak membuktikan kebenaran manifest/consent, keaslian respons, proctoring, validitas/equating rubrik, transfer permanen atau manfaat Portal. CSVmasihheader-only tanpaadapter; mode real ditolak, OLSsensitivitas optional deferred. Tidakboleh mengatakan seluruh rencana analisis/gate telah otomatis tersedia.

Untuk manusia, targetestimand seluruhrandomized berbeda dari observed-permitted scoredsubset. Missing/withdrawn bukan0; Nacakagregat hanya jika berizin; tanpaN completion/bounds unassessable. G3kelengkapanrating terpisah dari adjudicationpending, G4denominator expectedsemuaeligible perarm/type, G5pooledpermitted. Semua itu baru kontrakprospektif atau pemeriksaan synthetic, belumhasilmanusia. N20 dan threshold tidak boleh menjadi denominator teramati.

Judul, abstrak dan kesimpulan harusmenyatakan draf review/protokol/perangkat, bukan paper hasil trial. Scope manualFase08 tidak menghapus gate05/06 atau statusmanusia. Rekomendasi investigate beralasan karena bukti belumcukup, bukan karenahipotesis terbantahkan; penelitian bisa memerlukan reviudesain prospektif sebelum eksekusi.

## Pemeriksaan naskah aktual

Draft `v0.1-synthesis-draft` dan18claimrows telah dibaca setelah template diganti koordinator. Angka dalam abstrak, bagian2.1, protokol3.2–3.3 dan tabelsoftware4.1 sesuai bukti pada tabel di atas. Semua18claimID unik dan seluruhpath sumber claimmap ada. Hash naskah/claimmap versi yang diaudit dicatat pada numerical-audit.json. Judul/subtitle, abstrak, bagianhasil dan kesimpulan mempertahankan scope draf tanpaefekpeserta; missing06 dan investigate07 tidakdiubah menjadi hasilnull/proceed. Tidak ditemukan angkaefekmanusia rekaan atau denominator20 yang dijadikan observasi aktual.

Dua koreksi dilaporkan segera kepada koordinator tanpa mengedit sharedfiles: referensiC02 masih menghasilkan URL `https://doi.org/not_available`, padahal tidakadaDOI di registry—gunakan originalURL `https://www.isetl.org/ijtlhe/pdf/IJTLHE3386.pdf`; dan frasa claimC16 `7minutes/rating` sebaiknya menjadi `7minutes/response/perrater` agar tidak tertukar dengan ratingdimensi. Angka danunit pada badanpaper untuk7menit/respons sudahbenar. Penyelesaian koreksi/pemeriksaan versi render menjadi integrasi koordinator; receipt audit tidak menyatakan paper empiris final selesai.
