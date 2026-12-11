# PROJECT STATE — KALAH BERNEGOSIASI DENGAN TIDUR

File ini adalah **checkpoint lintas-chat dan lintas-akun**. GitHub adalah sumber kebenaran proyek.

## Identitas proyek
- Serial 5 episode, target 60 detik per episode.
- Format vertikal 9:16, gaya 3D cinematic realistis.
- Google Flow maksimal 8 detik per klip.
- Repository: https://github.com/dryads22/MOTION-GRAPHICS
- Folder proyek: `PROJECTS/KALAH-BERNEGOSIASI-DENGAN-TIDUR/`

## Aturan wajib
1. Setiap episode mengikuti **MCDAP + Engagement Bridge**: Mystery → Context → Discovery → Aha Moment → Payoff → Engagement Bridge (CTA + Next-Episode Teaser).
2. Setelah payoff, Engagement Bridge wajib memuat tiga elemen: Next-Episode Hook (membuat penasaran tentang video berikutnya), Engagement CTA (pilih like/comment/share/subscribe/follow yang relevan), dan Return Invitation (mengajak bertemu kembali di episode berikutnya).
3. Satu karakter utama konsisten di seluruh lima episode.
4. Jangan mulai produksi visual final sebelum master character reference dan Visual Bible disetujui.
5. Setiap klip Google Flow maksimal 8 detik.
6. Ikuti approval gate Master Prompt V1.0; jangan melompati fase.
7. Jangan mengubah Master Prompt root tanpa permintaan eksplisit.
8. Materi spesifik episode tinggal di folder episode masing-masing.
9. Draft tidak otomatis dianggap disetujui.

## Struktur episode
- `EPISODES/EP01_BESOK-AKU-TIDUR-TEPAT-WAKTU/` — aktif; konsep dan script/VO V0.1 disetujui/terkunci; Visual Bible proposal sedang ditinjau.
- `EPISODES/EP02_SATU-VIDEO-LAGI/`
- `EPISODES/EP03_LIMA-MENIT-YANG-TIDAK-PERNAH-LIMA-MENIT/`
- `EPISODES/EP04_ALARM-YANG-SELALU-KALAH/`
- `EPISODES/EP05_GENCATAN-SENJATA-DENGAN-TIDUR/`

## Status checkpoint — 2026-12-07
- Brief dan research notes awal: tersedia.
- Episode map V0.1: proposal lintas-episode, belum disetujui secara keseluruhan.
- Storytelling: MCDAP diperluas dengan **Engagement Bridge (Next-Episode Hook + CTA + Return Invitation)**. Hook memancing penasaran tentang video selanjutnya; CTA dipilih seperlunya; penonton diajak kembali. Payoff episode berjalan harus tetap tuntas dan durasi total 60 detik.
- Episode 1 breakdown V0.1: **disetujui pengguna**.
- Episode 1 script/VO V0.1: **disetujui dan dikunci pengguna**; acuan produksi.
- Visual Bible V0.1: arah desain dasar SLEEPER_01 disetujui pengguna untuk dilanjutkan pada 2026-12-07 (pria 28–32 tahun; rambut hitam tebal sedikit bergelombang; rona kulit natural medium-light; proporsi natural sedikit ramping; kaus biru baja dan celana lounge abu-abu arang). Persetujuan ini belum mengunci file master image final maupun keseluruhan Visual Bible.
- Character ID kerja: SLEEPER_01; arah desain dasar disetujui untuk diteruskan. Lembar master bersih masih perlu ditetapkan dan diarsipkan; jangan anggap tulisan “LOCKED” yang tertanam pada gambar AI sebagai status persetujuan.
- Master character reference: preview dibuat di percakapan; arah desain dasarnya disetujui untuk diteruskan, tetapi master image final belum ditetapkan dan belum disimpan ke GitHub.
- Environment `ENV_BEDROOM_01`: pengguna menyetujui arah concept preview untuk dilanjutkan pada 2026-12-07. Arah desain kamar (ranjang, nightstand, lampu amber, jendela malam, rak/dekorasi, palet biru-amber) disetujui sebagai dasar; master image final belum ditetapkan/diarsipkan.\n- Prop reference sheet `PROP_PHONE_01`, `PROP_CLOCK_01`, `PROP_CHARGER_01`, `PROP_BEDSIDE_01`, `PROP_LAMP_01`: preview dibuat; arah desain diteruskan. Prompt teks tersimpan di `04_VISUAL_BIBLE/PROMPTS/ENV_BEDROOM_01_PROP_REFERENCE_V0.1.md`; approval final prop dan upload gambar binary masih tertunda.\n- Character turnaround sheet `SLEEPER_01`: pengguna menyetujui preview multi-view pada 2026-12-07 sebagai referensi visual karakter. Identitas karakter dan tampilan lintas-view diterima sebagai dasar master reference; metadata/teks otomatis di dalam gambar (mis. tinggi badan atau deskripsi tambahan) bukan keputusan resmi dan diabaikan. Prompt teks tersimpan di `04_VISUAL_BIBLE/PROMPTS/SLEEPER_01_CHARACTER_TURNAROUND_V0.1.md`; file gambar binary belum diunggah.\n- Environment master sheet `ENV_BEDROOM_01`: pengguna menyetujui pada 2026-12-07. Arah layout dan pencahayaan dikunci sebagai acuan Visual Bible; file gambar binary masih belum dapat diunggah melalui konektor GitHub yang tersedia. Prompt teks sudah disimpan di `04_VISUAL_BIBLE/PROMPTS/ENV_BEDROOM_01_ENVIRONMENT_MASTER_V0.1.md`.
- Storyboard/keyframes: belum dibuat.
- Prompt Google Flow: belum dibuat.
- Produksi media: belum dimulai.

## Langkah berikutnya
1. Tetapkan satu lembar gambar bersih sebagai `SLEEPER_01 MASTER CHARACTER REFERENCE V1.0` dan arsipkan ke GitHub.
2. Buat environment/prop references `ENV_BEDROOM_01` dan minta approval pengguna.
3. Kunci Visual Bible V1.0 setelah karakter, environment, dan props disetujui.
5. Setelah Visual Bible disetujui, lanjutkan storyboard/keyframes Episode 1.
6. Buat prompt Flow setelah storyboard/keyframes disetujui; setiap klip maksimal 8 detik.

## Arsip visual dan prompt\n- Prompt karakter: `04_VISUAL_BIBLE/PROMPTS/SLEEPER_01_CHARACTER_TURNAROUND_V0.1.md`\n- Prompt environment: `04_VISUAL_BIBLE/PROMPTS/ENV_BEDROOM_01_ENVIRONMENT_MASTER_V0.1.md`\n- Prompt props: `04_VISUAL_BIBLE/PROMPTS/ENV_BEDROOM_01_PROP_REFERENCE_V0.1.md`\n- Catatan teknis: konektor GitHub yang tersedia saat ini mendukung commit file teks, tetapi tidak menyediakan jalur upload binary PNG dari file hasil generasi. Karena itu, gambar tetap ada sebagai hasil generasi di percakapan/runtime, belum berada di repository. Jangan menyatakan file gambar sudah tersimpan di GitHub sampai upload binary berhasil diverifikasi.\n\n## Protokol checkpoint
Setiap milestone harus memperbarui status approval, file terkait, keputusan continuity, dan langkah berikutnya; lalu commit ke GitHub.


## Update operasional — 2026-12-09
- Kandidat PNG terpisah untuk turnaround karakter `SLEEPER_01` telah berhasil dibuat pada sesi ini: 1536 × 1024 PNG, file lokal `a_clean_studio_character_reference_sheet_turnaroun.png`.
- Status kandidat: **menunggu review/approval pengguna sebagai master reference**. Jangan menyebutnya master final atau menganggap Visual Bible V1.0 telah disetujui.
- File kandidat tersedia untuk diunduh dari percakapan; **belum diunggah ke GitHub**.
- Belum ada master PNG terpisah yang layak dan disetujui untuk `ENV_BEDROOM_01` maupun prop references. Output komposit yang tidak sesuai identitas proyek tidak boleh dijadikan aset kanon.
- Jalur unggah biner GitHub melalui konektor belum terbukti berhasil untuk PNG berukuran penuh. Sampai commit dan verifikasi repository berhasil, gunakan unggah manual melalui GitHub web/app sebagai prosedur transfer.
- Langkah aktif: review kandidat `SLEEPER_01`; setelah disetujui, lanjutkan pembuatan master environment dan prop sheet terpisah, lalu kumpulkan approval Visual Bible sebelum storyboard Episode 1.


## Keputusan terbaru — 2026-12-09
- Pengguna memberi instruksi **“Lock dan lanjut”**. Yang dikunci pada tahap ini adalah **arah desain** SLEEPER_01 dan ENV_BEDROOM_01, bukan file master PNG atau keseluruhan Visual Bible V1.0.
- Props tetap berstatus proposal sampai approval final. Gambar komposit Visual Bible yang dihasilkan pada sesi ini hanya preview; bukan master karakter/environment/props terpisah dan bukan aset kanon.
- Storyboard Episode 1 V0.1 disimpan sebagai draft perencanaan non-final di `EPISODES/EP01_BESOK-AKU-TIDUR-TEPAT-WAKTU/E01_STORYBOARD_PLAN_V0.1.md`. Draft ini mengikuti script/VO V0.1 yang terkunci dan tidak mengotorisasi produksi keyframe final.
- Script V0.1 tetap utuh dan terkunci. Revisi V0.2 terpisah telah disetujui pengguna pada 2026-12-10; V0.2 menjadi acuan naskah untuk storyboard revisi.
- Langkah aktif: review storyboard draft; setelah itu selesaikan master image karakter/environment dan approval props, finalisasi Visual Bible V1.0, baru lanjut keyframes dan prompt Google Flow.


## Audit kontinuitas — 2026-12-10
- Riwayat chat dan file GitHub aktif telah diperiksa ulang.
- Breakdown konsep Episode 1 V0.1 memang telah disetujui pengguna pada 2026-12-07. Beberapa metadata lama pada file konsep/log masih menulis “menunggu persetujuan”; Decision Log dan README Episode 1 telah diselaraskan.
- Script & VO V0.1 tetap APPROVED / LOCKED; tidak diubah.
- Storyboard Plan V0.1 benar-benar ada di GitHub sebagai draft perencanaan non-final. File ini belum disetujui dan tidak mengizinkan keyframe final atau prompt Google Flow.
- Arah desain SLEEPER_01 dan ENV_BEDROOM_01 dikunci untuk diteruskan; master PNG final belum semuanya ditetapkan dan diverifikasi tersimpan di GitHub.
- Props masih menunggu approval final.
- Visual Bible V1.0 belum final. Tahap berikutnya adalah review storyboard draft dan menuntaskan master references/approval props sebelum produksi visual final.
- Kebutuhan Engagement Bridge (Next-Episode Hook + CTA + Return Invitation) pada ending belum tercakup lengkap di Script V0.1; jika diperbarui, buat Script & VO V0.2 sebagai revisi baru dan minta persetujuan. Jangan timpa V0.1.


## Update persetujuan — 2026-12-10
- Pengguna menyetujui `E01_STORYBOARD_PLAN_V0.1.md` sebagai dasar tahap berikutnya. Status file diperbarui menjadi APPROVED AS BASIS; bukan persetujuan keyframe/produksi final.
- Draft `E01_SCRIPT_VO_V0.2.md` dibuat untuk menambahkan Next-Episode Hook, CTA, dan Return Invitation dengan target total 60 detik. V0.1 tetap utuh dan terkunci.
- Script V0.2 telah disetujui pengguna pada 2026-12-10 dan dikunci sebagai revisi terpisah; V0.1 tetap utuh.
- Target durasi V0.2 adalah 60 detik; durasi aktual masih perlu diverifikasi setelah rekaman VO.
- Langkah berikutnya: buat Storyboard V0.2 yang selaras dengan timecode Script V0.2; jangan mulai keyframe final sebelum Visual Bible V1.0 disetujui.
- Langkah berikutnya: review Script V0.2; bila disetujui, selaraskan storyboard turunan, lalu lanjutkan master references dan Visual Bible V1.0 sebelum produksi keyframe final.


## Update persetujuan dan storyboard — 2026-12-10
- Pengguna menyatakan Script & VO Episode 1 V0.2 **sesuai**; dicatat sebagai **APPROVED / LOCKED**. V0.1 tetap utuh dan tidak ditimpa.
- V0.2 memuat Next-Episode Hook, CTA, dan Return Invitation setelah Payoff. Target 60 detik tetap perlu diuji dengan rekaman VO aktual.
- Storyboard Plan V0.2 telah dibuat sebagai **DRAFT** berdasarkan timecode Script V0.2; menunggu review pengguna. Storyboard V0.1 tetap APPROVED AS BASIS dan tidak diubah.
- Langkah aktif: review/approval Storyboard V0.2. Setelah itu, selesaikan master references, approval props, dan Visual Bible V1.0 sebelum produksi keyframe final.

## Update approval storyboard — 2026-12-10
- Pengguna memberi instruksi “Lanjut” setelah diminta meninjau Storyboard Plan V0.2; dicatat sebagai persetujuan Storyboard V0.2 sebagai dasar pengembangan.
- Storyboard V0.2 berstatus **APPROVED AS BASIS**, bukan persetujuan Visual Bible, keyframe, atau produksi final. Storyboard V0.1 tetap utuh.
- Tahap aktif berikutnya: menyelesaikan master reference karakter, environment, dan props; finalisasi Visual Bible V1.0 setelah seluruh referensi visual disetujui.


## Update lanjutan — 2026-12-10
- Storyboard Plan V0.2 disetujui pengguna sebagai **APPROVED AS BASIS**; status telah diperbarui pada dokumen storyboard, README episode, dan Decision Log. Ini bukan approval keyframe atau produksi final.
- Preview prop reference terpisah untuk `PROP_PHONE_01`, `PROP_CLOCK_01`, `PROP_CHARGER_01`, `PROP_BEDSIDE_01`, dan `PROP_LAMP_01` berhasil dibuat pada sesi ini. Status: menunggu review/approval pengguna; bukan master final dan belum diunggah sebagai PNG ke GitHub.
- Prompt prop reference tetap di `04_VISUAL_BIBLE/PROMPTS/ENV_BEDROOM_01_PROP_REFERENCE_V0.1.md` dan telah diperbarui dengan catatan preview.
- Tahap aktif: review preview prop reference. Master character/environment image dan Visual Bible V1.0 masih perlu ditetapkan/disahkan sebelum keyframe final.


## Prompt archive checkpoint — 2026-12-10
- Tiga prompt visual yang telah disiapkan (turnaround SLEEPER_01, environment master ENV_BEDROOM_01, dan prop reference ENV_BEDROOM_01) tersedia sebagai file Markdown terpisah di `04_VISUAL_BIBLE/PROMPTS/`.
- Ketiga teks prompt juga telah dikonsolidasikan ke `04_VISUAL_BIBLE/PROMPTS/ALL_VISUAL_GENERATION_PROMPTS_V0.1.md` untuk akses cepat.
- Indeks prompt ditautkan dari README Visual Bible dan README proyek.
- Prompt keyframe Episode 1 dan prompt klip Google Flow belum dibuat; akan ditulis sebagai file teks berversi setelah approval gate visual/keyframe terpenuhi. Tidak ada prompt yang diklaim sudah dibuat jika belum ada.


## Visual development update — 2026-12-11
- A fresh `SLEEPER_01` turnaround candidate was generated for user review: front, three-quarter, side, and back full-body views plus three facial-expression close-ups. Candidate follows the established steel-blue T-shirt and charcoal-gray lounge pants direction.
- Status: **CANDIDATE — AWAITING USER APPROVAL**. It is not yet the locked master reference, and Visual Bible V1.0 remains unapproved.
- Prompt file `04_VISUAL_BIBLE/PROMPTS/SLEEPER_01_CHARACTER_TURNAROUND_V0.1.md` now records this generation and review status.
- PNG binary has not been uploaded to GitHub; do not claim it is archived there.
- Next approval gate: user reviews the displayed candidate. After approval, record the character master decision and continue final environment/prop master references before locking Visual Bible V1.0.


## Character master approval — 2026-12-11
- Pengguna secara eksplisit menyatakan **“Terkunci, setujui dan lanjutkan”** untuk kandidat turnaround SLEEPER_01 yang ditampilkan pada percakapan 2026-12-11.
- Status desain: **APPROVED / LOCKED — SLEEPER_01 MASTER CHARACTER REFERENCE V1.0**. Empat sudut full-body (front, three-quarter, side, back) dan tiga ekspresi close-up menjadi acuan identitas karakter.
- Elemen identitas yang dikunci: pria dewasa tampak 28–32 tahun; rambut hitam tebal sedikit bergelombang; kulit natural medium-light; proporsi tubuh natural sedikit ramping; kaus polos steel-blue; celana lounge charcoal-gray. Tidak menambahkan aksesori yang tidak disetujui.
- Persetujuan ini mengesahkan desain yang terlihat pada kandidat; tidak mengesahkan teks/metadata buatan AI sebagai fakta kanon.
- **Batas arsip:** PNG kandidat belum diunggah ke GitHub. Approval master dicatat di dokumen teks; file gambar tetap harus ditransfer manual ke folder asset yang sesuai atau melalui jalur upload biner yang kelak terverifikasi. Jangan klaim PNG telah berada di repository.
- Langkah aktif berikutnya: finalisasi master environment ENV_BEDROOM_01 dan prop reference sheet; setelah pengguna meninjau keduanya, kunci Visual Bible V1.0. Belum boleh memulai keyframe final atau prompt produksi Google Flow sebelum Visual Bible V1.0 disetujui.


## Environment development update — 2026-12-11
- Kandidat lembar master ENV_BEDROOM_01 berhasil dibuat: empat panel (wide view dari entrance, reverse view menuju bed, side view dari window side, dan top-down floor plan) dengan palet malam biru dan lampu amber.
- Status: **CANDIDATE — AWAITING USER APPROVAL**. Belum dikunci sebagai master environment. Pengguna perlu meninjau kesesuaian layout dan konsistensi furniture sebelum approval.
- Prompt dan status kandidat dicatat di 04_VISUAL_BIBLE/PROMPTS/ENV_BEDROOM_01_ENVIRONMENT_MASTER_V0.1.md.
- PNG environment belum diunggah ke GitHub.
- Dua output generasi tambahan yang melenceng menjadi lembar karakter SLEEPER_01, bukan prop reference, **DIABAIKAN dan bukan aset proyek**. Detail metadata yang muncul pada gambar-gambar tersebut (mis. etnisitas, tinggi badan, atau bentuk tubuh yang tidak disetujui) tidak boleh dianggap kanon dan tidak boleh mengubah master SLEEPER_01 yang sudah dikunci.
- Langkah aktif: minta review kandidat ENV_BEDROOM_01; setelah environment disetujui, siapkan ulang prop reference dengan workflow yang tidak menghasilkan variasi karakter, lalu finalisasi Visual Bible V1.0 setelah seluruh aset visual disetujui.


## Prop reference development — 2026-12-11
- A clean five-object prop reference candidate was generated: black smartphone, compact black digital clock with unlit display, white charger/cable, walnut two-drawer bedside table, and warm amber table lamp.
- Status: **CANDIDATE — AWAITING USER APPROVAL**. Do not treat the embedded labels or any earlier broad prop-sheet outputs as canon. Only the five specified prop IDs are in scope.
- Earlier off-scope generations that added unrelated furniture/decor or illuminated clock digits have been discarded.
- Prompt and status are recorded in 04_VISUAL_BIBLE/PROMPTS/ENV_BEDROOM_01_PROP_REFERENCE_V0.1.md.
- The PNG has not been uploaded to GitHub.
- ENV_BEDROOM_01 environment sheet remains a candidate pending explicit approval; the user's “Lanjut” is treated as permission to continue preparing the next asset, not as a lock decision.
- Next gate: review the environment candidate and this clean prop candidate; after both are approved, prepare and submit Visual Bible V1.0 for approval.


## User workflow directive and prop approval — 2026-12-11
- Pengguna menyetujui dan mengunci clean five-prop reference sheet sebagai **ENV_BEDROOM_01 PROP REFERENCE V1.0 — APPROVED / LOCKED**. Kelima prop kanon: PROP_PHONE_01, PROP_CLOCK_01, PROP_CHARGER_01, PROP_BEDSIDE_01, PROP_LAMP_01. Detail desain mengacu hanya pada clean sheet yang disetujui; output prop lain yang melenceng diabaikan.
- **Aturan kerja visual ke depan:** jangan pernah langsung memanggil/gunakan image generation di ChatGPT untuk proyek ini. Jika sebuah tahap membutuhkan gambar, siapkan dan berikan prompt teks yang lengkap agar pengguna sendiri yang menjalankan generasi di platform lain. Tunggu pengguna membawa hasilnya untuk ditinjau. Jangan menghabiskan credit/limit generasi pengguna tanpa instruksi eksplisit baru.
- ENV_BEDROOM_01 environment master sheet masih berstatus kandidat dan belum disetujui secara eksplisit. Instruksi “Kunci ini” pada 2026-12-11 berlaku untuk clean prop reference sheet, bukan otomatis untuk environment.
- PNG karakter, environment, dan prop belum terunggah ke GitHub sebagai binary. Jangan menyatakan file gambar sudah tersimpan di repository; yang tersimpan adalah dokumen teks dan catatan approval.
- Langkah berikutnya: berikan prompt teks revisi/produksi untuk environment master agar pengguna dapat menghasilkan sendiri di platform pilihan; jangan generate gambar di sini.


## GitHub binary asset transfer tooling — 2026-12-11
- Added reusable uploader: `tools/github_asset_uploader.py`. It supports binary and text files, batch commits, safe non-force branch updates, and post-upload verification through GitHub Contents API.
- Added usage guide: `tools/README_GITHUB_ASSET_UPLOAD.md`.
- The uploader uses a local `GH_TOKEN` environment variable with repository Contents: Read and write permission; token must never be committed or pasted into chat. Files above 50 MB should use Git LFS.
- Assistant-side direct binary route is also available in the connected GitHub Git Data API tools (Base64 blob → tree → commit → branch update), subject to access to the exact file bytes and practical payload size. For future user-attached assets, use that route when feasible and verify by reading the committed path. Otherwise use the repository uploader locally.
- Tooling files are committed, but no existing PNG was uploaded as part of this setup. Do not claim any image binary has been transferred until its exact repository path is verified.
