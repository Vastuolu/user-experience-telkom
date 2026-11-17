# Perubahan pada `project4.md`

**Disusun:** 17 November 2026 · **Bandingkan:** `project4.md` di root (SEBELUM) vs `perbaikan/project4.md` (SESUDAH)

> **Dua jenis perubahan:**
> 1. **Perubahan isi** (angka, fakta, kalimat) — didokumentasikan satu per satu di bawah.
> 2. **Perbaikan karakter encoding** (mojibake `�` → tanda kutip/dash yang benar, NBSP → spasi) — akibat konversi cp1252 → UTF-8, **bukan** perubahan isi. Polanya: `istilah �kuota kelas�` → `istilah “kuota kelas”`. Tidak didokumentasikan satu per satu.
>
> Baris yang tidak disebut di dokumen ini = tidak berubah.

---

## 1. Insight Tiap Predisposition › PD1 Observation Statement (tabel)

### 1.1 Observation 1.1

| | |
|---|---|
| **SEBELUM** | "Seluruh **6** partisipan berhasil melakukan top-up kuota dengan success rate 100% dan skor opinion **5.0/5** (100% rated 5)." |
| **SESUDAH** | "Seluruh **8** partisipan berhasil melakukan top-up kuota dengan success rate 100% dan skor opinion **5,0/5** (100% rated 5), **dengan misclick 35,5% dan durasi 35,6 detik**." |

**Alasan:** terlewat pada pengerjaan awal, ditemukan saat verifikasi diff. Sekaligus menutup isu B12 (misclick top-up tidak pernah disebut).

### 1.2 Observation 1.2

| | |
|---|---|
| **SEBELUM** | "Seluruh partisipan mengecek kelas yang sudah dibooking dalam rata-rata **12.4 detik** dengan skor **5.0/5**, alur tercepat sekaligus benchmark." |
| **SESUDAH** | "Seluruh **8** partisipan mengecek kelas yang sudah dibooking dalam rata-rata **12,3 detik** dengan skor **5,0/5** dan **misclick 18,5%**, alur tercepat sekaligus benchmark." |

### 1.3 Observation 1.3

| | |
|---|---|
| **SEBELUM** | "Seluruh partisipan berhasil mengecek riwayat transaksi (100%, skor **4.8/5**), namun P2 menyatakan "saya bingung cari kemana"." |
| **SESUDAH** | "Seluruh partisipan berhasil mengecek riwayat transaksi (100%, skor **4,9/5**), namun P2 menyatakan "saya bingung cari kemana"." |

### 1.4 Observation 1.4

| | |
|---|---|
| **SEBELUM** | "Task mendaftar kelas menjadi satu-satunya task dengan success rate di bawah 100% (**83.3%**); P3 abandon setelah halaman "Daftar" dead-end…" |
| **SESUDAH** | "Task mendaftar kelas menjadi satu-satunya task dengan success rate di bawah 100% (**87,5%**); P3 abandon setelah halaman "Daftar" dead-end…" |

### 1.5 Observation 1.5

| | |
|---|---|
| **SEBELUM** | "Rata-rata SUS **77.5** (di atas patokan 68) dengan rentang lebar **67.5 sampai 95.0**, dan **P2 serta P6** berada di bawah 68." |
| **SESUDAH** | "Rata-rata SUS **77,8** (di atas patokan 68) dengan rentang lebar **65,0 sampai 95,0**, dan **P2, P6, serta P7** berada di bawah 68." |

### 1.6 Observation 1.6

| | |
|---|---|
| **SEBELUM** | "Dimensi pragmatik semantic differential konsisten tinggi (**Kejelasan 6.0, Kepraktisan 6.0, Prediktif 6.2**)." |
| **SESUDAH** | "Dimensi pragmatik semantic differential konsisten tinggi (**Kejelasan 5,9, Kepraktisan 6,0, Prediktif 6,3**)." |

**Alasan:** terlewat pada pengerjaan awal, ditemukan saat verifikasi diff.

---

## 2. Insight Tiap Predisposition › PD1 Insight Statement (tabel)

### 2.1 I1 (sekaligus memperbaiki isu B23)

| | |
|---|---|
| **SEBELUM** | "Karena **top-up dan pengecekan jadwal berhasil 100% dengan skor sempurna 5.0/5 serta waktu tercepat (12.4 detik)**, kemungkinan pengguna sudah memiliki mental model yang matang…" |
| **SESUDAH** | "Karena **pengecekan jadwal berhasil 100% dengan skor sempurna 5,0/5 dan waktu tercepat (12,3 detik), sementara top-up juga unggul pada kepuasan (5,0/5) meski misclick-nya 35,5%**, kemungkinan pengguna sudah memiliki mental model yang matang…" |

**Alasan:** isu B23 — klaim top-up dan jadwal tercampur. 12,4 detik (kini 12,3) milik jadwal, sedangkan top-up durasinya 35,6 detik dengan misclick tertinggi. Klaim kini dipisah per task.

### 2.2 I3

| | |
|---|---|
| **SEBELUM** | "Karena satu-satunya kegagalan task (booking, **83.3%**) berasal dari dead-end pada prototipe…" |
| **SESUDAH** | "Karena satu-satunya kegagalan task (booking, **87,5%**) berasal dari dead-end pada prototipe…" |

### 2.3 I4

| | |
|---|---|
| **SEBELUM** | "Karena skor SUS bervariasi lebar (**67.5 sampai 95.0**) dengan **2 dari 6** partisipan di bawah 68…" |
| **SESUDAH** | "Karena skor SUS bervariasi lebar (**65,0 sampai 95,0**) dengan **3 dari 8** partisipan di bawah 68…" |

### 2.4 I5

| | |
|---|---|
| **SEBELUM** | "Karena dimensi pragmatik tinggi (**6.0 sampai 6.2**) sementara dimensi hedonic jauh lebih rendah…" |
| **SESUDAH** | "Karena dimensi pragmatik tinggi (**5,9 sampai 6,3**) sementara dimensi hedonic jauh lebih rendah…" |

**Alasan:** terlewat pada pengerjaan awal, ditemukan saat verifikasi diff.

---

## 3. Insight Tiap Predisposition › PD2 Observation Statement (tabel)

### 3.1 Observation 2.1 (sekaligus memperbaiki isu B22)

| | |
|---|---|
| **SEBELUM** | "**5 dari 6 partisipan (83.3%)** mengartikan "kuota kelas" sebagai "batas jumlah peserta dalam satu kelas", bukan jatah pertemuan milik pengguna; hanya P3 yang menjawab benar di kuesioner, **padahal di wawancara pembuka P3 juga menjawab "pembatasan jumlah aplikan yang boleh ikut"**." |
| **SESUDAH** | "**7 dari 8 partisipan (87,5%)** mengartikan "kuota kelas" sebagai "batas jumlah peserta dalam satu kelas", bukan jatah pertemuan milik pengguna; hanya P3 yang menjawab benar di kuesioner, **dan pemahaman P3 pun tidak stabil karena di wawancara pembuka ia sempat menjawab "pembatasan jumlah aplikan yang boleh ikut"**." |

**Alasan:** isu B22 — kata "padahal" dipakai untuk hal yang saling bertentangan, padahal kalimatnya justru menunjukkan dua fakta yang **mendukung** satu sama lain (P3 tidak stabil). Diganti frasa "pemahaman P3 pun tidak stabil karena…".

### 3.2 Observation 2.3

| | |
|---|---|
| **SEBELUM** | "Pengguna lama (P3, IRT) dan pengguna melek digital (P5 "batas member untuk kelas"; P6 "Kota yang berkelas?") juga salah mengartikan istilah ini." Sumber: "Transkrip P3, P5, P6" |
| **SESUDAH** | "Pengguna lama (P3, IRT) dan pengguna melek digital (P5 "batas member untuk kelas"; P6 "Kota yang berkelas?"; **P7 dan P8 keduanya "batas jumlah peserta dalam satu kelas"**) juga salah mengartikan istilah ini." Sumber: "Transkrip P3, P5, P6, **dan Kuesioner P7, P8**" |

### 3.3 Observation 2.4

| | |
|---|---|
| **SEBELUM** | "Task melihat kuota memiliki misclick rate **35.7%** dan durasi rata-rata **42.2 detik**…" |
| **SESUDAH** | "Task melihat kuota memiliki misclick rate **32,8%** dan durasi rata-rata **43,8 detik**…" |

---

## 4. Insight Tiap Predisposition › PD2 Insight Statement (tabel)

### 4.1 I1

| | |
|---|---|
| **SEBELUM** | "Karena **83.3%** partisipan mengartikan "kuota" sebagai batas peserta kelas…" |
| **SESUDAH** | "Karena **87,5%** partisipan mengartikan "kuota" sebagai batas peserta kelas…" |

### 4.2 I3

| | |
|---|---|
| **SEBELUM** | "Karena pengguna lama maupun pengguna melek digital (**P3, P5, P6**) ikut salah mengartikan…" |
| **SESUDAH** | "Karena pengguna lama maupun pengguna melek digital (**P3, P5, P6, P7, P8**) ikut salah mengartikan…" |

### 4.3 I4

| | |
|---|---|
| **SEBELUM** | "Karena task melihat kuota mencatat misclick **35.7%** dan durasi **42.2 detik** meski akhirnya berhasil…" |
| **SESUDAH** | "Karena task melihat kuota mencatat misclick **32,8%** dan durasi **43,8 detik** meski akhirnya berhasil…" |

---

## 5. Insight Tiap Predisposition › PD3 Observation Statement (tabel)

### 5.1 Observation 3.1

| | |
|---|---|
| **SEBELUM** | "Dimensi "Inovatif Design" memperoleh skor terendah pada semantic differential, rata-rata hanya **3.8/7**, dengan P4 memberi 1/7 dan P2 memberi 2/7." |
| **SESUDAH** | "Dimensi "Inovatif Design" memperoleh skor terendah pada semantic differential, rata-rata hanya **4,0/7**, dengan P4 memberi 1/7 dan P2 memberi 2/7." |

### 5.2 Observation 3.6

| | |
|---|---|
| **SEBELUM** | "Terdapat gap antara dimensi pragmatik (**6.0 sampai 6.2/7**) dan hedonic (Ketertarikan **5.3**, Kesan 5.5, Inovatif **3.8**)." |
| **SESUDAH** | "Terdapat gap antara dimensi pragmatik (**5,9 sampai 6,3/7**) dan hedonic (Ketertarikan **5,1**, Kesan 5.5, Inovatif **4,0**)." |

---

## 6. Insight Tiap Predisposition › PD3 Insight Statement (tabel)

### 6.1 I1

| | |
|---|---|
| **SEBELUM** | "Karena skor "Inovatif Design" paling rendah (**3.8/7**) di antara semua dimensi…" |
| **SESUDAH** | "Karena skor "Inovatif Design" paling rendah (**4,0/7**) di antara semua dimensi…" |

### 6.2 I4

| | |
|---|---|
| **SEBELUM** | "Karena gap antara dimensi pragmatik (**6.0**) dan hedonic (**3.8 sampai 5.5**) cukup lebar…" |
| **SESUDAH** | "Karena gap antara dimensi pragmatik (**5,9-6,3**) dan hedonic (**4,0 sampai 5,5**) cukup lebar…" |

---

## 7. Rangkuman Insight & Problem Space (paragraf "Statement Insight Menyeluruh")

| | |
|---|---|
| **SEBELUM** | "…Hal ini terlihat dari rata-rata skor SUS sebesar **77,5** dan keberhasilan tinggi pada sebagian besar task, tetapi **83,3%** partisipan masih salah mengartikan istilah �kuota kelas� sebagai batas jumlah peserta… Dari sisi visual, skor inovasi desain yang hanya **3,8/7** menunjukkan… Riset juga menemukan kurangnya transparansi feedback mengenai konsekuensi pembatalan kelas." |
| **SESUDAH** | "…Hal ini terlihat dari rata-rata skor SUS sebesar **77,8** dan keberhasilan tinggi pada sebagian besar task, tetapi **87,5%** partisipan masih salah mengartikan istilah "kuota kelas" sebagai batas jumlah peserta… Dari sisi visual, skor inovasi desain yang hanya **4,0/7** menunjukkan… Riset juga menemukan kurangnya transparansi feedback mengenai konsekuensi pembatalan kelas, **terlihat dari 62,5% partisipan (5 dari 8) yang menjawab "hangus" atau tidak tahu, padahal aturannya pertemuan dikembalikan**." |

**Alasan:** kalimat terakhir sebelumnya hanya menyebut "menemukan kurangnya transparansi" tanpa angka — sekarang diberi bukti 62,5%.

---

## 8. Aktivitas/Kontribusi Masing-masing Anggota (tabel)

| | |
|---|---|
| **SEBELUM** | `\| 103022400003 \| Rifky Muhammad Prayudhi \| Revisi Project 3, Wawancara tambahan (untuk memenuhi requirements 8 orang yang kemarin kurang) \| 25 \|` |
| **SESUDAH** | `\| 103022400003 \| Rifky Muhammad Prayudhi \| Revisi Project 3, wawancara tambahan P7 dan P8 sehingga data lengkap menjadi 8 partisipan \| 25 \|` |

Plus perbaikan ejaan di baris Naufal: `Muhamad Naufal **Nabilansyah**` → `Muhamad Naufal **Nabillansyah**` (isu B25).

---

## 9. Koreksi tambahan: transkrip P4 ditemukan (17 Nov 2026)

### 9.1 Observation 2.3 — sumber data & isi
| | |
|---|---|
| **SEBELUM** | "Pengguna lama (P3, IRT) dan pengguna melek digital (P5 "batas member untuk kelas"; P6 "Kota yang berkelas?"; P7 dan P8 keduanya "batas jumlah peserta dalam satu kelas") juga salah mengartikan istilah ini." Sumber: "Transkrip P3, P5, P6, dan Kuesioner P7, P8" |
| **SESUDAH** | "Pengguna lama (P3, IRT) dan pengguna melek digital (**P4 yang di transkrip menjelaskan interpretasinya bergeser dua kali**; P5 "batas member untuk kelas"; P6 "Kota yang berkelas?"; P7 dan P8 keduanya "batas jumlah peserta dalam satu kelas") juga salah mengartikan istilah ini." Sumber: "Transkrip P3, **P4**, P5, P6, dan Kuesioner P7, P8" |

### 9.2 Insight PD2-I3 — daftar partisipan
| | |
|---|---|
| **SEBELUM** | "Karena pengguna lama maupun pengguna melek digital (**P3, P5, P6, P7, P8**) ikut salah mengartikan…" |
| **SESUDAH** | "Karena pengguna lama maupun pengguna melek digital (**P3, P4, P5, P6, P7, P8**) ikut salah mengartikan…" |

---

## 10. Yang TIDAK berubah di file ini

Isu lama yang **bukan** urusan data P7–P8 dan masih perlu dikerjakan terpisah:

- PD2-I2 belum dimasukkan ke Problem Space mana pun (isu P1 #18) — seharusnya ke PS1.
- JTBD #5 baru menunjuk PS3, padahal PD3-I5 ada di PS4 (isu P1 #19).
- JTBD #3 menunjuk "Transparansi feedback" yang tidak ada sebagai Problem Space (isu P1 #20) — dibiarkan sesuai keputusan D7, jangan dipakai di Project 05.
- PS5 masih merujuk I5 yang isinya gap hedonic, bukan konsistensi (isu P1 #24).
