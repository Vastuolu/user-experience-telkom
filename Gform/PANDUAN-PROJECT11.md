# Panduan Menjalankan Generator Google Form Project 11

File ini menjelaskan cara membuat Google Form Project 11 dari `Gform/CodeProject11.gs`.

Skrip membuat dua form sekaligus.

1. **Form utama Project 11** untuk SUS, semantic differential, pemahaman istilah, dan pertanyaan terbuka.
2. **Form Sesi Banding Desain** untuk perbandingan desain lama dan prototype baru.

Dua form dipisah agar Form Sesi Banding Desain benar-benar diisi setelah form utama selesai dikirim dan skor utama terkunci.

## 1. Menjalankan skrip

1. Buka <https://script.google.com>
2. Pilih **New project**.
3. Hapus isi `Code.gs` yang kosong, lalu tempel seluruh isi `Gform/CodeProject11.gs`.
4. Klik **Save**.
5. Pada dropdown fungsi, pilih **main**, bukan `bagian`, `isiSkala`, atau fungsi pembantu lain.
6. Klik **Run**.
7. Pilih akun Google, lalu klik **Advanced**, pilih **Go to project (unsafe)**, dan klik **Allow**.
8. Buka panel **Execution log**.
9. Ambil empat tautan yang tercetak.
   - **Edit utama** untuk menyunting form utama di Google Forms.
   - **Isi utama** untuk membagikan form utama ke partisipan.
   - **Edit banding** untuk menyunting form Sesi Banding Desain.
   - **Isi banding** untuk membagikan form Sesi Banding Desain.

Form akan tersimpan di Google Drive akun Anda. Skrip tidak mengirim data ke mana pun.

## 2. Isi form utama

Form utama terdiri atas 5 bagian.

1. **Identitas dan persetujuan**
   - Persetujuan menjadi partisipan.
   - Kode partisipan dengan format P diikuti 1 sampai 3 angka, misalnya P011 atau P1.
   - Kelompok partisipan, yaitu mahasiswa 18-23 tahun atau ibu rumah tangga 30-50 tahun.
   - Status familiaritas dengan aplikasi Danta Yoga lama.

2. **Penilaian pengalaman atau SUS**
   - 10 pernyataan skala 1-5 sesuai urutan Project 03.
   - Item positif dan negatif bergantian agar skor dapat dihitung dengan rumus SUS.

3. **Kesan terhadap prototype**
   - 10 dimensi semantic differential skala 1-7.
   - Urutan dimensi mengikuti Project 03, termasuk Kerumitan, Kejelasan, Kepraktisan, Prediktif, Ketertarikan, Kesan, Inovatif Design, Perasaan saat memakai, Tampilan, dan Keseluruhan.

4. **Pemahaman istilah dan aturan pembatalan**
   - Pertanyaan terbuka untuk "Tiket Kelas", "Sisa tempat: X orang", microcopy "1 tiket dipesan. 5 tiket lagi masih bebas.", batas pembatalan H-2 pukul 11.00, dan nasib Tiket Kelas setelah batal.
   - Tiga skala 1-5 untuk keyakinan pembatalan berhasil, ketenangan saat mengatur Tiket Kelas dan pembayaran, serta kenyamanan membaca teks dan tombol.

5. **Task tersulit dan pertanyaan terbuka**
   - Pilihan task tersulit dari T1 sampai T6 atau "Tidak ada yang sulit".
   - Alasan task sulit, satu hal yang ingin diubah, serta kesan warna dan tampilan.

## 3. Isi form Sesi Banding Desain

Form ini diisi setelah form utama dikirim. Isinya sebagai berikut.

- Kode partisipan yang sama dengan form utama.
- Reaksi spontan terhadap beranda desain lama.
- 15 pertanyaan pilihan untuk lima layar, yaitu Beranda, Detail Kelas, Riwayat Transaksi, Jadwal Saya, dan Top Up.
- Setiap layar dinilai dengan tiga kriteria, yaitu lebih mudah dipahami, lebih meyakinkan, dan lebih ingin dipakai.
- Setiap pertanyaan memakai pilihan Desain lama, Prototype baru, atau Sama saja.
- Bentuknya pilihan tunggal per layar karena Apps Script belum menyediakan pembuat grid pilihan.
- Alasan per layar, bagian yang paling terasa berbeda, dan kesan keseluruhan.

Karena posisi kiri-kanan layar diacak antar partisipan, pilihan di form memakai label "Desain lama" dan "Prototype baru", bukan posisi kiri atau kanan.

## 4. Pengaturan yang bisa diubah

Ubah nilai di bagian atas `CodeProject11.gs`.

```javascript
const KONFIG = {
  JUDUL_UTAMA: 'Usability Testing Prototype - Danta Yoga Studio (Project 11)',
  JUDUL_BANDING: 'Sesi Banding Desain - Danta Yoga Studio (Project 11)',
  DESKRIPSI_UTAMA: [ ... ].join('\n\n'),
  DESKRIPSI_BANDING: [ ... ].join('\n\n'),
  POLA_KODE: '^P[0-9]{1,3}$',
  BUAT_FORM_BANDING: true
};
```

- `BUAT_FORM_BANDING` diubah menjadi `false` bila hanya ingin membuat form utama.
- `POLA_KODE` dapat dilonggarkan bila kode partisipan memakai format lain. Contoh format bebas adalah `'^[A-Za-z0-9-]{2,12}$'`.

## 5. Urutan pemakaian saat sesi

1. Partisipan menjalankan task T1-T6 di Maze dan prototype.
2. Partisipan mengisi form utama lalu menekan Kirim.
3. Fasilitator memastikan jawaban form utama sudah masuk.
4. Fasilitator menampilkan screenshot beranda lama 10-15 detik, lalu lima pasang layar desain lama dan baru.
5. Partisipan menjawab pertanyaan banding lewat wawancara langsung atau mengisi form Sesi Banding Desain.
6. Jika Sesi Banding Desain memakai wawancara langsung, form Sesi Banding Desain tidak perlu dikirim.

Jangan menyalakan mode kuis. Jangan membatasi satu tanggapan per pengguna bila partisipan perlu membuka ulang form. Nama asli partisipan tidak boleh ditulis di form.

## 6. Memetakan jawaban ke analisis

Setiap butir dicatat di Execution log dengan kode berikut.

| Kode | Isi |
| --- | --- |
| P1-P4 | Identitas, persetujuan, kelompok, familiaritas |
| SUS1-SUS10 | 10 item System Usability Scale |
| SD1-SD10 | 10 dimensi semantic differential |
| C1-C5 | Pemahaman istilah, microcopy, aturan batal, nasib tiket |
| C6-C8 | Keyakinan, ketenangan, kenyamanan membaca |
| O1-O4 | Task tersulit dan pertanyaan terbuka |
| B0-B7 | Sesi Banding Desain, dengan B2-B4 dipecah per layar menjadi 15 butir pilihan |

Skor SUS dihitung per responden. Item ganjil memakai nilai jawaban dikurangi 1. Item genap memakai 5 dikurangi nilai jawaban. Jumlahkan sepuluh nilai itu lalu kalikan 2,5 agar menjadi skala 0-100. Rata-ratakan skor seluruh responden lalu bandingkan dengan baseline 77,8.

Semantic differential dianalisis per dimensi. Bandingkan rata-rata tiap dimensi dengan baseline pragmatik 5,9-6,3, hedonik 4,0-5,5, Inovatif Design 4,0, dan Ketertarikan 5,1.

## 7. Bila muncul error

| Pesan error | Penyebab | Tindakan |
| --- | --- | --- |
| `TypeError` karena fungsi `isiSkala` tidak punya `form` | Yang dijalankan bukan fungsi `main` | Pilih `main` di dropdown lalu Run |
| `You do not have permission` | Izin belum diberikan | Run ulang lalu pilih Advanced, Go to project (unsafe), Allow |
| `Invalid argument` pada skala | Batas skala atau label tidak valid | Pastikan `min` lebih kecil dari `max` dan label terisi |
| Kode partisipan ditolak | Format tidak sesuai `POLA_KODE` | Masukkan kode seperti P011 atau longgarkan `POLA_KODE` |
| `addMultipleChoiceGridItem is not a function` | Kode di Apps Script masih versi lama | Hapus semua isi `Kode.gs`, tempel ulang seluruh isi `Gform/CodeProject11.gs`, lalu Save |
