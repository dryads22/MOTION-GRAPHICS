# KALAH BERNEGOSIASI DENGAN TIDUR

Project video baru. Folder ini menampung seluruh dokumen dan aset produksi khusus project ini.

## Storytelling framework wajib
**MYSTERY → CONTEXT → DISCOVERY → AHA MOMENT → PAYOFF**

- **Mystery:** buka dengan konflik atau pertanyaan yang memancing rasa ingin tahu.
- **Context:** berikan konteks secukupnya agar penonton memahami persoalan.
- **Discovery:** bangun penemuan secara bertahap dan logis.
- **Aha Moment:** hadirkan perubahan pemahaman yang terasa kuat dan didukung alur sebelumnya.
- **Payoff:** jawab pertanyaan utama dan tuntaskan janji cerita.
- **Next-episode teaser:** hanya untuk serial; letakkan setelah payoff dan jangan mengorbankan penyelesaian episode ini.


## Sistem folder per episode dan kelanjutan lintas akun

Mulai sekarang, **setiap episode memiliki satu folder induk** di `EPISODES/`. Semua materi episode tersebut disimpan di foldernya sendiri, dengan penamaan file berawalan E01–E05. Jangan menyebarkan naskah, storyboard, prompt, dan catatan produksi episode ke folder episode lain.

- [Episode 1 — Besok Aku Tidur Tepat Waktu](EPISODES/EP01_BESOK-AKU-TIDUR-TEPAT-WAKTU/README.md)
- [Episode 2 — Satu Video Lagi](EPISODES/EP02_SATU-VIDEO-LAGI/README.md)
- [Episode 3 — Lima Menit yang Tidak Pernah Lima Menit](EPISODES/EP03_LIMA-MENIT-YANG-TIDAK-PERNAH-LIMA-MENIT/README.md)
- [Episode 4 — Alarm yang Selalu Kalah](EPISODES/EP04_ALARM-YANG-SELALU-KALAH/README.md)
- [Episode 5 — Gencatan Senjata dengan Tidur](EPISODES/EP05_GENCATAN-SENJATA-DENGAN-TIDUR/README.md)

### Pemanggilan dari chat atau akun lain

Ketik:

> Lanjutkan project **KALAH BERNEGOSIASI DENGAN TIDUR** dari GitHub. Baca PROJECT_STATE.md dan RESUME_INSTRUCTIONS.md, lalu lanjutkan dari checkpoint terakhir.

Asisten harus membaca:
- [PROJECT_STATE.md](00_PROJECT_ADMIN/PROJECT_STATE.md) — status terakhir dan langkah berikutnya.
- [RESUME_INSTRUCTIONS.md](00_PROJECT_ADMIN/RESUME_INSTRUCTIONS.md) — protokol pemulihan konteks lintas chat/akun.
- Master Prompt V1.0 di README root repository.

GitHub menjadi sumber kebenaran proyek. Akun baru tetap harus memiliki akses ke repository dan koneksi GitHub yang sesuai; nama folder saja tidak memberikan akses atau memindahkan riwayat chat.

## Struktur folder
- `00_PROJECT_ADMIN/` — status, keputusan, dan dokumen kendali.
- `01_BRIEF_RESEARCH/` — brief, target penonton, riset, sumber, dan fact-check.
- `02_STORY_CONCEPT/` — angle, premis, hook, struktur cerita, dan persetujuan konsep.
- `03_SCRIPT_VOICEOVER/` — naskah, voice-over, revisi, dan subtitle.
- `04_VISUAL_BIBLE/` — arah visual, referensi, palet, tipografi, dan konsistensi gaya.
- `05_STORYBOARD_KEYFRAMES/` — storyboard, shot list, dan keyframe per scene.
- `06_AI_VIDEO_PROMPTS/` — prompt gambar/video dan catatan generasi.
- `07_GENERATED_MEDIA/` — hasil generasi gambar, video, audio, dan aset mentah.
- `08_EDITING_POST/` — proyek editing, musik, sound design, color, dan export review.
- `09_PUBLISHING_ANALYTICS/` — master final, thumbnail, metadata, publikasi, dan analitik.
- `99_ARCHIVE/` — versi lama dan materi yang tidak aktif.

## Aturan produksi
1. Ikuti Master Prompt dan workflow utama di root repository.
2. Jangan melompati approval gate: konsep disetujui sebelum naskah final; naskah/arah visual disetujui sebelum storyboard dan prompt produksi.
3. Simpan sumber riset dan catatan verifikasi klaim.
4. Gunakan penamaan file konsisten: `YYYYMMDD_TOPIK_JENIS_VERSI` atau pola scene seperti `SC01_KF01`.
5. Jangan commit file besar secara langsung tanpa pertimbangan; gunakan Git LFS atau penyimpanan media eksternal bila diperlukan.
6. Folder ini baru berisi kerangka kerja. Isi kreatif akan ditambahkan setelah brief dan konsep dikembangkan.

## Status
- Tahap: **01 — Brief dan konsep awal disusun**
- Durasi tiap episode: **±1 menit (60 detik)**
- Jumlah episode: **5 episode**
- Formula cerita: **wajib digunakan**
- Master prompt: gunakan `/README.md` pada root repository.
