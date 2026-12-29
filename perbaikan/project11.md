# Project 11 - Prototype Interaktif & Test Plan

_Dokumen ini adalah sumber kebenaran untuk Project 11 dan mengikuti keputusan D23 ("Tiket Kelas"), D28 ("Sisa tempat: X orang"), dan D29 (14 fitur F01-F14 masuk prototipe). Bagian Test Plan disamakan dengan baseline pengujian Project 03 versi 8 partisipan (Maze + Google Form) dan target peningkatan Project 05 agar hasil Project 12 dapat dibandingkan langsung (apple-to-apple) dengan baseline._

## Prototype Interaktif

### Dokumentasi Hero-Flow & Fitur Prioritas

Tautan Figma Prototype Interaktif (pastikan akses publik/share aktif) tersedia di <https://www.figma.com/design/VXDnjYsFPhBwpTxoOLCNTH/PRPL---Nasi-Cumi-Pak-Kris?node-id=1465-885&t=6A1SDke4pSsf8oMj-1>.

| No. | Hero-Flow Step / Fitur (dari Project 10) | Status (Baru/Dimodifikasi/Dipertahankan) | Diimplementasikan di Prototype? (Ya/Tidak + alasan) |
| --- | --- | --- | --- |
| 1. | Beranda & Kartu Hero Tiket Kelas | Dimodifikasi. Homepage lama 36-56 berisi banner Black Friday, teks Lorem ipsum, Fasilitas, Galeri, & Lokasi tanpa info tiket/kuota. Tombol Top Up sebelumnya redundan di Profil & tombol bawah. | Ya, diimplementasikan dengan menampilkan kartu hero Tiket Kelas (data contoh), sapaan pengguna, seksi Kelas Populer & Fasilitas Kami, serta satu pintu tombol Beli Tiket Kelas. Perubahan ini dipilih (effort M) untuk langsung menjawab kebutuhan informasi tiket tanpa mengubah identitas visual pink (D1), sekaligus membersihkan banner Black Friday, Lorem ipsum, dan tombol Top Up yang redundan. |
| 2. | Bottom Navigation Bar (5 Tab) | Baru. Menggantikan navigation drawer/hamburger menu di pojok kanan atas pada desain lama yang dinilai merepotkan. | Ya, diimplementasikan dengan 5 tab statis (Beranda, Kelas, Jadwal, Riwayat, Profil) dan penanda pil pink pada tab aktif, menggantikan navigation drawer di pojok kanan atas serta menghapus tombol mengambang/badge. Perubahan ber-effort S/M ini langsung mengatasi keluhan navigasi pada desain lama dan merapikan alur utama antarhalaman (D2, D3). |
| 3. | Pencarian & Daftar Kelas Yoga | Dipertahankan. Struktur filter dan daftar kartu kelas di Full App Flow tetap mempertahankan tata letak layar Daftar Kelas 65-4166 dari desain lama. | Ya, diimplementasikan dengan mempertahankan struktur filter (Jenis Yoga dan Tanggal) serta daftar kartu kelas (jadwal, coach, status ketersediaan/Sudah Penuh, dan tombol Detail Kelas). Alur ini dipertahankan karena sudah bernilai tinggi pada evaluasi sebelumnya sehingga sesuai guardrail PD1 agar skor SUS tidak turun di bawah 77,8, dengan data kursi bersifat contoh (T3). |
| 4. | Detail Kelas & Akordeon Ketentuan | Dimodifikasi. Desain lama Detail Kelas 69-690 tidak memiliki foto studio, masih menulis "30 Orang.", menampilkan 10 poin ketentuan memanjang tanpa akordeon, dan tombol Daftar menutupi baris terbawah ketentuan. | Ya, diimplementasikan dengan menambahkan foto studio, badge sisa tempat ("Sisa tempat: X orang" sesuai D23/D28), akordeon Ketentuan Kelas, serta memindahkan tombol Daftar Kelas ke baris bawah bersama info sisa tiket agar tidak menutupi ketentuan. Perubahan (effort M) difokuskan pada perbaikan keterbacaan dan masalah tombol yang menutupi teks tanpa menambah peta/ulasan di luar lingkup (T1). |
| 5. | Konfirmasi Pendaftaran Kelas Berhasil | Dimodifikasi. Menggantikan pop-up Daftar Done generik berikon terompet pesta yang tidak menampilkan rincian kelas, sisa tiket, maupun tombol navigasi ke Jadwal Saya. | Ya, diimplementasikan sebagai halaman penuh Pendaftaran Berhasil (menggantikan pop-up generik berikon terompet) yang menampilkan ilustrasi, ringkasan konfirmasi, kartu Sisa Tiketmu, serta tombol Lihat Jadwal Saya dan Kembali ke Beranda. Penambahan langkah ini (effort S) memberikan kepastian status pemesanan kepada pengguna tanpa fitur tambah-ke-kalender karena keterbatasan integrasi dan waktu (T1). |
| 6. | Jadwal Saya - Empty State | Baru. Desain lama Jadwal Saya 51-320 belum memiliki tampilan empty state berilustrasi dan CTA pengarah ke daftar kelas. | Ya, diimplementasikan dengan tampilan empty state berilustrasi, pesan informatif, dan tombol CTA yang mengarahkan pengguna ke daftar kelas. Fitur ber-effort S ini melengkapi celah desain lama yang sebelumnya hanya berupa halaman kosong ketika pengguna belum memiliki jadwal. |
| 7. | Jadwal Saya - Daftar Kelas Aktif & Selesai | Dipertahankan. Tata letak daftar kartu Jadwal dan Selesai di Full App Flow mempertahankan desain lama Jadwal Saya 51-320. | Ya, diimplementasikan dengan mempertahankan tata letak daftar kartu kelas pada tab Jadwal dan Selesai dari desain lama serta menyesuaikannya dengan bottom navigation 5 tab. Keputusan mempertahankan struktur ini (effort design XS, dev M) mengikuti guardrail PD1 karena alur pemantauan jadwal sudah dipahami pengguna. |
| 8. | Riwayat Kelas Diikuti & Pesan Lagi | Dimodifikasi. Desain lama Riwayat Transaksi 69-940 hanya daftar polos "Kuota + 6" tanpa tab filter kelas diikuti, tanpa detail kelas/coach, dan tanpa fitur pesan ulang. | Ya, diimplementasikan pada layar Riwayatmu! dengan tab Kelas Diikuti, filter bulan, kartu detail kelas (nama kelas, coach, status, sisa tiket), tombol Detail Kelas, tombol Pesan Lagi, serta empty state. Fitur Pesan Lagi disesuaikan menjadi pengarah ke filter tab Kelas (effort M) karena penjadwalan dan ketersediaan coach masih dikelola secara manual (B3). |
| 9. | Riwayat Transaksi Top Up & Bukti QRIS | Dimodifikasi. Desain lama hanya menampilkan "Kuota + 6" dan tanggal tanpa nama paket, harga, bukti QRIS, serta sempat tidak sinkron dengan notifikasi "kuota +4". | Ya, diimplementasikan pada tab Pembelian Tiket yang menampilkan nama paket, tanggal, total harga, jumlah Tiket Kelas, tombol Lihat Bukti QRIS, serta empty state dengan tombol Beli Tiket. Perubahan (effort M) ini mengatasi ketidakjelasan daftar polos "Kuota + 6" dan ketidaksinkronan notifikasi pada desain lama. |
| 10. | Pemilihan Paket Top Up | Dipertahankan. Menggunakan layar 11-3143 dari desain lama sesuai kesepakatan Project 01-06 bahwa alur top-up tidak diubah karena skor UAT 5,0/5. | Ya, diimplementasikan pada layar Beli Tiketmu! dengan daftar paket (Starter, Basic, Pro, Superior, Hacker), jumlah tiket, harga, dan tombol Pesan sesuai desain lama. Alur ini dipertahankan (effort design XS, dev M) sesuai kesepakatan Project 01-06 karena alur top-up sudah meraih skor UAT sempurna 5,0/5. |
| 11. | Pemilihan Metode Pembayaran | Dipertahankan. Menggunakan tata letak layar 717-455 dari desain lama di Full App Flow. | Ya, diimplementasikan pada layar Bayar Tiketmu! yang memuat ringkasan paket, pilihan metode QRIS dan Virtual Account beserta daftar bank, total pembayaran, dan tombol Bayar Sekarang. Desain lama dipertahankan (effort design XS, dev M) dengan pembatasan kanal pembayaran hanya QRIS dan VA sesuai batasan B2. |
| 12. | Pembayaran Virtual Account & QRIS | Dipertahankan. Menggunakan tata letak 16-3625 dan 16-3723 dari desain lama dengan alur percabangan "Pakai QRIS?" dan "Pengguna Sudah Bayar?". | Ya, diimplementasikan untuk layar pembayaran QRIS (kartu QR, Unduh QR, Cek Status) dan Virtual Account (nomor VA, bank, Cek Status Pembayaran) lengkap dengan hitungan waktu dan rincian transaksi. Alur percabangan QRIS/VA dipertahankan dari desain lama (effort dev L) untuk mengakomodasi status pembayaran yang tidak seketika (T2). |
| 13. | Bottom Sheet Konfirmasi Pembayaran & Unduh QR | Dimodifikasi. Pada desain lama Top Up, Component 1/Variant4 berupa card pop-up statis. Pada Full App Flow disesuaikan menjadi Bottom Sheet. | Ya, diimplementasikan dengan mengganti card pop-up statis Component 1/Variant4 menjadi bottom sheet interaktif untuk konfirmasi Kode QR Berhasil Diunduh, proses verifikasi pembayaran, dan status Pembayaran Belum Diterima (tombol Cek Lagi & Kembali ke Pembayaran). Modifikasi (effort S) ini memperjelas umpan balik status menunggu agar tidak tercampur dengan status berhasil. |
| 14. | Elemen Beranda & Navigasi Lama yang Disederhanakan (F14) | Dihapus. Navigation drawer menu hamburger atas, banner promo Black Friday, teks Lorem ipsum, seksi statis Fasilitas/Galeri/Lokasi, serta pop-up konfirmasi Ya/Tidak dan Daftar Done lama digantikan komponen baru. | Ya, diimplementasikan melalui penggantian navigation drawer oleh bottom navigation 5 tab, Beranda baru dengan kartu hero Tiket Kelas, dan halaman konfirmasi penuh (tercakup pada baris 1–2 dan 5). |

## Perbandingan Fitur Kunci antara Desain Lama dan Prototype Baru

Untuk beberapa layar kunci, tunjukkan perbandingan antara desain lama dan prototipe baru agar perubahan desain terlihat jelas.

| Fitur | Screenshot/Link Desain Lama | Screenshot/Link Prototype Baru | Perubahan Utama |
| --- | --- | --- | --- |
| Beranda & Kartu Hero Tiket Kelas | ![Desain Lama - Beranda](mockup/project11/image1.png) | ![Prototype Baru - Beranda](mockup/project11/image2.png) | Homepage lama 36-56 berisi banner Black Friday, teks Lorem ipsum, Fasilitas, Galeri, & Lokasi tanpa info tiket/kuota, dengan tombol Top Up yang redundan di Profil dan bawah. Beranda baru menampilkan sapaan, kartu hero deep rose berisi jumlah Tiket Kelas dan tombol Beli Tiket Kelas, bagian Kelas Populer dan Fasilitas Kami, serta bottom navigation 5 tab. |
| Bottom Navigation Bar (5 Tab) | ![Desain Lama - Bottom Navigation](mockup/project11/image3.png) | ![Prototype Baru - Bottom Navigation](mockup/project11/image4.png) | Navigation drawer di pojok kanan atas diganti bottom navigation 5 tab (Beranda, Kelas, Jadwal, Riwayat, Profil). Tab aktif ditandai pil pink, tanpa badge dan tanpa tombol Top Up mengambang. |
| Pencarian & Daftar Kelas Yoga | ![Desain Lama - Pencarian & Daftar Kelas](mockup/project11/image5.png) | ![Prototype Baru - Pencarian & Daftar Kelas](mockup/project11/image6.png) | Struktur filter dan daftar kartu tetap mengikuti layar Daftar Kelas 65-4166. Judul diubah menjadi Cari Kelasmu! dengan filter Jenis Yoga dan Tanggal, tombol Cari Kelas, kartu berisi jadwal, coach, dan status ketersediaan, tombol Detail Kelas, serta keadaan Sudah Penuh. |
| Detail Kelas & Akordeon Ketentuan | ![Desain Lama - Detail Kelas](mockup/project11/image7.png) | ![Prototype Baru - Detail Kelas](mockup/project11/image8.png) | Ditambahkan foto studio di bagian atas, informasi kelas, coach, durasi, kapasitas, dan akordeon Ketentuan Kelas. Tombol Daftar Kelas pindah ke baris bawah bersama info sisa kelas dan Tiket Kelas sehingga tidak menutupi ketentuan. Setelah terdaftar, tombol berubah menjadi Batalkan Kelas. |
| Konfirmasi Pendaftaran Kelas Berhasil | ![Desain Lama - Konfirmasi Pendaftaran](mockup/project11/image9.png) | ![Prototype Baru - Konfirmasi Pendaftaran](mockup/project11/image10.png) | Pop-up Daftar Done generik diganti halaman penuh Pendaftaran Berhasil dengan ilustrasi, pesan konfirmasi, kartu Sisa Tiketmu, tombol Lihat Jadwal Saya, dan Kembali ke Beranda. |
| Jadwal Saya - Empty State | - | ![Prototype Baru - Jadwal Saya Empty State](mockup/project11/image11.png) | Jadwal Saya memiliki empty state berilustrasi dengan pesan yang jelas dan tombol pengarah ke daftar kelas, menggantikan halaman kosong pada desain lama 51-320. |
| Jadwal Saya - Daftar Kelas Aktif & Selesai | ![Desain Lama - Jadwal Saya](mockup/project11/image12.png) | ![Prototype Baru - Jadwal Saya](mockup/project11/image13.png) | Tetap mempertahankan tata letak daftar kartu Jadwal dan Selesai dari layar 51-320. Kartu menampilkan info kelas dan status, dengan bottom navigation 5 tab. |
| Riwayat Kelas Diikuti & Pesan Lagi | ![Desain Lama - Riwayat Kelas](mockup/project11/image12.png) | ![Prototype Baru - Riwayat Kelas Diikuti](mockup/project11/image14.png) | Riwayat polos Kuota + 6 diganti layar Riwayatmu! dengan tab Kelas Diikuti dan Pembelian Tiket, filter bulan, serta kartu kelas yang memuat nama kelas, coach, status, dan sisa tiket. Tersedia tombol Detail Kelas, tombol Pesan Lagi, dan empty state Belum ada pendaftaran kelas. |
| Riwayat Transaksi Top Up & Bukti QRIS | ![Desain Lama - Riwayat Top Up](mockup/project11/image15.png) | ![Prototype Baru - Riwayat Top Up](mockup/project11/image16.png) | Tab Pembelian Tiket menampilkan riwayat pembelian paket dengan nama paket, tanggal, total harga, jumlah Tiket Kelas, dan tombol Lihat Bukti. Tersedia juga empty state Belum ada pembelian tiket dengan tombol Beli Tiket. |
| Pemilihan Paket Top Up | ![Desain Lama - Pemilihan Paket](mockup/project11/image17.png) | ![Prototype Baru - Pemilihan Paket](mockup/project11/image18.png) | Alur pemilihan paket mengikuti layar 11-3143. Layar Beli Tiketmu! menampilkan pilihan paket Starter, Basic, Pro, Superior, dan Hacker beserta jumlah tiket, harga, dan tombol Pesan. |
| Pemilihan Metode Pembayaran | ![Desain Lama - Pemilihan Metode](mockup/project11/image19.png) | ![Prototype Baru - Pemilihan Metode](mockup/project11/image20.png) | Layar Bayar Tiketmu! menampilkan ringkasan paket, pilihan QRIS dan Virtual Account beserta daftar bank, total pembayaran, dan tombol Bayar Sekarang. |
| Pembayaran Virtual Account & QRIS | ![Desain Lama - Pembayaran VA](mockup/project11/image21.png) ![Desain Lama - Pembayaran QRIS](mockup/project11/image22.png) | ![Prototype Baru - Pembayaran VA](mockup/project11/image23.png) ![Prototype Baru - Pembayaran QRIS](mockup/project11/image24.png) | QRIS menampilkan kartu QR, nominal, hitungan waktu, rincian transaksi, tombol Unduh QR, dan Cek Status. Virtual Account menampilkan nomor VA, bank, nominal, hitungan waktu, rincian transaksi, dan tombol Cek Status Pembayaran. Keduanya mempertahankan percabangan alur QRIS dan Virtual Account. |
| Bottom Sheet Konfirmasi Pembayaran & Unduh QR | ![Desain Lama - Bottom Sheet 1](mockup/project11/image25.png) ![Desain Lama - Bottom Sheet 2](mockup/project11/image26.png) | ![Prototype Baru - Bottom Sheet 1](mockup/project11/image27.png) ![Prototype Baru - Bottom Sheet 2](mockup/project11/image28.png) ![Prototype Baru - Bottom Sheet 3](mockup/project11/image29.png) | Card pop-up statis Component 1/Variant4 diganti bottom sheet untuk unduhan QR berhasil, proses verifikasi pembayaran, dan Pembayaran Belum Diterima dengan tombol Cek Lagi serta Kembali ke Pembayaran. Tersedia juga konfirmasi Kode QR Berhasil Diunduh dengan tombol Oke, Mengerti. |

## Checklist Kesiapan Prototype untuk Pengujian

- [x] Prototype dapat diklik/interaktif (bukan gambar statis)
- [x] Seluruh langkah Hero-Flow dari Project 10 tercakup
- [x] Seluruh fitur prioritas (kategori "Realistis-Diprioritaskan" dari Project 10) sudah diimplementasikan
- [x] Tautan prototipe dapat diakses partisipan tanpa perlu login/izin khusus
- [x] Konsistensi visual (warna, tipografi, komponen) sudah diperiksa

## Test Plan

### Focus dan Scope Pengujian Prototype

Pengujian prototipe ini mengulang metode, task, dan instrumen pengujian Project 03 (baseline n=8, P1–P8) dengan partisipan segar agar hasil Project 12 dapat dibandingkan langsung (apple-to-apple) dengan baseline. Maze mengukur metrik perilaku per task, sedangkan Google Form mengukur SUS, semantic differential, pemahaman istilah, dan pertanyaan terbuka. Acuan pembanding utama adalah baseline n=8, bukan angka Project 01.

Ringkasan baseline Maze Project 03 adalah sebagai berikut.

- Rata-rata opinion scale 6 task 4,67/5.
- Success rate 100%, kecuali T2 daftar kelas 87,5% karena 1 dari 8 partisipan drop-off di dead-end prototipe.
- Skor per task T1 5,0, T2 4,3, T3 4,9, T4 5,0, T5 4,4, dan T6 4,5.
- Misclick T1 18,5%, T2 31,3%, T3 24,1%, T4 35,5%, T5 32,8%, dan T6 24,7%.
- Durasi T1 12,3 s, T2 25,7 s, T3 30,1 s, T4 35,6 s, T5 43,8 s, dan T6 42,0 s.
- Skor SUS baseline 77,8 dengan rentang 65,0-95,0. Sebanyak 3 dari 8 partisipan di bawah 68. Angka ini berasal dari kuesioner Project 03, karena Project 01 belum memakai SUS.

Angka 4,84/5 di Project 01 adalah opinion scale baseline awal dengan urutan task berbeda dan hanya dipakai sebagai konteks. Sesi Banding Desain ditambahkan setelah pengukuran utama sebagai data komparatif eksploratif dan tidak mengubah perbandingan baseline.

**Focus pengujian**

Target pada bagian ini diturunkan dari target peningkatan Project 05 untuk O1, O2, dan O3, lalu diterjemahkan menjadi ambang terukur yang sudah dipakai sejak Project 08. Guardrail PD1 menjaga alur inti dan skor SUS tidak turun di bawah baseline.

1. **O1 Navigasi (DP1.1-DP1.2 dan PR01 Lima Tab, Satu Jalur).** Menguji apakah bottom navigation 5 tab (Beranda, Kelas, Jadwal, Riwayat, Profil) dan satu jalur yang bisa ditebak menurunkan pencarian coba-coba. Misclick T5 lihat Tiket Kelas turun dari 32,8% menjadi di bawah 15% dan durasi dari 43,8 detik menjadi di bawah 15 detik. Riwayat transaksi dan tombol pesan ulang coach dapat ditemukan maksimal dalam 2 ketukan. Salah ketuk antar-tab pada layar 360-390 px tetap rendah dengan target sentuh minimal 48 dp.
2. **O2 Terminologi & Onboarding (DP2.1-DP2.2 dan PR02 Tiket Kelas Dijelaskan Berlapis).** Menguji apakah partisipan mengartikan "Tiket Kelas" sebagai jatah pertemuan miliknya (bukan kapasitas kelas) dan membedakannya dari "Sisa tempat: X orang" tanpa penjelasan fasilitator. Baseline menunjukkan 7 dari 8 (87,5%) salah mengartikan "kuota", sedangkan concept test menunjukkan 7 dari 8 benar untuk "Tiket Kelas" dan 8 dari 8 benar untuk "Sisa tempat". Pengujian juga mengecek pemahaman microcopy "1 tiket dipesan. 5 tiket lagi masih bebas." serta aturan batal H-2 pukul 11.00 dan nasib tiket yang dikembalikan, karena pada baseline 5 dari 8 (62,5%) menjawab "hangus" atau tidak tahu.
3. **O3 Visual & Hedonik (DP3.1-DP3.2 dan PR03 Pink Bertingkat Bersih).** Menguji apakah skor "Inovatif Design" naik di atas 4,0/7, "Ketertarikan" naik dari 5,1, dan gap antara kualitas pragmatik (5,9-6,3) dan hedonik (4,0-5,5) menyempit, dengan identitas pink, blush #FBF0F4, deep rose #9E2A55, foto studio, tanpa polkadot, serta rasio kontras teks minimal 4,5 banding 1.
4. **Guardrail PD1 (fungsi inti tidak boleh rusak).** Menguji apakah alur inti yang dipertahankan tetap berjalan. Success rate harus 100% di semua task tanpa dead-end, termasuk T2 daftar kelas yang pada baseline 87,5%. Skor T1, T3, dan T4 tetap di rentang 4,9-5,0. Rata-rata SUS minimal 77,8 dan tidak ada partisipan yang skornya di bawah 68.

**Ambang baca keberhasilan (ditetapkan sebelum pengujian, bukan hasil)**

- Success rate 100% tanpa dead-end.
- Misclick dan durasi T5 di bawah 15% dan 15 detik.
- Pemahaman "Tiket Kelas", "Sisa tempat: X orang", aturan batal H-2 pukul 11.00, dan konsekuensi pembatalan minimal 85% benar tanpa bantuan.
- SUS rata-rata minimal 77,8 tanpa responden di bawah 68.
- Inovatif Design di atas 4,0/7 dan gap pragmatik-hedonik menyempit.

**Scope pengujian** mencakup prototipe hi-fi Figma Full App Flow (Happy Path) yang memuat 14 fitur prioritas Project 10 (F01-F14) dalam batasan Project 09.

- Batasan yang dipegang adalah paket pertemuan, pembayaran hanya QRIS dan Virtual Account, jadwal dan instruktur ditangani manual admin, serta prototipe statis tanpa backend dengan data contoh yang diberi penanda.
- Task yang diujikan adalah T1-T6 (lihat tabel). Keadaan wajib prototipe (tiket nol, halaman kosong, pembayaran memproses, konfirmasi, gagal pembayaran) ikut diperiksa sebagai bagian dari pemahaman alur, bukan task terpisah.
- Di luar scope ada fitur ideal yang gugur di D29 (data real-time API, panel admin, reschedule/chat, split payment, push notification) dan alat ukur yang tidak dipakai baseline (UEQ, eye-tracking).

Sesi Banding Desain (10-15 menit) dilakukan setelah Google Form selesai sebagai pengukuran komparatif eksploratif, bukan bagian dari skor utama T1-T6, SUS, atau semantic differential.

### Rencana Pengambilan Data (Metode & Alat Ukur)

Alat ukur wajib mencakup SUS untuk perbandingan before-after dengan baseline, dan dapat dilengkapi alat ukur lain (misalnya UEQ) sesuai kebutuhan.

Alat ukur utama adalah SUS untuk perbandingan before-after dengan baseline Project 03, dilengkapi semantic differential, comprehension check, dan pertanyaan terbuka dari Google Form yang sama. UEQ tidak dipakai agar tetap apple-to-apple dengan baseline. Sesi Banding Desain memakai lembar panduan wawancara dan bagian khusus Google Form sebagai pelengkap eksploratif.

| Metode | Alat Ukur | Deskripsi Pelaksanaan |
| --- | --- | --- |
| Usability testing terpandu dengan Maze dan think-aloud (task T1-T6) | Maze (prototipe Figma tertanam) + panduan sesi | Partisipan menjalankan 6 task berurutan dari Beranda sambil mengucapkan apa yang dilihat, dipikirkan, dan dibingungkan. Maze merekam success rate, drop-off, misclick rate, avg duration, dan opinion scale 1-5 per task. Momen ragu dan alasan singkat terekam dari think-aloud serta probe netral fasilitator. Penyebab kegagalan ditelusuri dari rekaman sesi dan jejak task Maze. Fasilitator tidak membantu atau mengoreksi istilah. |
| System Usability Scale (SUS) | Google Form, 10 item skala 1-5 (orientasi positif dan negatif bergantian) | Diisi partisipan setelah seluruh task selesai, tanpa diskusi dengan fasilitator. Skor dikonversi ke skala 0-100 per partisipan lalu dirata-rata. Hasilnya dibandingkan dengan baseline Project 03 sebesar 77,8 dan ambang tidak ada responden di bawah 68. |
| Semantic differential | Google Form, 10 dimensi skala 1-7 (Kerumitan, Kejelasan, Kepraktisan, Prediktif, Ketertarikan, Kesan, Inovatif Design, Perasaan saat memakai, Tampilan, Keseluruhan) | Diisi setelah sesi untuk menangkap kesan pragmatik dan hedonik. Analisis membandingkan tiap dimensi dengan baseline (pragmatik 5,9-6,3, hedonik 4,0-5,5, Inovatif Design 4,0/7, Ketertarikan 5,1). |
| Comprehension check istilah, microcopy, dan konsekuensi pembatalan | Google Form, pertanyaan terbuka dan pilihan (arti "Tiket Kelas", "Sisa tempat: X orang", microcopy "1 tiket dipesan. 5 tiket lagi masih bebas.", aturan batal H-2 pukul 11.00, nasib tiket setelah batal, keyakinan/ketenangan/kenyamanan membaca) | Dijawab partisipan tanpa koreksi fasilitator, lalu dinilai dengan rubrik yang sama untuk semua partisipan. Jawaban benar berarti mengartikan "Tiket Kelas" sebagai jatah pertemuan dan "Sisa tempat" sebagai sisa kursi peserta kelas. Target minimal 85% benar tanpa bantuan. Hasilnya dibandingkan dengan baseline 87,5% salah arti "kuota" dan 62,5% tidak tahu konsekuensi batal. |
| Wawancara pembuka, pertanyaan terbuka pascasesi, dan transkrip rekaman | Panduan wawancara, Google Form (task tersulit, alasan, saran perbaikan, kesan warna dan tampilan), transkrip rekaman | Wawancara pembuka menanyakan kebiasaan kelas yoga dan arti istilah sebelum partisipan melihat prototipe. Setelah sesi, partisipan menjawab pertanyaan terbuka di Google Form. Transkrip rekaman dipakai untuk mengutip momen ragu dan alasan partisipan. Data dianalisis tematik dan dikutip verbatim tanpa nama asli. |
| Sesi Banding Desain Lama vs Prototype Baru (opsional micro-task) | Screenshot desain lama, lembar panduan wawancara, dan Google Form bagian banding desain | Dilakukan setelah Google Form selesai dan skor utama terkunci. Fasilitator menampilkan screenshot beranda lama 10-15 detik, lalu 5 pasang layar lama dan baru (Beranda, Detail Kelas, Riwayat Transaksi, Jadwal Saya, Top Up) dengan posisi kiri-kanan diacak. Partisipan menjawab pertanyaan banding lewat wawancara langsung atau bagian khusus Google Form. Opsional, 1-2 micro-task di desain lama untuk memperkuat kontras. Data dilaporkan sebagai temuan komparatif eksploratif. |

### Rencana Partisipan

Kriteria partisipan dan relevansinya tercantum pada tabel berikut. Total partisipan adalah 2 x jumlah anggota kelompok, yaitu 8 orang dengan setiap anggota merekrut 2 partisipan. Sebagian partisipan familiar dengan produk lama agar perbandingan pengalaman lama dan baru lebih valid.

| Kriteria Partisipan | Relevansi |
| --- | --- |
| Pengguna atau calon pengguna Danta Yoga, usia 18-50 tahun, terbiasa memakai ponsel, dan bersedia mengikuti sesi daring sekitar 70 menit termasuk think-aloud dan sesi banding desain. Total 8 partisipan (2 x 4 anggota kelompok, setiap anggota merekrut 2 partisipan). | Mewakili pengguna aktual dan calon pengguna. Seluruh partisipan baseline Project 03 berada pada rentang usia ini. Partisipan direkrut segar (bukan P1-P8) agar tidak terkontaminasi penjelasan istilah atau prototipe baru, sehingga pemahaman istilah dapat diukur mandiri. |
| Komposisi mengikuti baseline, yaitu 6 mahasiswa (18-23 tahun) dan 2 ibu rumah tangga (30-50 tahun). | Menyamakan komposisi dengan baseline 8 partisipan agar perbandingan before-after apple-to-apple. Ibu rumah tangga adalah persona utama meskipun di baseline hanya 2 dari 8 orang, sehingga hasil tidak digeneralisasi ke seluruh segmen. Tidak ada klaim segmen remaja 16-18 tahun karena baseline tidak memuat partisipan remaja. |
| Sebagian partisipan (minimal 4 dari 8) familiar atau pernah memakai aplikasi Danta Yoga lama, sisanya pengguna baru. | Memungkinkan perbandingan pengalaman lama versus baru, terutama untuk istilah dan navigasi. Partisipan baru menguji pemahaman mandiri "Tiket Kelas" dan "Sisa tempat: X orang" tanpa penjelasan. Status familiaritas dicatat saat skrining sebagai informasi sampel, bukan sebagai temuan performa. |

### Strategi Pengujian (moderated/unmoderated, think-aloud, dll.)

**Jenis pengujian.** Jenis pengujian yang dipakai adalah moderated individual usability testing, remote melalui Google Meet/Teams (tatap muka bila partisipan dan fasilitator memungkinkan).

Setiap sesi didampingi 1 pewawancara dan 1 pencatat dengan pembagian peran seperti Project 03, yaitu Aruna (pewawancara) serta Joanne (pencatatan dan jadwal). Partisipan memakai ponselnya sendiri. Fasilitator tidak menyentuh perangkat partisipan dan tidak membantu saat task berjalan.

**Alur sesi (estimasi 70 menit).** Alur sesi berlangsung sekitar 70 menit. Pertanyaan tentang arti istilah ditanyakan pada wawancara pembuka sebelum partisipan melihat prototipe. Kuesioner diisi di akhir agar skor mencerminkan seluruh pengalaman. Sesi banding desain dilakukan setelah Google Form selesai agar penilaian utama tidak terpengaruh desain lama.

- Pembukaan dan persetujuan rekaman, 5 menit.
- Wawancara pembuka, 10 menit.
- Task T1-T6 dengan think-aloud di Maze dan prototipe Figma, 25 menit.
- Pengisian Google Form SUS, semantic differential, comprehension check, dan pertanyaan terbuka, 10 menit.
- Sesi banding desain, 15 menit.
- Penutupan, 5 menit.

**Think-aloud.** Think-aloud dilakukan dengan meminta partisipan mengucapkan apa yang dilihat, dipikirkan, dan dibingungkan. Fasilitator tidak mengoreksi istilah atau mengarahkan jawaban. Bila partisipan diam atau berhenti, gunakan probe netral (misalnya "Apa yang ada di pikiran Kakak di layar ini?" atau "Menurut Kakak, seharusnya di sini ada apa?"). Setelah tiap task, partisipan memberi skor kemudahan 1-5 di Maze dan alasan singkat.

**Urutan task.** Task dijalankan dalam urutan yang sama dengan baseline (T1 sampai T6) dan setiap task dimulai dari Beranda agar hasil per task dapat dibandingkan langsung. Success rate, drop-off, misclick, durasi, dan opinion scale dibaca dari Maze. Kegagalan karena dead-end prototipe dicatat terpisah sebagai artefak prototipe, seperti T2 daftar kelas pada baseline, dan tidak dihitung sebagai kesalahan pengguna.

**Penilaian comprehension.** Memakai rubrik yang sama dengan baseline. Jawaban benar berarti "Tiket Kelas" dipahami sebagai jatah pertemuan yang dapat diikuti dan "Sisa tempat: X orang" sebagai sisa kursi peserta kelas, bukan arti kapasitas kelas. Jawaban dikutip verbatim untuk analisis tematik dan tidak dikoreksi fasilitator.

**Analisis dan pelaporan.** Mencakup rata-rata opinion scale 6 task, success rate, misclick, durasi, dan drop-off per task yang dibandingkan dengan baseline n=8 Project 03. SUS dihitung per responden (0-100) lalu dirata-rata, semantic differential dibandingkan per dimensi, dan jawaban terbuka dianalisis tematik. Ambang keberhasilan mengikuti daftar di bagian Focus dan Scope dan tidak diubah setelah data terkumpul. Jawaban sesi banding desain dianalisis tematik dan dilaporkan terpisah sebagai temuan komparatif eksploratif.

**Sesi Banding Desain (10-15 menit).** Dilakukan setelah partisipan selesai mengisi Google Form dan seluruh skor utama terkunci. Tujuannya memperoleh reaksi kualitatif dan bukti kontras langsung antara desain lama dan prototipe baru.

- Fasilitator menutup prototipe baru, lalu menampilkan screenshot beranda desain lama selama 10-15 detik tanpa meminta penilaian. Reaksi spontan dicatat sebagai kutipan.
- Setelah itu fasilitator menampilkan lima pasang layar lama dan baru secara berdampingan, yaitu Beranda, Detail Kelas, Riwayat Transaksi, Jadwal Saya, dan Top Up. Posisi kiri dan kanan diacak antar partisipan.

**Skrip fasilitator.** Dimulai dengan kalimat "Sekarang saya tunjukkan tampilan lama Danta Yoga. Coba lihat baik-baik." Setelah 10-15 detik, fasilitator bertanya "Apa yang paling Kakak ingat dari tampilan lama ini?"

Pada tahap berdampingan, fasilitator bertanya "Tunjukkan bagian mana yang paling terasa bedanya." Setelah itu partisipan menjawab pertanyaan banding "Untuk tiap layar, desain mana yang lebih mudah dipahami, lebih meyakinkan, dan lebih ingin Kakak pakai? Apa alasannya?"

Fasilitator tidak mengarahkan jawaban.

**Pengumpulan pendapat.** Pendapat partisipan dapat disampaikan langsung saat wawancara atau diisi sendiri pada bagian khusus Sesi Banding Desain di Google Form. Opsional, partisipan menjalankan 1-2 micro-task di desain lama, misalnya mencari sisa kuota kelas atau membuka riwayat transaksi, untuk memperkuat kontras.

Sesi ini tidak mengubah skor T1-T6, SUS, maupun semantic differential dan dilaporkan sebagai temuan komparatif eksploratif.

**Task yang diujikan**

| No. | Task/Skenario yang Diujikan | Tujuan Task |
| --- | --- | --- |
| T1 | Melihat jadwal kelas yoga yang sudah dibooking atau didaftar. | Mengukur kemudahan menemukan jadwal lewat tab Jadwal pada bottom navigation 5 tab. Baseline success 100%, skor 5,0, misclick 18,5%, durasi 12,3 s (task terbaik). Target mempertahankan atau meningkatkan kinerja tanpa penurunan. |
| T2 | Mendaftar atau booking kelas yoga dari daftar kelas sampai layar konfirmasi. | Menguji alur daftar kelas, detail kelas (akordeon ketentuan dan label "Sisa tempat: X orang"), dan layar konfirmasi "Kelas Berhasil Didaftarkan" (F03-F05). Baseline success 87,5%, skor 4,3, misclick 31,3%, durasi 25,7 s. Satu-satunya kegagalan karena dead-end prototipe. Target success 100% tanpa dead-end dan skor naik dari 4,3. |
| T3 | Melihat riwayat transaksi top-up atau pembelian paket kelas. | Menguji akses tab Riwayat serta tampilan riwayat Top Up dengan bukti QRIS dan tab kelas diikuti (F08-F09). Baseline success 100%, skor 4,9, misclick 24,1%, durasi 30,1 s. Target mempertahankan atau meningkatkan. Riwayat transaksi dan tombol pesan ulang coach dapat ditemukan maksimal dalam 2 ketukan. |
| T4 | Melakukan top-up atau pembelian Tiket Kelas (memilih paket, metode QRIS atau Virtual Account, lalu menyelesaikan pembayaran). | Menjaga guardrail alur top-up yang dipertahankan (F10-F13), termasuk status menunggu dan percabangan QRIS/Virtual Account. Baseline success 100%, skor 5,0, misclick 35,5% (tertinggi), durasi 35,6 s. Target success 100%, skor tetap 5,0, dan misclick tidak naik. |
| T5 | Melihat jumlah Tiket Kelas yang dimiliki (pada baseline task ini bernama "Melihat Kuota Kelas yang Dimiliki"). | Fokus utama O1 dan O2 adalah menemukan Tiket Kelas lewat Beranda/tab dan membaca "Sisa tempat: X orang" tanpa salah arti. Baseline success 100%, skor 4,4 (terendah), misclick 32,8%, durasi 43,8 s (terlama). Target Project 08 meliputi misclick di bawah 15%, durasi di bawah 15 detik, skor naik dari 4,4, dan comprehension minimal 85% benar. |
| T6 | Membatalkan kelas yang pernah dibooking atau didaftar. | Menguji dialog konfirmasi pembatalan, aturan batal H-2 pukul 11.00, dan pemahaman bahwa Tiket Kelas dikembalikan. Baseline success 100%, skor 4,5, misclick 24,7%, durasi 42,0 s. Sebanyak 62,5% (5 dari 8) menjawab "hangus" atau tidak tahu nasib tiket setelah batal. Target success 100%, skor naik dari 4,5, dan comprehension minimal 85% benar tanpa bantuan. |

### Lingkungan Pengujian (remote/tatap muka, tools yang digunakan, estimasi durasi per sesi)

**Pelaksanaan.** Dilakukan secara remote daring melalui Google Meet/Teams, satu partisipan per sesi dengan estimasi 70 menit. Opsi tatap muka di ruang tenang tersedia bila partisipan dan fasilitator memungkinkan.

Partisipan memakai ponsel sendiri dengan lebar layar 360-390 px sesuai batasan D2 Project 09 dan browser yang terpasang. Tautan Maze dan prototipe Figma dibagikan fasilitator.

Sesi direkam layar dan suaranya dengan izin partisipan untuk transkrip. Nama asli dianonimkan menjadi kode P1-P8 (atau kode partisipan baru) sebelum dilaporkan.

**Tools.** Tools yang dipakai dalam pengujian meliputi beberapa layanan berikut.

- Maze untuk task T1-T6 dan metrik otomatis (success rate, drop-off, misclick rate, avg duration, opinion scale).
- Figma prototype untuk Full App Flow dengan akses publik tanpa login.
- Google Form untuk SUS, semantic differential, comprehension check, pertanyaan terbuka, dan bagian banding desain.
- Google Sheets untuk rekap jawaban dan perhitungan skor.
- Google Meet/Teams dan perekaman layar/suara.
- Screenshot desain lama untuk sesi banding desain.
- Google Docs untuk transkrip.

Pembagian peran mengikuti Project 03, yaitu Aruna (pewawancara) serta Joanne (pencatatan dan jadwal).

**Rundown sesi 70 menit.** Rundown sesi berjumlah 70 menit dan mengikuti urutan pada bagian Alur sesi. File mentah Maze, Google Form, dan catatan sesi banding desain disimpan di folder temuan/ tanpa nama asli.

### Tautan/lampiran instrumen kuesioner yang akan digunakan

**Instrumen baru (Project 11).** Terdiri atas Maze Project 11, Google Form Project 11 (Usability Test dan Sesi Banding), serta lembar panduan wawancara sesi banding desain.

- Maze Project 11 tersedia di <https://t.maze.co/624721854> dan <https://app.maze.co/report/Danta-Yoga-Redesign-Test/z_tjdvXXrRLxBgERo5NYIrZAheRMiFUn/intro>.
- Google Form Usability Test tersedia di <https://docs.google.com/forms/d/e/1FAIpQLSdNfVwXDnIzuSiBSWj91zgYImL4K0SJgatK6yvanihZx4-S6w/viewform>.
- Google Form Sesi Banding tersedia di <https://docs.google.com/forms/d/e/1FAIpQLSc5U7_xyuw7K4mxVQb6XY4wLt5j5IK_xaUDj8RXj7XtcLQIGQ/viewform>.
- Lembar panduan wawancara sesi banding desain mengikuti bagian Strategi Pengujian — Skrip fasilitator di dokumen ini dan dipakai bersama Google Form Sesi Banding.

Butir Google Form mengikuti butir Project 03, yaitu SUS 10 item skala 1-5, semantic differential 10 dimensi skala 1-7, pemahaman istilah, task tersulit, konsekuensi pembatalan, keyakinan/ketenangan/kenyamanan membaca, dan pertanyaan terbuka. Google Form juga memuat bagian khusus Sesi Banding Desain untuk pilihan layar, alasan, dan kesan perbandingan desain lama dan baru.

Prototipe tersedia di Figma PRPL - Nasi Cumi Pak Kris pada <https://www.figma.com/design/VXDnjYsFPhBwpTxoOLCNTH/PRPL---Nasi-Cumi-Pak-Kris?node-id=1465-885&t=6A1SDke4pSsf8oMj-1>

**Instrumen baseline Project 03 (acuan pembanding apple-to-apple).**

- Maze baseline tersedia di <https://app.maze.co/report/New-Maze/Mb1QzBqUW5qQqhsWUcvWFUybSairRJ2T/intro>.
- Google Form baseline tersedia di <https://docs.google.com/forms/d/1pKc3UrtxelOd3P89sOTdLRaLZvapP1K28fVIy1Zr1xA/preview>.
- Rekap respons baseline tersedia di <https://docs.google.com/spreadsheets/d/1RAqsm2jedvp7OwzNkXPFnaoDAVALN8bgOzogYyQplzE/edit?usp=sharing>.

**Rubrik comprehension.** Disusun dari daftar istilah tunggal D23/D28 yang memuat "Tiket Kelas" (jatah pertemuan milik pengguna) dan "Sisa tempat: X orang" (sisa kursi peserta kelas), ditambah microcopy "1 tiket dipesan. 5 tiket lagi masih bebas." dan aturan batal H-2 pukul 11.00.

### Aktivitas/Kontribusi Masing-masing Anggota

| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| --- | --- | --- | --- |
| 103022400003 | Rifky Muhammad Prayudhi | Prototype Interaktif (Dokumentasi Hero-Flow & Fitur Prioritas serta tautan prototipe Figma) | 25% |
| 103022400073 | Muhamad Naufal Nabillansyah | Test Plan (Focus & Scope, Rencana Pengambilan Data, Rencana Partisipan, Strategi Pengujian, Lingkungan Pengujian, dan Tautan/lampiran instrumen) | 25% |
| 103022430015 | Aruna Jannu Rezasyah | Perbandingan Fitur Kunci Desain Lama vs Prototype Baru (Screenshot/Link Desain Lama dan Screenshot/Link Prototype Baru) | 25% |
| 103022400114 | Joanne Agnesia Nempung | Perubahan Utama pada Perbandingan Fitur Kunci dan Checklist Kesiapan Prototype | 25% |
