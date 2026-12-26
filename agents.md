# AGENTS.md - Danta Yoga Studio

Panduan kerja untuk agen AI yang membantu proyek ini. Baca dulu sebelum mengubah dokumen apa pun.

**Terakhir diperbarui:** 21 Desember 2026 (Project 11 selesai diisi: Prototype Interaktif 13 baris Hero-Flow/Fitur Kunci beserta tautan Figma, Perbandingan Fitur Kunci desain lama vs prototipe baru, Checklist Kesiapan Prototype tercentang, Test Plan lengkap dengan tautan Maze dan dua Google Form, kontribusi 25% tiap anggota. Sisa: kolom Screenshot/Link di md masih `_(menyusul)_` karena gambar ada di docx, lembar panduan sesi banding desain menyusul, dan Project 10 masih menyisakan pembedaan kontribusi Joanne/Aruna serta microcopy gambar hero flow).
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
5. **Istilah final pengganti "kuota" = "Tiket Kelas" (D23).** Diputuskan di Project 08 dari hasil concept test: "Sisa Pertemuan" dan "Tiket Kelas" sama-sama dipahami 7 dari 8 responden, lalu dipilih lewat suara preferensi 3-0. "Sisa Pertemuan" sekarang berstatus kandidat historis, bukan istilah kerja. Kalau istilah ini berubah lagi, ganti di **empat tempat**: kartu `project5.md` (O2 + DP2.2), label diagram, microcopy prototipe/Figma, dan daftar istilah tunggal. "Kuota" hanya boleh muncul saat mengutip desain lama, kutipan partisipan, atau JTBD verbatim dari Project 04.
6. **Angka desimal:** dokumen lama mencampur titik dan koma. Saat menulis baru, pakai koma (`83,3%`, `4,7`). Saat mengutip verbatim dari Project 04, pertahankan apa adanya.
7. **Penomoran design principle mengikuti nomor opportunity:** `DP<opportunity>.<nomor>`. O1 = DP1.1-DP1.2, O2 = DP2.1-DP2.2, O3 = DP3.1-DP3.2. Jangan memberi nomor DP2.x untuk opportunity ketiga (itu kesalahan lama yang sudah diperbaiki 28 Oktober 2026).
8. **Mengubah opportunity berarti mengubah empat tempat:** daftar opportunity, tabel PRInCiPleS, Design Critique, dan diagram. Jangan hanya mengedit satu bagian.
9. **Concept test memakai survei mandiri daring (unmoderated).** Instrumen: Google Form 54 butir (penomoran form 1-54). Tanpa Maze, tanpa SUS/UEQ, tanpa rekaman. Metrik perilaku (misclick, durasi) dan skor SUS/UEQ menjadi milik prototype testing setelah prototipe hi-fi jadi. Nomor butir di `project7.md` dan `project6.md` memakai penomoran form; pemetaan Code.gs ada di `Gform/PEMETAAN-NOMOR-BUTIR.md`.
10. **Batasan Project 09 mengikat.** Paket pertemuan (bukan membership), pembayaran hanya QRIS dan Virtual Account, jadwal dan instruktur ditangani manual admin, prototipe tanpa backend, logo teratai dan warna pink wajib. Menambah fitur di luar itu (split payment, paylater, reschedule mandiri, chat instruktur) berarti keluar lingkup.
11. **Satu daftar istilah untuk semua mockup.** Semua layar memakai "Tiket Kelas" dan "Sisa tempat: X orang". Label lama seperti "KUOTA KELAS KAMU", "ticket aktif", dan "Sisa slot" tidak boleh muncul lagi di frame Figma.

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
| **D9** | Istilah pengganti "kuota" = **"Sisa Pertemuan"** | Ditutup oleh D23 | Statusnya dulu istilah kerja sementara. Concept test menguji 3 kandidat: Sisa Pertemuan, Tiket Kelas, Kuota Booking Kelas. Hasilnya "Sisa Pertemuan" tidak dipilih, istilah final pindah ke D23 |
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
| **D23** | Istilah final pengganti "kuota" = **"Tiket Kelas"** | Final (Project 08) | Menutup D9. "Sisa Pertemuan" dan "Tiket Kelas" sama-sama dipahami 7 dari 8, lalu "Tiket Kelas" menang suara preferensi 3-0. Ganti di kartu `project5.md`, label diagram, microcopy prototipe/Figma, dan daftar istilah tunggal |
| **D24** | Butir konsolidasi **PR04 dipecah** | Final (Project 08) | Keadaan sisa tiket nol dan perilaku masuk dari notifikasi melekat ke PR01; empty state, tombol pembayaran memproses, dan layar konfirmasi melekat ke PR03. Tabel rekomendasi `project8.md` jadi tiga poin |
| **D25** | **Batasan Project 09 mengikat** (B1-B3, T1-T3, D1-D3) | Final (Project 09) | Paket pertemuan bukan membership; pembayaran hanya QRIS dan Virtual Account; jadwal dan instruktur manual admin; prototipe tanpa backend; logo teratai dan pink wajib; layar 360-390 px |
| **D26** | Prototipe **Figma statis tanpa backend**, data contoh wajib diberi penanda | Final (Project 09) | Keadaan wajib sebelum uji hi-fi: tiket nol, halaman kosong, pembayaran memproses, konfirmasi, dan gagal pembayaran |
| **D27** | Tombol **"Pesan Lagi dgn Coach Ini"** diubah perannya | Final (Project 09) | Bukan pemesanan langsung, melainkan pintasan filter tab Kelas berdasarkan nama instruktur, dengan keadaan cadangan bila instruktur belum punya jadwal |
| **D28** | **Satu daftar istilah** untuk semua mockup | Berjalan | Semua layar memakai "Tiket Kelas" dan "Sisa tempat: X orang". Label lama "KUOTA KELAS KAMU", "ticket aktif", dan "Sisa slot" masih ada di frame Figma dan harus dibersihkan |
| **D29** | **Scope final prototipe** (Project 10): 14 fitur F01-F14 masuk, 5 fitur ideal tidak | Final (Project 10) | Hero-Flow memakai **Full App Flow (Happy Path)**. F01-F14 lanjut ke Project 11-12 dengan urutan prioritas (navigasi -> alur daftar & konfirmasi -> riwayat -> transaksi); alur inti tetap (PD1) dan SUS >= 77,8. Fitur ideal (data real-time API, panel admin, reschedule/chat, split payment, push notification) gugur karena B2, B3, T1, T3 |
| **D30** | **Test Plan Project 11**: moderated usability testing lewat Maze + Google Form, ditambah Sesi Banding Desain setelah skor utama | Final (Project 11) | 8 partisipan segar (2 x 4 anggota, komposisi 6 mahasiswa + 2 IRT), 6 task T1-T6 urutan baseline, Google Form memuat SUS, semantic differential, comprehension check, pertanyaan terbuka, dan bagian Sesi Banding Desain. Alat ukur utama SUS, UEQ tidak dipakai agar apple-to-apple dengan baseline 77,8. Sesi Banding Desain (10-15 menit) bersifat komparatif eksploratif dan tidak mengubah skor utama |

### Catatan D7

`project3.md` dan `project4.md` memang memuat temuan feedback pembatalan. Itu tidak dihapus, hanya **tidak dinaikkan** menjadi problem space atau JTBD baru. Baris Design Critique di `project5.md` yang menyoroti dialog konfirmasi pembatalan **sah** dan tidak melanggar D7. Namun buktinya kini 62,5% (5 dari 8), jadi layak dibuka lagi di rapat.

### Catatan D9

Urutan yang memakai "Sisa Pertemuan": kartu di `project5.md`, tabel PRInCiPleS, label diagram, dan rancangan lama prototipe. Kutipan Project 04 tetap berbunyi "kuota" karena verbatim. Concept test menguji tiga kandidat: "Sisa Pertemuan", "Tiket Kelas" (soal 7), dan "Kuota Booking Kelas" (soal 8). Pemilihan istilah di soal 10. Hasilnya ditetapkan di D23.

### Catatan D23

Dasar pemilihan: "Sisa Pertemuan" dan "Tiket Kelas" sama-sama dipahami 7 dari 8 responden (87,5% benar, 0 salah arti kapasitas), dan satu-satunya yang meleset pada keduanya hanya P003, sehingga pemahamannya setara. Karena itu keputusan memakai suara preferensi sebagai pemecah seri: "Tiket Kelas" 3 suara (P002, P004, P008) berbanding 0 suara untuk "Sisa Pertemuan". Kandidat paling disukai, "Kuota Booking Kelas" dengan 5 suara, gugur karena pemahamannya hanya 4 dari 8 dan memicu makna kapasitas kelas. Batasan B1 Project 09 memperkuat pilihan ini.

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

### Concept test (Project 07, 8 responden segar P001-P008)

Sumber: `temuan/Concept Test - Danta Yoga Studio (Jawaban) - Form Responses 1.csv` (8 baris, 18 Nov 2026). Komposisi: 6 mahasiswa, 2 ibu rumah tangga, 0 remaja.

| Ukuran | Hasil |
|---|---|
| Pemahaman "kuota" lama | 7 dari 8 (87,5%) benar, 0 memakai makna "batas peserta" |
| Pemahaman "Sisa Pertemuan" | 7 dari 8 (87,5%) benar, 0 makna kapasitas |
| Pemahaman "Tiket Kelas" | 7 dari 8 (87,5%) benar, 0 makna kapasitas |
| Pemahaman "Kuota Booking Kelas" | 4 dari 8 (50%) benar, 1 responden (P006) membacanya sebagai kapasitas kelas |
| Pemahaman "Sisa tempat" | 8 dari 8 (100%) benar dan bisa membedakannya |
| Preferensi istilah | Kuota Booking Kelas 5, Tiket Kelas 3, Sisa Pertemuan 0 |
| Screening C1 (menarik/menjawab/kredibel/berbeda) | 4,5 / 4,4 / 4,6 / 2,9; top-box 7 Ya, 1 Ragu |
| Screening C2 | 4,5 / 4,5 / 4,8 / 3,4; top-box 8 Ya |
| Screening C3 | 5,0 / 4,5 / 4,1 / 3,6; top-box 8 Ya |
| Semantic differential sketsa (1-7) | 6,0 / 6,1 / 6,3 / 5,0 / 6,4 |
| Panel kunci | kartu hero 8-0, pil pink 8-0, lima tab 6-1-1, state 0 selaras 6 dari 8, pola titik 6 keluhan (P003 3x, P005 3x) |

**Temuan yang membalik ekspektasi:** replikasi soal "kuota" lama tidak mengulang temuan 87,5% salah arti. Pada sampel ini 7 dari 8 justru benar. Dicatat sebagai keterbatasan, karena sampel dan konteksnya berbeda dari sesi Maze.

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
| **07** Concept Test Report | Selesai | Latar belakang, metode survei mandiri daring 54 butir, temuan 8 respons, rekomendasi, kutipan | Bersih-bersih teknis (encoding, gambar) |
| **08** Concept Refinement | Selesai isi, gambar menyusul | Tiga poin rekomendasi (PR01-PR03), state before-after per PR dengan 6 slot gambar, penyesuaian batasan, traceability, kontribusi terisi 25% | Tempel 6 gambar State Before/After; rapikan tabel traceability; penomoran Ringkasan; tautan Figma |
| **09** Batasan Bisnis, Teknis & Desain | Selesai isi | B1-B3, T1-T3, D1-D3, 9 baris perubahan konsep, validasi selaras opportunity, tautan Figma | Kontribusi kosong, encoding cp1252, label mockup masih campur |
| **10** Hero-Flow, Design Spec & Effort | Selesai isi | Hero-Flow Full App Flow (Happy Path), Design Specification 14 fitur (F01-F14), Perbandingan fitur ideal vs realistis, Ringkasan keputusan final + aksesibilitas | Kontribusi Joanne & Aruna sama-sama tertulis "Design Specification & Effort"; gambar hero flow belum disamakan microcopy-nya (D28) |
| **11** Prototype Interaktif & Test Plan | Selesai isi | Prototype Interaktif 13 baris Hero-Flow/Fitur Kunci + tautan Figma node 1465-885, Perbandingan Fitur Kunci 13 baris, Checklist Kesiapan Prototype tercentang, Test Plan (Focus & Scope, Metode & Alat Ukur, Rencana Partisipan, Strategi Pengujian, Lingkungan Pengujian, tautan Maze + Google Form Usability Test & Sesi Banding), kontribusi 25% tiap anggota | Kolom Screenshot/Link Desain Lama dan Prototype Baru di md masih `_(menyusul)_` (25 gambar ada di docx), lembar panduan sesi banding desain menyusul |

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

**Project 07 - Concept Test Report.** Selesai. Survei mandiri daring lewat Google Form 54 butir diikuti 8 responden segar (P001-P008: 6 mahasiswa, 2 IRT, 0 remaja). Hasil utama: "Sisa Pertemuan" dan "Tiket Kelas" sama-sama dipahami 7 dari 8 (87,5%), "Kuota Booking Kelas" hanya 4 dari 8 (50%) meski paling disukai; kartu hero 8-0 dan pil pink 8-0; susunan lima tab menang 6-1-1; state 0 selaras 6 dari 8; keluhan pola titik 6 kali (P003 dan P005 masing-masing 3). Rekomendasi: C1 revisi variasi, C2 lanjutkan, C3 revisi variasi. Detail di `project7.md`.

**Project 08 - Concept Refinement.** Selesai isi. Tiga poin rekomendasi: PR01 Lima Tab Satu Jalur, PR02 "Tiket Kelas" Dijelaskan Berlapis, PR03 Pink Bertingkat Bersih. Butir konsolidasi lama (PR04) dipecah ke PR01 (state 0 tiket, deep link notifikasi) dan PR03 (empty state, tombol pembayaran memproses, layar konfirmasi). Istilah final "Tiket Kelas", microcopy "1 tiket dipesan. 5 tiket lagi masih bebas.", "Sisa tempat: 16 orang", target sentuh 48 dp / 44 pt, blush #FBF0F4 dan deep rose #9E2A55. Tabel rantai memakai format satu insight per baris seperti `project7.md`. Kontribusi: Rifky (State After + Penyesuaian), Naufal (Justifikasi + Traceability), Aruna (Ringkasan), Joanne (Poin-Poin Rekomendasi), 25% masing-masing. Sisa: 6 slot gambar State Before/After, tabel traceability yang baris lanjutannya rusak, penomoran Ringkasan, dan tautan Figma yang masih "#".

**Project 09 - Batasan Bisnis, Teknis & Desain.** Selesai isi. Sembilan batasan: bisnis B1 (paket pertemuan, batal H-2 pukul 11.00), B2 (pembayaran hanya QRIS dan Virtual Account), B3 (jadwal dan instruktur manual admin); teknis T1 (prototipe Figma statis tanpa backend), T2 (status pembayaran tidak seketika), T3 (data dari input manual); desain D1 (logo teratai dan pink wajib), D2 (layar 360-390 px, lima tab), D3 (foto studio belum lengkap, label mockup masih campur). Tiap batasan punya perubahan pendekatan dan perbaikan konsep (9 baris before-after). Tautan Figma tercantum di file. Sisa: kontribusi kosong dan penyimpanan UTF-8.

**Project 10 - Hero-Flow, Design Specification & Effort Estimation.** Selesai isi. Hero-Flow memakai **Full App Flow (Happy Path)** dari Beranda sampai Jadwal Saya, plus cabang top-up, riwayat, dan empty state; penyesuaian utama = penambahan layar konfirmasi "Kelas Berhasil Didaftarkan" (status **Dimodifikasi**). Design Specification memuat **14 fitur (F01-F14)** dengan skala **T-shirt sizing XS/S/M/L** (XS < 1 hari, S 1-2, M 3-5, L 1 minggu+), tiap fitur punya status baru/dimodifikasi/dihapus/dipertahankan dan effort design & development. Perbandingan fitur ideal vs realistis menjelaskan trade-off per kelompok dengan rujukan langsung ke effort, waktu, dan kode batasan (B1-B3, T1-T3, D1-D3). Keputusan final: **F01-F14 masuk prototipe Project 11-12**, 5 fitur ideal (data real-time API, panel admin, reschedule/chat, split payment, push notification) tidak masuk; aksesibilitas dikunci (target sentuh 48 dp / 44 pt, kontras 4,5:1). Kontribusi terisi 25% tiap orang, tetapi Joanne dan Aruna masih sama-sama "Design Specification & Effort". Gambar hero flow versi revisi sudah merapikan label bank, sisa microcopy konfirmasi "1 tiket dipesan, sisa 5 tiket" perlu disamakan ke D28.

**Project 11 - Prototype Interaktif & Test Plan.** Selesai isi. Prototype Interaktif memuat tabel 13 baris Hero-Flow Step / Fitur Kunci (Beranda & Kartu Hero Tiket Kelas sampai Bottom Sheet Konfirmasi Pembayaran & Unduh QR) dengan status Baru/Dimodifikasi/Dipertahankan dan alasan implementasi yang merujuk effort serta batasan B1-B3, T1-T3, D1-D3, dan guardrail PD1. Tautan Figma prototipe memakai node 1465-885. Perbandingan Fitur Kunci berisi 13 baris layar lama vs prototipe baru (kolom Screenshot/Link masih `_(menyusul)_`, gambar ada di docx). Checklist Kesiapan Prototype sudah tercentang semua. Test Plan memakai moderated usability testing via Maze dan Google Form: 8 partisipan segar (2 x 4 anggota, komposisi 6 mahasiswa + 2 IRT), task T1-T6 urutan baseline, alat ukur SUS (acuan baseline 77,8), semantic differential, comprehension check, pertanyaan terbuka, ditambah Sesi Banding Desain 10-15 menit setelah skor utama sebagai data komparatif eksploratif. Tautan Maze, Google Form Usability Test, dan Google Form Sesi Banding sudah tercantum. Kontribusi 25% tiap anggota: Rifky (Prototype Interaktif), Naufal (Test Plan), Aruna (Perbandingan Fitur Kunci), Joanne (Perubahan Utama dan Checklist).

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

**Concept test memakai partisipan segar** (kode P001-P008), bukan P1-P8. Alasan: P1-P8 sudah dikontaminasi penjelasan arti "kuota" di sesi sebelumnya. Pelaksanaan: 8 responden mengumpulkan jawaban, terdiri dari 6 mahasiswa dan 2 ibu rumah tangga (P002 dan P003). **Kuota remaja 16-18 tahun tidak terisi (0 responden)**, sehingga segmen itu tidak diklaim terwakili. Target 12-16 responden juga tidak tercapai.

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
| 25 | `project1.md`-`project4.md`, `project8.md`-`project10.md` | Encoding cp1252 dan mojibake | Simpan ulang UTF-8 |
| 26 | Semua `.md` | Judul `**bold**`, bukan `# H1` | Seragamkan |
| 27 | `project2.md`, `project3.md` | Penomoran list "1." berulang | Ganti jadi 1., 2., 3. |
| 28 | Root | Belum ada `README.md` | Buat daftar file + status |
| 29 | Root | Draft bercampur deliverable | Pindahkan ke `draft/` |
### Project 07-11 (baru, Desember 2026)

| # | Lokasi | Masalah | Tindakan |
|---|---|---|---|
| 31 | `project8.md` | 6 slot gambar State Before dan State After masih `data:image/png;base64...` | Tempel sketsa `gambar/project6_concept_01/04/08.png` untuk Before dan screenshot frame Figma untuk After |
| 32 | `project8.md` | Tabel traceability rusak: baris lanjutan (I2, I3, I5, I3, I4, I5) hanya punya satu sel, sehingga tabel berantakan saat dirender. Kalimat pengantar tabel hilang dan catatan PD1 kehilangan awalan "Catatan:" | Kembalikan tiap baris lanjutan menjadi lima sel (selain kolom Insight dikosongkan), kembalikan kalimat pengantar, beri awalan "Catatan:" |
| 33 | `project8.md` | Penomoran Ringkasan kembali "1." berulang di empat butir | Ubah menjadi 1., 2., 3., 4. |
| 34 | `project8.md` | Bagian "Tautan/lampiran konsep versi final" hanya berisi "#" | Isi dengan tautan Figma yang dipakai di `project9.md` |
| 35 | `project9.md` | Tabel kontribusi masih kosong (Project 10 sudah terisi) | Isi sesuai pembagian tim |
| 36 | Frame Figma "State After" | Label masih campur: "KUOTA KELAS KAMU", "ticket aktif", "Sisa slot", dan "Sisa tempat: 16 kursi". Frame juga masih bernama PR04 | Seragamkan ke "Tiket Kelas" dan "Sisa tempat: X orang"; pindahkan frame PR04 sesuai D24 |
| 37 | Frame Figma | Bottom sheet "Apa itu Tiket Kelas?" memuat "selama langganan bulanan", bertentangan dengan "Sistem paket tanpa langganan bulanan" | Hapus anak kalimat itu |
| 38 | Frame Figma | Microcopy konfirmasi masih "1 tiket dipesan, sisa 5 tiket", sedangkan teks md memakai "1 tiket dipesan. 5 tiket lagi masih bebas." | Samakan salah satu, arahnya diputuskan tim |
| 39 | `project10.md` / docx Project 10 | Kontribusi Joanne dan Aruna sama-sama tertulis "Design Specification & Effort" | Bedakan perannya (mis. salah satu pegang Perbandingan atau Ringkasan), lalu samakan di md dan docx |
| 40 | Frame Figma (halaman Bayar) | Label bank salah tulis: BNI tertulis "Bank Rakyat Indonesia" (temuan B2 Project 09) | Ganti menjadi "BNI" saja, lalu cek ulang seluruh daftar bank di kanal Virtual Account |
| 41 | `project11.md` | Kolom Screenshot/Link Desain Lama dan Screenshot/Link Prototype Baru pada tabel Perbandingan Fitur Kunci masih `_(menyusul)_`, padahal docx Project 11 sudah memuat 25 gambar | Ekstrak gambar dari `source/Project 11 - Kulit Ayam Slebew.docx` ke `mockup/` lalu tautkan di md |
| 42 | `project11.md` | Lembar panduan wawancara Sesi Banding Desain masih berstatus menyusul, padahal Maze dan dua Google Form sudah tertaut | Susun lembar panduan wawancara atau tautkan dokumennya |

---

## Arah Desain (Elevate)

1. **Terminologi & IA** - istilah final "Tiket Kelas" (D23); "Sisa tempat: N orang" dipisah jelas; "Top Up" satu bentuk; satu daftar istilah untuk semua mockup (D28).
2. **Navigasi** - lima tab bottom navigation (Beranda, Kelas, Jadwal, Riwayat, Profil), label satu kata, tanpa badge dan tanpa tombol Top Up mengambang. Dikonfirmasi P7: "menu nya jdi di bawah, bukan di atas".
3. **Visual & hedonic** - pink tetap dengan tiga tone: blush polos `#FBF0F4`, kartu putih, hero deep rose `#9E2A55`; tanpa polkadot; kontras teks minimal 4,5:1; foto studio asli dengan ilustrasi garis sebagai cadangan.
4. **Guardrail** - jangan ubah alur inti (daftar, top-up, batal) yang sudah 4,9-5,0; SUS tidak boleh turun di bawah 77,8.

---

## Artefak

| File / Folder | Isi |
|---|---|
| `pengujianAwal.md` | Laporan UAT Week 13 (baseline Maze) |
| `project1.md` - `project11.md` | Deliverable Project 01-11 |
| `project11.md` | Project 11: Prototype Interaktif, Perbandingan Fitur Kunci, Checklist Kesiapan Prototype, Test Plan, dan kontribusi |
| `mockup/Group/` | Foto grouping layar redesign untuk mengisi Perubahan Utama Project 11 (`Auth`, `Beli Tiket Kelas`, `Daftar Kelas Yoga`, `Essential`, `Launch Screen & On Boarding`) |
| `mockup/hero-flow/` | 17 screenshot alur prototipe baru (Beranda sampai pembayaran) |
| `mockup/redesign/` | Tangkapan layar State After Project 08 (PR01-PR04) |
| **`Gform/CodeProject11.gs`** | Skrip generator dua Google Form Project 11 (Form utama SUS/semantic differential/comprehension dan Form Sesi Banding Desain) |
| **`Gform/PANDUAN-PROJECT11.md`** | Panduan menjalankan `Gform/CodeProject11.gs` |
| `project10-perbandingan-per-fitur.md` | Lampiran Project 10: versi per fitur Perbandingan Fitur Ideal vs Realistis (alternatif layout) |
| `project6-sketsa.html` | Generator sketsa lo-fi Project 06 (10 konsep + 3 lembar variasi) |
| `gambar/project6_concept_01-10.png` | Sketsa 10 konsep (Step 2) |
| `gambar/project6_variasi_1-3.png` | Lembar variasi 3 konsep terpilih (Step 5) |
| `gambar/variasi/c1/`, `c2/`, `c3/` | 30 file panel variasi terpisah (v1-v10 per konsep), hasil crop dari lembar variasi |
| `gambar/versi-lama/` | Tangkapan layar desain lama dari Figma: `profil.png`, `homepage.png` |
| `gambar/Hero Flow (Happy Path).png`, `gambar/Hero Flow Lengkap (Happy Path).png`, `gambar/Hero Flow Lengkap Revisi (Happy Path).png` | Riwayat gambar hero flow; yang dipakai di Project 10 = versi **Revisi** (Full App Flow) |
| `gambar/project10/` | 17 mockup per fitur Project 10 (F01-F14), hasil ekstrak dari docx Project 10 |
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
| `perbaikan/Perubahan project8.md` | Teks pengganti per subbab untuk `project8.md`, versi ringan dibaca, siap salin |
| `perbaikan/State Before-After revisi.md` | Teks revisi bagian State Before-After (isinya sudah termuat di `Perubahan project8.md`) |
| `brief-figma-state-after.md` | Brief perancangan Figma State After + konteks lengkap Project 01-08 |
| Figma `PRPL---Nasi-Cumi-Pak-Kris` | Frame `State After - Project 08 (PR01-PR04)` di <https://www.figma.com/design/VXDnjYsFPhBwpTxoOLCNTH/PRPL---Nasi-Cumi-Pak-Kris> |

### Format tabel PRInCiPleS

Tabel Predisposition -> Insight -> Opportunity di `project5.md` memakai **HTML table dengan `rowspan`** di dalam markdown. Insight ditulis **verbatim** dari Project 04.

Tabel pemetaan konsep di `project6.md` memakai markdown biasa dengan kolom **Concept**; teks disalin verbatim dari `project5.md`. Diagram 4 kolom: `principles-diagram-concept.html` dan `gambar/principles-diagram-concept.png`.

### Format Design Principle

`DP<n>.<n> **Judul singkat.** Aplikasi Danta Yoga harus menawarkan ..., sehingga ..., (kebutuhan <Need>).`
Dua prinsip per opportunity. Judul memakai frasa pendek berbahasa Indonesia.

---

## Langkah Berikutnya

1. **Project 08**: tempel 6 gambar menggantikan `data:image/png;base64...` (Before: sketsa `gambar/project6_concept_01/04/08.png`; After: screenshot frame Figma). Rapikan tabel traceability yang baris lanjutannya kini hanya satu sel, kembalikan kalimat pengantar tabel, perbaiki penomoran Ringkasan, dan isi tautan Figma.
2. **Project 09**: isi kontribusi, simpan UTF-8, lalu samakan seluruh label mockup Figma ke "Tiket Kelas" dan "Sisa tempat: X orang" (D28). Frame masih memakai "KUOTA KELAS KAMU", "ticket aktif", dan "Sisa slot".
3. **Project 10**: sudah selesai diisi. Sisa: bedakan kontribusi Joanne/Aruna yang masih sama, dan samakan microcopy pada gambar hero flow dengan D28 ("1 tiket dipesan. 5 tiket lagi masih bebas.").
4. **Project 11**: ekstrak 25 gambar perbandingan dari `source/Project 11 - Kulit Ayam Slebew.docx` ke `mockup/`, ganti `_(menyusul)_` di kolom Screenshot/Link `project11.md`, lalu susun lembar panduan wawancara Sesi Banding Desain. Docx belum diubah.
5. **Figma**: perbarui frame "State After - Project 08 (PR01-PR04)" sesuai D24 (state 0 dan deep link ke PR01; empty state, loading, konfirmasi ke PR03), hapus frasa "selama langganan bulanan", dan seragamkan microcopy konfirmasi.
6. **Project 05**: ganti nomor O3 ke DP3.1/DP3.2, selesaikan tabrakan O1/DP1.1, ganti "Sisa Pertemuan" menjadi "Tiket Kelas" (D23).
7. **Project 03**: perbaiki gambar, referensi, tabel mapping T1-T6, dan catatan keterbatasan (D12, D17).
8. **Project 01-02**: angka 4,6 ke 4,7, NIM, jadwal P6. **Project 04**: I2 ke PS1, PS4 ke JTBD #5.
9. **Anonimkan nama responden** (D19) di `temuan/P4.txt`, `temuan/P7.txt`, `temuan/P8.txt`, dan `Hasil Kuisioner.csv`.
10. **Project 12**: jalankan usability testing v2 memakai Test Plan Project 11 (Maze T1-T6, Google Form SUS/semantic differential/comprehension, Sesi Banding Desain) dengan 8 partisipan segar, lalu bandingkan dengan baseline 4,67/5, SUS 77,8, dan target Project 08.
