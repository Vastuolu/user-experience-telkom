# Perubahan pada `agents.md`

**Disusun:** 17 November 2026 · **Bandingkan:** `agents.md` di root (SEBELUM) vs `perbaikan/agents.md` (SESUDAH)

> File ini **tidak** mengalami perubahan encoding (sudah UTF-8 sejak awal). Seluruh perubahan bersifat isi. Baris yang tidak disebut di dokumen ini = tidak berubah.

---

## 1. Bagian Header (setelah baris judul)

| | |
|---|---|
| **SEBELUM** | `**Terakhir diperbarui:** 4 November 2026.` |
| **SESUDAH** | `**Terakhir diperbarui:** 17 November 2026 (penambahan data P7–P8, seluruh angka dihitung ulang ke n=8).` |

---

## 2. Aturan Kerja nomor 3

| | |
|---|---|
| **SEBELUM** | "3. **Partisipan: data 6, target 8.** Yang sudah diwawancarai/diisi hanya P1–P6. P7–P8 (remaja 16–18, daring) **belum punya data**. Selama belum ada, semua persentase memakai pembagi 6 dan tabel partisipan harus menandai P7–P8 sebagai "belum diwawancarai". Begitu P7–P8 masuk, **hitung ulang** seluruh persentase, tabel perbandingan, SUS, semantic differential, dan klaim "5 dari 6"." |
| **SESUDAH** | "3. **Partisipan: data 8 (P1–P8), tetapi tanpa segmen remaja.** P7–P8 sudah diwawancarai dan masuk kuesioner (21/10/2026), sehingga seluruh persentase memakai pembagi 8. **Perhatikan:** P7–P8 ternyata **Mahasiswa**, bukan Remaja seperti rencana Project 02. Komposisi aktual: 6 mahasiswa + 2 ibu rumah tangga + **0 remaja**. Jangan membuat klaim apa pun tentang segmen 16–18 tahun." |

**Alasan:** aturan lama bersifat "kalau nanti P7–P8 masuk, hitung ulang". Kondisi itu sudah terjadi, jadi aturannya diganti dengan keadaan final plus peringatan soal komposisi segmen.

---

## 3. Keputusan & Status (tabel)

### 3.1 Baris D1

| | |
|---|---|
| **SEBELUM** | `\| **D1** \| **Data 6 partisipan, target 8 menyusul** \| 🔄 Berjalan \| Analisis memakai n=6 sampai P7–P8 benar-benar diwawancarai. Project 03 sudah menampilkan 8 baris, jadi beri tanda "belum diwawancarai" atau kembalikan ke 6 + keterbatasan \|` |
| **SESUDAH** | `\| **D1** \| Data 6 partisipan, target 8 menyusul \| ✅ **Selesai 17 Nov 2026** \| P7–P8 masuk (21/10/2026), n=8. Seluruh persentase, SUS, dan semantic differential sudah dihitung ulang. **Catatan:** P7–P8 ternyata Mahasiswa, bukan Remaja — lihat D17 \|` |

### 3.2 Baris D12

| | |
|---|---|
| **SEBELUM** | `\| **D12** \| Bias acquiescence P5 **diungkap** sebagai keterbatasan \| ✅ Final \| Belum ditulis di \`project3.md\`; skor SUS 77,5 terlihat lebih kuat dari kenyataan \|` |
| **SESUDAH** | `\| **D12** \| Bias acquiescence P5 **diungkap** sebagai keterbatasan \| ✅ Final \| Belum ditulis di \`project3.md\`. Sudah dicek: P7 dan P8 **tidak** menunjukkan pola acquiescence, jadi P5 tetap satu-satunya kasus \|` |

**Alasan:** P7 dan P8 diverifikasi manual dari `Hasil Kuisioner.csv` (P7: 3,2,4,1,3,3,2,1,4,3 — konsisten; P8: 4,1,5,1,5,1,5,1,4,2 — konsisten). Jadi catatan acquiescence tetap khusus P5.

### 3.3 Tiga keputusan BARU (D17–D19)

Ditambahkan setelah baris D16:

```
| **D17** | Bagaimana melaporkan komposisi partisipan? | ⚠️ **Perlu rapat** | Aktual 6 mahasiswa + 2 IRT + 0 remaja, bukan 3/3/2 seperti rencana. Rekomendasi: tulis apa adanya plus keterbatasan eksplisit. Jangan menyebut klaim segmen remaja |
| **D18** | Apakah klaim segmen remaja dihapus dari semua dokumen? | ⚠️ **Perlu rapat** | Karena 0 partisipan remaja, seluruh klaim soal 16–18 tahun harus gugur, termasuk kriteria partisipan concept test kalau tidak mau lagi merekrut remaja |
| **D19** | Anonimkan nama asli di transkrip P7/P8 dan CSV | 🔄 Berjalan | Nama responden masih ada di `temuan/P7.txt`, `temuan/P8.txt`, dan kolom Partisipan `Hasil Kuisioner.csv`. Wajib dibereskan sebelum dikumpulkan |
```

**Alasan:** ketiganya muncul dari data P7–P8 dan tidak tercakup keputusan D1–D16.

---

## 4. Angka Acuan › Pengujian baru (Maze)

### 4.1 Judul bagian dan baris sumber

| | |
|---|---|
| **SEBELUM** | `### Pengujian baru (Maze, 6 partisipan)`<br>`Sumber: \`temuan/Hasil Maze Usability Testing - Sheet1.csv\`.` |
| **SESUDAH** | `### Pengujian baru (Maze, 8 partisipan)`<br>`Sumber: \`temuan/Hasil Maze Usability Testing - Sheet1.csv\`. Angka 6 partisipan diarsipkan di \`temuan/Arsip Hasil Maze Usability Testing (6 partisipan).csv\`.` |

### 4.2 Isi tabel (seluruh enam baris diganti)

| Task | SEBELUM | SESUDAH |
|---|---|---|
| Cek jadwal dibooking | 100% · 5,0 · 22,7% · 12,4 s | 100% · 5,0 · **18,5%** · **12,3 s** |
| Daftar kelas | **83,3%** · **4,2** · 20,0% · 21,7 s | **87,5%** · **4,3** · **31,3%** · **25,7 s** |
| Riwayat top-up | 100% · 4,8 · 22,2% · 34,5 s | 100% · **4,9** · 24,1% · **30,1 s** |
| Top-up | 100% · 5,0 · 38,5% · 31,7 s | 100% · 5,0 · **35,5%** · **35,6 s** |
| Lihat kuota | 100% · **4,7** · 35,7% · 42,2 s | 100% · **4,4** · **32,8%** · **43,8 s** |
| Batalkan kelas | 100% · 4,5 · 27,1% · 48,3 s | 100% · 4,5 · **24,7%** · **42,0 s** |

### 4.3 Paragraf BARU di bawah tabel

> "Rata-rata opinion scale = **4,67/5** (4,75 bila Task booking dikecualikan)."

### 4.4 Bagian "Yang memburuk, jangan disembunyikan" (ditulis ulang)

| | |
|---|---|
| **SEBELUM** | "- Misclick top-up naik 32,4% → **38,5%** (jadi tertinggi).<br>- Task pembatalan turun 4,9 → **4,5**, misclick 15,9% → **27,1%**.<br>- Booking gagal 16,7% karena dead-end prototipe (bukan salah pengguna)." |
| **SESUDAH** | "- **Skor lihat kuota turun 4,7 → 4,4** — ini yang paling menonjol, padahal dulunya jadi andalan "membaik".<br>- Misclick booking naik 20,0% → **31,3%** dan durasinya memanjang 21,7 → 25,7 s.<br>- Misclick top-up tetap yang **tertinggi (35,5%)** dan durasinya memanjang 31,7 → 35,6 s.<br>- Booking masih gagal 12,5% (1 dari 8) karena dead-end prototipe (bukan salah pengguna)." |

**Catatan:** di versi lama, "Task pembatalan turun 4,9 → 4,5" membandingkan dengan **baseline** (4,9), sedangkan angka task pembatalan di pengujian sendiri tetap 4,5 (tidak berubah antara n=6 dan n=8). Pada versi baru pembanding baseline dipindah ke penjelasan dokumen perubahan supaya tidak membingungkan; yang ditonjolkan adalah perubahan antara n=6 dan n=8.

### 4.5 Bagian "Yang membaik"

| | |
|---|---|
| **SEBELUM** | "**Yang membaik:** misclick kuota 47,1% → 35,7%, waktu 98,7 s → 42,2 s." |
| **SESUDAH** | "**Yang membaik:** misclick jadwal 22,7% → 18,5%, misclick batal 27,1% → 24,7% dan waktunya 48,3 → 42,0 s, skor riwayat 4,8 → 4,9 dengan durasi 34,5 → 30,1 s." |

**Catatan:** versi lama membandingkan dengan **baseline** (47,1% → 35,7%), padahal konteks tabel ini adalah pengujian **baru**. Di versi baru dipakai pembanding antara n=6 dan n=8. Perbandingan dengan baseline tetap ada di bagian tersendiri (lihat `PENJELASAN PERUBAHAN.md` bagian 3.1).

---

## 5. Angka Acuan › SUS (bagian tersendiri)

| | |
|---|---|
| **SEBELUM** | `### SUS (6 partisipan)`<br>`P1 95,0 · P2 67,5 · P3 92,5 · P4 72,5 · P5 70,0 · P6 67,5 → **rata-rata 77,5** (di atas patokan 68). Dua partisipan (P2, P6) di bawah 68.` |
| **SESUDAH** | `### SUS (8 partisipan)`<br>`P1 95,0 · P2 67,5 · P3 92,5 · P4 72,5 · P5 70,0 · P6 67,5 · P7 65,0 · P8 92,5 → **rata-rata 77,8** (di atas patokan 68). **Tiga** partisipan (P2, P6, P7) di bawah 68. Rentang 65,0–95,0.` |

---

## 6. Angka Acuan › Semantic differential (bagian tersendiri)

| | |
|---|---|
| **SEBELUM** | "Pragmatic quality **6,0**; hedonic **3,8–5,5**. Dimensi "Inovatif Design" **3,8/7** (terendah). Gap pragmatic–hedonic inilah dasar Opportunity 3." |
| **SESUDAH** | "Pragmatic quality **5,9–6,3**; hedonic **4,0–5,5**. Dimensi "Inovatif Design" **4,0/7** (masih terendah), "Ketertarikan" turun ke 5,1. Gap pragmatic–hedonic inilah dasar Opportunity 3." |

**Alasan:** ditambah catatan "Ketertarikan turun ke 5,1" karena ini satu-satunya dimensi hedonic yang **memburuk** dari n=6 ke n=8 (5,3 → 5,1), dan O3 justru menyasar dimensi itu.

---

## 7. Angka Acuan › Bagian BARU "Arti "kuota" dan konsekuensi pembatalan"

Ditambahkan sebagai subbagian tersendiri setelah Semantic differential:

```
### Arti "kuota" dan konsekuensi pembatalan

- **7 dari 8 (87,5%)** salah mengartikan "kuota" sebagai batas peserta kelas. Hanya P3 yang benar, dan pemahamannya tidak stabil (di wawancara sempat salah juga).
- **5 dari 8 (62,5%)** tidak tahu atau menjawab "hangus" soal nasib pertemuan setelah pembatalan, padahal aturannya dikembalikan.
```

**Alasan:** dua angka ini tidak punya tempat di "Angka Acuan" sebelumnya, padahal keduanya temuan inti Project 03/04.

---

## 8. Status Project (tabel)

### 8.1 Baris Project 03

| | |
|---|---|
| **SEBELUM** | `\| **03** Design Research Report \| 🔴 Perlu revisi \| 5 fokus riset, SUS, perbandingan baseline \| Klaim 8 partisipan (data 6); P1 ditulis IRT; 4 gambar base64 rusak; referensi tidak sinkron; tanpa tabel mapping T1–T6 \|` |
| **SESUDAH** | `\| **03** Design Research Report \| 🟡 Selesai (data 8) \| 5 fokus riset, SUS 77,8, perbandingan baseline \| P7/P8 tertulis Mahasiswa (D17–D18); 4 gambar base64; referensi tidak sinkron; tanpa tabel mapping T1–T6 \|` |

**Alasan:** dua isu utama (klaim 8 vs data 6, dan P1 ditulis IRT) sudah dibereskan di `perbaikan/project3.md`. Status naik dari 🔴 ke 🟡. Isu yang tersisa disebut di kolom terakhir.

---

## 9. Arah Desain (bagian 4) dan Langkah Berikutnya

### 9.1 Guardrail

| | |
|---|---|
| **SEBELUM** | "4. **Guardrail** — jangan ubah alur inti (daftar, top-up, batal) yang sudah 4,9–5,0; SUS tidak boleh turun di bawah **77,5**." |
| **SESUDAH** | "4. **Guardrail** — jangan ubah alur inti (daftar, top-up, batal) yang sudah 4,9–5,0; SUS tidak boleh turun di bawah **77,8**." |

### 9.2 Bagian Langkah Berikutnya

| | |
|---|---|
| **SEBELUM** | "6. **Kalau P7-P8 akhirnya diwawancarai:** hitung ulang semua persentase, SUS, semantic differential, dan klaim "5 dari 6".<br>7. Prototipe hi-fi berdasarkan O1-O3 dan DP1.1-DP3.2, lalu usability testing v2 dibandingkan baseline 4,84 dan SUS **77,5**." |
| **SESUDAH** | "6. ✅ ~~Kalau P7-P8 akhirnya diwawancarai: hitung ulang semua persentase, SUS, semantic differential, dan klaim "5 dari 6".~~ **Selesai 17 Nov 2026** — P7–P8 masuk, n=8, seluruh angka dihitung ulang. Lihat `perbaikan/PENJELASAN PERUBAHAN.md`.<br>7. Prototipe hi-fi berdasarkan O1-O3 dan DP1.1-DP3.2, lalu usability testing v2 dibandingkan baseline 4,84 dan SUS **77,8**.<br>8. **Rapat D17–D19** (komposisi segmen, klaim remaja, anonimkan nama) — lihat `perbaikan/PENJELASAN PERUBAHAN.md` bagian 4." |

---

## 10. Bagian Partisipan (ditulis ulang hampir seluruhnya)

### 10.1 Judul dan tabel

| | |
|---|---|
| **SEBELUM** | `**Data aktual (6 orang):**`<br>Tabel 6 baris (P1–P6) dengan **4 kolom**: Kode · Profil · Status pengguna (Baru/Lama) · Sumber data.<br>`Hanya **4 transkrip** tersedia: P1, P3, P5, P6. Kutipan P2 dan P4 berasal dari kuesioner terbuka…`<br>Paragraf `**Target 8 orang:** rencananya 3 IRT, 3 mahasiswa, 2 remaja 16–18. P7–P8 adalah remaja via Teams dan **belum diwawancarai**…` |
| **SESUDAH** | `**Data aktual (8 orang):**`<br>Tabel 8 baris (P1–P8) dengan **3 kolom**: Kode · Profil · Sumber data (kolom "Status pengguna" **dihapus**).<br>`**Komposisi aktual: 6 mahasiswa + 2 IRT + 0 remaja.** Rencana Project 02 (3 IRT, 3 mahasiswa, 2 remaja) **tidak tercapai** — persona utama IRT hanya 2 dari 8, dan segmen remaja kosong.`<br>`**6 transkrip** tersedia: P1 (dua berkas), P3, P5, P6, P7, P8. Kutipan P2 dan P4 berasal dari kuesioner terbuka…`<br>`**Status pengguna baru vs lama tidak diukur** (tidak ada pertanyaannya di kuesioner), jadi jangan mengklaim pembagian itu sebagai temuan.`<br>`**Peringatan B17:** transkrip P7 dan P8 masih memuat **nama asli** responden, dan kolom Partisipan di \`Hasil Kuisioner.csv\` masih berbentuk "P1(Naufal)" dst. Anonimkan sebelum dokumen dikumpulkan.` |

**Alasan:** kolom "Status pengguna" (Baru/Lama) dihapus karena **tidak ada pertanyaannya di kuesioner** — klaim itu tidak berdasar data (isu A3). Tabel sekarang hanya memuat hal yang bisa diverifikasi.

### 10.2 Baris tabel yang berubah

| Kode | SEBELUM | SESUDAH |
|---|---|---|
| P1 | Mahasiswa 18–23 · **Baru** · Transkrip + Maze | Mahasiswa 18–23 · Transkrip + Maze + **Kuesioner** |
| P2 | Ibu rumah tangga 30–50 · **Baru** · Kuesioner saja | Ibu rumah tangga 30–50 · Kuesioner saja |
| P3 | Ibu rumah tangga 30–50 · **Lama** · Transkrip + Maze | Ibu rumah tangga 30–50 · Transkrip + Maze + **Kuesioner** |
| P4 | Mahasiswa 18–23 · **Baru** · Kuesioner saja | Mahasiswa 18–23 · Kuesioner saja |
| P5 | Mahasiswa 18–23 · **Lama** · Transkrip + Maze | Mahasiswa 18–23 · Transkrip + Maze + **Kuesioner** |
| P6 | Mahasiswa 18–23 · **Lama** · Transkrip + Maze | Mahasiswa 18–23 · Transkrip + Maze + **Kuesioner** |
| P7 | **tidak ada** | **Mahasiswa 18–23 · Transkrip + Maze + Kuesioner** |
| P8 | **tidak ada** | **Mahasiswa 18–23 · Transkrip + Maze + Kuesioner** |

---

## 11. Inkonsistensi yang Masih Terbuka (tabel)

Status beberapa baris diperbarui karena sudah dikerjakan di folder `perbaikan/`:

| Baris | SEBELUM (Tindakan) | SESUDAH |
|---|---|---|
| P0 #1 (klaim 8 vs data 6) | "Tandai P7–P8 'belum diwawancarai', atau tulis 6 + keterbatasan (D1)" | "✅ **Sudah benar sekarang** — data memang 8 (P1–P8). Yang perlu diperbaiki justru profil P7/P8 yang ternyata Mahasiswa, bukan Remaja (lihat D17–D18)" |
| P0 #5 (DP3.x) | "Ganti ke DP3.1/DP3.2 (D13) di docx, md, dan dua sel critique" | ditambah "**Masih terbuka** di `perbaikan/project5.md`" |
| P0 #6 (O1/DP1.1) | "Pindahkan bagian terminologi ke O2, atau ubah DP1.1…" | ditambah "**Masih terbuka — butuh keputusan tim**" |
| P1 #13 (23 poin) | "Ganti: 77,5 kategori Good, ±7,8 poin di bawah ambang 85,3" | "✅ Sudah diperbaiki di `perbaikan/project3.md`: 77,8 kategori Good, ±7,5 poin di bawah ambang 85,3" |
| P1 #15 (bias P5) | "Tambah catatan keterbatasan (D12)" | ditambah "Sudah diverifikasi: P7 dan P8 tidak menunjukkan pola itu, jadi P5 tetap satu-satunya" |
| P1 #16 (misclick top-up) | "Tambah catatan; kesimpulan 'alur tidak diubah' tetap boleh" | "✅ Sudah dicatat di `perbaikan/project3.md` (kini angkanya 35,5%)" |
| P1 #17 (pembatalan memburuk) | "Angkat sebagai temuan prioritas kedua" | "✅ Sudah diangkat di `perbaikan/project3.md` sebagai temuan prioritas, ditambah bukti baru 62,5% tidak tahu konsekuensi pembatalan" |
| P1 #22 (kalimat P3) | "Tulis ulang: pemahaman P3 tidak stabil" | "✅ Sudah diperbaiki di `perbaikan/project4.md`: pemahaman P3 tidak stabil" |
| P1 #23 (PD1-I1 campur) | "Pisahkan klaim per task" | "✅ Sudah diperbaiki di `perbaikan/project4.md` (jadwal 12,3 detik, top-up misclick 35,5%)" |
| P1 #25 (critique DP2.x) | "Tambahkan 1–2 baris (onboarding, Pusat Bantuan)" | ditambah "**Masih terbuka**" |
| P2 #31 (encoding) | "Simpan ulang UTF-8 saat menyunting" | "✅ **Selesai** untuk `perbaikan/project3.md`, `project4.md`, `project6.md` — sudah UTF-8 dan NBSP dinormalkan" |

---

## 12. Koreksi tambahan: transkrip P4 ditemukan (17 Nov 2026)

### 12.1 Bagian Partisipan — tabel dan klaim transkrip
| | |
|---|---|
| **SEBELUM** | `\| P4 \| Mahasiswa 18–23 \| Kuesioner saja \|`<br>`**6 transkrip** tersedia: P1 (dua berkas), P3, P5, P6, P7, P8. Kutipan P2 dan P4 berasal dari kuesioner terbuka, bukan wawancara…` |
| **SESUDAH** | `\| P4 \| Mahasiswa 18–23 \| Transkrip + Maze + Kuesioner \|`<br>`\| P2 \| Ibu rumah tangga 30–50 \| Kuesioner saja (satu-satunya tanpa transkrip) \|`<br>`**7 transkrip** tersedia: P1 (dua berkas), P3, P4, P5, P6, P7, P8. Hanya P2 yang tidak memiliki transkrip…` |

### 12.2 Angka Acuan › "Arti 'kuota' dan konsekuensi pembatalan"
| | |
|---|---|
| **SEBELUM** | "…Hanya P3 yang benar, dan pemahamannya tidak stabil (di wawancara sempat salah juga)." |
| **SESUDAH** | "…Hanya P3 yang benar, dan pemahamannya tidak stabil (di wawancara sempat salah juga). **P4 bahkan interpretasinya bergeser dua kali: 'jumlah maksimum orang-orang yang ikut kelasnya' lalu 'kuota kayak mobile data yang bisa dipake dalam kelas'.**" |

### 12.3 Keputusan D19 & Peringatan B17
| | |
|---|---|
| **SEBELUM** | "…transkrip P7 dan P8 masih memuat **nama asli** responden…" / "**D19** \| Anonimkan nama asli di transkrip P7/P8 dan CSV" |
| **SESUDAH** | "…transkrip **P4**, P7 dan P8 masih memuat **nama asli** responden…" / "**D19** \| Anonimkan nama asli di transkrip **P4/**P7/P8 dan CSV" |

**Alasan:** transkrip P4 (`temuan/P4.txt`) diterima tim setelah dokumen disusun. Sebelumnya dikira tidak ada — kuesioner P4 menunjukkan penguji "Aruna", tetapi transkripnya memang ada dan berisi sesi wawancara + think-aloud yang kaya kutipan.

---

## 13. Yang TIDAK berubah di file ini

- Seluruh isu **P0 #2–#4** (P1 = IRT sudah diperbaiki di project3; baseline 4,6 → 4,7 di project1/project2; placeholder gambar project3) — status aslinya di tabel tetap sama karena memang belum dikerjakan.
- Seluruh isu **P1 #7–#12, #14, #18** (NIM, jadwal P6, T0, referensi, secondary research kosong, tabel mapping T1–T6, heading) — belum dikerjakan.
- Seluruh isu **P2 #32–#35** (judul H1, penomoran list, README, pindahkan draft) — belum dikerjakan.
- Isu **P1 #21** (kontribusi Rifky menyebut "memenuhi 8 orang") dan **P1 #24** (PS5 merujuk I5) — sudah diperbaiki di `perbaikan/project4.md` sekaligus, tetapi tidak ditandai di tabel karena fokus baris itu di project4.
- Keputusan **D2–D11 dan D13–D16** — konsekuensinya tetap, hanya D1/D12 yang diperbarui dan D17–D19 yang ditambahkan.
