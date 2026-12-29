# Project 10 - Hero-Flow, Design Specification & Effort Estimation

_Catatan: Hero-Flow dan Design Specification memakai konsep final hasil Project 08-09 (satu Concept System: PR01 Lima Tab Satu Jalur, PR02 Tiket Kelas Dijelaskan Berlapis, PR03 Pink Bertingkat Bersih). Karena konsep sudah mengerucut ke satu Concept/Concept System final, format Hero-Flow diisi satu kali. Seluruh istilah mengikuti keputusan D23 ("Tiket Kelas") dan daftar istilah tunggal D28 ("Sisa tempat: X orang"). Tabel Design Specification di bawah disusun dari Daftar Fitur Full App Flow versi tim (14 fitur), dan mockup tiap fitur diambil dari file Figma "PRPL - Nasi Cumi Pak Kris"._

## Hero-Flow

*Buat Hero-Flow untuk konsep final Anda. Sertakan mockup beserta flow. Jika kelompok Anda masih membandingkan lebih dari satu arah konsep, duplikasikan format di bawah untuk tiap konsep. Namun jika sudah mengerucut ke satu Concept/Concept System final (hasil Project 08-09), cukup isi satu kali.*

#### Hero-Flow Konsep Final (PR01-PR03): Full App Flow (Happy Path)

![Hero Flow Lengkap Revisi (Happy Path)](<../gambar/Hero Flow Lengkap Revisi (Happy Path).png>)

**Langkah/Tangkapan Layar dalam Hero-Flow:**

*Alur utama (happy path daftar kelas):*

1. **Mulai - Beranda ("Halo, Rifky").** Pengguna membuka aplikasi dan langsung melihat kartu hero "Tiket Kelas Kamu: 6 tiket aktif" dengan tombol **Top Up**, serta seksi "Kelas untuk kamu". Navigasi bawah lima tab (Beranda, Kelas, Jadwal, Riwayat, Profil) dengan tab Beranda aktif berpil pink.
2. **Daftar Kelas.** Pengguna memakai filter Tanggal dan Kategori Kelas, lalu menekan **Cari Jadwal**. Daftar kartu kelas muncul lengkap dengan jadwal, instruktur, lokasi, dan penanda ketersediaan tempat.
3. **Detail Kelas.** Pengguna memilih kelas "Weekend Fun Flow Danta Yoga". Muncul foto suasana studio, judul kelas, badge **"Sisa tempat: 16 orang"**, rincian jadwal dan lokasi, serta ketentuan kelas dalam bentuk akordeon. Tombol **Daftar** menempel di bawah.
4. **Konfirmasi Pendaftaran (langkah baru).** Setelah menekan Daftar, muncul layar konfirmasi "Kelas Berhasil Didaftarkan" berisi ikon centang hijau, ringkasan kelas, kotak status tiket ("1 tiket dipesan. 5 tiket lagi masih bebas.") beserta aturan pembatalan maksimal H-2 pukul 11.00. Tombol arahannya **Lihat Jadwal Saya**.
5. **Jadwal Saya - Selesai.** Pengguna melihat kelas yang sudah terdaftar pada daftar Jadwal, lalu kelas berpindah ke bagian **Selesai** setelah diikuti. Alur utama berakhir di sini.

*Cabang Top Up (dari kartu hero di Beranda):*

6. **Pilih Nominal - Pilih Metode Pembayaran - Bayar.** Pengguna memilih paket (Starter, Basic, Pro, Superior, Hacker), lalu memilih metode pembayaran (Virtual Account atau QRIS), dan menekan **Bayar**.
7. **Pembayaran Virtual Account.** Pengguna memilih bank (BNI, BRI, Bank Mandiri, BCA, dan bank lain yang terdaftar), mengikuti instruksi bayar, lalu status dicek lewat percabangan "Pengguna Sudah Bayar?" yang menghasilkan **Pembayaran Berhasil** atau **Gagal**, dengan opsi membuka "Unduh QR?" dan **Download Berhasil**.
8. **Pembayaran QRIS.** Aplikasi menampilkan kode QR beserta instruksi bayar dan tombol **Unduh Kode QR**, dengan status akhir **Pembayaran Berhasil** atau **Gagal**.

*Cabang Riwayat:*

9. **Riwayat - Kelas Diikuti.** Pengguna membuka tab Riwayat, filter "Kelas Diikuti", dan melihat kartu kelas yang pernah diikuti beserta tombol **"Pesan Lagi dgn Coach Ini"** (pintasan filter tab Kelas, bukan pemesanan langsung).
10. **Riwayat - Top Up.** Pada filter "Top Up", pengguna melihat daftar transaksi (nama paket dan harga) beserta tombol **"Unduh bukti transaksi QRIS"**.

*Keadaan kosong:*

11. **Jadwal Saya - Empty State.** Bila belum ada kelas terdaftar, muncul ilustrasi garis dengan teks "Belum ada jadwal kelas" dan tombol **Cari Kelas**.

**Deskripsi Singkat:**

Hero-Flow ini memperlihatkan alur lengkap (Full App Flow) aplikasi Danta Yoga dari konsep final PR01-PR03, dengan alur utama mendaftar kelas sebagai happy path dan cabang top-up, riwayat, serta keadaan kosong sebagai pelengkap. Penyesuaian utamanya ada pada **langkah 4**: pada alur lama, setelah pengguna menekan "Daftar" tidak ada tampilan yang menegaskan bahwa pendaftaran berhasil, sehingga pengguna tidak punya kepastian apakah kelasnya benar-benar terpesan atau belum. Pada alur baru, layar konfirmasi ditambahkan tepat setelah pendaftaran berhasil, lengkap dengan kotak status tiket dan aturan pembatalan, supaya pengguna mendapat kepastian dan tahu dampaknya terhadap sisa tiket. Cabang pembayaran juga dibereskan: status memproses dipisahkan dari status berhasil, dan bukti QRIS tersedia di tab Riwayat. Seluruh cabang tetap memakai alur inti yang dipertahankan (PD1): daftar kelas, top-up, dan batal tidak diubah.

**Status terhadap Alur Desain Lama (Baru/Dimodifikasi/Dipertahankan):**

**Dimodifikasi.** Alur inti daftar kelas, top-up, dan batal tetap dipertahankan sesuai guardrail PD1 (tidak diubah, agar SUS tidak turun di bawah 77,8). Yang berubah: (1) **ditambahkan** layar konfirmasi "Kelas Berhasil Didaftarkan" setelah pendaftaran berhasil (langkah baru); (2) jalur dirapikan menjadi satu alur yang bisa ditebak, Daftar Kelas - Detail Kelas - Konfirmasi - Jadwal Saya, lewat navigasi bawah lima tab; dan (3) istilah diseragamkan di seluruh layar memakai "Tiket Kelas" dan "Sisa tempat: X orang" (D23, D28).

**Tautan/lampiran mockup & flow lengkap (Figma/gambar):**

* **Hero Flow (Figma board):** <https://www.figma.com/board/teFcQZ8aoF4qaH9GnXXp3w/Hero-Flow?node-id=0-1&t=kAZWssG5MHofLbcu-1>
* **Mockup (Figma design):** <https://www.figma.com/design/VXDnjYsFPhBwpTxoOLCNTH/PRPL---Nasi-Cumi-Pak-Kris?node-id=0-1&t=ZE8mfzAMvYqUomct-1>
* **Lampiran gambar hero flow lengkap (Full App Flow):** `gambar/Hero Flow Lengkap Revisi (Happy Path).png`

_Catatan singkat: revisi gambar Full App Flow sudah merapikan daftar bank pada kanal Virtual Account (BNI, BRI, BCA, dan Bank Mandiri tertulis benar) serta memakai label "Sisa tempat: 16 orang" di Detail Kelas. Microcopy konfirmasi pada dokumen ini sudah disamakan dengan kalimat baku D28: "1 tiket dipesan. 5 tiket lagi masih bebas." Pastikan teks pada gambar hero flow juga sudah memakai kalimat yang sama._

## Design Specification & Effort Estimation

*Tentukan daftar fitur yang perlu dirancang beserta estimasi pembuatan fitur tersebut (design dan development). Skala effort dapat menggunakan manweek, T-shirt sizing, atau storypoint.*

**Skala Effort yang Digunakan & Definisi Singkat:**

Skala yang digunakan adalah T-shirt Sizing:

* **XS (< 1 hari):** Penyesuaian minor, pembersihan/penghapusan komponen lama, atau perubahan microcopy tunggal.
* **S (1-2 hari):** Perancangan atau implementasi 1 layar/komponen sederhana tanpa percabangan logika kompleks.
* **M (3-5 hari):** Perancangan atau implementasi fitur dengan komponen interaktif baru, beberapa state UI, atau integrasi filter/navigasi lintas halaman.
* **L (1 minggu+):** Alur kompleks lintas beberapa layar dengan logika kondisional, validasi transaksi/kuota, countdown, atau integrasi metode pembayaran.

| **Kode Fitur** | **Nama Fitur** | **Sketsa/Mockup Fitur (deskripsi/lampiran)** | **Status terhadap Desain Lama (Baru/Dimodifikasi/Dihapus/Dipertahankan)** | **Effort Design** | **Effort Development** |
| --- | --- | --- | --- | --- | --- |
| F01 | Beranda & Kartu Hero Tiket Kelas | ![F01](../gambar/project10/project10_f01_beranda_kartu_hero.png) | Dimodifikasi: Homepage lama 36:56 berisi banner Black Friday, teks Lorem ipsum, Fasilitas, Galeri, & Lokasi tanpa info tiket/kuota; tombol Top Up sebelumnya redundan di Profil & tombol bawah. | M | M |
| F02 | Bottom Navigation Bar (5 Tab) | ![F02 - tampak pada mockup Beranda](../gambar/project10/project10_f01_beranda_kartu_hero.png) | Baru: Menggantikan navigation drawer/hamburger menu di pojok kanan atas pada desain lama yang dinilai merepotkan. | S | M |
| F03 | Pencarian & Daftar Kelas Yoga | ![F03](../gambar/project10/project10_f03_daftar_kelas.png) | Dipertahankan: Struktur filter dan daftar kartu kelas di Full App Flow tetap mempertahankan tata letak layar Daftar Kelas 65:4166 dari desain lama. | XS | M |
| F04 | Detail Kelas & Akordeon Ketentuan | ![F04](../gambar/project10/project10_f04_detail_kelas.png) | Dimodifikasi: Desain lama Detail Kelas 69:690 tidak memiliki foto studio, masih menulis "30 Orang.", menampilkan 10 poin ketentuan memanjang tanpa akordeon, dan tombol Daftar menutupi baris terbawah ketentuan. | M | M |
| F05 | Konfirmasi Pendaftaran Kelas Berhasil | ![F05](../gambar/project10/project10_f05_konfirmasi_daftar.png) | Dimodifikasi: Menggantikan pop-up Daftar Done generik berikon terompet pesta yang tidak menampilkan rincian kelas, sisa tiket, maupun tombol navigasi ke Jadwal Saya. | S | S |
| F06 | Jadwal Saya - Empty State | ![F06](../gambar/project10/project10_f06_jadwal_empty.png) | Baru: Desain lama Jadwal Saya 51:320 belum memiliki tampilan empty state berilustrasi dan CTA pengarah ke daftar kelas. | S | S |
| F07 | Jadwal Saya - Daftar Kelas Aktif & Selesai | ![F07](../gambar/project10/project10_f07_jadwal_daftar.png) | Dipertahankan: Tata letak daftar kartu Jadwal dan Selesai di Full App Flow mempertahankan desain lama Jadwal Saya 51:320. | XS | M |
| F08 | Riwayat Kelas Diikuti & Pesan Lagi | ![F08](../gambar/project10/project10_f08_riwayat_kelas.png) | Dimodifikasi: Desain lama Riwayat Transaksi 69:940 hanya daftar polos "Kuota + 6" tanpa tab filter kelas diikuti, tanpa detail kelas/coach, dan tanpa fitur pesan ulang. | M | M |
| F09 | Riwayat Transaksi Top Up & Bukti QRIS | ![F09](../gambar/project10/project10_f09_riwayat_topup.png) | Dimodifikasi: Desain lama hanya menampilkan "Kuota + 6" dan tanggal tanpa nama paket, harga, bukti QRIS, serta sempat tidak sinkron dengan notifikasi "kuota +4". | S | M |
| F10 | Pemilihan Paket Top Up | ![F10](../gambar/project10/project10_f10_paket_topup.png) | Dipertahankan: Menggunakan layar 11:3143 dari desain lama sesuai kesepakatan Project 01-06 bahwa alur top-up tidak diubah karena skor UAT 5,0/5. | XS | M |
| F11 | Pemilihan Metode Pembayaran | ![F11](../gambar/project10/project10_f11_metode_bayar.png) | Dipertahankan: Menggunakan tata letak layar 717:455 dari desain lama di Full App Flow. | XS | M |
| F12 | Pembayaran Virtual Account & QRIS | ![F12a](../gambar/project10/project10_f12a_va.png) ![F12b](../gambar/project10/project10_f12b_qris.png) | Dipertahankan: Menggunakan tata letak 16:3625 dan 16:3723 dari desain lama dengan alur percabangan "Pakai QRIS?" dan "Pengguna Sudah Bayar?". | XS | L |
| F13 | Bottom Sheet Konfirmasi Pembayaran & Unduh QR | ![F13a](../gambar/project10/project10_f13a_bottom_sheet_konfirmasi.png) ![F13b](../gambar/project10/project10_f13b_unduh_qr.png) | Dimodifikasi: Pada desain lama Top Up, Component 1/Variant4 berupa card pop-up statis; pada Full App Flow disesuaikan menjadi Bottom Sheet. | S | S |
| F14 | Elemen Beranda & Navigasi Lama yang Disederhanakan | Penghapusan komponen desain lama yang digantikan pada Full App Flow: (1) Navigation drawer menu hamburger atas (51:447), (2) Banner promo Black Friday merah-hitam, teks Lorem ipsum, & seksi statis Fasilitas/Galeri/Lokasi di Beranda (36:56), dan (3) Pop-up konfirmasi Ya/Tidak & Daftar Done lama (935:716). | Dihapus: Digantikan oleh Bottom Navigation Bar, Hero Card Tiket Kelas + "Kelas untuk kamu" di PR01-A1, dan halaman konfirmasi penuh PR04-D4. | XS | XS |

## Perbandingan Fitur Ideal vs Realistis

*Bandingkan fitur ideal (jika tanpa batasan waktu/sumber daya) dan fitur yang realistis untuk dikembangkan pada tugas besar ini, dengan mempertimbangkan estimasi effort di atas dan batasan yang telah diidentifikasi di Project 09.*

| **Fitur** | **Kategori (Ideal/Realistis-Diprioritaskan)** | **Alasan (kaitkan ke effort/waktu/batasan Project 09)** |
| --- | --- | --- |
| Data tiket, sisa tempat, dan jadwal real-time dari API studio | Ideal | **Ideal:** angka tiket, sisa tempat, dan jadwal tersinkron langsung dari server. **Tidak dibuat** karena prototipe hanya Figma statis tanpa backend (T1) dan kursi berasal dari input manual admin (T3). Effort pengembangan **L** (merancang API + integrasi) dan waktu tugas besar tidak cukup. |
| Panel admin pengelolaan jadwal dan penugasan instruktur | Ideal | **Ideal:** admin mengatur jadwal lewat panel. **Tidak dibuat** karena jadwal dan instruktur masih manual (B3) dan panel admin di luar lingkup redesain (T3). Effort **L** dan waktu tidak memadai. |
| Reschedule mandiri dan chat langsung ke instruktur | Ideal | **Ideal:** pengguna memindah jadwal dan menghubungi instruktur sendiri. **Ditolak** karena menambah beban operasional studio (B3, T3) dan menambah fitur di luar O1-O3. Effort **M-L**, tidak sepadan dengan waktu yang ada. |
| Split payment, paylater, atau auto-debit | Ideal | **Ideal:** pembayaran bisa dipecah atau ditunda. **Dibatasi** B2 (hanya QRIS dan Virtual Account). Effort **L** untuk integrasi gateway baru dan berisiko menurunkan alur yang sudah berskor 5,0/5; waktu tidak memadai. |
| Notifikasi push native ke perangkat | Ideal | **Ideal:** notifikasi langsung ke perangkat. Butuh backend dan layanan notifikasi (T1); effort **M**. Waktu tidak cukup, sehingga pada prototipe hanya disimulasikan lewat perilaku masuk dari notifikasi (deep link). |
| F01 Beranda & Kartu Hero Tiket Kelas | Realistis-Diprioritaskan | **Ideal:** tiket real-time + rekomendasi personal. **Realistis:** kartu hero statis berisi angka contoh, penjelasan berlapis, dan Top Up satu pintu. Dipilih karena effort **M** dan langsung menjawab O1; angka contoh diterima selama diberi penanda uji (T1, T3). Identitas pink tetap wajib (D1). |
| F02 Bottom Navigation (5 Tab) + F14 Pembersihan Elemen Lama | Realistis-Diprioritaskan | **Ideal:** navigasi adaptif. **Realistis:** lima tab statis berpil pink + hapus drawer, banner, dan pop-up lama. Effort **S/M** (F02) dan **XS** (F14), waktu singkat, langsung menutup keluhan navigasi dan label lama (D2, D3). |
| F03 Pencarian & Daftar Kelas + F07 Jadwal Saya (Daftar Aktif & Selesai) | Realistis-Diprioritaskan | **Ideal:** pencarian live + kursi real-time. **Realistis:** filter + daftar kartu statis memakai tata letak lama. Effort design **XS-M**, dev **M**; data kursi tetap contoh (T3). Alur daftar yang sudah bernilai tinggi dipertahankan (PD1). |
| F04 Detail Kelas & Akordeon Ketentuan | Realistis-Diprioritaskan | **Ideal:** detail kelas dengan peta, ulasan, dan profil instruktur. **Realistis:** foto studio, badge "Sisa tempat: X orang", ketentuan akordeon, dan CTA menempel. Effort **M**; peta dan ulasan di luar lingkup (T1). Fokus pada masalah nyata: ketentuan menutupi tombol Daftar. |
| F05 Konfirmasi Pendaftaran + F06 Jadwal Saya Empty State | Realistis-Diprioritaskan | **Ideal:** tiket digital beranimasi + tambah ke kalender. **Realistis:** layar konfirmasi statis (ikon, ringkasan, kotak status) + empty state berilustrasi, dengan aturan batal H-2 pukul 11.00 (B1). Effort **S**; tambah-ke-kalender butuh integrasi (T1) dan waktu tidak tersedia. |
| F08 Riwayat Kelas Diikuti & Pesan Lagi | Realistis-Diprioritaskan | **Ideal:** pemesanan ulang satu ketuk langsung membuat booking baru. **Realistis:** tombol "Pesan Lagi dgn Coach Ini" menjadi filter tab Kelas + keadaan cadangan. Effort **M**; peran tombol diubah karena jadwal dan instruktur manual (B3). |
| F09 Riwayat Top Up + F10 Paket + F11 Metode + F12 Pembayaran + F13 Bottom Sheet | Realistis-Diprioritaskan | **Ideal:** verifikasi instan otomatis + banyak metode. **Realistis:** hanya QRIS/Virtual Account dengan status menunggu, cek "Pengguna Sudah Bayar?", bukti QRIS, dan bottom sheet. Effort dev **L** untuk percabangan pembayaran (F12); dibatasi B2 (kanal) dan T2 (status tidak seketika); alur top-up dipertahankan karena berskor 5,0/5. |

## Ringkasan Keputusan Final

**Keputusan final (tegas):**

* **Masuk ke Prototype (Project 11-12): 14 fitur realistis-diprioritaskan, F01 sampai F14.** Tidak ada yang menggantung.
* **Tidak masuk: 5 fitur ideal** (data real-time API, panel admin, reschedule/chat, split payment, push notification) karena menabrak batasan Project 09 (B2, B3, T1, T3) dan tidak tertampung waktu.
* **Guardrail:** alur inti daftar, top-up, dan batal tidak diubah (PD1); SUS tidak boleh turun di bawah 77,8.

Urutan pengerjaan:

1. **Prioritas 1 - Navigasi (O1): F01, F02, F14.** Fondasi struktur: kartu hero Tiket Kelas di Beranda, lima tab satu jalur, dan pembersihan komponen lama (drawer, banner, pop-up). Menjawab masalah misclick dan durasi cek tiket.
2. **Prioritas 2 - Alur daftar & konfirmasi: F03, F04, F05, F06, F07.** Daftar Kelas, Detail Kelas dengan akordeon, layar konfirmasi baru, empty state, dan daftar Jadwal Saya.
3. **Prioritas 3 - Riwayat (O1): F08, F09.** Riwayat Kelas Diikuti dengan "Pesan Lagi dgn Coach Ini" dan Riwayat Top Up dengan bukti pembayaran QRIS.
4. **Prioritas 4 - Transaksi & Top Up: F10, F11, F12, F13.** Pemilihan paket, pemilihan metode, pembayaran Virtual Account/QRIS, dan bottom sheet konfirmasi pembayaran. Tetap memakai alur dan kanal pembayaran yang sudah ada (B2, T2).

**Aksesibilitas yang ikut dikunci di prototipe:** target sentuh minimal 48 dp (Android) atau 44 pt (iOS), kontras teks minimal 4,5:1, status memakai gabungan warna + ikon/bentuk + teks (tidak bergantung pada warna saja), label tab satu kata, dan teks penjelasan tetap terbaca tanpa gesture rumit. Ini melayani pengguna dengan keterbatasan motorik (jari besar atau tremor), penglihatan (low vision), dan kognitif (layar tidak terasa penuh) sesuai batasan D2 dan D3.

**Tautan/lampiran Hero-Flow, mockup, dan daftar fitur lengkap:**

* **Hero Flow (Figma board):** <https://www.figma.com/board/teFcQZ8aoF4qaH9GnXXp3w/Hero-Flow?node-id=0-1&t=kAZWssG5MHofLbcu-1>
* **Mockup/frame Figma (State After - Project 08, PR01-PR03):** <https://www.figma.com/design/VXDnjYsFPhBwpTxoOLCNTH/PRPL---Nasi-Cumi-Pak-Kris?node-id=0-1&t=ZE8mfzAMvYqUomct-1>
* **Lampiran gambar hero flow lengkap (Full App Flow):** `gambar/Hero Flow Lengkap Revisi (Happy Path).png`
* **Sketsa konsep lo-fi (Project 06):** ![C1](../gambar/project10/project10_lampiran_1.png) ![C2](../gambar/project10/project10_lampiran_2.png) ![C3](../gambar/project10/project10_lampiran_3.png)

### Aktivitas/Kontribusi Masing-masing Anggota

| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| --- | --- | --- | --- |
| 103022400003 | Rifky Muhammad Prayudhi | Hero-Flow (penyusunan alur utama dan cabang Full App Flow serta keterkaitannya ke konsep final PR01-PR03) | 25% |
| 103022400073 | Muhamad Naufal Nabillansyah | Design Specification & Effort Estimation (daftar 14 fitur, skala effort, dan estimasi design/development) | 25% |
| 103022430015 | Aruna Jannu Rezasyah | Perbandingan Fitur Ideal vs Realistis (kaitan tiap keputusan fitur ke batasan Project 09 dan effort) | 25% |
| 103022400114 | Joanne Agnesia Nempung | Ringkasan keputusan final dan Tautan/lampiran (daftar fitur yang lanjut ke prototipe Project 11-12) | 25% |
