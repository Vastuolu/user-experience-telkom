# Panduan Menjalankan Generator Google Form — Concept Test Project 07

Isi folder ini:

- `Code.gs` — skrip yang membangun form (8 bagian, 35 butir + 6 kolom alasan + 1 pemeriksa perhatian).
- `PANDUAN.md` — dokumen ini.

---

## 1. Menjalankan skrip (sekali saja, ±5 menit)

1. Buka <https://script.google.com> → **New project**.
2. Hapus isi `Code.gs` yang kosong, tempel seluruh isi `Code.gs` dari folder ini, lalu **Save**.
3. Pilih fungsi **`main`** di dropdown (bukan `aktif`, `judul`, atau `catat`), klik **Run**.
   Menjalankan fungsi pembantu akan gagal dengan pesan seperti
   `Cannot read properties of undefined (reading 'indexOf')`.
4. Google akan meminta izin. Pilih akun, **Advanced → Go to project (unsafe) → Allow**.
   Alasan: skrip perlu akses Forms (membuat form) dan Drive (membaca gambar stimulus).
   Kalau Anda belum mengisi ID gambar, izin Drive tetap diminta tetapi tidak dipakai.
5. Buka panel **Execution log**. Di sana tercetak:
   - `Edit :` tautan untuk menyunting form,
   - `Isi :` tautan untuk dibagikan ke partisipan,
   - daftar pemetaan `b5 | ...` yang dipakai mengisi tabel Parameter 1–5,
   - daftar gambar yang masih kosong.

Form jadi di Drive akun Anda. Tidak ada data yang dikirim ke mana pun.

## 2. Menyiapkan gambar stimulus

Skrip memakai ID file Drive. Ambil ID dari URL:
`https://drive.google.com/file/d/`**`<ID>`**`/view`

| Kunci di `GAMBAR` | Isi | Sumber |
|---|---|---|
| `st1_profil_lama` | Halaman Profil versi lama, kotak "Kuota : 0 Pertemuan" | `gambar/versi-lama/profil.png` |
| `st3_sisa_pertemuan` | Kartu "Sisa Pertemuan: 6" | screenshot blok stimulus, atau rakit sendiri |
| `st4_tiket_kelas` | Kartu "Tiket Kelas: 6" | idem |
| `st5_kuota_booking` | Kartu "Kuota Booking Kelas: 6" | idem |
| `st6_sisa_tempat` | Kartu "Sisa tempat: 16 orang" | idem |
| `st7_concept_c1` | Concept board C1 | `gambar/project6_concept_01.png` |
| `st8_concept_c2` | Concept board C2 | `gambar/project6_concept_04.png` |
| `st9_concept_c3` | Concept board C3 | `gambar/project6_concept_08.png` |
| `st11`–`st16` | Enam stimulus panel C1 | crop `gambar/project6_variasi_1.png` |
| `st17`–`st19` | Tiga stimulus panel C2 | crop `gambar/project6_variasi_2.png` |
| `st20`–`st23` | Empat stimulus panel C3 | crop `gambar/project6_variasi_3.png` |

Kalau dibiarkan kosong, form tetap jadi dan di posisi gambar muncul penanda
`[Sisipkan gambar: st11_letak_info]` yang bisa Anda ganti manual lewat editor form
(Insert → Image). Cara ini sah dan lebih cepat kalau gambarnya belum siap.

**Penting untuk stimulus A/B:** gabungkan sisi kiri dan kanan menjadi **satu gambar**
(judul kecil "Kiri" dan "Kanan" di dalam gambar). Di layar ponsel, dua gambar terpisah
akan tampil bertumpuk dan partisipan tidak bisa membandingkan berdampingan.

## 3. Tiga sakelar di bagian atas `Code.gs`

| Sakelar | Default | Guna |
|---|---|---|
| `TAMPILKAN_NOMOR_BUTIR` | `false` | `true` = judul butir diberi akhiran `(b11)` supaya rekap mudah dicocokkan ke `project7.md` |
| `ATTENTION_CHECK` | `true` | `false` = butir pemeriksa perhatian dihapus |
| `SISA_TEMPAT_DULU` | `false` | `true` = kartu "sisa tempat" ditanya **sebelum** tiga kandidat istilah (mengurangi efek priming) |

`PANEL_AKTIF` mengatur panel mana yang dipakai. Hapus satu kunci untuk memangkas:

```javascript
c1: ['letak', 'penanda', 'susunan', 'tambahan1', 'state0', 'tambahan2'],
c2: ['bentuk_penjelasan', 'isi_kartu', 'cara_muncul'],
c3: ['kekuatan_warna', 'unsur', 'penyusunan', 'momen']
```

Menyisakan 3 kunci per konsep (9 keputusan) memotong waktu pengisian sekitar 8–10 menit
dan biasanya cukup; sisanya bisa diputuskan tim tanpa responden.

## 4. Hal yang sengaja berbeda dari `project7.md`

Perbedaan ini bukan kelalaian; semuanya konsekuensi dari mode survei mandiri.

| Hal | `project7.md` (termoderasi) | Form ini (mandiri) |
|---|---|---|
| Posisi penjelasan | Dijelaskan fasilitator di akhir sesi | Ditaruh di **Bagian 4**, setelah seluruh micro-check istilah selesai |
| Aturan "jangan dijelaskan dulu" | Dijaga fasilitator | Dijaga urutan bagian + instruksi teks; tidak bisa dipaksakan, dicatat sebagai keterbatasan |
| Jawaban ragu | Fasilitator meminta perjelas netral | Instruksi "tulis apa adanya, mis. 'belum yakin'" pada Bagian 2 |
| Kutipan | Rekaman + transkrip | Kolom terbuka + opsi unggah voice note |
| Pemeriksa perhatian | Tidak ada (tidak perlu) | Ada 1 butir; respons yang gagal dibuang |
| Durasi | 60 menit dengan fasilitator | 20–25 menit mandiri |
| Pengodean benar/meleset | Fasilitator menandai saat sesi | Dikode setelah ekspor, sebaiknya oleh 2 anggota tim |

Nomor butir tetap sama dengan `project7.md` (b5–b35), kecuali:
butir `10.1` (alasan pilih istilah), `11.1`, `12.1`, `13.1`, `17.1`, `20.1` sebagai kolom alasan,
dan satu butir `A` sebagai pemeriksa perhatian.

## 5. Yang perlu diubah di `project7.md` bila form ini yang dipakai

1. Judul metode: "survei termoderasi (moderated concept survey)" → **"survei mandiri daring (unmoderated, self-administered)"**.
2. Bagian *Justifikasi dan trade-off*: buang butir tentang fasilitator, naskah dibacakan, dan probe netral; ganti dengan keterbatasan tanpa probing, tanpa observasi, dan risiko putus di tengah.
3. Bagian *Metode Pengujian Konsep*: hapus kalimat "fasilitator membuka Google Form di perangkatnya sendiri... mengetikkan jawaban lisan".
4. *Rundown Sesi* 60 menit → ganti menjadi alur pengisian 8 bagian + estimasi durasi per bagian.
5. *Pelaksanaan*: hapus Teams, rekaman, transkrip, dua fasilitator; ganti kanal distribusi (WhatsApp/kelas) dan cara membagikan kode partisipan.
6. *Partisipan*: tambah kuota per segmen (mis. 2–4 IRT, 6–8 mahasiswa, 2–4 remaja) dan target n minimal 12.
7. *Catatan Inklusivitas*: turunkan menjadi keterbatasan yang tidak teramati, atau isi dari jawaban terbuka.
8. *Lampiran 2* (naskah sesi) → ganti menjadi teks pengantar per bagian form (sudah ada di deskripsi tiap bagian).
9. Kolom "Catatan fasilitator" pada tabel Parameter → "Catatan partisipan / hasil pengodean".
10. *Kontribusi*: peran "fasilitator sesi" → "penyusun instrumen & pengodean"; "pelaksanaan" → "distribusi & pembersihan data".

## 6. Sebelum menyebar

1. **Uji coba 2 orang** di luar sampel. Catat berapa lama dan di butir mana mereka berhenti.
2. Ingat: **Google Form tidak menyimpan jawaban parsial.** Yang berhenti di tengah hilang seluruhnya.
   Karena itu pangkas panel bila uji coba menunjukkan durasi di atas 25 menit.
3. **Jangan nyalakan "Batasi 1 tanggapan"** — opsi itu memaksa login dan membunuh anonimitas.
   Deteksi pengisian ganda lewat kode partisipan.
4. **Jangan nyalakan mode kuis.** Kunci benar/meleset tidak boleh tampil ke partisipan.
5. Sebar kode partisipan lewat pesan pribadi, bukan di grup, supaya tidak ada yang memakai kode orang lain.
6. Untuk peserta remaja: kumpulkan izin orang tua **sebelum** mengirim tautan, simpan terpisah dari data jawaban.

## 7. Mode campuran (sebagian didampingi, sebagian mandiri)

Form ini bisa dipakai dua cara sekaligus: satu partisipan mengisi sendiri,
partisipan lain didampingi fasilitator yang membacakan pertanyaan dan mengetikkan
jawaban. Butir `[Diisi tim] Sesi ini diisi bagaimana?` di Bagian 1 merekam modenya
(matikan lewat `TANYA_MODE_SESI: false` bila semua sesi seragam).

Tiga aturan supaya campuran ini tidak merusak hasil:

1. **Satu partisipan, satu mode, dari awal sampai akhir.** Jangan mendampingi hanya
   di Bagian 2 lalu melepas. Perbedaan cara mengisi di tengah jalan lebih berbahaya
   daripada perbedaan antarpartisipan.
2. **Mode tidak boleh menempel pada segmen.** Kalau semua IRT didampingi dan semua
   mahasiswa mandiri, efek mode bercampur dengan efek segmen dan tidak bisa dipisahkan
   dengan n kecil. Acak atau seimbangkan.
3. **Micro-check istilah (butir 5-9) dibaca terpisah per mode, jangan digabung.**
   Ini satu-satunya bagian yang klaimnya bergantung pada kondisi pengisian: yang
   didampingi bisa bertanya balik, yang mandiri bisa membaca ulang sesukanya.

Yang aman digabung: panel A/B (11-23), concept screening (24-30), semantic differential (31).
Yang harus dipisah: pemahaman istilah (5-9) dan seluruh jawaban terbuka.

Fasilitator **boleh**: membacakan pertanyaan, mengetik jawaban apa adanya, menjawab
"menurut Anda bagaimana?" bila ditanya balik.
Fasilitator **tidak boleh**: menjelaskan arti istilah, memberi contoh, mengoreksi,
atau memberi isyarat setuju/tidak setuju sebelum butir 10 selesai.

## 8. Kalau muncul error

| Pesan error | Penyebab | Tindakan |
|---|---|---|
| `Cannot read properties of undefined (reading 'indexOf')` di `Kode.gs:91` | Yang dijalankan fungsi `aktif`, bukan `main` | Pilih `main` di dropdown fungsi, lalu Run |
| `Cannot read properties of undefined (reading 'c1')` | `PANEL_AKTIF` terhapus atau berubah nama kuncinya | Pastikan blok `const PANEL_AKTIF` utuh dengan kunci `c1`, `c2`, `c3` |
| `You do not have permission to call DriveApp` | Izin belum diberikan | Run lagi, pilih Advanced → Go to project (unsafe) → Allow |
| `No item with the given ID could be found` | ID gambar Drive salah atau file dipindah ke Trash | Kosongkan dulu ID tersebut (`''`), sisipkan gambar manual di editor form |
| `Kode partisipan` ditolak terus | Format harus `P` + 3 digit, misal `P001` | Periksa validasi butir 2 |
