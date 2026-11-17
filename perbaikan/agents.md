# AGENTS.md — Danta Yoga Studio

Panduan kerja untuk agen AI yang membantu proyek ini. Baca dulu sebelum mengubah dokumen apa pun.

**Terakhir diperbarui:** 17 November 2026 (penambahan data P7–P8, seluruh angka dihitung ulang ke n=8).
**Urutan berlaku:** kalau isi file ini bertentangan dengan `catatan-perbaikan-project1-5.md` (27 Oktober 2026), **file ini yang menang**. Dokumen catatan itu menyimpan riwayat audit, bukan keputusan terkini.

## Overview

**Danta Yoga Studio** — prototipe aplikasi mobile pemesanan kelas yoga untuk Studio Danta Yoga.
**Kelas:** SE-48-01 | **Program Studi:** S1 Rekayasa Perangkat Lunak | **Universitas Telkom**

### Tim

| NIM | Nama | Peran |
|---|---|---|
| 103022400003 | Rifky Muhammad Prayudhi | Project Lead, UI/UX, analisis predisposition, revisi Project 03 |
| 103022400073 | Muhamad Naufal Nabillansyah | Maze setup, metodologi riset, angka baseline |
| 103022430015 | Aruna Jannu Rezasyah | Interviewer, scenario design, output riset |
| 103022400114 | Joanne Agnesia Nempung | Experience model, rekrutmen partisipan, jadwal |

NIM yang benar: Naufal **103022400073**, Aruna **103022430015**. `project1.md` dan `project2.md` masih salah tulis (lihat Inkonsistensi).

---

## Aturan Kerja

1. **`.md` adalah sumber kebenaran.** File `.docx` di `source/` hanya arsip. Jangan mengedit docx lalu menganggap md sudah berubah.
2. **Jangan mengarang angka.** Semua persentase, skor, dan durasi harus bisa dilacak ke `pengujianAwal.md`, `temuan/*.csv`, atau `temuan/*.txt`. Kalau tidak ada sumbernya, tulis sebagai keterbatasan, bukan sebagai temuan.
3. **Partisipan: data 8 (P1–P8), tetapi tanpa segmen remaja.** P7–P8 sudah diwawancarai dan masuk kuesioner (21/10/2026), sehingga seluruh persentase memakai pembagi 8. **Perhatikan:** P7–P8 ternyata **Mahasiswa**, bukan Remaja seperti rencana Project 02. Komposisi aktual: 6 mahasiswa + 2 ibu rumah tangga + **0 remaja**. Jangan membuat klaim apa pun tentang segmen 16–18 tahun.
4. **Temuan emergent pembatalan: bukan opportunity, tapi boleh jadi kritik.** Jangan jadikan PD4, Problem Space baru, atau JTBD. Boleh muncul di Design Critique sebagai kritik desain lama, karena DP1.2 memang mencakup momen pembatalan (keputusan 4 Nov 2026). Jangan menaikkannya menjadi peluang baru tanpa rapat tim.
5. **Istilah "Sisa Pertemuan" belum final.** Statusnya rekomendasi yang sedang dipakai sementara (D9). Project 05, diagram, dan prototipe memakainya supaya tidak kosong. Kalau tim memilih istilah lain, ganti di **tiga tempat**: kartu di `project5.md` (O2 + DP2.2), label di `principles-diagram.html`, dan microcopy prototipe. "Kuota" hanya boleh muncul saat mengutip desain lama, kutipan partisipan, atau JTBD verbatim dari Project 04.
6. **Angka desimal:** dokumen lama mencampur titik dan koma. Saat menulis baru, pakai koma (`83,3%`, `4,7`). Saat mengutip verbatim dari Project 04, pertahankan apa adanya.
7. **Penomoran design principle mengikuti nomor opportunity:** `DP<opportunity>.<nomor>`. O1 = DP1.1–DP1.2, O2 = DP2.1–DP2.2, O3 = DP3.1–DP3.2. Jangan memberi nomor DP2.x untuk opportunity ketiga (itu kesalahan lama yang sudah diperbaiki 28 Oktober 2026).
8. **Mengubah opportunity berarti mengubah empat tempat:** daftar opportunity, tabel PRInCiPleS, Design Critique, dan diagram. Jangan hanya mengedit satu bagian.

---

## Keputusan & Status

Dikonfirmasi ulang 4 November 2026. Status **Final** = jangan dibuka lagi. **Berjalan** = masih dikerjakan. **Perlu rapat** = belum diputuskan.

| ID | Keputusan | Status | Konsekuensi |
|---|---|---|---|
| **D1** | Data 6 partisipan, target 8 menyusul | ✅ **Selesai 17 Nov 2026** | P7–P8 masuk (21/10/2026), n=8. Seluruh persentase, SUS, dan semantic differential sudah dihitung ulang. **Catatan:** P7–P8 ternyata Mahasiswa, bukan Remaja — lihat D17 |
| **D2** | **P1 = Mahasiswa**, ikut data bukan rencana segmen | ✅ Final | Persona utama (IRT) hanya diwakili P2 dan P3; tulis di keterbatasan |
| **D3** | Baseline kuota **4,7** (bukan 4,6) | ✅ Final | Hanya 4,7 yang mereproduksi headline 4,84 |
| **D4** | Baseline pembatalan **4,9** | ✅ Final | `pengujianAwal.md` menulis 4,8; pakai 4,9 dan catat selisihnya |
| **D5** | Misclick baseline pakai **Tabel 3.2** `pengujianAwal.md` | ✅ Final | Bukan angka di narasi severity (48,2% vs 47,1%) |
| **D6** | Penomoran task **T1–T6** + tabel mapping ke Task Maze | ✅ Final | Tabel mapping belum ada di `project3.md` — masih harus dibuat |
| **D7** | Temuan emergent pembatalan **tidak** jadi opportunity/JTBD | ✅ Final | Boleh muncul sebagai kritik desain lama. JTBD #3 tetap tidak dipakai di Project 05 |
| **D8** | Task booking 4,2 **dihitung** + catatan eksklusi eksplisit | ✅ Final | Catatan eksklusinya belum ditulis di Project 03 — jangan hapus angkanya diam-diam |
| **D9** | Istilah pengganti "kuota" = **"Sisa Pertemuan"** | ⚠️ Perlu rapat | Sudah dipakai di Project 05 dan diagram, tapi **belum disetujui final**. Kalau berubah, ikuti Aturan Kerja 5 |
| **D10** | Metode dilaporkan **apa adanya** (daring + form) | ✅ Final | Jangan mengklaim bukti yang tidak ada |
| **D11** | **`.md`** jadi acuan, docx hasil ekspor | ✅ Final | — |
| **D12** | Bias acquiescence P5 **diungkap** sebagai keterbatasan | ✅ Final | Belum ditulis di `project3.md`. Sudah dicek: P7 dan P8 **tidak** menunjukkan pola acquiescence, jadi P5 tetap satu-satunya kasus |
| **D13** | Penomoran prinsip **DP<opportunity>.<n>** | ✅ Final | O3 tadinya DP2.x, sudah diubah ke DP3.x (28 Okt 2026), termasuk 2 sel di Design Critique |
| **D14** | Diagram PRInCiPleS **sederhana**: kotak teks + panah, tanpa JS/animasi | ✅ Final | Sumber `principles-diagram.html`, ekspor `gambar/principles-diagram.png` (2×) untuk Word |
| **D15** | Project 05 memakai **3 opportunity**, bukan minimum 2 | ✅ Final | O1 navigasi (#2), O2 terminologi & onboarding (#4), O3 visual (#5). Masing-masing 2 prinsip |
| **D16** | Project 06 memilih **3 konsep**, satu per opportunity | 🔄 Berjalan | C1 Empat Tab, Satu Jalur (O1), C2 Sisa Pertemuan, Dijelaskan di Tempat (O2), C3 Pink Bertingkat (O3). Dipilih untuk diuji; bisa berubah setelah concept test |
| **D17** | Bagaimana melaporkan komposisi partisipan? | ⚠️ **Perlu rapat** | Aktual 6 mahasiswa + 2 IRT + 0 remaja, bukan 3/3/2 seperti rencana. Rekomendasi: tulis apa adanya plus keterbatasan eksplisit. Jangan menyebut klaim segmen remaja |
| **D18** | Apakah klaim segmen remaja dihapus dari semua dokumen? | ⚠️ **Perlu rapat** | Karena 0 partisipan remaja, seluruh klaim soal 16–18 tahun harus gugur, termasuk kriteria partisipan concept test kalau tidak mau lagi merekrut remaja |
| **D19** | Anonimkan nama asli di transkrip P4/P7/P8 dan CSV | 🔄 Berjalan | Nama responden masih ada di `temuan/P4.txt`, `temuan/P7.txt`, `temuan/P8.txt`, dan kolom Partisipan `Hasil Kuisioner.csv`. Wajib dibereskan sebelum dikumpulkan |

### Catatan D7

`project3.md` (baris 177, 213, 216, 220, 256) dan `project4.md` (baris 77) memang memuat temuan feedback pembatalan. Itu tidak dihapus, hanya **tidak dinaikkan** menjadi problem space atau JTBD baru. Baris Design Critique di `project5.md` yang menyoroti dialog konfirmasi pembatalan **sah** dan tidak melanggar D7.

### Catatan D9

Urutan yang sudah memakai "Sisa Pertemuan": kartu di `project5.md` (narasi O1, O2, DP1.1, DP2.2), tabel PRInCiPleS (kolom Opportunity), label diagram, dan rancangan prototipe. Kutipan Project 04 tetap berbunyi "kuota" karena verbatim. Di `project6.md` Step 5, lembar variasi C2 menguji dua istilah pembanding sebagai kandidat, bukan istilah final: "Tiket Kelas" (v1) dan "Kuota Booking Kelas" (v2).

---

## Angka Acuan

### Baseline Maze (sebelum redesain)

| Kode | Task | Skor | n | Misclick | Waktu |
|---|---|---|---|---|---|
| T1 | Melihat kuota kelas | 4,7 | 10* | 47,1% | 98,7 s |
| T2 | Top-up | 5,0 | 8 | 32,4% | 52,7 s |
| T3 | Riwayat transaksi | 4,8 | 8 | 25,6% | 56,6 s |
| T4 | Daftar kelas | 5,0 | 7 | 21,4% | 47,6 s |
| T5 | Jadwal yang dibooking | 4,7 | 7 | 34,2% | 35,8 s |
| T6 | Batalkan kelas | 4,9 | 7 | 15,9% | 56,2 s |

Rata-rata tertimbang n = 47 → **4,84/5**. Kalau T1 dipakai 4,6, hasilnya 4,82 — jadi 4,6 salah.
Sumber: `pengujianAwal.md` Tabel 3.2 (kecuali T6 = 4,9 per D4; tabel menulis 4,8).

* **Perlu dicek:** tabel 3.2 menulis T1 "67% sangat mudah, 22% mudah, 11% biasa saja". Persentase itu hanya bisa dihasilkan **n=9**, bukan 10. Angka 4,84 tetap konsisten dengan bobot 10/8/8/7/7/7, jadi jangan ubah headline dulu — cocokkan n per task ke ekspor Maze asli sebelum mengutip n di dokumen baru.

### Pengujian baru (Maze, 8 partisipan)

Sumber: `temuan/Hasil Maze Usability Testing - Sheet1.csv`. Angka 6 partisipan diarsipkan di `temuan/Arsip Hasil Maze Usability Testing (6 partisipan).csv`.

| Task | Success | Skor | Misclick | Waktu |
|---|---|---|---|---|
| Cek jadwal dibooking | 100% | 5,0 | 18,5% | 12,3 s |
| Daftar kelas | 87,5% | 4,3 | 31,3% | 25,7 s |
| Riwayat top-up | 100% | 4,9 | 24,1% | 30,1 s |
| Top-up | 100% | 5,0 | 35,5% | 35,6 s |
| Lihat kuota | 100% | 4,4 | 32,8% | 43,8 s |
| Batalkan kelas | 100% | 4,5 | 24,7% | 42,0 s |

Rata-rata opinion scale = **4,67/5** (4,75 bila Task booking dikecualikan).

**Yang memburuk, jangan disembunyikan:**
- **Skor lihat kuota turun 4,7 → 4,4** — ini yang paling menonjol, padahal dulunya jadi andalan "membaik".
- Misclick booking naik 20,0% → **31,3%** dan durasinya memanjang 21,7 → 25,7 s.
- Misclick top-up tetap yang **tertinggi (35,5%)** dan durasinya memanjang 31,7 → 35,6 s.
- Booking masih gagal 12,5% (1 dari 8) karena dead-end prototipe (bukan salah pengguna).

**Yang membaik:** misclick jadwal 22,7% → 18,5%, misclick batal 27,1% → 24,7% dan waktunya 48,3 → 42,0 s, skor riwayat 4,8 → 4,9 dengan durasi 34,5 → 30,1 s.

### SUS (8 partisipan)

P1 95,0 · P2 67,5 · P3 92,5 · P4 72,5 · P5 70,0 · P6 67,5 · P7 65,0 · P8 92,5 → **rata-rata 77,8** (di atas patokan 68). **Tiga** partisipan (P2, P6, P7) di bawah 68. Rentang 65,0–95,0.

### Semantic differential

Pragmatic quality **5,9–6,3**; hedonic **4,0–5,5**. Dimensi "Inovatif Design" **4,0/7** (masih terendah), "Ketertarikan" turun ke 5,1. Gap pragmatic–hedonic inilah dasar Opportunity 3.

### Arti "kuota" dan konsekuensi pembatalan

- **7 dari 8 (87,5%)** salah mengartikan "kuota" sebagai batas peserta kelas. Hanya P3 yang benar, dan pemahamannya tidak stabil (di wawancara sempat salah juga). P4 bahkan interpretasinya bergeser dua kali: "jumlah maksimum orang-orang yang ikut kelasnya" lalu "kuota kayak mobile data yang bisa dipake dalam kelas".
- **5 dari 8 (62,5%)** tidak tahu atau menjawab "hangus" soal nasib pertemuan setelah pembatalan, padahal aturannya dikembalikan.

---

## Status Project

| Project | Status | Isi | Yang masih kurang |
|---|---|---|---|
| **01** Baseline & Predisposition | Selesai | Arah **Elevate**, 3 predisposition | Kuota masih 4,6; NIM Naufal `10302240007`; mojibake |
| **02** Problem Framing & Plan | Selesai | 4 problem framing, triangulasi, 8 partisipan direncanakan | NIM Aruna `103022430005`; jadwal tidak ada sesi P6; T0 tidak pernah dijalankan |
| **03** Design Research Report | 🟡 Selesai (data 8) | 5 fokus riset, SUS 77,8, perbandingan baseline | P7/P8 tertulis Mahasiswa (D17–D18); 4 gambar base64; referensi tidak sinkron; tanpa tabel mapping T1–T6 |
| **04** Insight & Opportunities | 🟡 Perlu penambahan | PD1–PD3, 5 problem space, 5 JTBD | PD2-I2 tidak masuk PS mana pun; JTBD #5 hanya menunjuk PS3; JTBD #3 menunjuk PS yang tidak ada |
| **05** Design Opportunities & Principles | 🟡 Selesai (docx + md) | 3 opportunity, PRInCiPleS (tabel + diagram), 6 prinsip, design critique, Value/Be-Goals | O3 masih DP2.x di docx dan md; O1 bertabrakan dengan DP1.1; kontribusi kosong; placeholder gambar contoh |
| **06** Concept Exploration | ✅ Selesai (docx + md) | 10 konsep, C1/C2/C3 terpilih (satu per opportunity), 30 panel variasi, pemetaan konsep ke insight, concept test plan | Gambar di `project6.md` masih placeholder `data:image/png;base64...` walau PNG asli ada di `gambar/`; encoding cp1252; `project6-clean.md` sudah tidak ada |

### Ringkasan isi tiap project

**Project 01 — Baseline.** Opinion scale 4,84/5, success rate 100% di baseline, item terlemah T1 (kuota). Arah **Elevate**: fungsi inti sudah baik, redesign fokus ke kualitas pengalaman.

**Project 02 — Problem Framing.** Empat fokus: terminologi kuota, navigasi awal & posisi login, akses fitur berulang, kualitas visual. Metode triangulasi: wawancara, walkthrough think-aloud, kuesioner.

**Project 03 — Design Research.** Lima fokus: tujuan & situasi pemakaian, pemaknaan "kuota", navigasi & hambatan, kesan visual, perbandingan baseline.

**Project 04 — Insight.** 3 predisposition → insight statements → 5 problem space → 5 JTBD.

**Project 05 — Opportunities.** Tiga opportunity terpilih:

| Kode | Opportunity | JTBD | Fokus | Prinsip |
|---|---|---|---|---|
| **O1** | Navigasi | #2 | Bottom navigation, satu jalur yang bisa ditebak | DP1.1, DP1.2 |
| **O2** | Terminologi & onboarding | #4 | Istilah jatah kelas, petunjuk bertahap, penjelasan kontekstual, Pusat Bantuan konsisten | DP2.1, DP2.2 |
| **O3** | Visual & hedonic | #5 | Variasi tone pink, hierarki, ilustrasi, micro-interaction | DP3.1, DP3.2 |

PD1 (fungsi inti sudah baik) **bukan** opportunity, melainkan guardrail: alur inti tidak diubah, SUS tidak boleh turun di bawah **77,8**.

**Project 06 — Concept Exploration.** Metode 10+10: design challenge → 10 eksplorasi konsep (1–3 navigasi, 4–7 istilah, 8–10 visual dan umpan balik) → pilih 3 konsep → elaborasi 10 variasi per konsep → pemetaan konsep ke insight → concept test plan. Tiga konsep terpilih: **C1 Empat Tab, Satu Jalur** (O1), **C2 Sisa Pertemuan, Dijelaskan di Tempat** (O2), **C3 Pink Bertingkat** (O3). Sketsa lo-fi digenerate dari `project6-sketsa.html`; PNG asli ada di `gambar/project6_concept_01–10.png` dan `gambar/project6_variasi_1–3.png`. Semua gambar berstatus low fidelity dan low effort, bukan desain final.

---

## Partisipan

**Data aktual (8 orang):**

| Kode | Profil | Sumber data |
|---|---|---|
| P1 | Mahasiswa 18–23 | Transkrip + Maze + Kuesioner |
| P2 | Ibu rumah tangga 30–50 | Kuesioner saja (satu-satunya tanpa transkrip) |
| P3 | Ibu rumah tangga 30–50 | Transkrip + Maze + Kuesioner |
| P4 | Mahasiswa 18–23 | Transkrip + Maze + Kuesioner |
| P5 | Mahasiswa 18–23 | Transkrip + Maze + Kuesioner |
| P6 | Mahasiswa 18–23 | Transkrip + Maze + Kuesioner |
| P7 | Mahasiswa 18–23 | Transkrip + Maze + Kuesioner |
| P8 | Mahasiswa 18–23 | Transkrip + Maze + Kuesioner |

**Komposisi aktual: 6 mahasiswa + 2 IRT + 0 remaja.** Rencana Project 02 (3 IRT, 3 mahasiswa, 2 remaja) **tidak tercapai** — persona utama IRT hanya 2 dari 8, dan segmen remaja kosong.

**7 transkrip** tersedia: P1 (dua berkas), P3, P4, P5, P6, P7, P8. Hanya P2 yang tidak memiliki transkrip - kutipan P2 berasal dari kuesioner terbuka, bukan wawancara. Jangan menulis "P2 mengatakan" seolah-olah wawancara.

**Status pengguna baru vs lama tidak diukur** (tidak ada pertanyaannya di kuesioner), jadi jangan mengklaim pembagian itu sebagai temuan.

**Peringatan B17:** transkrip P4, P7 dan P8 masih memuat **nama asli** responden, dan kolom Partisipan di `Hasil Kuisioner.csv` masih berbentuk "P1(Naufal)" dst. Anonimkan sebelum dokumen dikumpulkan.

---

## Inkonsistensi yang Masih Terbuka

Jangan dianggap sudah beres. Daftar ini untuk mencegah agen berikutnya "menemukan" hal yang sama berulang kali. Daftar lengkap 53 temuan (7 P0 + 25 P1 + 8 P2 Project 01–04, plus 13 temuan Project 05 — 4 sudah dibereskan) ada di `catatan-perbaikan-project1-5.md`; di bawah ini yang paling berdampak. Untuk Project 06 (di luar audit itu), sisa dua hal: gambar di `project6.md` masih placeholder `data:image/png;base64...` dan file masih cp1252.

### P0 — memblokir penilaian

| # | Lokasi | Masalah | Tindakan |
|---|---|---|---|
| 1 | `project3.md` | Menulis "8 partisipan" dan tabel P1–P8, padahal data 6 | ✅ **Sudah benar sekarang** — data memang 8 (P1–P8). Yang perlu diperbaiki justru profil P7/P8 yang ternyata Mahasiswa, bukan Remaja (lihat D17–D18) |
| 2 | `project3.md` | Tabel partisipan: P1 = IRT | Ganti jadi Mahasiswa (D2) |
| 3 | `project1.md`, `project2.md` | Baseline kuota masih **4,6** | Ganti ke 4,7 (D3) |
| 4 | `project3.md` | 4 placeholder `data:image/png;base64...` | Ganti `gambar/project3_image1–4.png` + caption |
| 5 | docx + md | Opportunity 3 memakai **DP2.1/DP2.2**, sama dengan O2 → nomor ganda | Ganti ke DP3.1/DP3.2 (D13) di docx, md, dan dua sel critique. **Masih terbuka** di `perbaikan/project5.md` |
| 6 | `project5.md` | O1 (navigasi) memakai DP1.1 "satu istilah, satu makna" (terminologi) dan paragraf 2 tentang istilah | Pindahkan bagian terminologi ke O2, atau ubah DP1.1 agar benar-benar soal jalur/judul yang bisa ditebak. **Masih terbuka — butuh keputusan tim** |

### P1 — kredibilitas dan konsistensi

| # | Lokasi | Masalah | Tindakan |
|---|---|---|---|
| 7 | `project1.md` | NIM Naufal `10302240007` | Ganti ke 103022400073 |
| 8 | `project2.md` | NIM Aruna `103022430005` | Ganti ke 103022430015 |
| 9 | `project2.md` | Jadwal melompat P5 → P7 | Tambah sesi P6 |
| 10 | `project3.md` | T0 tidak pernah dijalankan, tapi tetap dijanjikan | Nyatakan klaim navigasi awal bersandar pada baseline |
| 11 | `project3.md` | Sitasi Dykes/Cardello/Lavie tidak ada di daftar; 5 referensi tidak dikutip | Satukan daftar dan teks |
| 12 | `project3.md` | Lampiran secondary research kosong | Isi ringkasan 3–5 paper |
| 13 | `project3.md` | "23 poin di bawah rata-rata Excellent (100)" | ✅ Sudah diperbaiki di `perbaikan/project3.md`: 77,8 kategori Good, ±7,5 poin di bawah ambang 85,3 |
| 14 | `project3.md` | Tidak ada tabel mapping T1–T6 ↔ Task 1–6 Maze | Buat sekali, pakai konsisten (D6) |
| 15 | `project3.md` | Bias acquiescence P5 tidak diungkap | Tambah catatan keterbatasan (D12). Sudah diverifikasi: P7 dan P8 tidak menunjukkan pola itu, jadi P5 tetap satu-satunya |
| 16 | `project3.md` | Misclick top-up naik 32,4% → 38,5% tidak disebut | ✅ Sudah dicatat di `perbaikan/project3.md` (kini angkanya 35,5%) |
| 17 | `project3.md` | Pembatalan memburuk (4,9 → 4,5; 15,9% → 27,1%) tidak jadi temuan | ✅ Sudah diangkat di `perbaikan/project3.md` sebagai temuan prioritas, ditambah bukti baru 62,5% tidak tahu konsekuensi pembatalan |
| 18 | `project4.md` | PS1 hanya I1, I3, I4 — PD2-I2 tidak masuk PS mana pun | Tambahkan I2 ke PS1 |
| 19 | `project4.md` | PD3-I5 ada di PS4, tapi JTBD #5 hanya menunjuk PS3 | Tambahkan PS4 ke kolom Problem Space JTBD #5 |
| 20 | `project4.md` | JTBD #3 menunjuk "Transparansi feedback", PS itu tidak ada | Biarkan (D7), tapi jangan dipakai di Project 05 |
| 21 | `project4.md` | Kontribusi Rifky menyebut "memenuhi 8 orang" | Sesuaikan dengan D1 |
| 22 | `project4.md` | 2.1: "hanya P3 yang menjawab benar, padahal di wawancara P3 juga salah" — kata "padahal" terbalik | ✅ Sudah diperbaiki di `perbaikan/project4.md`: pemahaman P3 tidak stabil |
| 23 | `project4.md` | PD1-I1 mencampur 12,4 detik (jadwal) dengan top-up | ✅ Sudah diperbaiki di `perbaikan/project4.md`: klaim dipisah per task (jadwal 12,3 detik, top-up misclick 35,5%) |
| 24 | `project4.md` | PS5 merujuk I5 yang isinya gap hedonic, bukan konsistensi | Hapus I5 dari rujukan PS5 |
| 25 | `project5.md` | Design Critique belum punya baris untuk DP2.1/DP2.2 | Tambahkan 1–2 baris (onboarding, Pusat Bantuan). **Masih terbuka** |
| 26 | `project5.md` | Placeholder `data:image/png;base64...` di "Contoh Design Principles" | Hapus atau ganti gambar asli |
| 27 | `pengujianAwal.md` | Executive summary 6 partisipan, bagian 2.2 "lima orang", tabel P1–P5 | Samakan; pakai n per task |
| 28 | `pengujianAwal.md` | Misclick severity 48,2/32,8/27,8/24,3/35,5/8,8 vs tabel 47,1/32,4/25,6/21,4/34,2/15,9 | Pakai tabel 3.2 (D5); batal 8,8% paling mencurigakan |
| 29 | `temuan/Hasil Kuisioner.csv` | Nama asli menempel: "P1(Naufal)" dst | Anonimkan jadi P1–P6 |
| 30 | Semua | Mojibake (karakter rusak) pada em dash/tanda kutip | Perbaiki saat menyunting file terkait |

### P2 — kerapian file

| # | Lokasi | Masalah | Tindakan |
|---|---|---|---|
| 31 | `project3.md`, `project4.md`, `project6*.md` | Encoding cp1252, git menganggap binary | ✅ **Selesai** untuk `perbaikan/project3.md`, `project4.md`, `project6.md` — sudah UTF-8 dan NBSP dinormalkan |
| 32 | Semua `.md` | Judul pakai `**bold**`, bukan `# H1` | Seragamkan |
| 33 | `project2.md`, `project3.md` | Penomoran list "1." berulang | Ganti jadi 1., 2., 3. |
| 34 | Root | Belum ada `README.md` | Buat daftar file + status |
| 35 | Root | Draft (`temuan_project3.md`, `project4-insight-tiap-predisposition.md`) bercampur deliverable | Pindahkan ke `draft/` atau tandai arsip |

---

## Arah Desain (Elevate)

1. **Terminologi & IA** — "Sisa Pertemuan" (sementara, D9); "Sisa tempat: N orang" dipisah jelas; "Top Up" satu bentuk.
2. **Navigasi** — bottom navigation (Beranda, Kelas, Jadwal Saya, Profil); login/sign up di posisi lazim; hapus jalur ganda.
3. **Visual & hedonic** — pink tetap, tapi tone bervariasi, kontras lebih baik, tipografi hierarkis, ilustrasi, micro-interaction.
4. **Guardrail** — jangan ubah alur inti (daftar, top-up, batal) yang sudah 4,9–5,0; SUS tidak boleh turun di bawah 77,5.

---

## Artefak

| File | Isi |
|---|---|
| `pengujianAwal.md` | Laporan UAT Week 13 (baseline Maze) |
| `project1.md` – `project6.md` | Deliverable Project 01–06 |
| `project6-sketsa.html` | Generator sketsa lo-fi Project 06 (10 konsep + 3 lembar variasi) |
| `gambar/project6_concept_01–10.png` | Sketsa 10 konsep (Step 2) |
| `gambar/project6_variasi_1–3.png` | Lembar variasi 3 konsep terpilih (Step 5) |
| `catatan-perbaikan-project1-5.md` | Audit lengkap Project 01–05: 7 P0 / 25 P1 / 8 P2 + 13 temuan Project 05 (4 selesai) + log D1–D15 (diperluas 4 Nov 2026) |
| `project4-insight-tiap-predisposition.md` | Draf insight per predisposition, termasuk bagian emergent |
| `temuan/` | CSV Maze & kuesioner, transkrip P1/P3/P5/P6 |
| `gambar/principles-diagram.png` | Diagram PRInCiPleS 3 kolom (2×, siap tempel ke Word) |
| `principles-diagram.html` | Sumber diagram PRInCiPleS (kotak polos, tanpa JS) |
| `gambar/principles-diagram-concept.png` | Diagram 4 kolom PRInCiPleS + Concept (2×) |
| `principles-diagram-concept.html` | Sumber diagram 4 kolom (Predisposition, Insight, Opportunity, Concept) |
| `source/` | File `.docx` asli. Versi terkirim: `source/Project 5 - SKK.docx` dan `source/Project 6 - SKK.docx` |

### Format tabel PRInCiPleS

Tabel Predisposition → Insight → Opportunity di `project5.md` memakai **HTML table dengan `rowspan`** di dalam markdown, karena markdown biasa tidak bisa menggabung sel. Insight ditulis **verbatim** dari Project 04, tidak disingkat. Diagram boleh memakai label pendek.

Tabel pemetaan konsep di `project6.md` memakai markdown biasa (tanpa `rowspan`) dengan kolom tambahan **Concept**; teks Predisposition, Insight, dan Opportunity disalin verbatim dari `project5.md`. Diagram 4 kolomnya ada di `principles-diagram-concept.html` dan `gambar/principles-diagram-concept.png`.

### Format Design Principle

`DP<n>.<n> **Judul singkat.** Aplikasi Danta Yoga harus menawarkan …, sehingga …, (kebutuhan <Need>).`
Dua prinsip per opportunity. Judul memakai frasa pendek berbahasa Indonesia, bukan istilah teknis.

---

## Langkah Berikutnya

1. **Rapikan Project 05**: ganti nomor O3 jadi DP3.1/DP3.2 di docx + md, selesaikan tabrakan O1/DP1.1, isi kontribusi, tambah baris critique Opportunity 2, buang placeholder gambar contoh.
2. **Project 03**: ubah 8 → 6 (atau tandai P7–P8), perbaiki P1, ganti gambar, satukan referensi, tambah tabel mapping task.
3. **Project 01–02**: angka 4,6 → 4,7, NIM, jadwal P6.
4. **Project 04**: masukkan I2 ke PS1, PS4 ke JTBD #5, rapikan kalimat P3.
5. **Project 06 sudah terisi** (`project6.md`): sisa ganti placeholder `data:image/png;base64...` dengan `gambar/project6_concept_01–10.png` dan `gambar/project6_variasi_1–3.png`, lalu simpan ulang sebagai UTF-8.
6. ✅ ~~Kalau P7-P8 akhirnya diwawancarai: hitung ulang semua persentase, SUS, semantic differential, dan klaim "5 dari 6".~~ **Selesai 17 Nov 2026** — P7–P8 masuk, n=8, seluruh angka dihitung ulang. Lihat `perbaikan/PENJELASAN PERUBAHAN.md`.
7. Prototipe hi-fi berdasarkan O1-O3 dan DP1.1-DP3.2, lalu usability testing v2 dibandingkan baseline 4,84 dan SUS **77,8**.
8. **Rapat D17–D19** (komposisi segmen, klaim remaja, anonimkan nama) — lihat `perbaikan/PENJELASAN PERUBAHAN.md` bagian 4.
