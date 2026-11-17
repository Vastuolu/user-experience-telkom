# Perubahan pada `project3.md`

**Disusun:** 17 November 2026 · **Bandingkan:** `project3.md` di root (SEBELUM) vs `perbaikan/project3.md` (SESUDAH)

> **Dua jenis perubahan:**
> 1. **Perubahan isi** (angka, fakta, kalimat) — didokumentasikan satu per satu di bawah.
> 2. **Perbaikan karakter encoding** (mojibake `�` menjadi tanda kutip/dash yang benar, NBSP menjadi spasi) — akibat konversi cp1252 → UTF-8, **bukan** perubahan isi. Polanya: `istilah �kuota�` → `istilah “kuota”`, `The 3 C�s` → `The 3 C’s`, `membosankan�menarik` → `membosankan–menarik`. Tidak didokumentasikan satu per satu.
>
> Baris yang tidak disebut di dokumen ini = tidak berubah.

---

## 1. Judul

| | |
|---|---|
| **SEBELUM** | `**Project 03 � Design Research Report**` |
| **SESUDAH** | `**Project 03 — Design Research Report**` |

Jenis: perbaikan encoding (em dash).

---

## 2. Prosedur Design Research › Metodologi (paragraf "Desain risetnya…")

| | |
|---|---|
| **SEBELUM** | "Desain risetnya berupa evaluasi desain yang sudah ada sebelum redesain. Kami melibatkan **8 partisipan, masing-masing dalam sesi individual 60 menit** dengan urutan wawancara, walkthrough, lalu kuesioner. Wawancara dilakukan lebih dulu supaya jawaban tentang arti �kuota kelas� belum terpengaruh oleh tampilan prototipe, dan kuesioner di akhir supaya skor mencerminkan seluruh pengalaman partisipan." |
| **SESUDAH** | "Desain risetnya berupa evaluasi desain yang sudah ada sebelum redesain. Kami melibatkan 8 partisipan (P1 sampai P8). Datanya terkumpul lewat tiga cara yang saling melengkapi: sesi terekam berisi wawancara pembuka dan usability walkthrough think-aloud pada prototipe lama (tersedia sebagai transkrip untuk P1, P3, P5, P6, P7, dan P8), Maze untuk metrik per task (seluruh 8 partisipan), serta kuesioner akhir berisi SUS dan semantic differential (seluruh 8 partisipan). P2 dan P4 hanya mengisi kuesioner, sehingga tidak ada transkrip untuk keduanya. Urutannya tetap wawancara lebih dulu supaya jawaban tentang arti "kuota kelas" belum terpengaruh oleh tampilan prototipe, dan kuesioner di akhir supaya skor mencerminkan seluruh pengalaman partisipan." |

**Alasan:** klaim "sesi individual 60 menit" tidak bisa dibuktikan (isu A4 dari `catatan-perbaikan-project1-5.md`). Sekarang disebut tiga sumber data apa adanya, plus status transkrip per partisipan.

---

## 3. Partisipan › Tabel partisipan

### 3.1 Baris P1

| | |
|---|---|
| **SEBELUM** | `\| 1 \| P1 \| Ibu rumah tangga (30-50 tahun), belum pernah memakai aplikasi Danta Yoga \| Persona utama dan pengguna baru, paling peka terhadap istilah "kuota" dan penataan menu (PD2, PF1, PF2) \|` |
| **SESUDAH** | `\| 1 \| P1 \| Mahasiswa (18-23 tahun), belum pernah memakai aplikasi Danta Yoga \| Pengguna baru yang melek digital, paling peka terhadap istilah "kuota" dan penataan menu (PD2, PF1, PF2) \|` |

**Alasan:** isu P0 #2 / keputusan D2 — data kuesioner menulis "P1(Naufal) Mahasiswa", bukan ibu rumah tangga.

### 3.2 Baris P7

| | |
|---|---|
| **SEBELUM** | `\| 7 \| P7 \| Remaja (16-18 tahun), calon anggota baru. Sesi daring via Teams dengan izin orang tua \| Peka terhadap visual dan tidak sabar dengan proses lambat, relevan untuk kesan tampilan dan titik masuk (PD3, PF2, PF4) \|` |
| **SESUDAH** | `\| 7 \| P7 \| Mahasiswa (18-23 tahun), belum pernah memakai aplikasi Danta Yoga \| Mengusulkan menu dipindah ke bawah, relevan untuk struktur navigasi dan titik masuk (PD2, PF2, PF3) \|` |

**Alasan:** data kuesioner menulis "P7(Rifky) Mahasiswa" — **bukan** remaja. Kolom relevansi disesuaikan karena P7 mengusulkan navigasi bawah, jadi relevan ke PD2/PF2/PF3.

### 3.3 Baris P8

| | |
|---|---|
| **SEBELUM** | `\| 8 \| P8 \| Remaja (16-18 tahun), calon anggota baru, sesi daring via Teams dengan izin orang tua \| Menguji kesan visual dan kejelasan alur pada calon anggota termuda (PD3, PF4) \|` |
| **SESUDAH** | `\| 8 \| P8 \| Mahasiswa (18-23 tahun), belum pernah memakai aplikasi Danta Yoga \| Menilai tampilan "terlalu simpel", relevan untuk kesan visual dan kejelasan alur (PD3, PF4) \|` |

### 3.4 Paragraf setelah tabel

| | |
|---|---|
| **SEBELUM** | "Semua partisipan adalah pengguna nyata atau calon pengguna Danta Yoga, bukan responden acak. **Tiga dari delapan orang (P3, P5, P6) sudah pernah memakai Danta Yoga, sedangkan lima lainnya (P1, P2, P4, P7, P8) belum pernah tetapi sesuai dengan persona calon anggota.** Pengguna yang sudah pernah memakai membantu kami melihat hambatan pada pemakaian berulang (jadwal, riwayat, kuota, responsivitas), sedangkan pengguna baru memperlihatkan hambatan pada pemahaman istilah dan navigasi, dua hal yang ditandai di baseline Maze." |
| **SESUDAH** | "Semua partisipan adalah pengguna nyata atau calon pengguna Danta Yoga, bukan responden acak. Komposisi aktualnya 6 mahasiswa (P1, P4, P5, P6, P7, P8) dan 2 ibu rumah tangga (P2, P3). Ini berbeda dari rencana Project 02 yang memuat 3 ibu rumah tangga, 3 mahasiswa, dan 2 remaja 16-18 tahun: tidak ada satu pun partisipan remaja, sehingga klaim tentang segmen 16-18 tahun tidak dapat dibuat dari riset ini. Pengalaman memakai aplikasi lebih dulu (pengguna baru versus pengguna lama) juga tidak ditanyakan secara langsung, sehingga pembagian itu tidak kami anggap sebagai temuan. Yang dapat kami pastikan, hambatan pada pemahaman istilah dan navigasi muncul pada kedua segmen yang terwakili, dua hal yang memang ditandai di baseline Maze. Persona utama, yaitu ibu rumah tangga, hanya diwakili 2 dari 8 orang, dan ini menjadi keterbatasan yang diakui." |

**Alasan:** isu A3 — klaim "pengguna baru vs lama" tidak punya dasar data (pertanyaan ini tidak ada di kuesioner). Komposisi segmen dilaporkan apa adanya sekaligus mengakui keterbatasan persona utama.

---

## 4. Temuan › Observation Statement PD1 (tabel)

### 4.1 Observation 1.1

| | |
|---|---|
| **SEBELUM** | "Ketika diminta melakukan top-up kuota kelas, seluruh **6 partisipan** berhasil menyelesaikan task dengan success rate 100% dan skor opinion **5.0/5** (100% rated 5), yang mengindikasikan bahwa alur transaksi finansial sudah sangat intuitif dan tidak memerlukan perubahan mendasar." |
| **SESUDAH** | "Ketika diminta melakukan top-up kuota kelas, seluruh **8 partisipan** berhasil menyelesaikan task dengan success rate 100% dan skor opinion **5,0/5** (100% rated 5), yang mengindikasikan bahwa alur transaksi finansial sudah sangat intuitif dan tidak memerlukan perubahan mendasar. **Namun task ini mencatat misclick 35,5% dan durasi 35,6 detik, sehingga yang kuat adalah kepuasan pemakai, bukan kebebasan dari salah klik.**" |

**Alasan:** isu B12 — misclick top-up naik tetapi tidak pernah disebut, sehingga terkesan tanpa cacat.

### 4.2 Observation 1.2

| | |
|---|---|
| **SEBELUM** | "…seluruh partisipan menyelesaikan task dalam waktu rata-rata **12.4 detik** dengan skor **5.0/5**, yang mengindikasikan bahwa alur ini adalah yang paling efisien dan menjadi benchmark untuk fitur lain." |
| **SESUDAH** | "…seluruh **8** partisipan menyelesaikan task dalam waktu rata-rata **12,3 detik** dengan skor **5,0/5** dan **misclick 18,5%**, yang mengindikasikan bahwa alur ini adalah yang paling efisien dan menjadi benchmark untuk fitur lain." |

### 4.3 Observation 1.3

| | |
|---|---|
| **SEBELUM** | "…seluruh partisipan berhasil (100%) dengan skor **4.8/5**, namun P2 menyatakan…" |
| **SESUDAH** | "…seluruh **8** partisipan berhasil (100%) dengan skor **4,9/5**, **durasi 30,1 detik, dan misclick 24,1%**, namun P2 menyatakan…" |

### 4.4 Observation 1.4

| | |
|---|---|
| **SEBELUM** | "…satu-satunya task dengan success rate < 100% (**83.3%**)." |
| **SESUDAH** | "…satu-satunya task dengan success rate < 100% (**87,5%, dengan drop-off 12,5% atau 1 dari 8 partisipan**)." |

### 4.5 Observation 1.5

| | |
|---|---|
| **SEBELUM** | "…sehingga ia abandon task dan memberi skor 1 yang menurunkan rata-rata task ini ke **4.2**, yang mengindikasikan bahwa masalah ini bersifat teknis pada prototype, bukan pada konsep alur pendaftaran." |
| **SESUDAH** | "…sehingga ia abandon task dan memberi skor 1 yang menurunkan rata-rata task ini ke **4,3 (distribusi: 13% skor 1, 25% skor 4, 63% skor 5)**, yang mengindikasikan bahwa masalah ini bersifat teknis pada prototype, bukan pada konsep alur pendaftaran. **Angka 4,3 tetap memenuhi kriteria prioritas Project 02 (di bawah 4,5), tetapi dikecualikan dari interpretasi desain karena artefak prototipe.**" |

**Alasan:** keputusan D8 — catatan eksklusi eksplisit, supaya angka 4,3 tidak dikira sengaja disembunyikan.

### 4.6 Observation 1.6

| | |
|---|---|
| **SEBELUM** | "rata-rata skor SUS dari **6** partisipan adalah **77.5** (di atas patokan 68), namun dengan rentang lebar **67.5–95.0**, yang mengindikasikan bahwa pengalaman penggunaan tidak merata partisipan tertentu (**P2, P6**) masih menemui hambatan yang cukup untuk menjatuhkan skor mereka di bawah 68." |
| **SESUDAH** | "rata-rata skor SUS dari **8** partisipan adalah **77,8** (di atas patokan 68), namun dengan rentang lebar **65,0-95,0**, yang mengindikasikan bahwa pengalaman penggunaan tidak merata partisipan tertentu (**P2, P6, P7**) masih menemui hambatan yang cukup untuk menjatuhkan skor mereka di bawah 68." |

### 4.7 Observation 1.7

| | |
|---|---|
| **SEBELUM** | "dimensi pragmatik (**Kejelasan=6.0, Kepraktisan=6.0, Prediktif=6.2**) mendapat skor konsisten tinggi…" |
| **SESUDAH** | "dimensi pragmatik (**Kejelasan=5,9, Kepraktisan=6,0, Prediktif=6,3**) mendapat skor konsisten tinggi…" |

---

## 5. Temuan › Observation Statement PD2 (tabel)

### 5.1 Observation 2.1

| | |
|---|---|
| **SEBELUM** | "…**5 dari 6 partisipan (83.3%)** menjawab "batas jumlah peserta dalam satu kelas", bukan jatah pertemuan milik pengguna…" |
| **SESUDAH** | "…**7 dari 8 partisipan (87,5%)** menjawab "batas jumlah peserta dalam satu kelas", bukan jatah pertemuan milik pengguna…" |

### 5.2 Observation 2.7

| | |
|---|---|
| **SEBELUM** | "task ini memiliki misclick rate **35.7%** dan waktu rata-rata **42.2 detik** salah satu yang tertinggi dan terlama di antara semua task…" |
| **SESUDAH** | "task ini memiliki misclick rate **32,8%** dan waktu rata-rata **43,8 detik** salah satu yang tertinggi dan terlama di antara semua task…" |

---

## 6. Temuan › Observation Statement PD3 (tabel)

### 6.1 Observation 3.1

| | |
|---|---|
| **SEBELUM** | "rata-rata skor hanya **3.8/7** (terendah dari seluruh dimensi), dengan P4 memberi 1/7 dan P2 memberi 2/7…" |
| **SESUDAH** | "rata-rata skor hanya **4,0/7** (terendah dari seluruh dimensi), dengan P4 memberi 1/7 dan P2 memberi 2/7…" |

### 6.2 Observation 3.2

Hanya perbaikan encoding: `(membosankan�menarik)` → `(membosankan–menarik)`.

### 6.3 Observation 3.8

| | |
|---|---|
| **SEBELUM** | "dimensi pragmatik (rata-rata **6.0-6.2/7**) namun dimensi hedonic lebih rendah (**Ketertarikan=5.3, Kesan=5.5, Inovatif=3.8**)…" |
| **SESUDAH** | "dimensi pragmatik (rata-rata **5,9-6,3/7**) namun dimensi hedonic lebih rendah (**Ketertarikan=5,1, Kesan=5.5, Inovatif=4,0**)…" |

---

## 7. Temuan › Key Findings (tabel)

### 7.1 Baris PD1

| | |
|---|---|
| **SEBELUM** | "**Terkonfirmasi.** Rata-rata SUS **77.5** (di atas 68), semua task utama (top-up, cek jadwal, cek riwayat) mencapai success rate 100% dengan skor opinion **4.5+**. Dimensi pragmatik pada semantic differential konsisten tinggi (**6.0+**). Satu-satunya kegagalan (Task Booking, **83.3%**) bersifat teknis pada prototype, bukan pada konsep alur." |
| **SESUDAH** | "**Terkonfirmasi.** Rata-rata SUS **77,8** (di atas 68), semua task utama (top-up, cek jadwal, cek riwayat) mencapai success rate 100% dengan skor opinion **4,9+**. Dimensi pragmatik pada semantic differential konsisten tinggi (**5,9 sampai 6,3**). Satu-satunya kegagalan (Task Booking, **87,5%**) bersifat teknis pada prototype, bukan pada konsep alur." |

### 7.2 Baris PD2

| | |
|---|---|
| **SEBELUM** | "**Terkonfirmasi kuat.** **83.3% (5/6)** partisipan salah mengartikan "kuota" sebagai batas peserta kelas… Task "Melihat Kuota" tetap menjadi salah satu dengan misclick rate dan durasi tertinggi (**35.7%, 42.2s**)." |
| **SESUDAH** | "**Terkonfirmasi kuat.** **87,5% (7/8)** partisipan salah mengartikan "kuota" sebagai batas peserta kelas… Task "Melihat Kuota" tetap menjadi salah satu dengan misclick rate dan durasi tertinggi (**32,8%, 43,8 detik**)." |

### 7.3 Baris PD3

| | |
|---|---|
| **SEBELUM** | "**Terkonfirmasi.** Skor "Inovatif Design" paling rendah (**3.8/7**). P4 memberi skor 1/7 untuk Ketertarikan dan menyebut tampilan "terlalu membosankan." P1 menyebut "terlalu polos" dan "kurang berwarna." Gap antara dimensi pragmatik (**6.0+**) dan hedonic (**3.8-5.5**) mengonfirmasi bahwa aplikasi fungsional tapi belum menyenangkan sesuai arah Elevate." |
| **SESUDAH** | "**Terkonfirmasi.** Skor "Inovatif Design" paling rendah (**4,0/7**). P4 memberi skor 1/7 untuk Ketertarikan dan menyebut tampilan "terlalu membosankan." P1 menyebut "terlalu polos" dan "kurang berwarna," **sedangkan P8 menilainya "terlalu simpel."** Gap antara dimensi pragmatik (**5,9-6,3**) dan hedonic (**4,0-5,5**) mengonfirmasi bahwa aplikasi fungsional tapi belum menyenangkan sesuai arah Elevate." |

### 7.4 Baris Emergent

| | |
|---|---|
| **SEBELUM** | "**Temuan baru.** Tidak ada konsensus tentang konsekuensi pembatalan kelas (hangus vs dikembalikan). P4 memberi skor terendah (2/5) untuk rasa tenang saat transaksi." |
| **SESUDAH** | "**Temuan baru.** Tidak ada konsensus tentang konsekuensi pembatalan kelas (hangus vs dikembalikan). **5 dari 8 partisipan (62,5%) menjawab "hangus" atau "tidak tahu, aplikasi tidak menjelaskan", padahal aturannya pertemuan dikembalikan.** P4 memberi skor terendah (2/5) untuk rasa tenang saat transaksi." |

**Alasan:** isu A7 — angka 50% lama diganti angka final 62,5% sekaligus bukti eksplisit.

---

## 8. Lampiran › Bukti Primary Research

**Paragraf BARU** (ditambahkan setelah judul bagian, sebelum daftar tautan):

> "Transkrip wawancara dan think-aloud tersedia untuk 6 dari 8 partisipan, yaitu P1 (dua berkas: Maze dan wawancara akhiran), P3, P5, P6, P7, dan P8. P2 dan P4 hanya mengisi kuesioner, sehingga kutipan mereka berasal dari jawaban kuesioner terbuka, bukan transkrip."

**Alasan:** klaim lama "hanya 4 transkrip" salah — `temuan/P7.txt` dan `temuan/P8.txt` sudah ada.

---

## 9. Lampiran › Kutipan Partisipan (tabel)

**9 baris BARU** ditambahkan setelah baris P6 "Oh ini batalkan" (sebelumnya tabel berhenti di situ):

```
| P6 (Mahasiswa) | "batas jumlah peserta dalam satu kelas" *(tentang arti "kuota kelas")* | Salah arti yang sama dengan mayoritas (PD2) |
| P7 (Mahasiswa) | "menu nya jadi di bawah, bukan di atas" *(hal yang ingin diubah)* | Langsung mengusulkan struktur navigasi yang kini diwakili konsep C1 (PD2) |
| P7 (Mahasiswa) | "oke, lucu karna pink" *(tentang warna dan tampilan)* | Warna pink tetap diapresiasi, jadi yang ditambah variasi bukan warna baru (PD3) |
| P7 (Mahasiswa) | "batas jumlah peserta dalam satu kelas" *(tentang arti "kuota kelas")* | Salah arti, memperkuat temuan terminologi (PD2) |
| P7 (Mahasiswa) | "lebih ke instruksinya, kata 'profil' baru muncul di akhir kalimat" *(soal task tersulit)* | Skenario instruksi Maze ikut menentukan kesulitan, bukan hanya antarmuka (Emergent) |
| P8 (Mahasiswa) | "design nya lebih di unikkan, terlalu simpel" *(hal yang ingin diubah)* | Ekspektasi kebaruan visual belum terpenuhi (PD3) |
| P8 (Mahasiswa) | "batas jumlah peserta dalam satu kelas" *(tentang arti "kuota kelas")* | Salah arti, memperkuat temuan terminologi (PD2) |
| P8 (Mahasiswa) | "tidak tahu, aplikasi tidak menjelaskan" *(soal nasib kuota setelah batal)* | Feedback pembatalan tidak transparan (Emergent) |
```

Baris P3–P6 yang lama tidak berubah (hanya perbaikan encoding di tanda kutip).

---

## 10. Lampiran › Perbandingan dengan skor SUS sebelumnya

### 10.1 Item 1 "Skor SUS sebagai baseline baru"

| | |
|---|---|
| **SEBELUM** | "Project 01 belum memakai SUS, jadi skor SUS rata-rata **77.5** dari riset ini menjadi baseline kuantitatif formal pertama. Dengan skor ini, aplikasi berada di kategori **Good namun masih 23 poin di bawah rata-rata Excellent (100)**. **Dua partisipan (P2 dan P6)** berada di bawah patokan 68, menandakan bahwa pengalaman belum konsisten untuk semua segmen." |
| **SESUDAH** | "Project 01 belum memakai SUS, jadi skor SUS rata-rata **77,8** dari riset ini menjadi baseline kuantitatif formal pertama. Dengan skor ini, aplikasi berada di kategori **Good, sekitar 7,5 poin di bawah ambang Excellent (85,3)**. **Tiga partisipan (P2, P6, dan P7)** berada di bawah patokan 68, menandakan bahwa pengalaman belum konsisten untuk semua segmen." |

**Alasan:** isu P1 #13 (klaim "23 poin di bawah rata-rata Excellent (100)" salah konsep — Excellent dimulai ±85,3, bukan 100) + data baru.

### 10.2 Item 2 "Opinion scale task-level"

| | |
|---|---|
| **SEBELUM** | "Rata-rata opinion scale riset ini (**4.70/5**) sedikit lebih rendah dari baseline Project 01 (**4.84/5**), perbedaan **-0.14** poin. Penurunan ini terutama disebabkan oleh Task Mendaftar Kelas (**4.2** vs 5.0 baseline) yang dipengaruhi masalah prototype. Bila task tersebut dikecualikan, rata-rata menjadi **4.80/5** hampir identik dengan baseline." |
| **SESUDAH** | "Rata-rata opinion scale riset ini (**4,67/5**) sedikit lebih rendah dari baseline Project 01 (**4,84/5**), perbedaan **-0,17** poin. Penurunan ini terutama disebabkan oleh Task Mendaftar Kelas (**4,25** vs 5.0 baseline) yang dipengaruhi masalah prototype. Bila task tersebut dikecualikan, rata-rata menjadi **4,75/5**, jauh lebih dekat ke baseline." |

### 10.3 Item 3 "Konfirmasi masalah yang sama"

| | |
|---|---|
| **SEBELUM** | "Istilah "kuota" tetap menjadi masalah terbesar bahkan lebih terkonfirmasi (**83.3%** salah arti vs temuan kualitatif di Project 01). · Melihat Kuota tetap menjadi task dengan misclick rate dan durasi tinggi (**35.7%, 42.2s**), meskipun membaik dibanding baseline (**47.1%, 98.7s**)." |
| **SESUDAH** | "Istilah "kuota" tetap menjadi masalah terbesar bahkan lebih terkonfirmasi (**87,5%** salah arti vs temuan kualitatif di Project 01). · Melihat Kuota tetap menjadi task dengan misclick rate dan durasi tinggi (**32,8%, 43,8 detik**), meskipun membaik dibanding baseline (**47,1%, 98,7 detik**)." |

### 10.4 Item 4 "Temuan baru yang melengkapi baseline"

| | |
|---|---|
| **SEBELUM** | "Feedback pembatalan tidak pernah teridentifikasi eksplisit di Project 01, namun riset ini mengungkap bahwa **50%** partisipan tidak tahu konsekuensi pembatalan." |
| **SESUDAH** | "Feedback pembatalan tidak pernah teridentifikasi eksplisit di Project 01, namun riset ini mengungkap bahwa **62,5% partisipan (5 dari 8)** tidak tahu atau salah tentang konsekuensi pembatalan." |

### 10.5 Item 5 "Tidak ada temuan yang membantah baseline"

| | |
|---|---|
| **SEBELUM** | "Arah Elevate semakin terkonfirmasi karena fungsionalitas dasar sudah kuat (SUS **77.5**, success rate 100% untuk **5/6 task**) namun aspek hedonic (Inovatif **3.8/7**)…" |
| **SESUDAH** | "Arah Elevate semakin terkonfirmasi karena fungsionalitas dasar sudah kuat (SUS **77,8**, success rate 100% untuk **5 dari 6 task**) namun aspek hedonic (Inovatif **4,0/7**)…" |

> **Catatan penting:** "5 dari 6" di kalimat ini merujuk **jumlah task** (5 dari 6 task mencapai success 100%), **bukan** jumlah partisipan. Penyebutnya tetap 6 karena jumlah task memang 6. Pada awalnya sempat salah diganti menjadi "7 dari 8 task" akibat penggantian massal, lalu dikoreksi kembali.

### 10.6 Penomoran list

Item 2–5 sebelumnya **seluruhnya ditulis "1."** (isu P2 #33) → sekarang "2.", "3.", "4.", "5.".

---

## 11. Aktivitas/Kontribusi Masing-masing Anggota

| | |
|---|---|
| **SEBELUM** | `\| 103022400073 \| Muhamad Naufal Nabilansyah \| Temuan/Findings, Partisipan, Catatan(Redesign) \| 25 \|` |
| **SESUDAH** | `\| 103022400073 \| Muhamad Naufal Nabillansyah \| Temuan/Findings, Partisipan, Catatan(Redesign) \| 25 \|` |

**Alasan:** isu B25 (ejaan nama: dua L).

---

## 12. Koreksi tambahan: transkrip P4 ditemukan (17 Nov 2026)

Setelah dokumen ini disusun, tim menerima **transkrip P4** (`temuan/P4.txt`, sesi 2026-10-14 18:40:21) yang sebelumnya dikira tidak ada. Ini mengubah beberapa klaim dan menambah kutipan:

### 12.1 Metodologi (paragraf "Desain risetnya…")
| | |
|---|---|
| **SEBELUM (versi revisi awal)** | "…tersedia sebagai transkrip untuk P1, P3, P5, P6, P7, dan P8) … **P2 dan P4 hanya mengisi kuesioner, sehingga tidak ada transkrip untuk keduanya.**" |
| **SESUDAH** | "…tersedia sebagai transkrip untuk P1, P3, **P4**, P5, P6, P7, dan P8) … **Hanya P2 yang tidak memiliki transkrip, sehingga kutipannya semata-mata berasal dari kuesioner terbuka.**" |

### 12.2 Lampiran › Bukti Primary Research
| | |
|---|---|
| **SEBELUM** | "Transkrip wawancara dan think-aloud tersedia untuk **6** dari 8 partisipan, yaitu P1 (dua berkas: Maze dan wawancara akhiran), P3, **P5, P6, P7, dan P8**. **P2 dan P4 hanya mengisi kuesioner**, sehingga kutipan mereka berasal dari jawaban kuesioner terbuka, bukan transkrip." |
| **SESUDAH** | "Transkrip wawancara dan think-aloud tersedia untuk **7** dari 8 partisipan, yaitu P1 (dua berkas: Maze dan wawancara akhiran), P3, **P4**, P5, P6, P7, dan P8. **Hanya P2 yang tidak memiliki transkrip**, sehingga kutipan P2 berasal dari jawaban kuesioner terbuka, bukan transkrip." |

### 12.3 Observation 2.1 — ditambah bukti dari transkrip P4
| | |
|---|---|
| **SEBELUM** | "…7 dari 8 partisipan (87,5%) menjawab "batas jumlah peserta dalam satu kelas"… \| **Kuesioner (semua partisipan)**" |
| **SESUDAH** | "…7 dari 8 partisipan (87,5%) menjawab "batas jumlah peserta dalam satu kelas"… **Pada transkrip P4 bahkan terlihat pemahamannya bergeser dua kali: awalnya "jumlah maksimum orang-orang yang ikut kelasnya", lalu "kuota kayak mobile data yang bisa dipake dalam kelas".** \| **Kuesioner & Transkrip (semua partisipan)**" |

**Alasan:** transkrip P4 mengungkap pola "pemahaman tidak stabil" yang sama dengan P3, sekaligus menambah satu interpretasi salah yang belum pernah tercatat ("mobile data dalam kelas"). Ini memperkuat klaim 87,5%.

### 12.4 Observation 2.3 (sumber data)
Sumber "Transkrip P3, P5, P6, dan Kuesioner P7, P8" → "Transkrip P3, **P4**, P5, P6, dan Kuesioner P7, P8".

### 12.5 Kutipan Partisipan — 5 baris BARU untuk P4
Ditambahkan setelah baris P4 "Terlalu membosankan cari UI design…" dan sebelum baris P4 "Tidak tahu, aplikasi tidak menjelaskan.":

```
| P4 (Mahasiswa) | "The website design is soo fucking boring." *(kesan pertama saat sesi dimulai)* | Keluhan visual paling tajam dari seluruh partisipan, memperkuat temuan PD3 |
| P4 (Mahasiswa) | "At first kayak...jumlah maksimum orang-orang yang ikut kelasnya, tapi pas ngeliat top-up jadi bingung. So like, I thought 'kuota' kayak mobile data yang bisa dipake dalam kelas gitu...that's kinda stupid." *(tentang arti "kuota kelas")* | Pemahaman bergeser dua kali — pola sama dengan P3 yang tidak stabil, plus satu interpretasi baru ("mobile data dalam kelas") yang memperkuat PD2 |
| P4 (Mahasiswa) | "It's super conventional design." | Tampilan dinilai tidak menawarkan kebaruan, konsisten dengan skor Inovatif 4,0/7 (PD3) |
| P4 (Mahasiswa) | "The streets are calling it the most mediocre app you've used." | Kesan keseluruhan rendah, konsisten dengan skor Ketertarikan 1/7 (PD3) |
| P4 (Mahasiswa) | "I'm pretty sure the majority of people visiting the website are going to be middle-aged moms... I don't imagine it'd be easy for the target demographic to be using this thing." *(tentang target pengguna)* | Menyoroti ketidakcocokan desain dengan persona utama (IRT) — relevan dengan keterbatasan komposisi segmen (Emergent, lihat keputusan D17) |
```

### 12.6 Key Findings PD3 dan Emergent
- **Baris PD3:** ditambah kutipan transkrip P4: *"bahkan di transkrip menyebutnya 'soo fucking boring' dan 'the most mediocre app'"*.
- **Baris Emergent:** ditambah observasi P4 soal ketidakcocokan desain dengan persona utama IRT.

---

## 13. Yang TIDAK berubah di file ini

Isu lama yang **bukan** urusan data P7–P8 dan masih perlu dikerjakan terpisah:

- Tabel mapping T1–T6 ↔ Task Maze (isu P1 #14) — belum dibuat.
- Klaim navigasi awal/T0 yang tidak pernah dijalankan (isu P0 #10).
- Daftar referensi tidak sinkron dengan sitasi di teks (isu P1 #11).
- Lampiran secondary research masih kosong (isu P1 #12).
- Catatan keterbatasan bias acquiescence P5 belum ditulis (isu P1 #15, keputusan D12).
- 4 placeholder `![](data:image/png;base64...)` belum diganti `gambar/project3_image1–4.png` (isu P0 #4).
- Header tabel kosong dan hierarki heading (isu P1 #18).
