# Perubahan pada `project6.md`

**Disusun:** 17 November 2026 · **Bandingkan:** `project6.md` di root (SEBELUM) vs `perbaikan/project6.md` (SESUDAH)

> **Dua jenis perubahan:**
> 1. **Perubahan isi** (angka, fakta, kalimat) — didokumentasikan satu per satu di bawah.
> 2. **Perbaikan karakter encoding** (mojibake `�` → tanda kutip/dash yang benar, NBSP → spasi) — akibat konversi cp1252 → UTF-8, **bukan** perubahan isi. Polanya: `Tomorrow�s Narrative` → `Tomorrow’s Narrative`, `istilah �kuota�` → `istilah “kuota”`, `tombol �Mengerti� dan �Lewati�` → `tombol “Mengerti” dan “Lewati”`. Perubahan ini mencakup sebagian besar baris di tabel 10 konsep, tabel variasi, dan narasi — tidak didokumentasikan satu per satu.
>
> Baris yang tidak disebut di dokumen ini = tidak berubah.

---

## 1. Step 1 › Asumsi yang digunakan dalam eksplorasi konsep (tabel)

### 1.1 Asumsi 1

| | |
|---|---|
| **SEBELUM** | `\| 1 \| Alur daftar kelas, top-up, dan pembatalan tidak diubah \| PD1 dan skor task 4,9 sampai 5,0 pada pengujian awal. Perubahan pada alur ini berisiko menurunkan SUS 77,5. \|` |
| **SESUDAH** | `\| 1 \| Alur daftar kelas, top-up, dan pembatalan tidak diubah \| PD1 dan skor task 4,9 sampai 5,0 pada pengujian awal. Perubahan pada alur ini berisiko menurunkan SUS 77,8. \|` |

**Alasan:** guardrail PD1 ikut diperbarui (SUS baseline kini 77,8).

### 1.2 Asumsi 7

| | |
|---|---|
| **SEBELUM** | `\| 7 \| Prototipe konsep harus punya tombol yang benar-benar berfungsi \| Kegagalan daftar kelas 83,3% di pengujian sebelumnya berasal dari dead-end prototipe, bukan dari salah pengguna. \|` |
| **SESUDAH** | `\| 7 \| Prototipe konsep harus punya tombol yang benar-benar berfungsi \| Kegagalan daftar kelas 87,5% di pengujian sebelumnya berasal dari dead-end prototipe, bukan dari salah pengguna. \|` |

### 1.3 Asumsi 9

| | |
|---|---|
| **SEBELUM** | `\| 9 \| Data tetap 6 partisipan, P7 dan P8 belum di olah dan dimasukkan \| Konsep tidak diklaim tervalidasi untuk segmen remaja 16 sampai 18 tahun. \|` |
| **SESUDAH** | `\| 9 \| Data 8 partisipan (P1 sampai P8), tetapi tanpa segmen remaja \| Komposisi aktual 6 mahasiswa dan 2 ibu rumah tangga. Konsep tidak diklaim tervalidasi untuk segmen remaja 16 sampai 18 tahun karena tidak ada satu pun partisipan remaja. \|` |

**Alasan:** data sudah 8 (P7–P8 masuk), tetapi **nol** di antaranya remaja. Asumsi sebelumnya memuat frasa "belum di olah dan dimasukkan" yang kini tidak berlaku.

---

## 2. Step 1 › Bagian Desain Lama yang menjadi konteks

### 2.1 Butir "Halaman Profil & Beranda"

| | |
|---|---|
| **SEBELUM** | "Kartu *"Kuota: 0 Pertemuan"* pada halaman Profil yang menggunakan istilah ambigu sehingga memicu salah tafsir pada **83,3%** partisipan, tidak tersedianya informasi sisa pertemuan langsung di Beranda (mencatat *misclick* **35,7%** dan durasi **42,2 detik**)…" |
| **SESUDAH** | "Kartu *"Kuota: 0 Pertemuan"* pada halaman Profil yang menggunakan istilah ambigu sehingga memicu salah tafsir pada **87,5%** partisipan, tidak tersedianya informasi sisa pertemuan langsung di Beranda (mencatat *misclick* **32,8%** dan durasi **43,8 detik**)…" |

### 2.2 Butir "Tampilan Visual & Hierarki Informasi Beranda / Pusat Bantuan"

| | |
|---|---|
| **SEBELUM** | "…antarmuka yang monoton dan polos tanpa ilustrasi (skor *Inovative Design* rendah yaitu **3,8/7**)…" |
| **SESUDAH** | "…antarmuka yang monoton dan polos tanpa ilustrasi (skor *Inovative Design* rendah yaitu **4,0/7**)…" |

---

## 3. Step 3 & 4 › Pilih Dua–Tiga Konsep (tabel Justifikasi)

### 3.1 Baris "Konsep 1: Empat Tab, Satu Jalur (O1)"

| | |
|---|---|
| **SEBELUM** | "…task melihat kuota mencatat misclick **35,7%** dengan durasi **42,2 detik** meski berhasil 100%…" |
| **SESUDAH** | "…task melihat kuota mencatat misclick **32,8%** dengan durasi **43,8 detik** meski berhasil 100%…" |

### 3.2 Baris "Konsep 4: Sisa Pertemuan, Dijelaskan di Tempat (O2)"

| | |
|---|---|
| **SEBELUM** | "Konsep ini menyasar akar masalah istilah: **5 dari 6 partisipan (83,3%)** mengartikan “kuota” sebagai batas peserta, dan P1 baru paham setelah dijelaskan fasilitator (I1, I2, I3)." |
| **SESUDAH** | "Konsep ini menyasar akar masalah istilah: **7 dari 8 partisipan (87,5%)** mengartikan "kuota" sebagai batas peserta, dan P1 baru paham setelah dijelaskan fasilitator (I1, I2, I3)." |

### 3.3 Baris "Konsep 8: Pink Bertingkat (O3)"

| | |
|---|---|
| **SEBELUM** | "Konsep ini menjawab I1, I3, I4, dan I5 pada PD3. Skor Inovatif Design **3,8/7** adalah yang terendah, sementara dimensi pragmatik bertahan di **6,0**." |
| **SESUDAH** | "Konsep ini menjawab I1, I3, I4, dan I5 pada PD3. Skor Inovatif Design **4,0/7** adalah yang terendah, sementara dimensi pragmatik bertahan di **5,9-6,3**." |

---

## 4. Pemetaan Konsep ke Insight (tabel 4 kolom)

Empat baris insight diubah supaya kutipannya **verbatim sama** dengan `project4.md` dan `project5.md`:

### 4.1 Baris PD2-I1
"Karena **83.3%** partisipan mengartikan…" → "Karena **87,5%** partisipan mengartikan…"

### 4.2 Baris PD2-I4
"misclick **35.7%** dan durasi **42.2 detik** meski akhirnya berhasil…" → "misclick **32,8%** dan durasi **43,8 detik** meski akhirnya berhasil…"

### 4.3 Baris PD3-I1
"paling rendah (**3.8/7**) di antara semua dimensi…" → "paling rendah (**4,0/7**) di antara semua dimensi…"

### 4.4 Baris PD3-I4
"pragmatik (**6.0**) dan hedonic (**3.8 sampai 5.5**) cukup lebar…" → "pragmatik (**5,9-6,3**) dan hedonic (**4,0 sampai 5,5**) cukup lebar…"

---

## 5. Catatan di bawah tabel + narasi "C3 menyasar penilaian emosional"

### 5.1 Catatan (setelah tabel pemetaan konsep)

| | |
|---|---|
| **SEBELUM** | "…alur inti tidak diubah dan SUS tidak boleh turun di bawah **77,5**. Nomor insight mengikuti Project 04." |
| **SESUDAH** | "…alur inti tidak diubah dan SUS tidak boleh turun di bawah **77,8**. Nomor insight mengikuti Project 04." |

### 5.2 Paragraf "C3 menyasar penilaian emosional"

| | |
|---|---|
| **SEBELUM** | "**C3 menyasar penilaian emosional.** Skor pragmatik **6,0** menunjukkan aplikasi sudah dianggap jelas dan praktis. Yang rendah adalah **dimensi** hedonik, terutama Inovatif Design **3,8/7**." |
| **SESUDAH** | "**C3 menyasar penilaian emosional.** Skor pragmatik **5,9-6,3** menunjukkan aplikasi sudah dianggap jelas dan praktis. Yang rendah adalah **dimensi** hedonik, terutama Inovatif Design **4,0/7**." |

---

## 6. Yang TIDAK berubah di file ini (penting)

> **Seluruh bagian Concept Test Plan (Focus dan Scope, Rencana Pengambilan Data, Kriteria Partisipan, Alat Ukur dan Metrics) TIDAK diubah.** Masih memakai versi lama berbasis Maze + SUS + comprehension check + semantic differential.
>
> **Alasan:** revisi Concept Test Plan ke survei termoderasi (Google Form, tanpa Maze/SUS) adalah **pekerjaan terpisah** yang belum disetujui final. Drafnya sudah ada di:
> - `draft/concept-test-plan-baru.md` — versi teks rencananya.
> - `draft/simulasi-sesi-concept-test.md` — naskah simulasi sesi.
> - `simulasi-gform.html` — mockup Google Form 35 soal.
> - `simulasi-sesi.html` — storyboard 5 adegan sesi.
>
> Perubahan data P7–P8 **tidak mengubah rancangan concept test** itu, karena concept test memang menguji konsep lo-fi dan sengaja tidak memakai metrik Maze maupun SUS. Jangan menimpa bagian Concept Test Plan sebelum arahan pengujian konsep dari dosen (12/11) dikonversi final.

### Isu lama lain yang masih terbuka di file ini

- Judul memakai `**bold**`, bukan `# H1` (isu P2 #32).
- 10 placeholder `![](data:image/png;base64...)` di tabel konsep dan variasi belum diganti PNG asli dari `gambar/project6_concept_01–10.png` dan `gambar/project6_variasi_1–3.png` (isu terpisah dari catatan perbaikan).
- Tabel pemetaan konsep di baris PD2-I2, I3 dan PD3-I3, I5 tidak lengkap kolom Opportunity dan Concept-nya (hanya diisi di baris pertama tiap PD) — memang format rowspan markdown, bukan isu baru.
