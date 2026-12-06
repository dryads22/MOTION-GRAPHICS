# KALAH BERNEGOSIASI DENGAN TIDUR

Project serial edukasi-hiburan tentang kebiasaan manusia menunda tidur dan bernegosiasi dengan alarm.

## Storytelling framework wajib

**MYSTERY → CONTEXT → DISCOVERY → AHA MOMENT → PAYOFF**

- **Mystery:** buka dengan konflik atau pertanyaan yang memancing rasa ingin tahu.
- **Context:** berikan konteks secukupnya agar penonton memahami persoalan.
- **Discovery:** bangun penemuan secara bertahap dan logis.
- **Aha Moment:** hadirkan perubahan pemahaman yang terasa kuat dan didukung alur sebelumnya.
- **Payoff:** jawab pertanyaan utama dan tuntaskan janji cerita.
- **Next-episode teaser:** untuk serial, letakkan setelah payoff; jangan mengorbankan penyelesaian episode aktif.

Formula ini wajib diterapkan dan diperiksa pada **setiap episode**, bukan hanya pada serial secara keseluruhan.

## Sistem satu episode = satu folder

Semua materi spesifik episode disimpan di folder induk episode masing-masing di `EPISODES/`. Jangan menyebarkan script, storyboard, prompt, hasil generasi, dan catatan editing antar-folder episode.

- [Episode 1 — Besok Aku Tidur Tepat Waktu](EPISODES/EP01_BESOK-AKU-TIDUR-TEPAT-WAKTU/README.md)
- [Episode 2 — Satu Video Lagi](EPISODES/EP02_SATU-VIDEO-LAGI/README.md)
- [Episode 3 — Lima Menit yang Tidak Pernah Lima Menit](EPISODES/EP03_LIMA-MENIT-YANG-TIDAK-PERNAH-LIMA-MENIT/README.md)
- [Episode 4 — Alarm yang Selalu Kalah](EPISODES/EP04_ALARM-YANG-SELALU-KALAH/README.md)
- [Episode 5 — Gencatan Senjata dengan Tidur](EPISODES/EP05_GENCATAN-SENJATA-DENGAN-TIDUR/README.md)

Setiap folder episode memiliki README sebagai indeks, file konsep, log keputusan/approval, dan nantinya naskah, visual direction, storyboard, keyframe, prompt Flow, media, serta deliverable. Gunakan awalan E01, E02, dan seterusnya pada nama file. Subfolder aset dibuat saat aset terkait mulai diproduksi.

## Pemulihan konteks lintas chat dan akun

GitHub menjadi **sumber kebenaran proyek**. Checkpoint utama:
- [PROJECT_STATE.md](00_PROJECT_ADMIN/PROJECT_STATE.md) — status terakhir, keputusan terkunci, approval, dan langkah berikutnya.
- [RESUME_INSTRUCTIONS.md](00_PROJECT_ADMIN/RESUME_INSTRUCTIONS.md) — protokol pemanggilan dan pemulihan konteks.
- [Master Prompt V1.0](../../README.md) — workflow produksi utama repository.

Frasa pemanggilan yang dapat disalin ke chat/akun lain:

> Lanjutkan project KALAH BERNEGOSIASI DENGAN TIDUR dari GitHub. Baca PROJECT_STATE.md dan RESUME_INSTRUCTIONS.md, periksa folder episode aktif, lalu lanjutkan dari checkpoint terakhir tanpa mengulang pekerjaan yang sudah selesai.

Agar berfungsi, akun baru harus memiliki akses ke repository dan kemampuan membaca GitHub. Nama folder tidak dengan sendirinya memindahkan riwayat chat atau memberikan akses akun; dokumen checkpoint-lah yang memungkinkan konteks kerja dipulihkan.

## Aturan kontinuitas karakter

- Satu karakter utama yang sama untuk seluruh lima episode.
- Master character reference, Character ID, wardrobe, dan visual bible harus dibuat serta disetujui sebelum produksi visual final.
- Setelah disetujui, jangan mengubah identitas wajah, rambut, warna kulit, usia tampak, proporsi, atau ciri khas karakter.
- Gunakan master reference yang sama pada prompt dan pemeriksaan setiap klip.
- Perubahan pose, ekspresi, framing, dan gerakan kamera diperbolehkan selama identitas karakter tetap konsisten.
- Catat setiap perubahan yang disetujui di project state dan log episode.

## Spesifikasi produksi

- 5 episode, target 60 detik per episode.
- Format vertikal 9:16.
- Gaya 3D cinematic realistis.
- Google Flow: maksimal 8 detik untuk setiap klip generasi.
- Tiap episode mengikuti formula cerita wajib secara utuh.
- Klaim edukasi harus diverifikasi pada sumber tepercaya; hindari klaim sebab-akibat yang tidak didukung.

## Struktur folder tingkat proyek

- `00_PROJECT_ADMIN/` — checkpoint, keputusan, dan protokol kelanjutan.
- `01_BRIEF_RESEARCH/` — brief, riset, sumber, dan fact-check umum.
- `02_STORY_CONCEPT/` — peta serial dan konsep lintas-episode.
- `03_SCRIPT_VOICEOVER/` — hanya materi script/VO yang bersifat umum lintas-episode; script episode tetap di folder episodenya.
- `04_VISUAL_BIBLE/` — master character reference dan visual bible bersama.
- `05_STORYBOARD_KEYFRAMES/` — hanya standar atau referensi umum lintas-episode; storyboard/keyframe spesifik episode tetap di folder episodenya.
- `06_AI_VIDEO_PROMPTS/` — template prompt umum; prompt produksi spesifik episode tetap di folder episodenya.
- `07_GENERATED_MEDIA/` — aset bersama lintas-episode; media spesifik episode tetap di folder episodenya.
- `08_EDITING_POST/` — workflow dan preset bersama; file edit spesifik episode tetap di folder episodenya.
- `09_PUBLISHING_ANALYTICS/` — strategi serial dan analitik keseluruhan; deliverable episode tetap di folder episodenya.
- `99_ARCHIVE/` — versi lama yang sudah tidak aktif.

## Approval gates

1. Brief dan riset.
2. Peta serial/konsep.
3. Konsep episode disetujui.
4. Script dan voice-over disetujui.
5. Visual Bible dan master character reference disetujui.
6. Storyboard/keyframe disetujui.
7. Prompt dan generasi visual.
8. Editing, QC, dan publikasi.

Jangan melompati approval gate. Jangan mengubah Master Prompt root tanpa permintaan eksplisit pengguna.

## Status saat ini

- Folder untuk kelima episode sudah tersedia.
- Episode 1: breakdown konsep V0.1 tersimpan di folder Episode 1 dan **menunggu persetujuan**.
- Episode map V0.1: proposal awal, belum disetujui.
- Script final, master character reference, storyboard, keyframe, dan prompt Flow: belum dibuat.
- Lihat [PROJECT_STATE.md](00_PROJECT_ADMIN/PROJECT_STATE.md) untuk checkpoint paling mutakhir.
