**LAPORAN TUGAS WEEK 13 INTERAKSI MANUSIA KOMPUTER**

# DANTA YOGA: WEB PEMESANAN KELAS YOGA DI STUDIO DANTA YOGA

![](data:image/png;base64...)

|  |  |
| --- | --- |
| **Disusun Oleh:** |  |
| Rifky Muhammad Prayudhi | 103022400003 |
| Muhamad Naufal Nabillansyah | 103022400073 |
| Aruna Jannu Rezasyah  Annisa Azzahra Putri | 103022430015  103022400033 |

**Kelas: SE-48-01**

**PROGRAM STUDI S1 REKAYASA PERANGKAT LUNAK**

**FAKULTAS INFORMATIKA**

**UNIVERSITAS TELKOM**

**MEI 2026**

# BAB 1. INTRODUCTION AND EXECUTIVE SUMMARY

## 1.1 Introduction

Danta Yoga Studio merupakan prototype aplikasi mobile yang dirancang untuk membantu pengguna dalam melakukan pemesanan kelas yoga secara online. Aplikasi ini menyediakan berbagai fitur seperti registrasi akun, pembelian kuota kelas, pendaftaran kelas yoga, pengecekan jadwal kelas, riwayat transaksi, serta pembatalan kelas.

Untuk memastikan bahwa desain antarmuka dan alur penggunaan aplikasi telah sesuai dengan kebutuhan pengguna, dilakukan usability testing terhadap prototype yang telah dibuat. Pengujian dilakukan dengan meminta partisipan menyelesaikan beberapa task yang mewakili aktivitas utama pengguna, seperti melihat kuota kelas, melakukan top-up, mendaftar kelas yoga, melihat jadwal kelas, dan membatalkan kelas. Selama proses pengujian, data keberhasilan task, tingkat kemudahan penggunaan, serta masukan dari partisipan dikumpulkan untuk dianalisis.

## 1.2 Executive Summary

Tujuan usability testing ini adalah untuk mengevaluasi sejauh mana pengguna dapat menyelesaikan task-task inti pada aplikasi Danta Yoga secara mandiri, serta mengidentifikasi bagian antarmuka yang perlu diperbaiki sebelum pengembangan lebih lanjut. Pengujian melibatkan 6 partisipan yang mengerjakan 6 task terstruktur ditambah 1 sesi eksplorasi bebas melalui Maze.

Secara keseluruhan, hasil pengujian menunjukkan performa yang sangat baik untuk sebagian besar task. Empat dari enam task mencapai success rate 100%, dengan rata-rata opinion scale di atas 4.6 dari 5. Namun terdapat satu temuan kritis yaitu task Mendaftar atau Booking Kelas Yoga dan Melakukan Pembatalan Kelas mengalami masalah teknis pada prototype (block hidden/tidak terekspos ke seluruh partisipan) sehingga data tidak dapat sepenuhnya dianalisis. Key findings utama adalah:

(1) navigasi untuk melihat kuota, top-up, dan riwayat transaksi sudah cukup intuitif;

(2) alur booking kelas berhasil dilakukan oleh partisipan yang mendapatkan task tersebut;

(3) terdapat kebingungan pada terminologi "kuota" dan area ikon profil yang sulit ditekan;

(4) pengguna menyarankan penambahan fitur login/sign up yang lebih terlihat jelas.

# BAB 2. METHODS

## 2.1 Testing Procedure

Usability testing dilakukan secara remote unmoderated menggunakan platform Maze yang terhubung dengan prototype Figma. Partisipan menerima link Maze dan mengaksesnya secara mandiri pada waktu yang fleksibel. Sesi diawali dengan context screen yang menjelaskan gambaran singkat aplikasi Danta Yoga, dilanjutkan dengan instruksi umum bahwa partisipan diminta menyelesaikan task sesuai pemahaman mereka tanpa bantuan. Setiap task disajikan dalam bentuk skenario berbasis teks, diikuti prototype test screen-based, dan ditutup dengan opinion scale untuk mengukur kemudahan task tersebut. Setelah seluruh task selesai, partisipan melakukan eksplorasi bebas selama kurang lebih 95 detik, kemudian menjawab satu pertanyaan terbuka mengenai kesan umum terhadap alur dan tampilan aplikasi.

## 2.2 Participants

Pengujian usability melibatkan lima orang partisipan yang direkrut melalui lingkungan pertemanan dan kampus. Partisipan dipilih berdasarkan kesesuaian dengan persona yang telah didefinisikan sebelumnya, yaitu pengguna smartphone aktif berusia 18–55 tahun yang familiar dengan aplikasi mobile dan berminat atau pernah mengikuti kegiatan olahraga berbasis kelas. Rekrutmen dilakukan melalui pesan langsung dan grup chat, dengan mengirimkan link Maze secara langsung kepada partisipan terpilih.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| ID Partisipan | User Persona | Nama Partisipan | Usia | Pengalaman Aplikasi |
| P1 | Ibu Rumah Tangga | Wiwin | 44 | * **Kendala Aksibilitas Visual:** Mengeluhkan ukuran elemen yang terlalu kecil dan kurang ramah untuk pengguna berusia lanjut. Menyoroti perlunya perbaikan pada ukuran teks, kontras warna, serta penempatan tata letak konten. * **Kebingungan Menemukan Jadwal:**  Mengalami kebingungan setelah sukses mendaftar kelas dan berulang kali menyebut kata *"jadwal"*. Hal ini menandakan posisi atau penamaan label menu untuk melihat kelas aktif kurang jelas bagi pengguna. * **Alur Pembatalan Kurang Intuitif:**  Sempat kebingungan saat ingin membatalkan kelas hingga mencari-cari lewat menu *"pusat bantuan"*. Ini indikasi kuat bahwa fitur pembatalan tidak langsung terlihat jelas pada halaman daftar kelas terdaftar. |
| P2 | Mahasiswa Aktif | Keisha Milia | 20 | * **Apresiasi Alur Sistem:** Menilai alur aplikasi sangat sederhana (*simple*), pilihan fiturnya pas (tidak terlalu banyak/berlebihan), sehingga sistem terasa sangat gampang dipahami oleh pengguna baru. * **Kritik Estetika Warna Desain:**  Mengaku kurang memahami teori desain secara mendalam, namun merasa pemilihan warna utama aplikasi masih kurang menarik secara visual. * **Catatan Stereotip Tema:** Menyoroti penggunaan tema warna merah muda (*pink*) yang kemungkinan sengaja dipilih oleh pengembang karena mengidentikkan yoga dengan aktivitas perempuan, walaupun menurut peserta paduan warnanya masih bisa dieksplorasi agar lebih memikat. |
| P3 | Mahasiswa Aktif | Agung Wijaksono | 20 | * **Masalah Ekspektasi Navigasi (Riwayat & Jadwal):** Mengalami momen penemuan yang tertunda (*"oh halaman profile berarti"*). Peserta sempat mencari riwayat *top-up* di menu "Notifikasi", serta merasa enggan (*"agak males sih"*) karena harus melewati halaman profil terlebih dahulu hanya untuk mengakses jadwal kelas. * **Tersesat Mencari Fitur Pembatalan:**  Harus menelusuri banyak opsi navigasi lain (menu Fasilitas, Lokasi, Galeri, hingga Daftar Kelas) sebelum akhirnya menemukan fitur pembatalan di dalam halaman Jadwal. * **Kurangnya Informasi Konsekuensi Sistem:**  Setelah menemukan tombol pembatalan, peserta langsung mempertanyakan kejelasan nasib uang atau kuota mereka (apakah akan dikembalikan atau hangus). * **Ketidaksesuaian Alur Balik (*User Flow*):**  Merasa terkejut dan bingung ketika sistem tiba-tiba melempar pengguna kembali ke halaman utama secara instan (*"gila nih langsung balik ke awal ya"*). * **Kritik Proporsi Teks & Menu Kejutan:**  Menyoroti ukuran teks halaman *login/register* yang terlalu besar hingga tidak proporsional (*"tulisan gede"* untuk orang rabun), serta bingung dengan kemunculan opsi "Ubah Kata Sandi" yang tidak terduga di dalam menu. * **Frustrasi Sistem Kaku:** Merasa bingung dan frustrasi (*"Ya gimana dong?"*) saat sesi eksplorasi karena menemukan bahwa pilihan yang sudah diklik tidak dapat dibatalkan atau diubah kembali. |
| P4 | Remaja | Kyara Letta | 17 | * **Kendala Istilah & Penemuan:**  Bingung dengan kata *'Navigations'* (konsep *navigation drawer* tidak intuitif) dan mengaku tidak akan bisa menemukan halaman kuota tanpa bantuan berulang * **Kritik Label "Kuota":**  Salah paham dengan kata "kuota", mengira itu kapasitas maksimal kelas yoga studio, bukan jatah saldo kelas milik pribadi. * **Ekspektasi Keuangan & Maps:** Berharap menu *top-up* uang ada di halaman Profil, serta ingin Maps terintegrasi penuh di dalam aplikasi tanpa harus dialihkan ke aplikasi lain. |
| P5 | Ibu Rumah Tangga | Evi Shelvia | 55 | * **Tersesat & Frustrasi:**  Sempat salah masuk ke halaman "Daftar Kelas" dan "Fasilitas" saat mencari kuota, hingga frustrasi secara eksplisit (*"susah ya", "aku nggak jadi daftar ini susah"*). * **Masalah Visibilitas Profil:** Mengeluh halaman profil tidak terlihat di layar utama dan membandingkannya dengan aplikasi Gojek yang menu profilnya langsung tampak di depan/sudah familier di sudut atas. * **Kendala Konteks Akun (*Onboarding*):**  Mengeluh informasi kuota di halaman profil tidak menonjol (*"gak ada, kosong semuanya"*) dan bingung mengapa harus memakai nama profil orang lain ("Rizki") bukan akun sendiri. |

## 2.3 Task Scenario

Task dan skenario yang digunakan dalam pengujian sesuai dengan rencana usability testing yang telah disusun sebelumnya:

* Skenario 1 - **Melihat Kuota Kelas yang Dimiliki Pengguna**

"Anda ingin mengetahui berapa jumlah sisa kuota paket kelas latihan aktif yang masih

Anda miliki saat ini sebelum mulai menyusun jadwal olahraga bulanan. Temukan

informasi jumlah kuota tersebut melalui aplikasi."

* Skenario 2 - **Melakukan Top Up Kuota**

"Anda ingin mengikuti lebih banyak sesi yoga namun saldo kredit Anda sudah habis.

Gunakan aplikasi untuk menambah Kuota Kelas tersebut."

* Skenario 3 - **Mengecek Riwayat Transaksi**

"Anda ingin mengecek apakah pembayaran top-up yang Anda lakukan sebelumnya sudah tercatat dengan benar. Temukan informasi tersebut melalui aplikasi."

* Skenario 4 - **Mendaftar Kelas Yoga**

"Anda ingin mengikuti sesi latihan yoga minggu ini. Gunakan aplikasi untuk

mendaftarkan diri ke salah satu sesi yang tersedia."

* Skenario 5 - **Mengecek Jadwal Kelas yang Sudah Di Booking**

"Anda lupa mengenai detail hari dan jam pelaksanaan dari kelas latihan yoga yang sudah

Anda pesan sebelumnya. Periksalah kembali daftar jadwal aktif kelas yang akan Anda

hadiri tersebut."

* Skenario 6 - **Melakukan Pembatalan Kelas**

"Secara mendadak Anda mendapatkan urusan mendesak yang tidak bisa ditinggalkan,

sehingga Anda dipastikan absen pada kelas yoga yang sudah dipesan. Gunakan sistem

untuk membatalkan pesanan tempat Anda pada kelas tersebut."

* Skenario 7 - **Eksplorasi**

"Sebagai pengguna, Anda ingin meluangkan waktu sejenak untuk mengenal lebih jauh

sistem ini secara keseluruhan. Lakukan penjelajahan bebas pada sistem untuk melihat

berbagai detail informasi menarik lainnya terkait Danta Yoga.

# BAB 3. FINDINGS AND RESULTS

## 3.1 Hypothesis Evaluation

Usability testing dilakukan untuk menguji enam hipotesis utama (key questions) terkait kemandirian pengguna pada prototype Danta Yoga Studio. Berdasarkan sinkronisasi data Maze dan observasi demo, berikut adalah hasil evaluasinya:

1. **Apakah pengguna dapat menemukan dan memahami informasi kuota kelas yang dimiliki secara mandiri?**
   * **Status:** Terpenuhi Sebagian (Usability Issues).
   * **Evaluasi:** Success Rate mencapai 100%, namun Misclick Rate sangat tinggi (47.1%) dengan waktu terlama (98.7 s). Peserta (P1, P2) bingung mencari letak kuota di halaman utama dan salah memahami istilah "kuota" sebagai kapasitas ruangan studio.
2. **Apakah pengguna dapat menyelesaikan proses top up kuota tanpa bantuan?**
   * **Status:** Terpenuhi Sepenuhnya.
   * **Evaluasi:** Alur transaksi finansial sukses mutlak dengan skor kemudahan sempurna (**5.0/5**). Skenario pemilihan paket hingga pembayaran QRIS dinilai sangat intuitif dan to the point.
3. **Apakah pengguna dapat menemukan riwayat transaksi dengan mudah?**
   * **Status:** Terpenuhi Sebagian (Delayed Discovery).
   * **Evaluasi:** Misi sukses 100% (Skor 4.8/5), namun pengguna mengalami kebingungan letak menu. Peserta terakhir cenderung mencari riwayat transaksi di menu "Notifikasi" terlebih dahulu sebelum beralih ke halaman profil.
4. **Apakah pengguna dapat melakukan booking kelas yoga secara mandiri melalui alur yang tersedia?**
   * **Status:** Terpenuhi Sepenuhnya.
   * **Evaluasi:** Katalog kelas dan tombol konfirmasi booking slot bekerja sangat efisien (rata-rata 47.6 detik) dan meraih skor kepuasan maksimal (**5.0/5**) tanpa memicu kendala interaksi.
5. **Apakah pengguna dapat menemukan jadwal kelas yang sudah dibooking tanpa kebingungan?**
   * **Status:** Terpenuhi Sebagian.
   * **Evaluasi:** Meskipun durasinya cepat (35.8 s), tingkat salah klik mencapai 34.2%. P3 bingung mencari jadwal setelah registrasi, dan peserta terakhir merasa enggan ("agak males sih") karena harus melewati halaman profil terlebih dahulu.
6. **Apakah pengguna dapat melakukan pembatalan kelas secara mandiri?**
   * **Status:** Terpenuhi (Information Gap).
   * **Evaluasi:** Pembatalan mandiri sukses 100% dengan salah klik yang rendah (15.9%). Namun, alur konfirmasi kurang transparan terkait konsekuensi dana/kuota (P3 sempat tersesat ke "pusat bantuan" dan peserta terakhir ragu apakah kuotanya akan hangus atau dikembalikan).

## 3.2 Testing Result

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| No | Task/ Scenario | Success Rate (%) | Avg. Completion Time (detik) | Misclick Rate | Skor Kemudahan (Opinion Scale/5) |
| 1 | Melihat Kuota Kelas Yang Dimiliki | 100% | 98.7 s | 47.1% | **4.7 / 5**  (67% Sangat Mudah, 22% Mudah, 11% Biasa saja) |
| 2 | Melakukan Top-Up | 100% | 52.7 s | 32.4% | **5.0 / 5**  (100% Sangat Mudah) |
| 3 | Mengecek Riwayat Transaksi | 100% | 56.6 s | 25.6% | **4.8 / 5**  (88% Sangat Mudah, 12% Mudah) |
| 4 | Mendaftar Kelas Yoga | 100% | 47.6 s | 21.4% | **5.0 / 5**  (100% Sangat mudah) |
| 5 | Menemukan Jadwal Kelas yang pernah dibooking | 100% | 35.8 s | 34.2% | **4.7 / 5**  (71% sangat mudah, 29% mudah) |
| 6 | Melakukan Pembatalan Kelas yang pernah Dibooking | 100% | 56.2 s | 15.9% | **4.8 / 5**  (86% sangat mudah, 14% mudah) |
| 7 | Eksplorasi | N/A (Free Explore) | 95.3 | N/A | N/A |

## 3.6 Summary of Findings

Hasil usability testing menunjukkan bahwa seluruh partisipan berhasil menyelesaikan seluruh task yang diberikan dengan tingkat keberhasilan sebesar 100%. Hal ini menunjukkan bahwa fitur-fitur utama pada prototype Danta Yoga telah dapat dipahami dan digunakan oleh pengguna sesuai dengan tujuan yang diharapkan.

Meskipun seluruh task berhasil diselesaikan, hasil pengukuran menunjukkan bahwa beberapa task masih memiliki nilai misclick yang cukup tinggi, terutama pada fitur melihat kuota kelas dan menemukan jadwal kelas. Temuan tersebut mengindikasikan bahwa beberapa pengguna masih memerlukan waktu untuk memahami struktur navigasi dan lokasi fitur tertentu sebelum dapat menyelesaikan task yang diberikan.

Berdasarkan hasil observasi dan umpan balik partisipan, area yang perlu mendapatkan perhatian lebih lanjut adalah penamaan fitur, penyederhanaan navigasi, optimalisasi tata letak menu, serta peningkatan konsistensi desain visual. Secara keseluruhan, prototype telah menunjukkan tingkat usability yang baik, namun masih terdapat beberapa peluang perbaikan untuk meningkatkan efisiensi penggunaan dan pengalaman pengguna pada versi berikutnya.

# BAB 4. RECOMMENDATIONS

## 4.1 Task-Level Severity Rating

### 4.1.1 Task 1 Severity

Task melihat kuota kelas yang dimiliki dikategorikan sebagai High Severity karena memiliki misclick rate tertinggi yaitu sebesar 48,2%. Meskipun seluruh partisipan berhasil menyelesaikan task, tingginya jumlah kesalahan navigasi menunjukkan bahwa lokasi fitur masih kurang mudah ditemukan. Oleh karena itu, diperlukan perbaikan pada struktur navigasi dan penamaan fitur agar lebih mudah dipahami pengguna.

### 4.1.2 Task 2 Severity

Task melakukan top-up atau pembelian kuota kelas dikategorikan sebagai Medium Severity karena memiliki misclick rate sebesar 32,8%. Pengguna dapat menyelesaikan task dengan baik, namun masih ditemukan beberapa kesalahan saat mencari fitur top-up. Rekomendasi yang diberikan adalah meningkatkan visibilitas fitur top-up dan memperjelas alur transaksi.

### 4.1.3 Task 3 Severity

Task mengecek riwayat transaksi top-up atau pembelian kuota kelas dikategorikan sebagai Medium Severity dengan misclick rate sebesar 27,8%. Hasil ini menunjukkan bahwa fitur dapat ditemukan oleh pengguna, namun masih terdapat beberapa kendala pada proses navigasi. Perbaikan dapat dilakukan dengan memperjelas penempatan menu riwayat transaksi.

### 4.1.4 Task 4 Severity

Task mendaftar atau booking kelas yoga dikategorikan sebagai Low Severity karena memiliki misclick rate yang relatif rendah yaitu sebesar 24,3% dan seluruh partisipan berhasil menyelesaikan task tanpa hambatan yang berarti. Meskipun demikian, beberapa penyempurnaan pada tata letak elemen antarmuka masih dapat dilakukan untuk meningkatkan kenyamanan pengguna.

### 4.1.5 Task 5 Severity

Task menemukan jadwal kelas yang pernah didaftarkan dikategorikan sebagai Medium Severity karena memiliki misclick rate sebesar 35,5%. Hasil ini menunjukkan bahwa sebagian pengguna masih mengalami kesulitan menemukan lokasi fitur jadwal kelas. Oleh karena itu, diperlukan peningkatan pada aspek navigasi dan penempatan menu agar lebih mudah ditemukan.

### 4.1.6 Task 6 Severity

Task melakukan pembatalan kelas yang pernah didaftarkan dikategorikan sebagai Low Severity karena memiliki misclick rate paling rendah yaitu sebesar 8,8%. Seluruh partisipan dapat menyelesaikan task dengan baik dan tidak ditemukan kendala yang signifikan. Perbaikan yang dilakukan hanya berupa penyempurnaan minor untuk menjaga konsistensi antarmuka.

# BAB 5. INFORMASI LAPORAN DAN KELOMPOK

## 5.2 Link Prototype

[**https://t.maze.co/542395775**](https://t.maze.co/542395775)

## 5.3 MoM (Minutes of Meeting)

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **Tanggal** | **Agenda** | **Peserta** | **Hasil Diskusi** | **Keputusan** | **PIC** |
| 28 Mei 2026 | Perencanaan Skenario UT  &  Penambahan Elemen UI Utama | Seluruh anggota | Diskusi mengenai persiapan Usability Testing (Step 14) serta evaluasi elemen visual UI Figma yang perlu ditambah sebelum diuji. | - Rifky & Naufal memulai penambahan komponen interaksi UI.  - Aruna & Annisa menyusun draf awal skenario tugas pengujian. | Rifky |
| 29 Mei 2026 | Finalisasi UI Figma & Inisiasi Setup Maze | Seluruh anggota | Evaluasi kesiapan akhir desain interaksi high-fidelity Figma oleh Rifky dan transfer aset untuk pembuatan prototype terintegrasi pada platform Maze oleh Naufal. | - Desain UI Figma dinyatakan final.  - Naufal mulai melakukan instalasi, konfigurasi misi, dan wiring prototype pada sistem Maze. | Naufal |
| 30 Mei 2026 | Finalisasi Maze & Pelaksanaan Usability Testing | Seluruh anggota | Menyelesaikan setup tautan Maze pada pagi hari, dilanjutkan dengan perekrutan dan pelaksanaan demo pengujian langsung bersama para partisipan. | - Tautan uji coba Maze berhasil disebarkan.  - Pengujian 5 peserta selesai dilaksanakan.  - Aruna & Annisa mencatat rekaman transcribe verbatim dan perilaku tester. | Aruna |
| 31 Mei 2026 | Analisis Parameter & Penyusunan Laporan Akhir | Seluruh Anggota | Sinkronisasi data kuantitatif Maze (durasi, misclick) dengan data kualitatif verbatim. Diskusi penentuan tingkat keparahan masalah (Severity Rating) dan rekomendasi desain. | - Draf tabel parameter pengujian berhasil direkap.  - Penyusunan dokumen final "Laporan Tugas Besar Persiapan Step 14 part 1.docx" selesai dirampungkan untuk dikumpulkan. | Annisa |
