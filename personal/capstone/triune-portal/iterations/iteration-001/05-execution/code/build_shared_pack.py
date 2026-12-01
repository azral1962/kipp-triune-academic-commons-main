"""Create private draft CI snapshots and sourced, paraphrased practice cards."""
from pathlib import Path
import hashlib, json

ROOT=Path.cwd()
WS=ROOT/'personal/capstone/triune-portal'
BASE=WS/'iterations/iteration-001/05-execution'
shared=BASE/'sources/shared'
snap=shared/'ci-snapshots'
snap.mkdir(parents=True,exist_ok=True)
candidates=json.loads((WS/'iterations/iteration-001/04-proposal/evidence/ci-candidates.json').read_text(encoding='utf-8'))['candidates']
rows=[]
for c in candidates:
    source=ROOT/c['repository_path']
    target=snap/(c['id']+'.qmd.txt')
    target.write_bytes(source.read_bytes())
    rows.append({'id':c['id'],'original':c['repository_path'],'snapshot':str(target.relative_to(BASE)).replace('\\','/'),'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'original_status':'draft','copy_status':'private preparation snapshot, not human-certified or frozen field release','relative_links_in_copy':'source-context links; may require original repository, not standalone navigation'})
registry=WS/'phases/02-systematic-review/evidence/coordinator/registry.json'
studies={s['id']:s for s in json.loads(registry.read_text(encoding='utf-8'))['studies']}
selected=[studies[x] for x in ['A01','A04','R01']]
(shared/'practice-source-metadata.json').write_text(json.dumps({'data_kind':'published_source_metadata_not_participant_data','source_registry':str(registry.relative_to(WS)).replace('\\','/'),'registry_sha256':hashlib.sha256(registry.read_bytes()).hexdigest(),'cards':[{'id':s['id'],'title':s['title'],'authors':s['authors'],'year':s['year'],'doi':s['doi'],'url':s['url'],'design':s['design'],'limitations':s['limitations'],'source_locations':s['source_locations']} for s in selected]},ensure_ascii=False,indent=2),encoding='utf-8')
(shared/'ci-guide.md').write_text('''# Paket CI bersama — draf persiapan v0.1

**Sama untuk A4 dan B3. Belum ditelaah ahli/diuji pengguna; bukan jaminan mutu minimum.** Snapshot privat mempertahankan status draft sumber. Jangan menaikkan label menjadi reviewed atau menganggap semua rujukan primer modul sudah diverifikasi. Gunakan panduan ini dan teks sumber, bukan mengganti judul agar tampak baru.

| ID | Fungsi yang dipilih | Cara membuka |
|---|---|---|
|K-W01|Menata pertanyaan, klaim, alasan, bukti, penghubung dan batas; struktur argumen.|[Snapshot teks](ci-snapshots/K-W01.qmd.txt)|
|S-W02|Membandingkan draf, kritik dan revisi; keputusan terima/modifikasi/tolak dengan alasan.|[Snapshot teks](ci-snapshots/S-W02.qmd.txt)|
|P-R01|Grounding ekstraksi pada teks yang benar-benar tersedia; tandai informasi tidak ditemukan.|[Snapshot teks](ci-snapshots/P-R01.qmd.txt)|
|K-L02|Membedakan rasa paham dari jawaban; monitoring dan tes penerapan mandiri.|[Snapshot teks](ci-snapshots/K-L02.qmd.txt)|

Semua materi tersebut sudah mengandung praktik regulasi/evaluasi. Kontras pilot hanya tambahan penawaran instruksi eksplisit A4 di atas akses yang sama; B3 tidak dilarang menerapkan materi secara spontan. Jangan menyembunyikan bagian materi pada B3 untuk memperbesar efek.

## Adaptasi untuk sesi singkat

Waktu/prasyarat tutorial asli tidak diperlakukan sebagai protokol pilot baru. Gunakan bagian struktur argumen K-W01 dan langkah revisi S-W02 secara terbatas dalam slot bersama. P-R01 asli memerlukan teks paper; kartu ringkasan praktik bukan teks primer lengkap. Bila input hanya kartu, AI harus menyebutnya ringkasan dan tidak mengklaim mengekstrak Methods/Results primer. K-L02 memuat latihan beserta indikator jawaban; latihan itu bukan tes A/B pilot dan tidak boleh dipakai sebagai sumber kunci tes.

Snapshot berbentuk teks, sehingga tautan internalnya tetap dalam konteks repositori sumber. Manifest mencatat path asli dan hash; navigasi paket menggunakan tabel di atas. Tidak menyalin seluruh dependensi lintas tema atau mengklaim situs snapshot telah berjalan.

## Kurasi yang masih diperlukan sebelum field

Ahli memeriksa akurasi rujukan/klaim modul, kesesuaian tugas dan keterbacaan, duplikasi/kontradiksi, beban akses serta pemisahan kunci tes. Uji navigasi manusia, versi AI/aturan akun, kasus/rubrik dan timing belum dilakukan. Setelah koreksi, buat release baru dengan alasan dan hash; jangan mengganti snapshot persiapan diam-diam. Manifest ini membekukan rekaman persiapan saja, bukan protokol lapangan yang telah disetujui.
''',encoding='utf-8')
(shared/'practice-paper.md').write_text('''# Praktik mini-paper — paket bersama A4/B3

**Draf instrumen, belum diuji manusia.** Bahan berikut adalah parafrase koordinator atas sumber nyata yang dicatat pada review Fase2, bukan kutipan primer lengkap dan bukan data peserta pilot. ID/lokasi/versi berada pada [metadata sumber](practice-source-metadata.json). Sumber primer tetap rujukan untuk pemeriksaan; tidak ada hasil baru diekstrak pada Fase5. Ketiga kartu berikut masing-masing dibatasi ringkas dan tidak mengimpor kesimpulan studi lain sebagai temuannya.

## Tugas

Tulis mini-paper argumentatif600–800kata untuk pengelola pembelajaran STI: *Dalam kondisi apa bantuan AI layak digunakan untuk tugas menulis, dan bukti apa yang masih dibutuhkan agar peningkatan kualitas karya dapat disebut peningkatan kemampuan mandiri?* Gunakan tiga kartu ini, jelaskan hubungan bukti dan rekomendasi, tanggapi setidaknya satu alternatif serta batasi generalisasi. Tidak wajib mendukung Portal atau menyatakan gabungan terbanyak selalu terbaik. Kartu memuat konteks berbeda dan skala berbeda; jangan menjumlahkan hasilnya. Penilaian log tidak menjadi skor pengetahuan. Jadwal/aturan bantuan mengikuti lembar lengan dan runbook.

### A01 — Bastani dkk. (2025), matematika sekolah menengah

Eksperimen acak tingkat kelas di Turki membandingkan praktik tanpa perangkat, GPT dasar dan tutor berpagar. Tabel1 melaporkan skor ternormalisasi0–1: perbedaan praktik GPT dasar+0,137 (SE0,031), tutor+0,361 (SE0,032); ujian tanpa bantuan segera setelahnya GPT dasar−0,054 (SE0,022), tutor−0,004 (SE0,013; tidak signifikan). Sebanyak2.848 adalah observasi siswa-sesi, bukan jumlah orang. Satu sekolah/matematika dan tes segera membatasi generalisasi; null tutor bukan bukti kesetaraan atau retensi. [Artikel primer, Tabel1](https://doi.org/10.1073/pnas.2422633122).

### A04 — Fan dkk. (issue2025, daring2024), menulis dan revisi

Eksperimen laboratorium empat kelompok melibatkan117mahasiswa. Pada Tabel3, keuntungan revisi esai AI dibanding tanpa dukungan berbeda1,970poin rubrik (p terkoreksi Tukey0,037). Perbandingan pengetahuan p0,438 dan transfer p0,996 tidak signifikan; itu bukan bukti setara. PDF menunjukkan jumlah kelompok CN/CL berbeda antara Methods dan Appendix; kondisi larangan alat pada post-test belum terverifikasi eksplisit dalam review. Hasil esai terbantu tidak sendirinya membuktikan penguasaan atau efek Portal. [Artikel primer, hlm.15/Tabel3](https://doi.org/10.1111/bjet.13544).

### R01 — Ates (2026), feedback argumentasi universitas

Studi acak berklaster48kelas pada empat universitas mencatat1.176sampel analitik. Ringkasan Results menyatakan reflective/hybrid mengungguli direct AI pada transfer tertunda tanpa AI; hybrid versus reflective tidak signifikan. Paket berbeda dalam waktu, pelatihan dan beban evaluasi. Koefisien numerik lengkap tidak diekstrak dalam review ini; jangan mengarang besar efek. Studi mendukung pertanyaan tentang desain feedback, tetapi tidak membuktikan keunggulan intrinsik paket paling lengkap atau Triune Portal lokal. [Artikel primer, Results/Limitations](https://doi.org/10.1186/s41239-026-00614-9).

## Pemakaian sumber dan batas

Sumber boleh mendukung, membatasi atau menentang rekomendasi Anda. Bila hanya kartu yang diberikan ke AI, sebut input ringkasan; minta informasi yang tidak tersedia ditandai, bukan ditebak. Tidak ada full PDF berbayar atau percakapan pribadi dalam paket. Bahan ini hanya untuk praktik; form tes A/B dan kunci penilai disimpan terpisah dan tidak diunggah ke AI.
''',encoding='utf-8')
(shared/'manifest.json').write_text(json.dumps({'version':'preparation-0.1','human_review_complete':False,'field_release_frozen':False,'ci_snapshots':rows,'practice_cards':['A01','A04','R01'],'test_cases_included':False,'notes':'Skill source snapshots are byte-identical drafts; operational guide/practice cards are coordinator adaptations. No AI endpoint called.'},ensure_ascii=False,indent=2),encoding='utf-8')
print('Created four private draft snapshots, shared navigation guide and three sourced practice cards.')

if __name__=='__main__':
    pass
