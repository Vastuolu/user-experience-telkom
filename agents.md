# AGENTS.md - Danta Yoga Studio

Panduan kerja untuk agen AI yang membantu proyek ini. Baca dulu sebelum mengubah dokumen apa pun.

**Terakhir diperbarui:** 18 November 2026 (Project 07 selesai, concept test plan disesuaikan ke survei mandiri daring 54 butir, Gform siap dipakai).
**Urutan berlaku:** kalau isi file ini bertentangan dengan `catatan-perbaikan-project1-5.md` (27 Oktober 2026), **file ini yang menang**. Dokumen catatan itu menyimpan riwayat audit, bukan keputusan terkini.

## Overview

**Danta Yoga Studio** - prototipe aplikasi mobile pemesanan kelas yoga untuk Studio Danta Yoga.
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
3. **Partisipan: data 8 (P1-P8), tetapi tanpa segmen remaja.** P7-P8 sudah diwawancarai dan masuk kuesioner (21/10/2026), sehingga seluruh persentase memakai pembagi 8. **Perhatikan:** P7-P8 ternyata **Mahasiswa**, bukan Remaja seperti rencana Project 02. Komposisi aktual: 6 mahasiswa + 2 ibu rumah tangga + **0 remaja**. Jangan membuat klaim apa pun tentang segmen 16-18 tahun. Untuk concept test, partisipan direkrut segar (bukan P1-P8) karena P1-P8 sudah dikontaminasi penjelasan arti "kuota".
4. **Temuan emergent pembatalan: bukan opportunity, tapi boleh jadi kritik.** Jangan jadikan PD4, Problem Space baru, atau JTBD. Boleh muncul di Design Critique sebagai kritik desain lama, karena DP1.2 memang mencakup momen pembatalan (keputusan 4 Nov 2026). Jangan menaikkannya menjadi peluang baru tanpa rapat tim.
5. **Istilah "Sisa Pertemuan" belum final.** Statusnya rekomendasi yang sedang dipakai sementara (D9). Project 05, diagram, dan prototipe memakainya supaya tidak kosong. Kalau tim memilih istilah lain, ganti di **tiga tempat**: kartu di `project5.md` (O2 + DP2.2), label di `principles-diagram.html`, dan microcopy prototipe. "Kuota" hanya boleh muncul saat mengutip desain lama, kutipan partisipan, atau JTBD verbatim dari Project 04. Concept test menguji tiga kandidat istilah: "Sisa Pertemuan", "Tiket Kelas", dan "Kuota Booking Kelas".
6. **Angka desimal:** dokumen lama mencampur titik dan koma. Saat menulis baru, pakai koma (`83,3%`, `4,7`). Saat mengutip verbatim dari Project 04, pertahankan apa adanya.
7. **Penomoran design principle mengikuti nomor opportunity:** `DP<opportunity>.<nomor>`. O1 = DP1.1-DP1.2, O2 = DP2.1-DP2.2, O3 = DP3.1-DP3.2. Jangan memberi nomor DP2.x untuk opportunity ketiga (itu kesalahan lama yang sudah diperbaiki 28 Oktober 2026).
8. **Mengubah opportunity berarti mengubah empat tempat:** daftar opportunity, tabel PRInCiPleS, Design Critique, dan diagram. Jangan hanya mengedit satu bagian.
9. **Concept test memakai survei mandiri daring (unmoderated).** Instrumen: Google Form 54 butir (penomoran form 1-54). Tanpa Maze, tanpa SUS/UEQ, tanpa rekaman. Metrik perilaku (misclick, durasi) dan skor SUS/UEQ menjadi milik prototype testing setelah prototipe hi-fi jadi. Nomor butir di `project7.md` dan `project6.md` memakai penomoran form; pemetaan Code.gs ada di `Gform/PEMETAAN-NOMOR-BUTIR.md`.

---

## Keputusan & Status

Status **Final** = jangan dibuka lagi. **Berjalan** = masih dikerjakan. **Perlu rapat** = belum diputuskan.

| ID | Keputusan | Status | Konsekuensi |
|---|---|---|---|
| **D1** | Data 8 partisipan (P1-P8), tanpa remaja | Tuntas (17 Nov 2026) | P7-P8 masuk, n=8, seluruh perhitungan sudah diulang. P7-P8 ternyata Mahasiswa, bukan Remaja. Lihat D17 |
| **D2** | P1 = Mahasiswa, ikut data bukan rencana segmen | Final | Persona utama (IRT) hanya diwakili P2 dan P3 |
| **D3** | Baseline kuota **4,7** (bukan 4,6) | Final | Hanya 4,7 yang mereproduksi headline 4,84 |
| **D4** | Baseline pembatalan **4,9** | Final | `pengujianAwal.md` menulis 4,8; pakai 4,9 dan catat selisihnya |
| **D5** | Misclick baseline pakai **Tabel 3.2** `pengujianAwal.md` | Final | Bukan angka di narasi severity (48,2% vs 47,1%) |
| **D6** | Penomoran task **T1-T6** + tabel mapping ke Task Maze | Final | Tabel mapping belum ada di `project3.md`, masih harus dibuat |
| **D7** | Temuan emergent pembatalan **tidak** jadi opportunity/JTBD | Final | Boleh muncul sebagai kritik desain lama. JTBD #3 tetap tidak dipakai. **Perlu rapat ulang** karena buktinya kini 5 dari 8 (62,5%) |
| **D8** | Task booking dihitung + catatan eksklusi | Final | Skor kini 4,3 (bukan 4,2). Catatan eksklusi masih perlu (1 dari 8 drop-off karena dead-end prototipe) |
| **D9** | Istilah pengganti "kuota" = **"Sisa Pertemuan"** | Perlu rapat | Dipakai sementara di Project 05, diagram, dan prototipe. Concept test menguji 3 kandidat: Sisa Pertemuan, Tiket Kelas, Kuota Booking Kelas |
| **D10** | Metode dilaporkan **apa adanya** (daring + form) | Final | Jangan mengklaim bukti yang tidak ada |
| **D11** | **`.md`** jadi acuan, docx hasil ekspor | Final | |
| **D12** | Bias acquiescence P5 **diungkap** sebagai keterbatasan | Final | P5 tetap satu-satunya kasus. P7 dan P8 sudah dicek, tidak menunjukkan pola acquiescence |
| **D13** | Penomoran prinsip **DP<opportunity>.<n>** | Final | O3 sudah diubah ke DP3.x (28 Okt 2026) |
| **D14** | Diagram PRInCiPleS **sederhana**: kotak teks + panah | Final | Sumber `principles-diagram.html`, ekspor PNG 2x untuk Word |
| **D15** | Project 05 memakai **3 opportunity** | Final | O1 navigasi (#2), O2 terminologi & onboarding (#4), O3 visual (#5) |
| **D16** | Project 06 memilih **3 konsep**, satu per opportunity | Final | C1 Empat Tab (O1), C2 Dijelaskan di Tempat (O2), C3 Pink Bertingkat (O3) |
| **D17** | Komposisi partisipan dilaporkan apa adanya | Perlu rapat | Aktual 6 mahasiswa + 2 IRT + 0 remaja. Jangan klaim segmen remaja |
| **D18** | Klaim segmen remaja | Perlu rapat | Karena 0 partisipan remaja, klaim soal 16-18 gugur. Kriteria concept test boleh tetap menyebut remaja sebagai target |
| **D19** | Anonimkan nama asli responden | Berjalan | Nama masih ada di `temuan/P4.txt`, `temuan/P7.txt`, `temuan/P8.txt`, dan `Hasil Kuisioner.csv` |
| **D20** | Concept test memakai **survei mandiri daring (unmoderated)** | Final (18 Nov 2026) | 54 butir form (penomoran Google Form). Tanpa Maze/SUS/UEQ. Pengisian 20-25 menit. Alat ukur: micro-check istilah, skrining panel, concept screening, semantic differential, jawaban terbuka + voice note opsional |
| **D21** | Nomor butir di dokumen memakai **penomoran form (1-54)** | Final (18 Nov 2026) | Bukan penomoran Code.gs. Pemetaan di `Gform/PEMETAAN-NOMOR-BUTIR.md` |
| **D22** | Pemeriksa perhatian (attention check) **dihapus** dari form | Final (18 Nov 2026) | Tidak ada butir attention check. Kualitas data dijaga lewat butir wajib dan penguncian urutan |

### Catatan D7

`project3.md` dan `project4.md` memang memuat temuan feedback pembatalan. Itu tidak dihapus, hanya **tidak dinaikkan** menjadi problem space atau JTBD baru. Baris Design Critique di `project5.md` yang menyoroti dialog konfirmasi pembatalan **sah** dan tidak melanggar D7. Namun buktinya kini 62,5% (5 dari 8), jadi layak dibuka lagi di rapat.

### Catatan D9

Urutan yang sudah memakai "Sisa Pertemuan": kartu di `project5.md`, tabel PRInCiPleS, label diagram, dan rancangan prototipe. Kutipan Project 04 tetap berbunyi "kuota" karena verbatim. Concept test menguji tiga kandidat sebagai kandidat, bukan istilah final: "Sisa Pertemuan", "Tiket Kelas" (soal 7), dan "Kuota Booking Kelas" (soal 8). Pemilihan istilah di soal 10.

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

Rata-rata tertimbang n = 47 menjadi **4,84/5**. Kalau T1 dipakai 4,6, hasilnya 4,82, jadi 4,6 salah.
Sumber: `pengujianAwal.md` Tabel 3.2 (kecuali T6 = 4,9 per D4; tabel menulis 4,8).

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
- **Skor lihat kuota turun 4,7 menjadi 4,4.** Ini perubahan paling menonjol.
- Misclick booking naik 20,0% menjadi **31,3%** dan durasinya memanjang.
- Misclick top-up tetap **tertinggi (35,5%)**.
- Booking masih gagal 12,5% karena dead-end prototipe (bukan salah pengguna).

**Yang membaik:** misclick jadwal 18,5%, misclick batal 24,7% dan waktunya 42,0 s, skor riwayat 4,9 dengan durasi 30,1 s.

### SUS (8 partisipan)

P1 95,0 - P2 67,5 - P3 92,5 - P4 72,5 - P5 70,0 - P6 67,5 - P7 65,0 - P8 92,5, rata-rata **77,8** (di atas patokan 68). **Tiga** partisipan (P2, P6, P7) di bawah 68. Rentang 65,0-95,0.

### Semantic differential

Pragmatic quality **5,9-6,3**; hedonic **4,0-5,5**. Dimensi "Inovatif Design" **4,0/7** (masih terendah), "Ketertarikan" turun ke 5,1. Gap pragmatic-hedonic inilah dasar Opportunity 3.

### Arti "kuota" dan konsekuensi pembatalan

- **7 dari 8 (87,5%)** salah mengartikan "kuota" sebagai batas peserta kelas. Hanya P3 yang benar, dan pemahamannya tidak stabil. P4 interpretasinya bergeser dua kali.
- **5 dari 8 (62,5%)** tidak tahu atau menjawab "hangus" soal nasib pertemuan setelah pembatalan, padahal aturannya dikembalikan.

---

## Status Project

| Project | Status | Isi | Yang masih kurang |
|---|---|---|---|
| **01** Baseline & Predisposition | Selesai | Arah **Elevate**, 3 predisposition | NIM, mojibake, angka 4,6 |
| **02** Problem Framing & Plan | Selesai | 4 problem framing, triangulasi | NIM, jadwal P6, T0 tidak dijalankan |
| **03** Design Research Report | Perlu revisi | 5 fokus riset, SUS 77,8, baseline | P7/P8 Mahasiswa (D17-D18), gambar base64, referensi, tabel mapping T1-T6 |
| **04** Insight & Opportunities | Perlu penambahan | PD1-PD3, 5 problem space, 5 JTBD | PD2-I2 tidak masuk PS, JTBD #5 hanya PS3, JTBD #3 tidak ada PS |
| **05** Design Opportunities & Principles | Perlu sinkron | 3 opportunity, PRInCiPleS, 6 prinsip, design critique, Value/Be-Goals | O3 masih DP2.x di docx/md, O1 bertabrakan DP1.1, kontribusi, critique O2, placeholder gambar |
| **06** Concept Exploration | Selesai (docx + md) | 10 konsep, C1/C2/C3, 30 panel variasi, pemetaan, **concept test plan (survei mandiri daring, 54 butir)** | Sisa: sinkron ke `perbaikan/project6.md` |
| **07** Concept Test Report | Selesai (rencana siap jalankan) | Latar belakang, asumsi, PRInCiPleS, target peningkatan, metode survei mandiri daring 54 butir, alat ukur & metrics, task/skenario, artefak, partisipan, kerangka temuan & rekomendasi | **Temuan, rekomendasi, kutipan: menunggu pelaksanaan** |

### Ringkasan isi tiap project

**Project 01 - Baseline.** Opinion scale 4,84/5, success rate 100%, item terlemah T1 (kuota). Arah **Elevate**.

**Project 02 - Problem Framing.** Empat fokus: terminologi kuota, navigasi awal & posisi login, akses fitur berulang, kualitas visual.

**Project 03 - Design Research.** Lima fokus: tujuan & situasi pemakaian, pemaknaan "kuota", navigasi & hambatan, kesan visual, perbandingan baseline. Data 8 partisipan, SUS 77,8.

**Project 04 - Insight.** 3 predisposition -> insight statements -> 5 problem space -> 5 JTBD.

**Project 05 - Opportunities.** Tiga opportunity:

| Kode | Opportunity | JTBD | Fokus | Prinsip |
|---|---|---|---|---|
| **O1** | Navigasi | #2 | Bottom navigation, satu jalur | DP1.1, DP1.2 |
| **O2** | Terminologi & onboarding | #4 | Istilah jatah kelas, penjelasan kontekstual | DP2.1, DP2.2 |
| **O3** | Visual & hedonic | #5 | Variasi tone pink, hierarki, ilustrasi | DP3.1, DP3.2 |

PD1 (fungsi inti sudah baik) **bukan** opportunity, melainkan guardrail: alur inti tidak diubah, SUS tidak boleh turun di bawah **77,8**.

**Project 06 - Concept Exploration.** Metode 10+10. Tiga konsep terpilih: **C1 Empat Tab, Satu Jalur** (O1), **C2 Sisa Pertemuan, Dijelaskan di Tempat** (O2), **C3 Pink Bertingkat** (O3). Concept test plan memakai survei mandiri daring 54 butir.

**Project 07 - Concept Test Report.** Laporan rencana pengujian konsep. Metode: survei mandiri daring (unmoderated) lewat Google Form 54 butir, 20-25 menit, tanpa Maze/SUS/UEQ. Alat ukur: micro-check istilah (soal 5-11), skrining panel (soal 13-30), concept screening (soal 31-46), semantic differential (soal 47-51), jawaban terbuka (soal 52-54). Threshold: minimal 6/8 benar untuk istilah, minimal 5/8 menebak jalur C1, rata-rata minimal 4/5 "menjawab masalah" + top-box minimal 5/8. GForm sudah dibuat (lihat `Gform/`). Temuan, rekomendasi, dan kutipan diisi setelah pelaksanaan.

---

## Partisipan

**Data aktual pengujian sebelumnya (8 orang):**

| Kode | Profil | Sumber data |
|---|---|---|
| P1 | Mahasiswa 18-23 | Transkrip + Maze + Kuesioner |
| P2 | Ibu rumah tangga 30-50 | Kuesioner saja (satu-satunya tanpa transkrip) |
| P3 | Ibu rumah tangga 30-50 | Transkrip + Maze + Kuesioner |
| P4 | Mahasiswa 18-23 | Transkrip + Maze + Kuesioner |
| P5 | Mahasiswa 18-23 | Transkrip + Maze + Kuesioner |
| P6 | Mahasiswa 18-23 | Transkrip + Maze + Kuesioner |
| P7 | Mahasiswa 18-23 | Transkrip + Maze + Kuesioner |
| P8 | Mahasiswa 18-23 | Transkrip + Maze + Kuesioner |

**Komposisi aktual: 6 mahasiswa + 2 IRT + 0 remaja.** Rencana Project 02 (3 IRT, 3 mahasiswa, 2 remaja) **tidak tercapai**. Persona utama IRT hanya 2 dari 8, dan segmen remaja kosong.

**7 transkrip** tersedia: P1 (dua berkas), P3, P4, P5, P6, P7, P8. Hanya P2 yang tidak memiliki transkrip. Kutipan P2 berasal dari kuesioner terbuka, bukan wawancara.

**Concept test memakai partisipan segar** (kode P001-P008), bukan P1-P8. Alasan: P1-P8 sudah dikontaminasi penjelasan arti "kuota" di sesi sebelumnya. Target komposisi concept test: 2-4 IRT, 6-8 mahasiswa, 2-4 remaja (total 8, minimal 6).

**Status pengguna baru vs lama tidak diukur** (tidak ada pertanyaannya di kuesioner). Jangan mengklaim pembagian itu sebagai temuan.

**Peringatan D19:** transkrip P4, P7, P8 masih memuat **nama asli** responden, dan kolom Partisipan di `Hasil Kuisioner.csv` masih berbentuk "P1(Naufal)" dst. Anonimkan sebelum dokumen dikumpulkan.

---

## Inkonsistensi yang Masih Terbuka

Jangan dianggap sudah beres. Daftar lengkap ada di `catatan-perbaikan-project1-5.md` dan `perbaikan/PENJELASAN PERUBAHAN.md`. Di bawah ini yang paling berdampak.

### P0 - memblokir penilaian

| # | Lokasi | Masalah | Tindakan |
|---|---|---|---|
| 1 | `project3.md` | Tabel partisipan P1 = IRT | Ganti jadi Mahasiswa (D2) |
| 2 | `project1.md`, `project2.md` | Baseline kuota masih **4,6** | Ganti ke 4,7 (D3) |
| 3 | `project3.md` | 4 placeholder `data:image/png;base64...` | Ganti `gambar/project3_image1-4.png` + caption |
| 4 | docx + md | O3 memakai **DP2.1/DP2.2** | Ganti ke DP3.1/DP3.2 (D13) |
| 5 | `project5.md` | O1 memakai DP1.1 terminologi, bukan navigasi | Pindahkan ke O2 atau ubah DP1.1 |
| 6 | `perbaikan/project5.md` | E3/E4 masih terbuka (tabrakan O1/DP1.1, target O1 sebut Stimulation) | Selesaikan sebelum ekspor ulang |

### P1 - kredibilitas dan konsistensi

| # | Lokasi | Masalah | Tindakan |
|---|---|---|---|
| 7 | `project1.md` | NIM Naufal `10302240007` | Ganti ke 103022400073 |
| 8 | `project2.md` | NIM Aruna `103022430005` | Ganti ke 103022430015 |
| 9 | `project2.md` | Jadwal melompat P5 ke P7 | Tambah sesi P6 |
| 10 | `project3.md` | T0 tidak pernah dijalankan | Nyatakan klaim bersandar baseline |
| 11 | `project3.md` | Sitasi tidak sinkron | Satukan daftar dan teks |
| 12 | `project3.md` | Lampiran secondary research kosong | Isi ringkasan 3-5 paper |
| 13 | `project3.md` | "23 poin di bawah Excellent" | Sudah diperbaiki di `perbaikan/project3.md` |
| 14 | `project3.md` | Tanpa tabel mapping T1-T6 | Buat sekali, pakai konsisten (D6) |
| 15 | `project3.md` | Bias acquiescence P5 | Tambah catatan (D12) |
| 16 | `project4.md` | PD2-I2 tidak masuk PS | Tambahkan I2 ke PS1 |
| 17 | `project4.md` | JTBD #5 hanya menunjuk PS3 | Tambahkan PS4 ke JTBD #5 |
| 18 | `project4.md` | PS5 merujuk I5 | Hapus I5 dari PS5 |
| 19 | `project5.md` | Design Critique belum ada baris DP2.1/DP2.2 | Tambahkan 1-2 baris |
| 20 | `project5.md` | Placeholder gambar contoh | Hapus atau ganti |
| 21 | `pengujianAwal.md` | Executive summary vs tabel tidak sinkron | Samakan |
| 22 | `pengujianAwal.md` | Misclick severity vs tabel 3.2 | Pakai tabel 3.2 (D5) |
| 23 | `temuan/Hasil Kuisioner.csv` | Nama asli menempel | Anonimkan (D19) |
| 24 | Semua | Mojibake pada em dash/tanda kutip | Perbaiki saat menyunting |

### P2 - kerapian file

| # | Lokasi | Masalah | Tindakan |
|---|---|---|---|
| 25 | `project3.md`, `project4.md` | Encoding cp1252 | Simpan ulang UTF-8 |
| 26 | Semua `.md` | Judul `**bold**`, bukan `# H1` | Seragamkan |
| 27 | `project2.md`, `project3.md` | Penomoran list "1." berulang | Ganti jadi 1., 2., 3. |
| 28 | Root | Belum ada `README.md` | Buat daftar file + status |
| 29 | Root | Draft bercampur deliverable | Pindahkan ke `draft/` |
| 30 | `perbaikan/` | Concept Test Plan masih versi termoderasi | Sudah disinkronkan ke survei mandiri daring (18 Nov 2026) |

---

## Arah Desain (Elevate)

1. **Terminologi & IA** - "Sisa Pertemuan" (sementara, D9); "Sisa tempat: N orang" dipisah jelas; "Top Up" satu bentuk. Concept test menguji 3 kandidat istilah.
2. **Navigasi** - bottom navigation (Beranda, Kelas, Jadwal Saya, Profil); login/sign up di posisi lazim; hapus jalur ganda. Dikonfirmasi langsung oleh P7: "menu nya jdi di bawah, bukan di atas".
3. **Visual & hedonic** - pink tetap, tapi tone bervariasi, kontras lebih baik, tipografi hierarkis, ilustrasi, micro-interaction. Homepage C3 sudah didesain ulang di Figma (frame `1373:885`).
4. **Guardrail** - jangan ubah alur inti (daftar, top-up, batal) yang sudah 4,9-5,0; SUS tidak boleh turun di bawah 77,8.

---

## Artefak

| File / Folder | Isi |
|---|---|
| `pengujianAwal.md` | Laporan UAT Week 13 (baseline Maze) |
| `project1.md` - `project7.md` | Deliverable Project 01-07 |
| `project6-sketsa.html` | Generator sketsa lo-fi Project 06 (10 konsep + 3 lembar variasi) |
| `gambar/project6_concept_01-10.png` | Sketsa 10 konsep (Step 2) |
| `gambar/project6_variasi_1-3.png` | Lembar variasi 3 konsep terpilih (Step 5) |
| `gambar/variasi/c1/`, `c2/`, `c3/` | 30 file panel variasi terpisah (v1-v10 per konsep), hasil crop dari lembar variasi |
| `gambar/versi-lama/` | Tangkapan layar desain lama dari Figma: `profil.png`, `homepage.png` |
| `gambar/principles-diagram.png` | Diagram PRInCiPleS 3 kolom (2x) |
| `gambar/principles-diagram-concept.png` | Diagram 4 kolom PRInCiPleS + Concept (2x) |
| `principles-diagram.html` | Sumber diagram PRInCiPleS |
| `principles-diagram-concept.html` | Sumber diagram 4 kolom |
| `catatan-perbaikan-project1-5.md` | Audit lengkap Project 01-05 |
| `perbaikan/` | Salinan file root yang sudah diperbarui ke n=8 + `PENJELASAN PERUBAHAN.md` |
| `draft/` | Draf konsep dan simulasi |
| `simulasi-gform.html` | Mockup Google Form (referensi tampilan, bukan form final) |
| `simulasi-sesi.html` | Visualisasi 5 adegan sesi |
| `temuan/` | CSV Maze & kuesioner (n=8), 7 transkrip (P1 x2, P3-P8) |
| `source/` | File `.docx` asli |
| **`Gform/Code.gs`** | Skrip generator Google Form (8 bagian, 54 butir form) |
| **`Gform/PANDUAN.md`** | Panduan menjalankan skrip Code.gs |
| **`Gform/PEMETAAN-GAMBAR.md`** | 21 kunci gambar stimulus ke file di `stimulus/` |
| **`Gform/PEMETAAN-NOMOR-BUTIR.md`** | Pemetaan Code.gs (1-35) ke form auto-number (1-54) ke parameter analisis |
| **`Gform/stimulus/`** | 21 file PNG stimulus siap unggah ke Google Drive |
| **`Gform/Concept Test - Danta Yoga Studio - Google Formulir.pdf`** | Form final (38 halaman, 54 butir bernomor) |
| **`Gform/Concept Test - Danta Yoga Studio (Jawaban) - Form Responses 1.csv`** | CSV respons form (masih kosong) |
| **`Gform/DUMMY-DATA-PERSEBARAN.csv`** | Dummy data 8 responden untuk simulasi analisis |

### Format tabel PRInCiPleS

Tabel Predisposition -> Insight -> Opportunity di `project5.md` memakai **HTML table dengan `rowspan`** di dalam markdown. Insight ditulis **verbatim** dari Project 04.

Tabel pemetaan konsep di `project6.md` memakai markdown biasa dengan kolom **Concept**; teks disalin verbatim dari `project5.md`. Diagram 4 kolom: `principles-diagram-concept.html` dan `gambar/principles-diagram-concept.png`.

### Format Design Principle

`DP<n>.<n> **Judul singkat.** Aplikasi Danta Yoga harus menawarkan ..., sehingga ..., (kebutuhan <Need>).`
Dua prinsip per opportunity. Judul memakai frasa pendek berbahasa Indonesia.

---

## Langkah Berikutnya

1. **Project 07: jalankan 8 sesi concept test.** Form sudah dibuat (`Gform/`), stimulus siap, dummy data tersedia untuk latihan analisis. Target: 8 responden segar (P001-P008). Isi kolom Temuan, Rekomendasi, dan Kutipan di `project7.md` setelah data masuk.
2. **Rapikan Project 05**: ganti nomor O3 jadi DP3.1/DP3.2, selesaikan tabrakan O1/DP1.1 (E3), target O1 sebut Autonomy/Competence (E4), isi kontribusi, tambah baris critique O2, buang placeholder gambar.
3. **Project 03**: perbaiki gambar, referensi, tabel mapping T1-T6, catatan keterbatasan (D12 acquiescence, D17 komposisi segmen).
4. **Project 01-02**: angka 4,6 ke 4,7, NIM, jadwal P6.
5. **Project 04**: I2 ke PS1, PS4 ke JTBD #5, rapikan kalimat P3.
6. **Sinkronkan `perbaikan/`**: salin `project7.md` dan `project6.md` terbaru ke `perbaikan/` setelah disetujui.
7. **Anonimkan nama responden** (D19) di `temuan/P4.txt`, `temuan/P7.txt`, `temuan/P8.txt`, dan `Hasil Kuisioner.csv`.
8. **Rapat D7, D17-D19** (komposisi segmen, klaim remaja, anonimkan, dan bukti pembatalan 62,5%).
9. **Prototipe hi-fi** berdasarkan O1-O3 dan DP1.1-DP3.2, lalu usability testing v2 dibandingkan baseline 4,84 dan SUS 77,8.
