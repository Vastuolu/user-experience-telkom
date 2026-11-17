# Catatan Perbaikan Project 01–05

> **Dokumen kerja internal** — daftar isu, keputusan, dan tindakan perbaikan untuk Project 01–05 sebelum masuk ke Project 06.
>
> **Status dokumen (4 November 2026):** arsip audit, bukan acuan keputusan terkini. Keputusan yang berlaku ada di `agents.md`.
>
> **Dasar audit Project 05:** `source/Project 5 - SKK.docx` (versi terkirim, 28 Oktober 2026 22.01) dan `project5.md` (21.57). Keduanya belum sama: md belum memuat Value/Be-Goals, sedangkan docx masih memakai DP2.1/DP2.2 untuk Opportunity 3.
>
> **Disusun:** 27 Oktober 2026 · **Diperluas ke Project 05:** 4 November 2026
> **Sumber yang diperiksa:** `project1.md`, `project2.md`, `project3.md`, `project4.md`, `project5.md`, `source/Project 5 - SKK.docx`, `pengujianAwal.md`, `temuan_project3.md`, `project4-insight-tiap-predisposition.md`, `temuan/Hasil Kuisioner.csv`, `temuan/Hasil Maze Usability Testing - Sheet1.csv`, `temuan/*.txt`, `gambar/`, `principles-diagram.html`
> **Tidak diperiksa:** isi `source/*.docx` selain Project 5 (hanya keberadaannya)

---

## 0. Cara pakai dokumen ini

- **P0** = blokir. Kalau tidak dibereskan, Project 06 akan berdiri di atas data yang salah. Selesaikan dulu.
- **P1** = penting. Mempengaruhi kredibilitas laporan dan konsistensi antar-project.
- **P2** = minor. Typo, format, penomoran. Bisa dikerjakan belakangan tapi jangan sampai lupa.
- Setiap isu punya **Tindakan** konkret dan **PIC saran** (bisa diubah sesuai kesepakatan tim).

---

## 1. Ringkasan kondisi

| Project | Status | Isu utama | Jumlah isu |
|---|---|---|---|
| 01 — Baseline & Predisposition | ⚠️ Perlu revisi angka | Angka baseline tidak konsisten dengan laporan aslinya dan dengan rata-rata 4,84 | 8 |
| 02 — Problem Framing & Research Plan | ⚠️ Perlu revisi | Jadwal kehilangan P6, T0 tidak pernah dijalankan, penomoran task bentrok | 7 |
| 03 — Design Research Report | 🔴 Perlu revisi besar | Klaim 8 partisipan vs data 6, profil P1 salah, bukti visual rusak, referensi tidak sinkron | 15 |
| 04 — Insight & Design Opportunities | 🟡 Perlu penambahan | PD2-I2 tidak masuk Problem Space; JTBD #5 hanya menunjuk PS3; JTBD #3 menunjuk Problem Space yang tidak ada | 9 |
| 05 — Design Opportunities & Design Principles | 🟡 Selesai (docx), md sudah disinkronkan | Value/Be-Goals, 3 opportunity, PRInCiPleS, 6 prinsip, dan design critique sudah ada di md maupun docx; nomor DP Opportunity 3 masih bentrok, kontribusi kosong | 13 (4 selesai) |

**Kesimpulan singkat:** isi analisis (insight, JTBD, SUS, semantic differential, value/be-goals) sudah kuat dan saling nyambung. Dua lapisan masih berisiko: **(1) identitas dan jumlah partisipan** — dokumen menceritakan 8 orang, datanya 6; **(2) sinkronisasi `project5.md` vs docx** — versi terkirim sudah memuat Value/Be-Goals, tetapi md belum, dan penomoran DP Opportunity 3 berbeda. Project 06 akan mewarisi keduanya kalau tidak dibereskan sekarang.

---

## 2. Data yang dianggap benar (source of truth)

Semua angka di bawah ini sudah diverifikasi langsung dari file mentah di `temuan/`. Pakai ini sebagai acuan saat memperbaiki dokumen.

### 2.1 Partisipan (dari `Hasil Kuisioner.csv`)

| Kode | Profil aktual | Penguji |
|---|---|---|
| P1 | **Mahasiswa** | Naufal |
| P2 | Ibu Rumah Tangga | Naufal |
| P3 | Ibu Rumah Tangga | Aruna |
| P4 | Mahasiswa | Aruna |
| P5 | Mahasiswa | Joanne |
| P6 | Mahasiswa | Joanne |

**Komposisi nyata: 2 IRT + 4 mahasiswa + 0 remaja. Total 6 orang.**

### 2.2 Hasil Maze (dari `Hasil Maze Usability Testing - Sheet1.csv`)

| Kode Maze | Task | Success | Misclick | Durasi | Opinion |
|---|---|---|---|---|---|
| Task 1 | Cek Jadwal Kelas | 100% | 22,7% | 12,4 s | 5,0 |
| Task 2 | Daftar Kelas Yoga | **83,3%** | 20,0% | 21,7 s | **4,2** |
| Task 3 | Riwayat Transaksi | 100% | 22,2% | 34,5 s | 4,8 |
| Task 4 | Top-up Kuota | 100% | **38,5%** | 31,7 s | 5,0 |
| Task 5 | Melihat Kuota | 100% | 35,7% | 42,2 s | 4,7 |
| Task 6 | Pembatalan Kelas | 100% | 27,1% | 48,3 s | 4,5 |

Rata-rata opinion scale = **4,70** (semua task) / **4,80** (tanpa Task 2).

### 2.3 SUS (dari CSV, sudah dicek ulang perhitungannya)

P1 95,0 · P2 67,5 · P3 92,5 · P4 72,5 · P5 70,0 · P6 67,5 → **rata-rata 77,5** ✓ (perhitungan benar)

### 2.4 Semantic differential (rata-rata, sudah dicek)

Kerumitan 5,7 · Kejelasan 6,0 · Kepraktisan 6,0 · Prediktif 6,2 · Ketertarikan 5,3 · Kesan 5,5 · **Inovatif 3,8** · Perasaan 5,7 · Tampilan 5,8 · Keseluruhan 6,0 ✓ (perhitungan benar)

### 2.5 Arti "kuota"

**5 dari 6 (83,3%) salah arti** di kuesioner. P3 satu-satunya yang benar di kuesioner, **tetapi di wawancara pembuka P3 juga salah** ("pembatasan jumlah aplikan"). Artinya pemahaman P3 tidak stabil — bukan bukti bahwa istilahnya jelas.

---

## 3. P0 — Isu kritis Project 01–04 (basis data)

### A1. Jumlah partisipan: dokumen bilang 8, data bilang 6

| Lokasi | Klaim |
|---|---|
| `project3.md` tabel partisipan | P1–P8 (8 orang) |
| `project3.md` Metodologi | "Kami melibatkan 8 partisipan" |
| `project3.md` Temuan | "seluruh 6 partisipan" (berulang) |
| `project4.md` | 6 partisipan |
| `Hasil Kuisioner.csv` | 6 baris data |
| `project4.md` tabel kontribusi | "Wawancara tambahan (untuk memenuhi requirements 8 orang yang kemarin kurang)" |

**Dampak:** laporan menjanjikan 8, membuktikan 6. Kalau dinilai, ini terbaca sebagai data yang tidak selesai.

**Tindakan:**
- Kalau tetap 6 → ubah tabel partisipan jadi 6 baris, hapus P7/P8, tambahkan satu paragraf "Keterbatasan Penelitian" yang menjelaskan kenapa 6 (bukan 8) dan apa efeknya ke generalisasi.
- Kalau mau tetap 8 → jalankan 2 sesi tambahan, lalu **hitung ulang** SUS, semantic differential, opinion scale, dan semua persentase. Jangan hanya menambah baris tabel.

**PIC:** Rifky (keputusan) + Naufal (hitung ulang)

---

### A2. Profil P1 salah di tabel partisipan

- `project3.md` tabel partisipan: P1 = **Ibu rumah tangga 30–50 th, belum pernah pakai**
- `Hasil Kuisioner.csv`: **"P1(Naufal) Mahasiswa"**
- `project3.md` tabel kutipan: **"P1 (Mahasiswa)"** ← sudah benar
- `temuan_project3.md` catatan: "P1 = Mahasiswa (bukan IRT seperti rencana)"

**Dampak ganda:**
1. Satu file memuat dua identitas berbeda untuk orang yang sama.
2. Persona utama (IRT) jadi kehilangan satu wakil. Komposisi nyata cuma **2 IRT**, padahal Project 02 menjanjikan 3.

**Tindakan:** perbaiki tabel partisipan di `project3.md` agar P1 = Mahasiswa. Lalu cek ulang kalimat yang bergantung pada profil, misalnya "persona utama" pada kolom Relevansi.

**PIC:** Joanne

---

### A3. Komposisi segmen tidak sesuai rencana Project 02

| Segmen | Direncanakan (Project 02) | Aktual |
|---|---|---|
| Ibu rumah tangga 30–50 | 3 | **2** |
| Mahasiswa 18–23 | 3 | **4** |
| Remaja 16–18 | 2 | **0** |
| Pengguna baru | min. 4 | **tidak terukur** |

Pengalaman pemakaian (baru vs lama) **tidak ditanyakan di kuesioner**, jadi klaim "3 dari 8 sudah pernah memakai Danta Yoga" di `project3.md` tidak punya dasar data.

**Tindakan:** pilih salah satu:
- (a) Hapus klaim pengguna baru/lama, ganti dengan keterbatasan eksplisit.
- (b) Tambahkan pertanyaan pengalaman di sesi susulan, lalu perbarui.

**PIC:** Joanne

---

### A4. Metode pelaksanaan tidak cocok dengan bukti yang ada

`project3.md` menulis: 8 partisipan, sesi individual 60 menit, 6 tatap muka di kampus + 2 via Teams.

Yang benar-benar tersedia:
- Kuesioner lewat **Google Form**, timestamp 14/10/2026 pukul 16.50–20.09 (berurutan, jarak ±1 jam)
- Transkrip wawancara hanya **4 file**: P1, P3, P5, P6 (`temuan/`)
- **Tidak ada transkrip P2 dan P4**
- Tidak ada tautan rekaman Teams

**Dampak:** klaim "sesi 60 menit tatap muka" tidak bisa dibuktikan. Beberapa observation statement menyebut sumber "Transkrip P2" padahal yang ada hanya jawaban kuesioner terbuka.

**Tindakan:**
1. Tulis ulang bagian **Pelaksanaan Research** sesuai kenyataan (mis. wawancara daring + kuesioner Google Form).
2. Untuk setiap observation statement, pastikan label sumbernya cocok: P2/P4 → "Kuesioner", bukan "Transkrip".
3. Kalau memang ada rekaman/transkrip P2 dan P4, tambahkan ke `temuan/` dan sebutkan di lampiran.

**PIC:** Aruna (transkrip) + Rifky (metodologi)

---

### A5. T0 (login/sign up) tidak pernah dijalankan

- `project2.md` menjanjikan T0 khusus pengguna baru.
- `project3.md` **tidak punya data T0 sama sekali**.
- Problem Framing #2 dan Predisposition 2 tetap memuat klaim "login/sign up tidak di posisi lazim".

Satu-satunya bukti untuk klaim itu berasal dari baseline lama (`pengujianAwal.md`, P5: "halaman profil tidak terlihat di layar utama", P1 di Maze).

**Dampak:** PD2 punya dua klaim yang berbeda kekuatan buktinya — terminologi (kuat, 83,3%) dan navigasi awal (lemah, hanya komentar).

**Tindakan:** pecah PD2 menjadi dua sub-klaim di Project 03 dan 04, dan nyatakan bahwa klaim navigasi awal bersandar pada data baseline, bukan riset ini. Atau tambahkan T0 ke sesi susulan.

**PIC:** Naufal

---

### A6. Kesimpulan "alur booking sudah sesuai harapan" tidak didukung data

`project4.md` PD1 I3: *"Karena satu-satunya kegagalan task (booking, 83,3%) berasal dari dead-end pada prototipe, kemungkinan konsep alur pendaftaran kelas sudah sesuai harapan pengguna."*

Dead-end berarti **alur tidak bisa dievaluasi**, bukan berarti alurnya baik. Menyimpulkan "sesuai harapan" dari kegagalan teknis adalah lompatan logika.

Ditambah lagi, `project2.md` sendiri menetapkan kriteria: **skor < 4,5 → prioritas**. Booking 4,2 memenuhi kriteria itu, tapi di Project 03/04 justru dikecualikan.

**Tindakan:**
- Ubah I3 menjadi: *"task booking tidak dapat dievaluasi karena dead-end pada prototipe, sehingga kualitas alur pendaftaran belum dapat disimpulkan dan perlu diuji ulang pada prototipe v2."*
- Tulis eksplisit di Project 03 bahwa 4,2 **dikecualikan** dari interpretasi desain karena artefak prototipe, dan sebutkan alasannya.

**PIC:** Naufal

---

### A7. Task pembatalan memburuk tapi tidak masuk prioritas

| Metrik | Baseline | Riset ini | Arah |
|---|---|---|---|
| Opinion | 4,9 | **4,5** | −0,4 |
| Misclick | 15,9% | **27,1%** | +70% relatif |

Kriteria Project 02 (selisih > 0,5) memang belum terlewati, tapi ini satu-satunya task yang **memburuk di kedua metrik sekaligus**, dan temuan emergent (konsekuensi pembatalan tidak jelas) mendukungnya.

**Tindakan:** angkat sebagai **temuan prioritas kedua** di Project 03/04, bukan sekadar catatan. Ini juga yang membuat JTBD #3 (transparansi feedback) jadi relevan.

**PIC:** Aruna

---

## 4. P1 — Isu penting (Project 01–04)

### Project 01

**B1. Angka baseline "kuota" 4,6 vs 4,7 — dan 4,6 kemungkinan besar salah.**

Rata-rata 4,84/5 yang jadi headline hanya bisa direproduksi dengan **kuota = 4,7** dan **batal = 4,9**, dibobot jumlah responden per task (10, 8, 8, 7, 7, 7 = 47 jawaban):

```
(4,7×10 + 5,0×8 + 4,8×8 + 5,0×7 + 4,7×7 + 4,9×7) / 47 = 4,84  ✓
(4,6×10 + 5,0×8 + 4,8×8 + 5,0×7 + 4,7×7 + 4,8×7) / 47 = 4,82  ✗
```

Artinya:
- `project1.md` dan `project2.md` menulis **4,6** → tidak konsisten dengan 4,84
- `pengujianAwal.md` tabel 3.2 menulis **4,7** (kuota) tapi **4,8** (batal) → setengah benar
- `project2.md` dan `AGENTS.md` menulis batal **4,9** → benar

**Tindakan:** pakai **kuota 4,7** dan **batal 4,9**. Perbaiki `project1.md`, `project2.md`, dan tabel perbandingan di `project3.md` (yang memakai 4,6 sebagai baseline). Kalau tetap mau 4,6, ganti headline 4,84 juga.

**PIC:** Naufal

---

**B2. Misclick baseline berbeda antara tabel dan teks severity** (`pengujianAwal.md`)

| Task | Tabel 3.2 | Teks 4.1 | Selisih |
|---|---|---|---|
| Kuota | 47,1% | 48,2% | 1,1 |
| Top-up | 32,4% | 32,8% | 0,4 |
| Riwayat | 25,6% | 27,8% | 2,2 |
| Booking | 21,4% | 24,3% | 2,9 |
| Jadwal | 34,2% | 35,5% | 1,3 |
| Batal | 15,9% | **8,8%** | **7,1** |

**Tindakan:** pakai angka tabel 3.2 (berasal dari data Maze) dan sinkronkan seluruh teks severity. Angka batal 8,8% paling mencurigakan — cek ulang ke Maze asli.

**PIC:** Naufal

---

**B3. Jumlah partisipan baseline: 6 vs 5**

- Executive summary: "6 partisipan"
- Bagian 2.2: "lima orang partisipan" + tabel P1–P5
- `project1.md`: "1 dari 5 responden"
- `project2.md`: "1 dari 10 responden", n=10/8/7 per task

**Tindakan:** tetapkan n per task dari data Maze asli, lalu pakai angka itu konsisten. Kemungkinan besar n berbeda per task karena drop-off — tulis apa adanya.

**PIC:** Naufal

---

**B4. Success rate baseline: 100% semua vs 4 dari 6**

`project1.md` bilang semua 100%. `pengujianAwal.md` executive summary bilang "empat dari enam task 100%", tapi tabel 3.2 bilang semua 100%. Tiga sumber, dua versi.

**Tindakan:** putuskan versi yang benar berdasarkan data Maze. Kalau memang ada task yang tidak 100%, koreksi `project1.md`.

**PIC:** Naufal

---

**B5. Typo dan penomoran di `project1.md`**
- "10302240007" → **103022400073** (NIM Naufal kurang satu digit)
- "Responded" → "Responden"
- "Ekspolarsi" → "Eksplorasi"
- "[?] Arah Elevate" → "[x] Arah Elevate" (atau hapus format checkbox)

**PIC:** Rifky

---

### Project 02

**B6. Jadwal riset kehilangan Partisipan 6**

`project2.md` Hari 4 hanya memuat sesi P5, P7, P8. **P6 tidak ada.** Total sesi terjadwal = 7, padahal target 8.

**Tindakan:** tambahkan slot P6 (mis. Hari 4 pukul 10.30–11.30).

**PIC:** Joanne

---

**B7. NIM Aruna salah**

`project2.md`: "103022430005" → seharusnya **103022430015** (sama dengan project1, 3, 4).

**PIC:** Aruna

---

**B8. Penomoran list berulang "1."**

Di `project2.md` (Focus and Topics ×4, Activities and Method ×3) dan `project3.md` (bagian Perbandingan ×5), semua item ditulis "1.". Di Markdown, tiap blok "1." yang dipisah baris kosong akan **dirender sebagai "1." semua**, bukan 1,2,3,4.

**Tindakan:** ganti jadi 1., 2., 3., 4. manual.

**PIC:** masing-masing pemilik bagian

---

**B9. Kriteria prioritas di Project 02 vs penerapannya di Project 03/04**

Project 02 menetapkan: skor < 4,5 **atau** selisih > 0,5 → prioritas. Hasilnya:
- Booking 4,2 → memenuhi, tapi dikecualikan (lihat A6)
- Batal 4,5 → tidak memenuhi ambang skor, tapi turun 0,4 dan misclick naik (lihat A7)

**Tindakan:** tambahkan satu paragraf di Project 03 yang menjelaskan **bagaimana kriteria itu diterapkan** dan kenapa booking dikecualikan. Jangan biarkan pembaca menyimpulkan sendiri.

**PIC:** Rifky

---

### Project 03

**B10. Task numbering bentrok: "T1" punya dua arti**

- `project2.md`: T1 = kuota, T2 = top-up, T5 = Jadwal Saya
- Maze asli: Task 1 = cek jadwal, Task 4 = top-up, Task 5 = kuota
- `project3.md` Latar Belakang memakai "T1 (kuota 4,6)"
- `project3.md` Temuan memakai "Task 1 (jadwal)", "Task 4 (top-up)", "Task 5 (kuota)"

**Dampak:** pembaca yang teliti akan mengira ada kontradiksi.

**Tindakan:** buat **tabel mapping** sekali di Project 03 (T1–T6 ↔ Task 1–6 Maze ↔ nama task), lalu pakai satu skema saja di seluruh dokumen. Rekomendasi: pakai T1–T6 sesuai Project 02 karena itu yang dipakai untuk perbandingan.

**PIC:** Naufal

---

**B11. Klaim "23 poin di bawah rata-rata Excellent (100)" salah konsep**

SUS maksimum 100, bukan "rata-rata Excellent". Kategori Excellent dimulai sekitar **85,3** (Bangor) atau **80,3** (Sauro–Lewis). Jarak 77,5 ke 85,3 adalah **±7,8 poin**, bukan 23.

**Tindakan:** ganti jadi *"77,5 termasuk kategori Good, sekitar 7,8 poin di bawah ambang Excellent (85,3)"* — atau hapus perbandingannya.

**PIC:** Joanne

---

**B12. Top-up dipuji padahal misclick-nya naik dan tertinggi**

| Metrik | Baseline | Riset ini |
|---|---|---|
| Opinion | 5,0 | 5,0 |
| Misclick | 32,4% | **38,5%** ← tertinggi dari semua task |

`project3.md` 1.1 dan `project4.md` PD1 I1 menyebut top-up "sangat intuitif" dan "tidak perlu perubahan mendasar". Itu benar untuk *kepuasan*, tapi menyembunyikan bahwa **misclick-nya justru naik** dan jadi yang tertinggi.

**Tindakan:** pertahankan kesimpulan "alur tidak perlu diubah", tapi tambahkan catatan bahwa misclick naik → kandidat perbaikan pada penempatan tombol top-up, bukan pada alurnya.

**PIC:** Naufal

---

**B13. Bukti visual masih placeholder**

`project3.md` memuat 4 placeholder `![](data:image/png;base64...)` dan `pengujianAwal.md` 1 placeholder. Padahal filenya ada:

| File gambar | Ukuran |
|---|---|
| `gambar/project3_image1.png` | 1304×1234 |
| `gambar/project3_image2.png` | 2880×1500 |
| `gambar/project3_image3.png` | 2338×1088 |
| `gambar/project3_image4.png` | 1698×1028 |
| `gambar/pengujianAwal_image1.png` | 276×324 |

**Tindakan:** ganti placeholder jadi `![](gambar/project3_image1.png)` dst. Tambahkan caption: jenis bukti (sesi wawancara / layar Maze / hasil kuesioner) dan partisipan terkait.

**PIC:** Aruna

---

**B14. Referensi tidak sinkron antara teks dan daftar**

Dikutip di badan teks: **Dykes (2026)**, **Cardello (2014)**, **Lavie & Tractinsky (2004)**.
Ada di Daftar Referensi: Nielsen, Brooke, Kurosu, Hassenzahl, Budiu.
→ Tiga sitasi tidak ada di daftar; lima referensi tidak pernah dikutip di teks.

Tambahan: "expressiv aesthetics" → **"expressive aesthetics"**.

**Tindakan:** satukan. Semua yang dikutip di teks harus ada di daftar, dan sebaliknya. Target minimal 8–10 referensi.

**PIC:** Aruna

---

**B15. Lampiran secondary research kosong**

Heading "Tautan/lampiran bukti secondary research (ringkasan literatur):" tidak punya isi.

**Tindakan:** isi ringkasan 3–5 paper (1 paragraf per paper: apa yang diteliti, temuan, relevansinya ke Danta Yoga).

**PIC:** Rifky

---

**B16. P5 kemungkinan acquiescence bias, tidak diungkap**

P5 memberi skor 5 pada item SUS negatif (item 2, 4, 10) — pola jawaban setuju untuk semua. Skor SUS-nya tetap 70,0. Catatan ini ada di `temuan_project3.md` tapi **hilang** di `project3.md`.

**Tindakan:** tambahkan sebagai catatan keterbatasan. Tidak perlu mengubah skor, cukup transparan.

**PIC:** Naufal

---

**B17. Nama partisipan asli terekspos di lampiran**

`Hasil Kuisioner.csv` memuat "P1(Naufal)", "P2(Naufal)", dst. Form response link juga dibagikan di `project3.md`. Padahal `project2.md` menjanjikan data anonim.

**Tindakan:** anonimkan kolom Partisipan di CSV (cukup P1–P6), dan pertimbangkan mengganti link spreadsheet publik dengan lampiran PDF. Pastikan tidak ada nama asli di dokumen yang dikumpulkan.

**PIC:** Joanne

---

**B18. Hierarki heading berantakan**

- Judul file pakai `**bold**`, bukan `# H1`
- "### Aktivitas/Kontribusi Masing-masing Anggota" berada di bawah "## Lampiran" — seharusnya `##`
- Beberapa tabel punya baris header kosong (`|  |  |  |`) sehingga tampil tanpa judul kolom

**Tindakan:** rapikan heading dan isi header tabel.

**PIC:** pemilik bagian

---

### Project 04

**B19. JTBD #3 menunjuk Problem Space yang tidak ada**

- JTBD #3 → "Transparansi feedback dan konsekuensi tindakan"
- Tabel Problem Space hanya punya 5 baris: terminologi, navigasi, kualitas visual, kredibilitas, konsistensi pengalaman
- **"Transparansi feedback" tidak ada di tabel**

**Tindakan:** tambahkan **Problem Space #6: Transparansi feedback dan konsekuensi tindakan** (PD: Emergent; Insight E1–E3; bagian desain lama: dialog konfirmasi pembatalan, status transaksi, halaman Jadwal Saya).

**PIC:** Aruna

---

**B20. Temuan Emergent hilang dari `project4.md`**

`project4.md` hanya memuat PD1–PD3. Padahal `project4-insight-tiap-predisposition.md` sudah menyiapkan E.1–E.4 beserta insight I1–I3. Dan JTBD #3 bergantung pada temuan ini.

**Tindakan:** salin bagian Emergent (observation + insight) dari draft ke `project4.md` sebagai bagian keempat. Ini juga menutup B19.

**PIC:** Naufal

---

**B21. Problem Space #4 tidak punya JTBD**

Problem Space #4 (persepsi kredibilitas) tidak punya JTBD pasangan, sementara JTBD #3 tidak punya Problem Space. Tabel jadi tidak seimbang.

**Tindakan:** setelah B19 ditambahkan, petakan ulang. Opsi: gabungkan PS#4 ke PS#3 (kualitas visual & kredibilitas) supaya jumlahnya seimbang 5–5.

**PIC:** Joanne

---

**B22. Kalimat kontradiktif soal P3 dan arti "kuota"**

`project4.md` 2.1: *"hanya P3 yang menjawab benar di kuesioner, padahal di wawancara pembuka P3 juga menjawab 'pembatasan jumlah aplikan'."*

Kalimat ini membingungkan karena "padahal" dipakai untuk hal yang saling mendukung, bukan bertentangan.

**Tindakan:** tulis ulang: *"P3 menjawab benar di kuesioner, tetapi di wawancara pembuka menyebut 'pembatasan jumlah aplikan yang boleh ikut' — pemahamannya tidak stabil dan baru menguat setelah melihat konteks."*

**PIC:** Naufal

---

**B23. PD1 I1 mencampur dua task berbeda**

*"top-up dan pengecekan jadwal berhasil 100% dengan skor sempurna 5.0/5 serta waktu tercepat (12,4 detik)"*

12,4 detik itu **jadwal**, bukan top-up (31,7 detik). Top-up juga punya misclick tertinggi (38,5%).

**Tindakan:** pisahkan klaim per task, atau tulis "pengecekan jadwal adalah alur tercepat (12,4 detik), sementara top-up unggul pada kepuasan (5,0/5)".

**PIC:** Naufal

---

**B24. Pemetaan insight ke Problem Space #5 kurang tepat**

PS#5 (konsistensi pengalaman) merujuk "PD1 Insight I2, I3, I4, I5". Tapi I5 isinya tentang gap pragmatik vs hedonic, bukan konsistensi.

**Tindakan:** hapus I5 dari rujukan PS#5 (cukup I2, I3, I4), atau pindahkan I5 ke PS#3.

**PIC:** Joanne

---

**B25. Nama "Nabilansyah" vs "Nabillansyah"**

`project3.md` dan `project4.md` menulis "Nabilansyah" (satu L). `project1.md` dan `AGENTS.md` menulis "Nabillansyah" (dua L).

**Tindakan:** samakan. Cek ke data akademik mana yang benar.

**PIC:** Rifky

---

## 5. P2 — Format, teknis, dan kebersihan file

| No | Isu | Lokasi | Tindakan |
|---|---|---|---|
| C1 | Encoding file ANSI/cp1252, bukan UTF-8 | `project3.md`, `project4.md` | Simpan ulang sebagai UTF-8. Efek samping sekarang: git menganggap file **binary**, jadi `git diff` tidak bisa menampilkan perubahan dan riwayat revisi tidak terbaca |
| C2 | Karakter rusak (em dash dan tanda kutip tampil sebagai `?` atau kotak) | `project1.md`, `project2.md`, `pengujianAwal.md` | Ganti dengan karakter yang benar: `—`, `“”`, `–`, `’` |
| C3 | Judul file pakai `**bold**` bukan `# H1` | semua `.md` | Seragamkan jadi `# Project 0X — Judul` |
| C4 | Tidak ada daftar isi | `project3.md`, `project4.md` | Tambahkan TOC kalau dokumen > 3 halaman |
| C5 | ✅ `AGENTS.md` sudah diperbarui 4 Nov 2026 (Project 04–05, keputusan D1–D15) | `agents.md` | Tidak ada aksi; jaga tetap sinkron |
| C6 | Dua sumber kebenaran: `.md` dan `source/*.docx` | root & `source/` | Tetapkan mana yang jadi acuan (rekomendasi: `.md`), lalu ekspor ulang docx setelah semua perbaikan selesai. Jangan mengedit dua tempat sekaligus |
| C7 | File draft berserakan | `temuan_project3.md`, `project4-insight-tiap-predisposition.md` | Pindahkan ke `draft/` atau tandai jelas sebagai arsip supaya tidak tertukar dengan file final |
| C8 | Tidak ada README | root | Buat `README.md` singkat: daftar file, status tiap project, siapa PIC-nya |

---

## 6. Project 05 — audit versi docx dan md

**Yang diaudit:** `source/Project 5 - SKK.docx` (28 Oktober 2026, 22.01) dan `project5.md` (diperbarui 4 November 2026). Md sudah menerima Value/Be-Goals dari docx; docx belum menerima renumbering DP3.x dan perbaikan tabel.

### 6.1 Yang sudah kuat

1. **Value/Be-Goals menyeluruh** diturunkan runtut: value → be-goal → do-goal → motor-goal → kebutuhan psikologis → tiga JTBD. Ini bagian terbaik di Project 05 dan tidak perlu diubah.
2. **Tiga opportunity** masing-masing punya JTBD, fakta pendukung, alasan, bagian desain lama, dan target peningkatan — formatnya lengkap.
3. **PRInCiPleS table** mengutip insight verbatim dari Project 04 dan memetakan PD2/PD3 dengan `rowspan` yang benar.
4. **Enam design principle** memakai format "Aplikasi … harus menawarkan … sehingga … (kebutuhan …)", dan kebutuhan psikologisnya cocok dengan insight.
5. **Design Critique** memakai bukti konkret (83,3%, 35,7%, 42,2 detik, 3,8/7) dan menunjuk elemen layar spesifik, bukan kritik umum.

### 6.2 P0 — bereskan sebelum Project 06

| # | Lokasi | Masalah | Tindakan |
|---|---|---|---|
| E1 | ✅ `project5.md` | **Value/Be-Goals kosong di md** — sudah disalin dari docx (4 Nov 2026); target O3 juga sudah lengkap | Tidak ada aksi |
| E2 | docx + md | **Opportunity 3 memakai DP2.1/DP2.2**, sama dengan Opportunity 2 → nomor ganda | Pakai **DP3.1/DP3.2** (D13); perbarui docx dan dua sel Design Critique |
| E3 | docx + md | **O1 (navigasi) memuat konten terminologi**: paragraf narasi kedua dan DP1.1 "Satu istilah, satu makna" | Pindahkan paragraf itu ke O2 dan ganti DP1.1 jadi prinsip navigasi, **atau** perluas O1 menjadi "navigasi + penamaan" lalu ubah tabel PRInCiPleS. Pilih satu, jangan biarkan dua-duanya |
| E4 | docx + md | **Target peningkatan O1 menyebut "kebutuhan Stimulation"**, padahal O1 soal navigasi (Autonomy/Competence) | Ganti jadi Autonomy dan Competence |

### 6.3 P1 — kredibilitas dan kerapian

| # | Lokasi | Masalah | Tindakan |
|---|---|---|---|
| E5 | docx + md | Kolom **Kontribusi** di tabel anggota kosong; persentase sudah 25% semua | Isi kontribusi per orang |
| E6 | docx + md | Belum ada baris Design Critique untuk prinsip **Opportunity 2** (onboarding, penjelasan kontekstual). Baris DP2.x yang ada merujuk prinsip Opportunity 3 karena nomornya bentrok | Tambah 1–2 baris: tidak ada onboarding, istilah di Pusat Bantuan/Notifikasi tidak konsisten |
| E7 | docx + md | Label **"Contoh Design Principles:"** masih ada; di md isinya placeholder `data:image/png;base64...` | Hapus label contoh, ganti dengan ringkasan enam prinsip atau gambar asli |
| E8 | docx + md | Typo: "emosial" → "emosional"; "Pusat Bantuan(Pembatalan" kurang spasi; "pragmatic & hedonic" campur bahasa | Rapikan |
| E9 | docx + md | "Nabilansyah" (satu L) vs "Nabillansyah" di Project 01 dan `agents.md` | Samakan (lihat B25) |
| E10 | docx + md (Value/Be-Goals) | Masih memakai "kuota" empat kali untuk jatah pengguna | Kalau D9 final, ganti "pertemuan"; kalau belum, biarkan dan catat sebagai konsekuensi |
| E11 | ✅ `project5.md` | Saat impor dari docx, file tersimpan **cp1252**: em dash dan tanda kutip jadi karakter rusak, NBSP masuk ke 12 tempat | Sudah dikonversi ke UTF-8 dan NBSP dinormalkan (4 Nov 2026). Simpan selalu sebagai UTF-8 |
| E12 | ✅ `project5.md` | Tautan **`gambar/principles-diagram.png` hilang** saat update, padahal bagian itu judulnya "PRInCiPleS Diagram" | Sudah dikembalikan di atas tabel |
| E13 | ✅ `project5.md` | Tabel PRInCiPleS diubah ke markdown dengan jumlah sel tidak konsisten (baris I2/I3/I5 hanya 1 sel, I4 hanya 2) | Sudah dinormalkan jadi 3 kolom. Catatan: markdown tidak punya rowspan, jadi di Word sel tidak lagi merge — kalau perlu merge, ekspor dari versi HTML atau atur manual di Word |

### 6.4 Catatan metodologis

- **Jangan mengubah angka** di Project 05 (83,3%, 35,7%, 42,2 detik, 3,8/7, SUS 77,5) — semuanya bisa dilacak ke CSV.
- **PRInCiPleS diagram** yang dipakai adalah `gambar/principles-diagram.png` (versi sederhana, kotak + panah). Jangan kembali ke versi beranimasi.
- **PD1 bukan opportunity**, melainkan guardrail: alur inti tidak diubah dan SUS tidak boleh turun di bawah 77,5. Ini sudah ditulis benar di catatan bawah tabel.
- **Tiga opportunity** (bukan dua) sudah final: O1 navigasi, O2 terminologi & onboarding, O3 visual & hedonic.

---

## 7. Keputusan yang harus diambil tim

Isi kolom "Keputusan" saat rapat, supaya tidak dibahas berulang.

| ID | Pertanyaan | Opsi | Rekomendasi | Konsekuensi kalau salah |
|---|---|---|---|---|
| **D1** | 6 atau 8 partisipan? | (a) 6 + keterbatasan · (b) tambah P7–P8 | 🔄 **Data 6, target 8 tetap jalan.** P7–P8 (remaja, daring) belum diwawancarai; selama datanya belum ada, semua persentase memakai n=6 | Kalau P7–P8 akhirnya masuk, seluruh persentase, SUS, semantic differential, dan tabel perbandingan harus dihitung ulang |
| **D2** | P1 mahasiswa atau IRT? | Ikut data atau ikut rencana | **Ikut data: Mahasiswa** | Persona utama kehilangan wakil; harus diakui di keterbatasan |
| **D3** | Baseline kuota 4,6 atau 4,7? | — | **4,7** (konsisten dengan headline 4,84) | Seluruh tabel perbandingan ikut salah |
| **D4** | Baseline batal 4,8 atau 4,9? | — | **4,9** | Idem |
| **D5** | Misclick baseline pakai tabel atau teks severity? | — | **Tabel 3.2** | Selisih sampai 7,1 poin pada task batal |
| **D6** | Skema penomoran task: T1–T6 atau Task 1–6? | — | **T1–T6** + tabel mapping | Pembaca mengira ada kontradiksi |
| **D7** | Temuan emergent masuk Project 04? | (a) ya, jadi PD4/PS#6 · (b) tidak | ✅ **(b) tidak** sebagai PD4, Problem Space, atau JTBD. Tapi **boleh muncul sebagai kritik desain lama** di Project 05 karena DP1.2 mencakup momen pembatalan (keputusan 4 Nov 2026) | JTBD #3 tetap menggantung; jangan dipakai memilih opportunity |
| **D8** | Task booking 4,2 dikecualikan atau dihitung? | — | **Dihitung, tapi diberi catatan eksklusi eksplisit** | Kalau dihapus diam-diam, terlihat seperti menyembunyikan data |
| **D9** | Istilah pengganti "kuota"? | "Sisa Pertemuan" / "Sisa Sesi" / "Kredit Kelas" / "Jatah Kelas" / tetap "Kuota" + subjudul | ⚠️ **Belum final.** "Sisa Pertemuan" dipakai sementara di Project 05, diagram, dan prototipe supaya tidak kosong; menunggu rapat tim | Kalau istilah berubah, ganti di tiga tempat: kartu `project5.md` (O2 + DP2.2), label diagram, dan microcopy prototipe |
| **D10** | Metode dilaporkan apa adanya atau dilengkapi? | (a) jujur tulis daring + form · (b) lengkapi bukti | **(a)** | Klaim tanpa bukti = risiko akademik |
| **D11** | `.md` atau `.docx` yang jadi acuan? | — | **`.md`**, docx hasil ekspor | Dua versi berbeda saat dikumpulkan |
| **D12** | P5 acquiescence bias diungkap? | — | **Ya, sebagai keterbatasan** | Skor 77,5 terlihat lebih kuat dari kenyataannya |
| **D13** | Penomoran design principle? | DP bebas / ikut nomor opportunity | ✅ **DP<opportunity>.<nomor>**: O1 = DP1.x, O2 = DP2.x, O3 = DP3.x | Nomor ganda seperti DP2.1 di O2 dan O3 membingungkan saat critique dan presentasi |
| **D14** | Gaya diagram PRInCiPleS? | Beranimasi / sederhana | ✅ **Sederhana**: kotak teks + panah, tanpa JS, webfont, atau animasi; ekspor PNG 2× untuk Word | Diagram sulit dicetak dan tidak terbaca di docx |
| **D15** | Jumlah opportunity di Project 05? | Minimum 2 / 3 | ✅ **3 opportunity**: O1 navigasi (JTBD #2), O2 terminologi & onboarding (JTBD #4), O3 visual & hedonic (JTBD #5) | Menambah/menghapus opportunity berarti memperbarui PRInCiPleS, critique, dan diagram |

---

## 8. Checklist tindakan

Urutannya sudah disusun supaya tidak ada pekerjaan ganda. Kerjakan dari atas.

### Tahap 1 — Putuskan dulu (tanpa ini, sisanya bisa salah)

- [~] **D1** Jumlah partisipan → data 6, target 8; P7–P8 belum diwawancarai
- [ ] **D2** Profil P1 final → PIC: Rifky
- [ ] **D3, D4, D5** Angka baseline final → PIC: Naufal
- [ ] **D6** Skema penomoran task → PIC: Naufal
- [x] **D7** Emergent masuk atau tidak → **tidak masuk** sebagai PD4/PS/JTBD; boleh sebagai kritik desain lama
- [ ] **D9** Istilah pengganti "kuota" → rekomendasi "Sisa Pertemuan" sudah ditulis di Project 05, tinggal dikonfirmasi → PIC: seluruh tim
- [ ] **D11** File acuan `.md` atau `.docx` → PIC: Rifky

### Tahap 2 — Perbaiki data (Project 01 & 02)

- [ ] Koreksi kuota 4,6 → 4,7 di `project1.md` dan `project2.md` → PIC: Naufal
- [ ] Sinkronkan angka misclick tabel vs severity di `pengujianAwal.md` → PIC: Naufal
- [ ] Tetapkan n per task dan success rate baseline yang benar → PIC: Naufal
- [ ] Perbaiki NIM Naufal (103022400073) → PIC: Rifky
- [ ] Perbaiki NIM Aruna (103022430015) → PIC: Aruna
- [ ] Tambahkan sesi P6 di jadwal `project2.md` → PIC: Joanne
- [ ] Typo: Responded, Ekspolarsi, checkbox Elevate → PIC: Rifky

### Tahap 3 — Perbaiki Project 03

- [ ] Ganti tabel partisipan jadi 6 baris dengan profil aktual (tandai P7–P8 "belum diwawancarai" kalau tetap ditampilkan) → PIC: Joanne
- [ ] Tulis ulang bagian Metodologi & Pelaksanaan sesuai fakta → PIC: Rifky
- [ ] Tambah subbagian Keterbatasan Penelitian (6 vs 8, komposisi segmen, P2/P4 tanpa transkrip, P5 bias) → PIC: Rifky
- [ ] Tambah tabel mapping T1–T6 ↔ Task Maze → PIC: Naufal
- [ ] Perbaiki label sumber: P2/P4 = kuesioner, bukan transkrip → PIC: Aruna
- [ ] Ganti 4 placeholder base64 dengan `gambar/project3_image1–4.png` + caption → PIC: Aruna
- [ ] Satukan daftar referensi dengan sitasi di teks → PIC: Aruna
- [ ] Isi lampiran secondary research → PIC: Rifky
- [ ] Perbaiki klaim "23 poin di bawah Excellent" → PIC: Joanne
- [ ] Tambah catatan misclick top-up naik 38,5% → PIC: Naufal
- [ ] Tambah catatan task pembatalan memburuk → PIC: Aruna
- [ ] Anonimkan nama di CSV dan link form → PIC: Joanne
- [ ] Rapikan heading dan header tabel kosong → PIC: pemilik bagian

### Tahap 4 — Perbaiki Project 04

- [x] ~~Salin bagian Emergent (E.1–E.4 + I1–I3) ke `project4.md`~~ → **dibatalkan (D7)**
- [x] ~~Tambah Problem Space #6 Transparansi feedback~~ → **dibatalkan (D7)**; JTBD #3 dibiarkan, tapi tidak dipakai di Project 05
- [ ] Petakan ulang PS #4/#5 dengan JTBD → PIC: Joanne
- [ ] Perbaiki kalimat P3 soal arti kuota → PIC: Naufal
- [ ] Pisahkan klaim top-up vs jadwal di I1 → PIC: Naufal
- [ ] Perbaiki rujukan insight PS#5 (hapus I5) → PIC: Joanne
- [ ] Samakan ejaan Nabillansyah → PIC: Rifky

### Tahap 5 — Kebersihan file

- [ ] Simpan semua `.md` sebagai UTF-8 → PIC: Rifky
- [ ] Buat `README.md` daftar file + status → PIC: Rifky
- [ ] Pindahkan file draft ke `draft/` → PIC: Rifky
- [x] Perbarui `AGENTS.md` (Project 04–05, 6 partisipan) → selesai 4 Nov 2026
- [ ] Ekspor ulang semua `.docx` dari `.md` final → PIC: masing-masing

### Tahap 6 — Project 05 (sudah dikerjakan, tinggal sinkron)

- [x] Rumuskan Value/Be-Goals menyeluruh → **sudah ada di docx dan md**
- [x] Pilih 3 opportunity dari 5 JTBD (O1 navigasi, O2 terminologi/onboarding, O3 visual)
- [x] Buat PRInCiPleS diagram + tabel (PD1 guardrail, PD2 → O1/O2, PD3 → O3)
- [x] Tulis Tomorrow's Narrative + 6 Design Principle (DP1.1–DP3.2)
- [x] Isi Design Critique terhadap desain lama
- [x] Sinkronkan Value/Be-Goals dari docx ke md (4 Nov 2026)
- [x] Perbaiki encoding md ke UTF-8 + kembalikan tautan diagram
- [ ] Samakan penomoran O3: DP2.1/DP2.2 di docx **dan md** → **DP3.1/DP3.2**
- [ ] Isi kolom Kontribusi anggota
- [ ] Tambah baris Design Critique untuk prinsip Opportunity 2

### Tahap 7 — Project 06

- [ ] Isi `project6-clean.md`: design challenge, 10 konsep, pilih 2–3, variasi, pemetaan konsep ke insight, concept test plan
- [ ] Jaga konsistensi istilah dan opportunity dengan Project 05

---

## 9. Yang sudah bagus — jangan diubah

Supaya tidak ikut "diperbaiki" dan malah rusak:

1. **Perhitungan SUS** — semua 6 skor partisipan dan rata-rata 77,5 sudah benar (sudah saya cek ulang manual dari CSV).
2. **Perhitungan semantic differential** — 10 dimensi, semua rata-rata benar.
3. **Format insight statement abduktif** ("Karena… kemungkinan… sebab…") — sudah sesuai template dan konsisten di ketiga PD.
4. **Pemetaan be/do/motor-goal** ke tiap insight — rapi dan tidak asal tempel.
5. **Tabel perbandingan baseline vs riset** di `temuan_project3.md` — strukturnya bagus, tinggal koreksi angkanya.
6. **Key Findings per PD** — narasinya kuat dan langsung menjawab predisposition.
7. **Tabel kutipan partisipan** — semua kutipan bisa dilacak ke transkrip/kuesioner.
8. **5 JTBD statement** — sudah mengikuti format When/I want/So I can dengan benar.
9. **Struktur rundown sesi & pembagian peran** — jelas dan bisa dieksekusi.
10. **Rantai Value → Be/Do/Motor-Goal → kebutuhan psikologis → JTBD di Project 05** — runtut dan tidak asal tempel; inilah yang membuat tiga opportunity terasa satu arah.
11. **PRInCiPleS table Project 05** — insight dikutip verbatim dari Project 04, pemetaan PD2/PD3 konsisten, dan PD1 dijaga sebagai guardrail.
12. **Design Critique Project 05** — memakai bukti angka dan elemen layar spesifik, bukan kritik umum.

---

## 10. Usulan urutan kerja

```
Hari 1  : Rapat keputusan D1–D15 (1–2 jam). Tanpa ini, sisanya bisa salah arah.
Hari 2  : Perbaiki data Project 01 & 02 (angka, NIM, jadwal).
Hari 3  : Perbaiki Project 03 bagian identitas & metodologi (partisipan, keterbatasan, mapping task).
Hari 4  : Perbaiki Project 03 bagian bukti (gambar, referensi, lampiran) + Project 04 (PS1, JTBD #5).
Hari 5  : Kebersihan file, ekspor docx, review silang.
Hari 6  : Sinkronkan Project 05 (md ↔ docx, nomor DP, kontribusi), lalu mulai Project 06.
```

**Review silang wajib:** minimal satu orang membaca ulang dokumen yang bukan bagiannya, khususnya untuk mengecek angka. Semua inkonsistensi di dokumen ini lolos justru karena tiap orang hanya membaca bagiannya sendiri.

---

## 11. Lampiran — fakta mentah untuk verifikasi

Kalau ada yang mempertanyakan angka di dokumen ini, tunjukkan sumbernya:

| Fakta | Sumber |
|---|---|
| 6 partisipan, P1 mahasiswa | `temuan/Hasil Kuisioner.csv` kolom terakhir |
| Semua metrik Maze per task | `temuan/Hasil Maze Usability Testing - Sheet1.csv` |
| Skor SUS per partisipan | `temuan/Hasil Kuisioner.csv` kolom 2–11, dihitung dengan rumus SUS |
| Kutipan P1, P3, P5, P6 | `temuan/P1 (Maze).txt`, `P1 (Wawancara Akhiran).txt`, `P3 (Maze).txt`, `P5.txt`, `P6.txt` |
| Tidak ada transkrip P2 & P4 | `temuan/` hanya berisi 5 file transkrip |
| Jawaban terbuka semua partisipan | `temuan/Hasil Kuisioner.csv` kolom 21–29 |
| 4 gambar bukti Project 03 | `gambar/project3_image1–4.png` |
| Baseline lama | `pengujianAwal.md` |
| Isi final Project 05 | `source/Project 5 - SKK.docx` (28 Okt 2026, 22.01) |
| Diagram PRInCiPleS | `gambar/principles-diagram.png` + `principles-diagram.html` |

**Cara cek cepat angka 4,84:** lihat bagian B1. Rumusnya ada di sana dan bisa dihitung ulang dengan kalkulator.
