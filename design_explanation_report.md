Pengalaman Pengguna - 2627-1

Design Explanation Report - Redesain Aplikasi Danta Yoga Studio (Kulit Ayam Slebew)

Rifky Muhammad Prayudhi

103022400003, S1 Rekayasa Perangkat Lunak, Fakultas Informatika, Universitas Telkom, <u>xxxx@telkomuniversity.ac.id</u>

Muhamad Naufal Nabillansyah

103022400073, S1 Rekayasa Perangkat Lunak, Fakultas Informatika, Universitas Telkom, <u>xxxx@telkomuniversity.ac.id</u>

Aruna Jannu Rezasyah

103022430015, S1 Rekayasa Perangkat Lunak, Fakultas Informatika, Universitas Telkom, <u>xxxx@telkomuniversity.ac.id</u>

Joanne Agnesia Nempung

103022400114, S1 Rekayasa Perangkat Lunak, Fakultas Informatika, Universitas Telkom, <u>xxxx@telkomuniversity.ac.id</u>

Bandung, 31 Desember 2026

# Introduction

Laporan ini mendokumentasikan redesain pengalaman pengguna aplikasi mobile Danta Yoga Studio, aplikasi pemesanan kelas yoga untuk Studio Danta Yoga. Tujuan proyek adalah memperbaiki kejelasan istilah, kemudahan navigasi, dan daya tarik visual tanpa mengubah alur inti yang sudah berfungsi baik. Arah perbaikan yang dipilih adalah Elevate, yaitu mempertahankan fungsi inti sambil meningkatkan pengalaman di sekitarnya.

Laporan disusun mengikuti kerangka PRInCiPleS dan merangkum dua belas tahap pengerjaan. Tahap tersebut dimulai dari baseline dan perumusan predisposition pada Project 01-02, riset desain dan insight pada Project 03-04, perumusan opportunity dan design principle pada Project 05, eksplorasi serta pengujian konsep pada Project 06-08, penetapan batasan pada Project 09, perancangan hero-flow dan design specification pada Project 10, prototipe interaktif dan test plan pada Project 11, lalu pengujian prototipe dan penyusunan pitch deck pada Project 12.

Ringkasan hasil laporan ini terdiri atas tiga hal. Pertama, masalah utama aplikasi lama terletak pada istilah kuota yang disalahartikan 7 dari 8 partisipan (87,5%), navigasi yang membuat pengguna mencoba-coba, dan tampilan yang dinilai kurang berkesan, sementara alur transaksi inti sudah berfungsi baik. Kedua, redesain menghasilkan tiga pilar perbaikan yaitu lima tab navigasi, istilah Tiket Kelas yang dijelaskan berlapis, dan tampilan Pink Bertingkat Bersih. Ketiga, prototipe hi-fi yang diuji pada 8 partisipan segar memperoleh SUS 86,9 (naik dari baseline 77,8), success rate 100%, dan opinion scale 4,90. Beberapa temuan masih perlu ditindaklanjuti, yaitu P08 memperoleh SUS 65, misclick T3 dan T2 meningkat, T5 tidak sebanding karena mencakup onboarding dan login, serta comprehension belum mencapai target 85%.

# Background

## Kebutuhan dan masalah

Danta Yoga Studio membutuhkan evaluasi pengalaman pengguna aplikasi pemesanannya sebelum dan sesudah redesain. Pada pengujian awal (UAT Week 13, lihat `pengujianAwal.md`), aplikasi lama memperoleh rata-rata opinion scale 4,84/5 dengan success rate 100% pada semua task. Fungsi inti seperti daftar kelas, top-up, dan pembatalan sudah dianggap mudah digunakan. Data per task tetap menunjukkan masalah yang jelas.

| Task baseline (pengujianAwal.md) | Skor | Misclick | Durasi |
|---|---|---|---|
| Melihat kuota kelas | 4,7 | 47,1% | 98,7 dtk |
| Top-up | 5,0 | 32,4% | 52,7 dtk |
| Riwayat transaksi | 4,8 | 25,6% | 56,6 dtk |
| Daftar kelas | 5,0 | 21,4% | 47,6 dtk |
| Jadwal yang dibooking | 4,7 | 34,2% | 35,8 dtk |
| Batalkan kelas | 4,9 | 15,9% | 56,2 dtk |

Temuan kualitatif dan inspeksi desain lama menunjukkan beberapa masalah. Istilah kuota membingungkan pengguna. Menu di bagian atas terlalu banyak dan posisi login atau sign up kurang lazim. Fitur top-up muncul ganda di Profil dan tombol bawah, sementara tombol profil terasa lambat. Tampilan pink dinilai kurang menarik dan kurang konsisten. Inspeksi juga menemukan label BNI yang tertulis sebagai Bank Rakyat Indonesia serta istilah Kuota, Top up, dan Topup yang bercampur. Angka baseline diambil dari Tabel 3.2 `pengujianAwal.md`. D5 menetapkan pemakaian tabel tersebut untuk misclick, dan D4 menetapkan skor baseline pembatalan 4,9 meskipun tabel lama menulis 4,8.

## Predisposition

Berdasarkan baseline tersebut, tim merumuskan tiga predisposition statement.

1. PD1 Fungsi inti sudah baik. Kami meyakini bahwa fungsi inti Danta Yoga (daftar kelas, top-up, dan pembatalan) sudah mudah digunakan, sehingga redesain difokuskan pada peningkatan kualitas pengalaman, bukan mengubah alur utama.
2. PD2 Istilah dan navigasi. Kami meyakini bahwa istilah kuota yang ambigu dan menu yang terlalu banyak di bagian atas membuat pengguna, terutama pengguna baru, sulit menemukan informasi kuota dan bernavigasi, sehingga redesain perlu memperjelas terminologi dan menyederhanakan struktur navigasi.
3. PD3 Daya tarik visual. Kami meyakini bahwa tampilan visual yang lebih menarik, konsisten, dan responsif akan membuat pengalaman memesan kelas lebih menyenangkan dan mendorong pengguna untuk kembali menggunakan Danta Yoga.

Ketiga predisposition ini menjadi acuan seluruh tahap berikutnya. PD1 berperan sebagai guardrail karena alur inti tidak diubah dan skor SUS tidak boleh turun di bawah baseline 77,8. PD2 dan PD3 diturunkan menjadi peluang redesain.

# Methods

## PRInCiPleS Design Framework

Kerangka PRInCiPleS menjadi alur kerja bertahap sepanjang dua belas project. Tim mulai dari Predisposition (Project 01), lalu menyusun rencana riset (Project 02), menjalankan Research (Project 03), menginterpretasikan hasilnya menjadi Insight dan Jobs-to-be-Done (Project 04), merumuskan Opportunity dan Design Principles (Project 05), mengeksplorasi Concept (Project 06), menguji konsep (Project 07), melakukan refinement (Project 08), menetapkan batasan (Project 09), menyusun hero-flow dan design specification (Project 10), membangun prototipe dan test plan (Project 11), lalu mengevaluasi prototipe serta menyusun pitch deck (Project 12).

Setiap tahap menghasilkan artefak yang menjadi input tahap berikutnya. Sebagai contoh, temuan 87,5% salah arti kuota di Project 03 menjadi dasar Insight PD2-I1 di Project 04, menjadi Opportunity 2 di Project 05, diuji sebagai konsep C2 di Project 06-07, disempurnakan menjadi PR02 Tiket Kelas Dijelaskan Berlapis di Project 08, lalu diukur ulang lewat comprehension check di Project 12. Keputusan desain dengan demikian dapat ditelusuri kembali ke data riset.

## Research

Riset utama dilakukan terhadap 8 partisipan (P1-P8) dengan komposisi aktual 6 mahasiswa (18-23 tahun), 2 ibu rumah tangga (30-50 tahun), dan 0 remaja. Komposisi ini berbeda dari rencana awal Project 02 yang memuat 3 IRT, 3 mahasiswa, dan 2 remaja. Keterbatasan tersebut dilaporkan apa adanya dan tidak ada klaim tentang segmen 16-18 tahun. Data P7 dan P8 ditambahkan pada 21 Oktober 2026 sehingga seluruh perhitungan memakai pembagi 8.

Pengumpulan data primer memakai tiga cara yang saling melengkapi.

1. Wawancara semi-terstruktur selama kurang lebih 10 menit sebelum partisipan melihat prototipe, untuk menggali tujuan, kebiasaan, dan arti istilah kuota.
2. Usability walkthrough dengan think-aloud selama kurang lebih 25 menit pada prototipe Figma lama, dengan task T1-T6 yang disamakan dengan skenario Maze baseline.
3. Kuesioner setelah sesi selama kurang lebih 10 menit berisi opinion scale 1-5 per task, SUS 10 item, semantic differential, dan pertanyaan terbuka.

Maze dipakai untuk mengukur success rate, misclick, durasi, dan opinion scale pada seluruh 8 partisipan. Transkrip tersedia untuk 7 dari 8 partisipan, yaitu P1 dalam dua berkas, P3, P4, P5, P6, P7, dan P8. P2 hanya memiliki data kuesioner sehingga kutipannya berasal dari jawaban terbuka. Riset sekunder memakai literatur tentang microcopy, findability dan navigasi, estetika visual, usability, SUS, serta kualitas pragmatik dan hedonik. Literatur yang dikutip adalah Dykes (2026), Cardello (2014), Lavie dan Tractinsky (2004), Nielsen (1994), Brooke (1996), Kurosu dan Kashimura (1995), Hassenzahl (2004), dan Budiu (2014).

Kode task laporan mengikuti urutan baseline Project 03, 11, dan 12. Urutan tersebut adalah T1 Cek Jadwal, T2 Daftar Kelas, T3 Riwayat, T4 Top-up, T5 Lihat Tiket Kelas, dan T6 Batalkan. Pemetaan ke Task Maze Project 03 dan kode `pengujianAwal.md` tampak pada tabel berikut.

| Kode laporan | Task | Task Maze Project 03 | Kode di pengujianAwal.md |
|---|---|---|---|
| T1 | Cek Jadwal yang Sudah Dibooking | Task 1 | T5 Jadwal yang dibooking |
| T2 | Daftar Kelas | Task 2 | T4 Daftar kelas |
| T3 | Riwayat Transaksi | Task 3 | T3 Riwayat transaksi |
| T4 | Top-up atau Beli Tiket Kelas | Task 4 | T2 Top-up |
| T5 | Lihat Tiket Kelas (dahulu Lihat kuota) | Task 5 | T1 Melihat kuota kelas |
| T6 | Batalkan Kelas | Task 6 | T6 Batalkan kelas |

Ada beberapa keterbatasan riset. Status pengguna baru versus pengguna lama tidak ditanyakan langsung pada baseline sehingga tidak dijadikan temuan. Pola acquiescence ditemukan pada P5 dan diungkap sebagai keterbatasan, sedangkan P7 dan P8 sudah dicek konsisten. T0 untuk membuka aplikasi dan masuk atau mendaftar akun tidak pernah dijalankan sehingga klaim tentang posisi login dan sign up bersandar pada baseline serta komentar responden. Tidak ada partisipan remaja sehingga klaim segmen 16-18 tahun tidak dibuat.

## Insight

Hasil riset diinterpretasikan memakai format insight abduktif. Formatnya berbunyi Karena [data atau temuan], kemungkinan [penjelasan], sebab [kaitan dengan do-goal atau be-goal dan kebutuhan psikologis]. Setiap insight dikaitkan dengan Predisposition, Problem Space, dan Jobs-to-be-Done (JTBD). Prosedurnya berjalan dalam lima langkah. Tim mengelompokkan observation statement per predisposition, lalu menghubungkan temuan kuantitatif (skor task, misclick, SUS, semantic differential) dengan kutipan transkrip dan kuesioner. Setelah itu tim merumuskan insight yang menjelaskan alasan di balik temuan, mengelompokkan insight ke dalam 5 Problem Space dan 5 JTBD di Project 04, lalu memilih tiga opportunity utama di Project 05. Ketiga opportunity tersebut adalah O1 Navigasi, O2 Terminologi dan onboarding, serta O3 Visual dan hedonic, masing-masing dengan dua design principle.

Keputusan D7 menetapkan bahwa temuan emergent tentang konsekuensi pembatalan (62,5% tidak tahu atau menjawab hangus) tetap dipakai sebagai kritik terhadap desain lama dan bahan perbaikan pada DP1.2. Temuan itu tidak dijadikan opportunity atau JTBD baru.

## Concept

Eksplorasi konsep memakai metode 10+10. Tim merumuskan design challenge, menghasilkan 10 konsep berbeda (1-3 navigasi, 4-7 istilah dan onboarding, 8-10 visual dan umpan balik), memilih konsep paling menjanjikan, lalu mengelaborasi 10 variasi untuk masing-masing dari tiga konsep terpilih sehingga total ada 30 panel. Tiga konsep terpilih di Project 06 adalah sebagai berikut.

- C1 Empat Tab, Satu Jalur untuk O1, berupa bottom navigation empat tab dengan informasi sisa tiket di Beranda.
- C2 Sisa Pertemuan, Dijelaskan di Tempat untuk O2, berupa istilah jatah kelas yang dijelaskan di tempat, dengan contoh angka dan pembeda dari sisa tempat.
- C3 Pink Bertingkat untuk O3, berupa variasi tone pink, hierarki tipografi, ilustrasi, dan gerak ringan.

Evaluasi konsep dilakukan lewat survei mandiri daring (unmoderated) berbasis sketsa low fidelity. Tim memakai Google Form 54 butir isian (55 item auto-number termasuk butir persetujuan) pada 8 responden segar P001-P008 yang terdiri atas 6 mahasiswa dan 2 IRT tanpa remaja, pada 18 November 2026. Metrik yang diukur mencakup pemahaman istilah lewat micro-check, concept screening (menarik, menjawab masalah, kredibel, berbeda, dan top-box pasti akan dipakai), semantic differential 5 pasang skala 1-7, serta pertanyaan terbuka. Ambang keberhasilan ditetapkan sebelum pengujian, misalnya pemahaman istilah minimal 6 dari 8 benar dan top-box minimal 5 dari 8 Ya. Maze, SUS, dan UEQ tidak dipakai pada tahap konsep karena stimulusnya sketsa statis. Ketiganya menjadi alat ukur prototype testing.

## Prototype

Prototipe dibuat dan diiterasi berdasarkan konsep final Project 08 (PR01 Lima Tab Satu Jalur, PR02 Tiket Kelas Dijelaskan Berlapis, dan PR03 Pink Bertingkat Bersih) serta batasan Project 09. Prosedurnya dimulai dengan menetapkan batasan bisnis (B1-B3), teknis (T1-T3), dan desain (D1-D3) beserta perubahan pendekatan pada 9 baris before-after di Project 09. Tim lalu menyusun Hero-Flow Full App Flow (Happy Path) dari Beranda sampai Jadwal Saya, ditambah cabang top-up, riwayat, dan empty state pada Project 10. Setelah itu tim menjabarkan 14 fitur prioritas F01-F14 dengan status terhadap desain lama (Baru, Dimodifikasi, Dipertahankan, atau Dihapus) dan estimasi effort T-shirt sizing XS/S/M/L. Tahap berikutnya mengimplementasikan prototipe interaktif hi-fi Figma statis tanpa backend dengan data contoh, memeriksa checklist kesiapan prototipe, lalu menyusun test plan moderated usability testing lewat Maze dan Google Form yang dilanjutkan Sesi Banding Desain sebagai data komparatif eksploratif.

Evaluasi prototipe dijalankan di Project 12 terhadap 8 partisipan segar P01-P08. Komposisinya adalah 6 mahasiswa dan 2 IRT tanpa remaja. Sebanyak 4 partisipan pernah memakai aplikasi lama (P03, P05, P06, dan P07), sedangkan 4 belum (P01, P02, P04, dan P08). Instrumen yang dipakai adalah Maze untuk T1-T6 (success, misclick, durasi, dan opinion), Google Form untuk SUS 10 item, semantic differential 10 dimensi, tiga skala tambahan 1-5, comprehension check terbuka, pertanyaan terbuka, dan bagian Sesi Banding Desain. Pembanding utama adalah baseline Project 03 n=8 dengan opinion 4,67/5 dan SUS 77,8, bukan angka Project 01. Urutan eksekusi Maze Project 12 berbeda dari penomoran laporan, yaitu Maze Task 1 = T5, Task 2 = T4, Task 3 = T3, Task 4 = T2, Task 5 = T1, dan Task 6 = T6.

# Results

## PRInCiPleS Diagram

![Diagram PRInCiPleS Concept](gambar/principles-diagram-concept.png)

Diagram di atas memetakan alur Predisposition, Insight, Opportunity, dan Concept. PD2 tentang istilah dan navigasi bercabang menjadi O1 Navigasi dan O2 Terminologi dan onboarding, sedangkan PD3 tentang daya tarik visual menjadi O3 Visual dan hedonic. PD1 tentang fungsi inti yang sudah baik berperan sebagai guardrail yang menjaga alur inti. Insight yang mendasari ketiga opportunity berasal dari Project 04 dengan angka n=8 di Project 03. Concept yang dipetakan adalah C1, C2, dan C3 yang diuji di Project 07 dan disempurnakan di Project 08.

## Research

### Ringkasan data primer dan sekunder

Baseline UAT pada Project 01 (`pengujianAwal.md`) memperoleh opinion scale rata-rata 4,84/5 dengan success rate 100% di semua task. Task terlemah adalah melihat kuota (4,7/5, misclick 47,1%, 98,7 dtk), diikuti menemukan jadwal yang dibooking (4,7/5, misclick 34,2%). Masalah kualitatif utama mencakup istilah kuota yang membingungkan, menu atas yang terlalu banyak, tombol profil yang lambat, dan tampilan yang kurang menarik.

Riset desain n=8 pada Project 03 (`perbaikan/project3.md`) menghasilkan angka berikut.

| Task (penomoran Project 03/11/12) | Success | Skor opinion | Misclick | Durasi |
|---|---|---|---|---|
| T1 Cek Jadwal yang Sudah Dibooking | 100% | 5,0 | 18,5% | 12,3 dtk |
| T2 Daftar Kelas | 87,5% | 4,3 | 31,3% | 25,7 dtk |
| T3 Riwayat Transaksi | 100% | 4,9 | 24,1% | 30,1 dtk |
| T4 Top-up atau Beli Tiket Kelas | 100% | 5,0 | 35,5% | 35,6 dtk |
| T5 Lihat Tiket Kelas (dahulu Lihat kuota) | 100% | 4,4 | 32,8% | 43,8 dtk |
| T6 Batalkan Kelas | 100% | 4,5 | 24,7% | 42,0 dtk |

Rata-rata opinion scale riset ini 4,67/5, atau 4,75 bila T2 dikecualikan karena kegagalan dead-end prototipe. SUS rata-rata 77,8 dengan kategori Good dan rentang 65,0-95,0. Tiga partisipan berada di bawah 68, yaitu P2 67,5, P6 67,5, dan P7 65,0. Semantic differential menunjukkan kualitas pragmatik 5,9-6,3 (Kejelasan 5,9, Kepraktisan 6,0, Prediktif 6,3) dan kualitas hedonik 4,0-5,5. Dimensi Inovatif Design 4,0/7 menjadi yang terendah, sedangkan Ketertarikan 5,1 turun dibanding data 6 partisipan.

Temuan kualitatif kunci menunjukkan 7 dari 8 partisipan (87,5%) mengartikan kuota sebagai batas jumlah peserta kelas. Hanya P3 yang benar dan pemahamannya tidak stabil, sedangkan P4 bergeser dua kali. Sebanyak 5 dari 8 partisipan (62,5%) tidak tahu atau menjawab hangus tentang nasib pertemuan setelah pembatalan, padahal aturannya dikembalikan. Task melihat kuota mencatat misclick 32,8% dan durasi 43,8 dtk meski success 100%, yang menunjukkan pengguna menemukan informasi lewat coba-coba. P2 mengeluhkan navigasi atas yang repot. P3 menilai top-up di Profil dan tombol bawah redundan. P1 menyebut tampilan terlalu polos dan kurang berwarna, P4 menyebut terlalu membosankan dan memberi Ketertarikan 1/7, P8 menilai terlalu simpel, dan P5 mengapresiasi warna pink sebagai adem. Data sekunder mendukung fokus tersebut. Microcopy yang jelas membantu pemahaman informasi, struktur informasi yang buruk menyulitkan findability, dan estetika visual berkaitan dengan persepsi kepercayaan serta kualitas pengalaman pragmatik dan hedonik.

### Pengalaman yang dirancang, target pengguna, dan konteks

Pada model Hassenzahl, pengalaman yang dituju memiliki dua sisi. Pragmatic quality mencakup kegunaan, kejelasan, dan efisiensi. Hedonic quality mencakup stimulasi, kebaruan, identitas, dan kenyamanan visual. Kebutuhan psikologis yang disasar adalah Competence untuk memahami istilah dan menyelesaikan transaksi tanpa bantuan, Autonomy untuk memegang kendali atas jalur navigasi dan pencarian informasi, Stimulation untuk pengalaman yang segar dan berkesan, Physical Thriving untuk kenyamanan membaca dan memindai tampilan, serta Security untuk rasa tenang dan yakin saat bertransaksi dan membatalkan.

Pengguna Danta Yoga adalah mahasiswa berusia 18-23 tahun dan ibu rumah tangga berusia 30-50 tahun yang terbiasa memakai ponsel untuk transaksi digital. Persona utama adalah ibu rumah tangga, tetapi pada riset aktual hanya diwakili 2 dari 8 partisipan sehingga hasil tidak digeneralisasi ke seluruh segmen. Pengguna baru dan pengguna lama sama-sama menjadi sasaran. Segmen remaja 16-18 tahun tidak terwakili.

Aplikasi dipakai lewat ponsel dengan target layar 360-390 px di sela aktivitas harian untuk mencari jadwal, mendaftar kelas, mengecek Tiket Kelas, top-up, melihat riwayat, dan membatalkan kelas. Penggunaan sering menuntut informasi cepat dan teks yang mudah dipindai. Studi Project 03 dilakukan di kampus dan daring lewat Teams. Pengujian prototipe Project 12 dilakukan secara daring dengan perangkat yang bervariasi, yaitu 3 Windows desktop, 3 Android, dan 2 iPad, sehingga keterbatasan responsif tablet dicatat.

## Insight Statement

Hasil interpretasi menghasilkan tiga kelompok insight sesuai predisposition. Ringkasan lengkapnya ada di `perbaikan/project4.md`, sedangkan inti yang dipakai untuk merumuskan prinsip adalah sebagai berikut.

Pada PD1, alur transaksi inti sudah kuat. Top-up memperoleh 5,0/5, cek jadwal 5,0/5 dengan durasi 12,3 dtk, dan riwayat 4,9/5. Satu-satunya kegagalan T2 sebesar 87,5% disebabkan dead-end prototipe, bukan kesalahan pengguna. Sebaran SUS 65-95 dan 3 dari 8 partisipan di bawah 68 menunjukkan pengalaman belum merata. Redesain tidak boleh mengubah alur inti dan harus menjaga SUS minimal 77,8.

Pada PD2, insight mencakup lima hal. I1 menunjukkan 87,5% salah arti kuota karena pengguna memetakan kata itu ke makna kapasitas peserta yang lebih familiar. I2 menunjukkan P1 baru memahami arti setelah dijelaskan fasilitator, sehingga antarmuka mengandalkan recall bukan recognition. I3 menunjukkan pengguna lama dan melek digital juga salah mengartikan sehingga istilahnya memang tidak self-explanatory. I4 menunjukkan task melihat kuota mencatat misclick 32,8% dan durasi 43,8 dtk sehingga informasi ditemukan lewat coba-coba. I5 menunjukkan P2 mengeluhkan navigasi atas dan P3 menyoroti top-up ganda, yang menandakan mental model bottom navigation dan kebutuhan satu jalur konsisten.

Pada PD3, insight juga mencakup lima hal. I1 menunjukkan Inovatif Design 4,0/7 terendah karena tampilan tidak menawarkan kebaruan visual. I2 menunjukkan P4 memberi Ketertarikan 1/7 dan menilai terlalu membosankan. I3 menunjukkan P1 menyebut terlalu polos dan kurang berwarna sementara P2 menyebut terlalu banyak teks sehingga isyarat visual dan hierarki kurang. I4 menunjukkan gap pragmatik 5,9-6,3 dan hedonik 4,0-5,5 cukup lebar sehingga usability yang baik belum otomatis menyenangkan. I5 menunjukkan P3 mengaitkan tampilan dengan kepercayaan sementara P5 mengapresiasi pink sebagai adem sehingga pink dipertahankan tetapi perlu variasi tone.

### Problem Space, JTBD, Opportunity, dan Design Principles

| Problem Space | JTBD terkait | Opportunity | Design Principle |
|---|---|---|---|
| PS1 Kejelasan terminologi dan informasi kuota. PS2 Kemudahan menemukan fitur dan konsistensi navigasi | JTBD #2 menemukan riwayat lewat navigasi jelas dan JTBD #4 memahami fitur yang belum familiar | O1 Navigasi | DP1.1 Satu jalur yang bisa ditebak. DP1.2 Satu tempat yang bisa ditebak |
| PS1 Kejelasan terminologi dan informasi kuota. PS5 Konsistensi pengalaman pada fungsi berjalan baik | JTBD #4 petunjuk bertahap tanpa bergantung bantuan | O2 Terminologi dan onboarding | DP2.1 Belajar sambil jalan. DP2.2 Penjelasan selalu satu ketukan dari istilahnya |
| PS3 Kualitas visual dan hierarki informasi. PS4 Persepsi kredibilitas dan rasa aman | JTBD #5 pengalaman menyenangkan dan nyaman untuk kembali | O3 Visual dan hedonic | DP3.1 Pink yang hidup. DP3.2 Sekali pandang, terpercaya |

JTBD #1 tentang konsistensi pola interaksi pada top-up dan jadwal serta JTBD #3 tentang alur pendaftaran dan konfirmasi tidak dinaikkan menjadi opportunity tersendiri. Keduanya melekat pada guardrail PD1 dan dipakai sebagai konteks perbaikan. Temuan pembatalan tetap diperlakukan sebagai kritik desain lama sesuai D7.

Prinsip-prinsip tersebut diuraikan sebagai berikut.

- DP1.1 Satu jalur yang bisa ditebak. Aplikasi harus menawarkan satu jalur navigasi utama yang konsisten dan bisa diprediksi dari halaman mana pun, tanpa menu ganda.
- DP1.2 Satu tempat yang bisa ditebak. Aplikasi harus menawarkan satu lokasi informasi Tiket Kelas yang mudah dijangkau dari navigasi utama, serta menampilkannya kembali saat mendaftar, membatalkan, atau top-up.
- DP2.1 Belajar sambil jalan. Pengenalan istilah dan alur diberikan satu per satu saat pertama relevan, dapat dilewati, dan tidak muncul lagi setelah dipahami.
- DP2.2 Penjelasan selalu satu ketukan dari istilahnya. Penjelasan singkat tersedia tepat di samping istilah yang berpotensi disalahartikan, memakai kata sehari-hari, contoh angka, dan kalimat yang sama di Pusat Bantuan serta Notifikasi.
- DP3.1 Pink yang hidup. Identitas pink dipertahankan tetapi dihidupkan lewat variasi tone, kontras, ilustrasi, dan gerak ringan pada momen penting.
- DP3.2 Sekali pandang, terpercaya. Hierarki tipografi dan tata letak yang jelas dengan teks seperlunya membuat halaman nyaman dipindai dan meyakinkan, terutama saat transaksi.

## Design Concepts

### Eksplorasi 10 konsep

Project 06 menghasilkan 10 konsep berbeda melalui metode 10+10. Kesepuluh konsep tersebut adalah Empat Tab, Satu Jalur, Papan Tugas, Pil Melayang, Sisa Pertemuan Dijelaskan di Tempat, Tur Satu Langkah, Glosarium Ketuk, Mode Bahasa Sederhana, Pink Bertingkat, Kartu Kelas Bercerita, dan Momen Berkesan. Sepuluh sketsa tersedia di `gambar/project6_concept_01.png` sampai `gambar/project6_concept_10.png`.

Dari 10 konsep dipilih tiga yang mewakili tiga opportunity, yaitu C1 Empat Tab, Satu Jalur untuk O1, C2 Sisa Pertemuan, Dijelaskan di Tempat untuk O2, dan C3 Pink Bertingkat untuk O3. Masing-masing dielaborasi menjadi 10 variasi sehingga ada 30 panel pada `gambar/project6_variasi_1-3.png` dan panel terpisah di `gambar/variasi/c1/`, `c2/`, dan `c3/`. Variasi menguji keputusan konkret seperti letak informasi, penanda tab aktif, jumlah tab, state sisa tiket nol, kandidat istilah, bentuk penjelasan, kekuatan tone, hierarki, dan pola latar.

### Hasil concept test Project 07

Pengujian konsep diikuti 8 responden segar P001-P008 yang terdiri atas 6 mahasiswa dan 2 IRT tanpa remaja. Hasil utamanya adalah sebagai berikut.

- Pemahaman istilah. Sisa Pertemuan dan Tiket Kelas masing-masing dipahami benar oleh 7 dari 8 responden (87,5%) dengan 0 makna kapasitas. Kuota Booking Kelas hanya dipahami benar oleh 4 dari 8 (50%) dan memicu makna kapasitas pada P006. Sisa tempat dipahami benar 8 dari 8 (100%). Preferensi istilah menempatkan Kuota Booking Kelas dengan 5 suara, Tiket Kelas dengan 3 suara, dan Sisa Pertemuan dengan 0 suara.
- Replikasi kuota lama. Pada sampel ini 7 dari 8 justru mengartikan kuota lama dengan benar sehingga temuan 87,5% salah arti di baseline tidak terulang. Hasil ini dicatat sebagai keterbatasan karena sampel dan konteksnya berbeda.
- Concept screening skala 1-5. C1 memperoleh menarik 4,5, menjawab masalah 4,4, kredibel 4,6, dan berbeda 2,9 dengan top-box 7 Ya dan 1 Ragu. C2 memperoleh 4,5, 4,5, 4,8, dan 3,4 dengan top-box 8 Ya. C3 memperoleh 5,0, 4,5, 4,1, dan 3,6 dengan top-box 8 Ya.
- Semantic differential sketsa skala 1-7. Membosankan ke menarik 6,0, polos ke berwarna 6,1, kuno ke modern 6,3, biasa ke inovatif 5,0, serta berantakan ke rapi 6,4.
- Panel kunci. Kartu hero mengalahkan chip dengan 8-0, pil pink mengalahkan garis dengan 8-0, lima tab dengan Riwayat menang 6-1-1, dan state sisa tiket nol selaras rancangan pada 6 dari 8 responden. Pola titik dikeluhkan enam kali oleh P003 dan P005, masing-masing tiga kali.

Rekomendasi Project 07 menetapkan C1 perlu revisi variasi dengan mengganti susunan tab menjadi lima tab dan menjadikan Riwayat sebagai tab sendiri. C3 juga perlu revisi variasi dengan menghapus pola titik, sedangkan C2 dilanjutkan dengan catatan pemilihan istilah final. Berdasarkan D23, istilah final ditetapkan menjadi Tiket Kelas setelah Sisa Pertemuan dan Tiket Kelas memiliki pemahaman setara (7/8 benar) dan Tiket Kelas menang suara preferensi 3-0 dari P002, P004, dan P008. Kuota Booking Kelas gugur karena pemahamannya hanya 50%.

### Refinement Project 08

Project 08 menetapkan tiga poin rekomendasi final sebagai satu sistem konsep.

- PR01 Lima Tab Satu Jalur. Bottom navigation lima tab (Beranda, Kelas, Jadwal, Riwayat, dan Profil) memakai label satu kata dan pil pink. Beranda memuat kartu hero Tiket Kelas. Tombol Pesan Lagi dgn Coach Ini berperan sebagai pintasan filter tab Kelas, bukan pemesanan langsung. Badge angka Profil dan tombol Top Up mengambang dihapus. Perilaku masuk dari notifikasi dan keadaan sisa tiket nol ditambahkan, dengan target sentuh minimal 48 dp atau 44 pt.
- PR02 Tiket Kelas Dijelaskan Berlapis. Istilah final Tiket Kelas dipakai di seluruh layar. Kartu memuat kalimat permanen dan contoh angka (1 kelas memakai 1 tiket dan bisa ikut 6 kelas), info sistem paket tanpa langganan bulanan, ikon penjelas, serta pemisahan tegas dari Sisa tempat yang ditulis dengan jumlah orang. Microcopy setelah daftar diubah menjadi 1 tiket dipesan. 5 tiket lagi masih bebas. dan subteks menjelaskan aturan batal H-2 pukul 11.00. Bahasanya diseragamkan di coach mark, Notifikasi, dan Pusat Bantuan.
- PR03 Pink Bertingkat Bersih. Latar polkadot dihapus dan diganti blush polos #FBF0F4 dengan kontras teks minimal 4,5 banding 1. Kartu hero memakai deep rose #9E2A55. Foto studio asli dipadukan dengan ilustrasi garis di empty state dan konfirmasi. Hierarki tiga tingkat, ketentuan akordeon, badge kontras tinggi, tombol bayar memproses, dan tombol Daftar menempel di bawah dipertahankan.

Penamaan PR04 dipisahkan sesuai D24. Keadaan sisa tiket nol dan deep link melekat ke PR01, sedangkan empty state, tombol pembayaran memproses, dan layar konfirmasi melekat ke PR03. Mockup State Before dan After Project 08 tersedia di `perbaikan/mockup/project8/image1.png` sampai `image6.png`. Konsep ini menjawab I1-I5 PD2 melalui O1 dan O2 serta I1-I5 PD3 melalui O3, dengan setiap perubahan ditelusuri ke design principle yang relevan.

## Prototypes

### Batasan Project 09

Batasan bisnis mencakup tiga hal. B1 adalah sistem paket pertemuan, bukan membership, dengan pembatalan maksimal H-2 pukul 11.00. B2 membatasi pembayaran hanya pada QRIS dan Virtual Account. B3 menetapkan jadwal dan penugasan instruktur diatur manual admin. Batasan teknis mencakup T1 prototipe Figma statis tanpa backend, T2 status pembayaran tidak seketika, dan T3 data jadwal serta kursi berasal dari input manual admin. Batasan desain mencakup D1 logo teratai dan warna pink wajib dipertahankan, D2 layar ponsel 360-390 px dengan lima tab, dan D3 foto studio asli belum lengkap serta label mockup masih bercampur.

Batasan tersebut mengubah pendekatan tim. B1 membuat penjelasan paket dan aturan batal dipindahkan ke titik keputusan. B2 mengarahkan fokus pada label bank, status memproses, dan bukti transaksi di Riwayat. B3 mengubah tombol Pesan Lagi dgn Coach Ini menjadi filter tab Kelas dengan keadaan cadangan. T1 dan T3 membuat data contoh diberi penanda dan pengujian menilai alur serta kejelasan, bukan integrasi. D1 sampai D3 mengatur palet tiga tone pink tanpa polkadot, target sentuh 48 dp atau 44 pt, dan satu daftar istilah Tiket Kelas serta Sisa tempat yang diikuti jumlah orang.

### Hero-Flow dan 14 fitur prioritas

Hero-Flow memakai Full App Flow (Happy Path). Alurnya mulai dari Beranda, Daftar Kelas, Detail Kelas, layar konfirmasi Kelas Berhasil Didaftarkan, sampai Jadwal Saya. Cabangnya mencakup Top Up (pilih paket, pilih metode QRIS atau Virtual Account, bayar, berhasil atau gagal, lalu unduh QR), Riwayat (Kelas Diikuti dan Top Up), serta empty state Jadwal Saya. Penyesuaian utama adalah penambahan layar konfirmasi setelah pendaftaran agar pengguna mendapat kepastian status pemesanan.

| Kode | Fitur | Status terhadap desain lama | Effort (Design/Dev) |
|---|---|---|---|
| F01 | Beranda dan Kartu Hero Tiket Kelas | Dimodifikasi | M / M |
| F02 | Bottom Navigation Bar (5 Tab) | Baru | S / M |
| F03 | Pencarian dan Daftar Kelas Yoga | Dipertahankan | XS / M |
| F04 | Detail Kelas dan Akordeon Ketentuan | Dimodifikasi | M / M |
| F05 | Konfirmasi Pendaftaran Kelas Berhasil | Dimodifikasi | S / S |
| F06 | Jadwal Saya - Empty State | Baru | S / S |
| F07 | Jadwal Saya - Daftar Kelas Aktif dan Selesai | Dipertahankan | XS / M |
| F08 | Riwayat Kelas Diikuti dan Pesan Lagi | Dimodifikasi | M / M |
| F09 | Riwayat Transaksi Top Up dan Bukti QRIS | Dimodifikasi | S / M |
| F10 | Pemilihan Paket Top Up | Dipertahankan | XS / M |
| F11 | Pemilihan Metode Pembayaran | Dipertahankan | XS / M |
| F12 | Pembayaran Virtual Account dan QRIS | Dipertahankan | XS / L |
| F13 | Bottom Sheet Konfirmasi Pembayaran dan Unduh QR | Dimodifikasi | S / S |
| F14 | Elemen Beranda dan Navigasi Lama yang Disederhanakan | Dihapus | XS / XS |

Lima fitur ideal tidak dimasukkan ke prototipe karena batasan. Fitur tersebut adalah data real-time API studio, panel admin pengelolaan jadwal, reschedule mandiri dan chat instruktur, split payment atau paylater atau auto-debit, serta push notification native. Skala effort memakai T-shirt sizing dengan XS kurang dari 1 hari, S 1-2 hari, M 3-5 hari, dan L 1 minggu atau lebih.

Urutan prioritas pengerjaan diawali dengan Navigasi O1 (F01, F02, dan F14), lalu Alur daftar dan konfirmasi (F03-F07), Riwayat (F08 dan F09), serta Transaksi dan Top Up (F10-F13). Aksesibilitas yang dikunci mencakup target sentuh 48 dp atau 44 pt, kontras 4,5 banding 1, status memakai gabungan warna, ikon atau bentuk, dan teks, serta label tab satu kata.

Tautan prototipe Figma tersedia di <https://www.figma.com/design/VXDnjYsFPhBwpTxoOLCNTH/PRPL---Nasi-Cumi-Pak-Kris?node-id=1465-885&t=6A1SDke4pSsf8oMj-1>.

Contoh layar prototipe ditampilkan pada gambar berikut.

![Hero Flow Lengkap Revisi (Happy Path)](<gambar/Hero Flow Lengkap Revisi (Happy Path).png>)

![Beranda prototipe](mockup/hero-flow/01-beranda.png)

![Detail Kelas prototipe](mockup/hero-flow/03-detail-kelas.png)

![Layar konfirmasi pendaftaran](mockup/hero-flow/05-daftar-berhasil.png)

![Riwayat Transaksi prototipe](mockup/hero-flow/14-riwayat.png)

### Perbandingan desain lama vs prototipe baru

Perbandingan lengkap 14 fitur dan screenshot desain lama vs prototipe baru tersedia di `perbaikan/project11.md` dan `perbaikan/mockup/project11/` dengan 29 gambar. Perubahan utamanya adalah navigation drawer dan banner Black Friday diganti bottom navigation 5 tab dan kartu hero Tiket Kelas. Detail Kelas mendapat foto studio, akordeon ketentuan, dan label Sisa tempat dengan jumlah orang. Pop-up pendaftaran generik diganti halaman konfirmasi penuh. Riwayat menjadi tab dengan filter Kelas Diikuti dan Top Up serta bukti QRIS. Alur top-up dipertahankan dengan status menunggu yang lebih jelas.

## Evaluation

Evaluasi utama berasal dari Project 12 (`perbaikan/project12.md`), yaitu pengujian prototipe hi-fi pada 8 partisipan segar P01-P08.

### SUS

Skor SUS per partisipan adalah P01 87,5, P02 100,0, P03 85,0, P04 100,0, P05 87,5, P06 82,5, P07 87,5, dan P08 65,0. Rata-rata skor mencapai 86,875 atau sekitar 86,9 dengan kategori Excellent, naik 9,1 poin dari baseline 77,8 yang berkategori Good. Sebanyak 7 dari 8 partisipan masuk Excellent (≥80,3), tetapi P08 memperoleh 65,0 yang termasuk Poor (<68). Syarat guardrail tidak ada partisipan di bawah 68 belum terpenuhi. P08 juga konsisten rendah pada tiga skala tambahan dengan skor 2-3 dari 5.

### Metrik Maze per task

| Task | Success baseline ke baru | Opinion baseline ke baru | Misclick gabungan baseline ke baru | Durasi baseline ke baru |
|---|---|---|---|---|
| T1 Cek Jadwal yang Sudah Dibooking | 100% ke 100% | 5,00 ke 5,00 | 18,5% ke 13,3% (2/15) | 12,3 ke 17,8 dtk |
| T2 Daftar Kelas | 87,5% ke 100% | 4,3 ke 4,88 | 31,3% ke 46,7% (28/60) | 25,7 ke 32,7 dtk |
| T3 Riwayat Transaksi | 100% ke 100% | 4,9 ke 4,88 | 24,1% ke 50,6% (42/83) | 30,1 ke 56,8 dtk |
| T4 Top-up atau Beli Tiket Kelas | 100% ke 100% | 5,00 ke 5,00 | 35,5% ke 23,4% (18/77) | 35,6 ke 41,2 dtk |
| T5 Lihat Tiket Kelas | 100% ke 100% | 4,4 ke 4,88 | 32,8% ke 37,3% (25/67) | 43,8 ke 33,2 dtk |
| T6 Batalkan Kelas | 100% ke 100% | 4,5 ke 4,75 | 24,7% ke 28,6% (12/42) | 42,0 ke 19,4 dtk |
| Rata-rata 6 task | 100% | 4,67 ke 4,90 | - | - |

Semua task berhasil 8/8 dengan 0 drop-off dan 0 give-up. Ada beberapa temuan yang memburuk. T3 Riwayat mengalami kenaikan misclick dari 24,1% menjadi 50,6% dan durasi dari 30,1 menjadi 56,8 dtk meski success 100%. T2 Daftar Kelas berhasil naik ke 100%, tetapi misclick naik dari 31,3% menjadi 46,7% dan durasi naik dari 25,7 menjadi 32,7 dtk. T1 durasi naik dari 12,3 menjadi 17,8 dtk meski misclick turun ke 13,3%. T6 misclick naik tipis dari 24,7% menjadi 28,6% karena P06 menyumbang 11 dari 12 misclick, meski durasi turun ke 19,4 dtk. T5 tidak sebanding langsung dengan baseline karena seluruh 25 dari 25 misclick terjadi di Launch Screen, Onboarding, atau Login dan 0 di Beranda, sehingga target misclick di bawah 15% dan durasi di bawah 15 dtk belum dapat dinilai adil.

Beberapa hasil membaik. T4 misclick turun dari 35,5% menjadi 23,4%, T1 misclick turun dari 18,5% menjadi 13,3%, dan seluruh task bebas dead-end.

### Semantic differential, skala tambahan, comprehension, dan Sesi Banding

Semantic differential menunjukkan kualitas pragmatik 6,12-6,62 (Kerumitan 6,12, Kejelasan 6,62, Kepraktisan 6,62, Prediktif 6,62, baseline 5,9-6,3) dan kualitas hedonik 5,62-6,50 (Ketertarikan 6,50, Kesan 5,75, Inovatif Design 5,62, Perasaan 6,38, Tampilan 6,38, Keseluruhan 6,50, baseline 4,0-5,5). Inovatif Design naik dari 4,0 menjadi 5,62 dan Ketertarikan naik dari 5,1 menjadi 6,50.

Tiga skala tambahan 1-5 menunjukkan hasil berikut. Keyakinan bahwa pembatalan berhasil memperoleh 4,50 dengan P01 4, P08 2, dan enam lainnya 5. Perasaan tenang dan yakin saat mengatur Tiket Kelas serta pembayaran memperoleh 4,63 dengan P08 2 dan tujuh lainnya 5. Kenyamanan membaca teks dan tombol memperoleh 4,75 dengan P08 3 dan tujuh lainnya 5.

Comprehension check menunjukkan Tiket Kelas tepat pada 4 dari 8 (50%), belum tepat atau tautologis pada 4 dari 8, dan 0 dari 8 salah arti kapasitas. Sisa tempat yang diikuti jumlah orang tepat pada 6 dari 8 (75%), sedangkan 2 dari 8 membacanya sebagai kapasitas atau maksimal. Nasib tiket setelah batal tepat pada 4 dari 8 (50%), sedangkan 4 dari 8 salah, ragu, atau tidak menjawab. Aturan batal H-2 tidak diukur sebagai butir terpisah. Target 85% belum tercapai. Sebagai pembanding, baseline mencatat 87,5% salah arti kuota dan 62,5% tidak tahu konsekuensi batal, sedangkan concept test mencatat 7 dari 8 benar untuk Tiket Kelas dan 8 dari 8 benar untuk Sisa tempat.

Sesi Banding Desain menunjukkan 39 dari 40 pilihan layar (97,5%) memilih prototipe baru. Beranda, Detail Kelas, Riwayat Transaksi, dan Top Up memperoleh 8/8. Jadwal Saya memperoleh 7/8 karena P02 menjawab Sama saja.

### Keterbatasan evaluasi

Komposisi partisipan adalah 6 mahasiswa, 2 IRT, dan 0 remaja sehingga tidak ada klaim segmen remaja. Perangkat yang tercatat mencakup 3 Windows desktop (P01, P02, dan P07), 3 Android (P03, P06, dan P08), dan 2 iPad (P04 dan P05), di luar target ponsel 360-390 px. P03 menyebut kendala iPad pada formulir sedangkan log Maze mencatat Android sehingga perangkat P03 perlu verifikasi ulang. Empat partisipan pernah memakai aplikasi lama (P03, P05, P06, dan P07) dan empat belum (P01, P02, P04, dan P08). Transkrip tersedia untuk P01, P04, P05, P06, P07, dan P08, sedangkan P02 dan P03 tidak memiliki transkrip. Comprehension merupakan penilaian analis atas jawaban verbatim. Sesi Banding Desain hanya data komparatif eksploratif dan tidak mengubah skor utama.

### Rekomendasi Project 12

| Aspek | Rekomendasi | Alasan ringkas |
|---|---|---|
| Alur inti dan pendaftaran kelas | Revisi Kecil | Alur inti berhasil dan dead-end teratasi, tetapi misclick Daftar Kelas naik dari 31,3% menjadi 46,7% dan durasi naik dari 25,7 menjadi 32,7 dtk |
| Navigasi dan akses Riwayat Transaksi | Revisi Besar | Misclick Riwayat naik dari 24,1% menjadi 50,6% dan durasi naik dari 30,1 menjadi 56,8 dtk. P04 dan P06 sempat masuk alur Top-up sehingga Riwayat Transaksi, Kelas Diikuti, dan Top-up perlu dibedakan tegas |
| Informasi tiket dan pembatalan kelas | Revisi Kecil | Tidak ada lagi salah arti kapasitas (0/8), tetapi hanya 4 dari 8 memahami konsekuensi pembatalan. Status tiket perlu ditampilkan saat konfirmasi dan setelah tindakan |
| Tampilan visual dan konsistensi desain | Lanjutkan | 39 dari 40 pilihan layar memilih desain baru, opinion scale naik dari 4,67 menjadi 4,90, dan Inovatif Design naik dari 4,0 menjadi 5,62 |

# Discussion

## Bagaimana konsep dan prototipe memenuhi experiential goals

Tomorrow's Narrative O1 tentang navigasi menggambarkan pengguna yang ingin melihat riwayat transaksi atau mengecek Tiket Kelas menemukannya lewat satu jalur navigasi yang jelas. Jalur tersebut berupa bottom navigation lima tab tanpa menu ganda dan tanpa membuka beberapa halaman dulu. Dalam satu atau dua ketukan mereka sampai di informasi yang dicari. Prototipe mewujudkannya melalui lima tab (Beranda, Kelas, Jadwal, Riwayat, dan Profil) dengan pil pink, tombol Pesan Lagi dgn Coach Ini sebagai pintasan filter, dan kartu hero di Beranda. Bukti evaluasi menunjukkan misclick T1 turun dari 18,5% menjadi 13,3% dan success semua task 100%. Namun T3 dan T2 menunjukkan misclick meningkat sehingga janji satu jalur belum sepenuhnya terwujud pada arsitektur Riwayat dan Daftar Kelas.

Tomorrow's Narrative O2 tentang terminologi dan onboarding menggambarkan pengguna baru yang tidak langsung dibanjiri panduan panjang. Sambil memakai aplikasi, mereka diperkenalkan satu hal setiap kali relevan. Mereka belajar bahwa satu kelas memakai satu Tiket Kelas, bahwa Sisa tempat di kartu kelas berbeda dari Tiket Kelas milik mereka, dan bahwa top-up menambah Tiket Kelas, bukan kursi. Penjelasan tersedia di samping istilah dan konsisten di Pusat Bantuan serta Notifikasi. PR02 mengganti kuota menjadi Tiket Kelas, menambah kalimat permanen, contoh angka, ikon penjelas, coach mark, dan microcopy konfirmasi. Hasil evaluasi menunjukkan 0 dari 8 salah arti kapasitas dan pemahaman Tiket Kelas meningkat dibanding baseline yang 87,5% salah arti. Pemahaman tepat baru 50%, dan konsekuensi pembatalan baru dipahami 50% peserta, sehingga target 85% belum tercapai.

Tomorrow's Narrative O3 tentang visual dan hedonic menggambarkan tampilan yang tetap pink khas Danta Yoga tetapi lebih hidup. Variasi tone membedakan judul, kartu, dan tombol. Ilustrasi ringan mengisi halaman kosong, hierarki huruf membuat informasi penting terbaca sekilas, ketentuan kelas diringkas menjadi akordeon, dan konfirmasi muncul jelas setelah mendaftar atau top-up. PR03 Pink Bertingkat Bersih memakai blush #FBF0F4, kartu putih, deep rose #9E2A55, tanpa polkadot, dan foto studio. Hasilnya, Inovatif Design naik dari 4,0 menjadi 5,62, Ketertarikan naik dari 5,1 menjadi 6,50, seluruh dimensi hedonik naik, dan 39 dari 40 pilihan Sesi Banding memilih desain baru. Kualitas pragmatik juga naik ke 6,12-6,62 sehingga gap pragmatik dan hedonik menyempit.

Secara keseluruhan, prototipe memenuhi pragmatic quality karena kejelasan dan efisiensi meningkat, success 100%, dan opinion 4,90. Sebagian besar hedonic quality juga terpenuhi karena stimulasi visual dan ketertarikan naik. Kebutuhan Competence, Autonomy, Stimulation, Physical Thriving, dan Security ikut terjawab. Pengalaman belum merata karena P08 memperoleh SUS 65 dan konsisten rendah pada skala tambahan, comprehension belum 85%, T3 dan T2 misclick memburuk, T5 belum dapat dibandingkan karena mencakup onboarding dan login, serta perangkat desktop dan iPad berada di luar target ponsel.

## Pembelajaran tim

1. Data yang berubah mengubah narasi. Penambahan P7 dan P8 mengubah komposisi partisipan menjadi 6 mahasiswa, 2 IRT, dan 0 remaja. Skor lihat kuota turun dari 4,7 menjadi 4,4, misclick booking naik dari 20,0% menjadi 31,3%, dan partisipan SUS di bawah 68 bertambah dari 2 menjadi 3. Tim belajar melaporkan angka terbaru apa adanya, termasuk angka yang memburuk, dan tidak mempertahankan rencana segmen remaja yang tidak tercapai.
2. Istilah adalah masalah desain, bukan sekadar copywriting. Sebanyak 87,5% salah arti kuota dan hanya 4 dari 8 tepat memahami Tiket Kelas pada prototype testing menunjukkan bahwa penggantian istilah perlu disertai penjelasan berlapis, contoh angka, dan pengujian pemahaman berulang.
3. Skor rata-rata tidak cukup. SUS naik ke 86,9 dengan kategori Excellent, tetapi P08 memperoleh 65 yang termasuk Poor dan misclick T3 serta T2 memburuk. Distribusi per partisipan dan per task perlu dibaca bersama rata-rata.
4. Perbandingan harus adil. T5 mencakup Launch Screen, Onboarding, dan Login sehingga tidak sebanding langsung dengan baseline. Tim memisahkan angka mentah dari interpretasi dan menandai target yang belum dapat dinilai.
5. Batasan membentuk keputusan. Batasan bisnis, teknis, dan desain membatasi ruang solusi sehingga tim memilih perbaikan yang realistis dan menguji alur serta kejelasan, bukan integrasi backend.
6. Temuan emergent tidak otomatis menjadi opportunity. Isu konsekuensi pembatalan sebesar 62,5% diangkat sebagai kritik desain lama dan perbaikan pada DP1.2, sesuai D7.

# Conclusion

Aplikasi Danta Yoga Studio sudah memiliki fungsi inti yang baik dengan baseline opinion 4,84/5 dan success 100%. Pengalaman pengguna tetap terhambat oleh istilah kuota yang ambigu dengan 87,5% salah arti, navigasi yang membuat pengguna mencoba-coba dengan misclick melihat kuota 47,1% di baseline dan 32,8% pada riset n=8, serta tampilan yang kurang berkesan dengan Inovatif Design 4,0/7. Redesain Elevate menjawab masalah tersebut lewat tiga pilar, yaitu PR01 Lima Tab Satu Jalur, PR02 Tiket Kelas Dijelaskan Berlapis, dan PR03 Pink Bertingkat Bersih. Ketiganya diwujudkan dalam 14 fitur prioritas F01-F14 pada prototipe hi-fi Figma.

Prototipe baru memperoleh SUS 86,9 yang termasuk Excellent dan naik 9,1 poin dari 77,8. Success rate mencapai 100% di semua task tanpa dead-end. Opinion scale naik dari 4,67 menjadi 4,90, Inovatif Design naik dari 4,0 menjadi 5,62, Ketertarikan naik dari 5,1 menjadi 6,50, dan 39 dari 40 pilihan layar pada Sesi Banding Desain memilih prototipe baru. Namun guardrail tanpa partisipan di bawah 68 belum terpenuhi karena P08 memperoleh SUS 65. Comprehension 85% belum tercapai, misclick T3 dan T2 memburuk, dan T5 tidak sebanding karena mencakup onboarding serta login.

Rekomendasi tindak lanjut disusun sebagai berikut.

1. Pertahankan alur inti daftar kelas, top-up, dan batal serta kualitas visual yang sudah dipilih pengguna.
2. Lakukan revisi kecil pada alur Daftar Kelas, khususnya penempatan atau label tombol Daftar dan jalur menuju Detail Kelas. Lakukan juga revisi besar pada arsitektur navigasi Riwayat Transaksi agar terpisah tegas dari Top-up dan Kelas Diikuti.
3. Perkuat pemahaman konsekuensi pembatalan dengan menampilkan status tiket dikembalikan atau hangus saat konfirmasi dan setelah tindakan. Pertahankan microcopy 1 tiket dipesan. 5 tiket lagi masih bebas. dan aturan batal H-2 pukul 11.00.
4. Tindak lanjuti P08 yang memperoleh SUS 65. Uji ulang pada perangkat tablet dan ponsel target, verifikasi perangkat P03, dan catat keterbatasan responsif tablet.
5. Evaluasi ulang T5 dengan memisahkan onboarding dan login dari Beranda agar perbandingan dengan baseline adil. Validasi pemahaman istilah sampai mencapai target 85%.
6. Untuk pengembangan jangka panjang, pertimbangkan sinkronisasi kursi real-time dan panel admin setelah batasan T1, T3, dan kapasitas studio terpenuhi. Validasi juga ke segmen remaja 16-18 tahun yang belum terwakili.

# Appendices

## Research

### Research plan dan discussion guide

Project 02 (`perbaikan/project2.md`) memuat tujuan riset, focus and topics, activities and method (wawancara semi-terstruktur, usability walkthrough think-aloud, kuesioner), participants and context, schedule, discussion guide, dan expected research output. Rencana awal memuat 3 IRT, 3 mahasiswa, dan 2 remaja, sedangkan aktualnya 6 mahasiswa, 2 IRT, dan 0 remaja. Project 03 (`perbaikan/project3.md`) memuat prosedur lengkap, instrumen wawancara, kuesioner SUS dan semantic differential, pemetaan task T1-T6, partisipan P1-P8, serta lampiran kutipan.

### Proof of interaction dan transkrip

Data Maze dan kuesioner baseline tersimpan di `temuan/Hasil Maze Usability Testing - Sheet1.csv`, `temuan/Hasil Kuisioner.csv`, dan arsip 6 partisipan di `temuan/Arsip Hasil Maze Usability Testing (6 partisipan).csv`. Transkrip baseline tersedia untuk P1 dalam dua berkas, P3, P4, P5, P6, P7, dan P8 di folder `temuan/`. P2 hanya memiliki data kuesioner terbuka. Nama asli responden tidak dicantumkan dalam laporan sesuai D19.

Data mentah Project 12 tersimpan di `temuan/Project 12/`, mencakup CSV Maze Task 1-6, opinion scale, Google Form Usability Test dan Sesi Banding, pemetaan ID Maze, serta transkrip P01, P04, P05, P06, P07, dan P08. P02 dan P03 tidak memiliki transkrip. Empat bukti visual Project 12 diekstrak ke `perbaikan/mockup/project12/image1.png` sampai `image4.png`.

### Tautan dan lampiran material riset

- Maze baseline tersedia di <https://app.maze.co/report/New-Maze/Mb1QzBqUW5qQqhsWUcvWFUybSairRJ2T/intro>
- Figma desain lama tersedia di <https://www.figma.com/design/VXDnjYsFPhBwpTxoOLCNTH/PRPL---Nasi-Cumi-Pak-Kris?node-id=0-1&t=Z0C3McETjq9KEn8f-1>
- Google Form baseline tersedia di <https://docs.google.com/forms/d/1pKc3UrtxelOd3P89sOTdLRaLZvapP1K28fVIy1Zr1xA/preview>
- Rekap respons baseline tersedia di <https://docs.google.com/spreadsheets/d/1RAqsm2jedvp7OwzNkXPFnaoDAVALN8bgOzogYyQplzE/edit?usp=sharing>
- Maze Project 11 tersedia di <https://t.maze.co/624721854> dan <https://app.maze.co/report/Danta-Yoga-Redesign-Test/z_tjdvXXrRLxBgERo5NYIrZAheRMiFUn/intro>
- Google Form Usability Test Project 11 tersedia di <https://docs.google.com/forms/d/e/1FAIpQLSdNfVwXDnIzuSiBSWj91zgYImL4K0SJgatK6yvanihZx4-S6w/viewform>
- Google Form Sesi Banding Project 11 tersedia di <https://docs.google.com/forms/d/e/1FAIpQLSc5U7_xyuw7K4mxVQb6XY4wLt5j5IK_xaUDj8RXj7XtcLQIGQ/viewform>
- Rekap Google Sheets Project 12 tersedia di <https://docs.google.com/spreadsheets/d/1OH0OA7shCC9ob--epUeg0KsUcrmMnKOJWAKVk2TOfhE/edit?usp=sharing> untuk Usability Testing dan <https://docs.google.com/spreadsheets/d/1N9RLJbep0vLPBYsmizBv74KZpiWNeNaMt_05K8IMjL8/edit?usp=sharing> untuk Sesi Banding
- Referensi literatur lengkap ada di `perbaikan/project3.md` bagian Referensi Literatur dan memuat Nielsen (1994), Brooke (1996), Kurosu dan Kashimura (1995), Hassenzahl (2004), Budiu (2014), Dykes (2026), Cardello (2014), serta Lavie dan Tractinsky (2004)

### Bukti visual riset

![Bukti visual 1](gambar/project3_image1.png)

![Bukti visual 2](gambar/project3_image2.png)

![Bukti visual 3](gambar/project3_image3.png)

![Bukti visual 4](gambar/project3_image4.png)

## Concept Exploration

### 10 konsep Project 06

1. Konsep 1 Empat Tab, Satu Jalur. Bottom navigation empat tab dengan kartu sisa tiket di Beranda, kapasitas kelas terpisah sebagai Sisa tempat sebanyak 16 orang, dan Top Up satu pintu.
2. Konsep 2 Papan Tugas. Beranda berubah menjadi empat kartu tugas besar tanpa bottom navigation sehingga semua aktivitas berangkat dari Beranda.
3. Konsep 3 Pil Melayang. Pil 6 pertemuan menempel di semua layar dan membuka rincian lewat bottom sheet tanpa navigation bar.
4. Konsep 4 Sisa Pertemuan, Dijelaskan di Tempat. Istilah baru memakai satu kalimat penjelas, contoh angka, pemisahan dari sisa tempat, dan ikon penjelas.
5. Konsep 5 Tur Satu Langkah. Petunjuk muncul satu per satu saat pertama relevan, dapat ditutup atau dilewati, dan tidak muncul lagi setelah dibaca.
6. Konsep 6 Glosarium Ketuk. Ikon tanda tanya yang konsisten di samping istilah membuka kamus mini tiga istilah.
7. Konsep 7 Mode Bahasa Sederhana. Sakelar di Profil mengganti istilah teknis menjadi kalimat sehari-hari.
8. Konsep 8 Pink Bertingkat. Tiga tone pink, hierarki tipografi, ilustrasi garis, latar bertekstur halus, animasi lembut, dan kontras minimal 4,5 banding 1.
9. Konsep 9 Kartu Kelas Bercerita. Ilustrasi pose per kelas, ringkasan tiga baris, badge sisa tempat yang konsisten, dan CTA menempel.
10. Konsep 10 Momen Berkesan. Micro-interaction dan konfirmasi pada momen daftar, top-up, dan batal.

Sketsa lengkap ditampilkan pada gambar berikut.

![Sketsa konsep 1](gambar/project6_concept_01.png)
![Sketsa konsep 2](gambar/project6_concept_02.png)
![Sketsa konsep 3](gambar/project6_concept_03.png)
![Sketsa konsep 4](gambar/project6_concept_04.png)
![Sketsa konsep 5](gambar/project6_concept_05.png)
![Sketsa konsep 6](gambar/project6_concept_06.png)
![Sketsa konsep 7](gambar/project6_concept_07.png)
![Sketsa konsep 8](gambar/project6_concept_08.png)
![Sketsa konsep 9](gambar/project6_concept_09.png)
![Sketsa konsep 10](gambar/project6_concept_10.png)

### 30 panel variasi dan prioritasi

Lembar variasi C1 Empat Tab Satu Jalur, C2 Sisa Pertemuan Dijelaskan di Tempat, dan C3 Pink Bertingkat ditampilkan pada gambar berikut.

![Lembar variasi C1](gambar/project6_variasi_1.png)
![Lembar variasi C2](gambar/project6_variasi_2.png)
![Lembar variasi C3](gambar/project6_variasi_3.png)

Panel terpisah tersedia di `gambar/variasi/c1/`, `gambar/variasi/c2/`, dan `gambar/variasi/c3/` dengan masing-masing v1-v10. Proses prioritasi di Project 07 menguji 26 keputusan panel. Keputusan dengan selisih suara tipis ditandai tidak konklusif lalu diputuskan lewat prinsip UX di Project 08. Keputusan tersebut mencakup badge angka di tab Profil 3-5, tombol Top Up mengambang 5-3, contoh angka 5-3, bar progres 4-4, dan preferensi kandidat istilah. Hasil refinement PR01 sampai PR03 beserta State Before dan After tersedia di `perbaikan/project8.md` dan `perbaikan/mockup/project8/image1.png` sampai `image6.png`.

## Prototypes Iteration

### Dokumentasi lo-fidelity ke high-fidelity

Dokumentasi lo-fi pada Project 06 dan 07 mencakup 10 sketsa konsep dan 30 panel variasi di `gambar/project6_concept_*` serta `gambar/variasi/`. Stimulus versi lama tersedia di `gambar/versi-lama/profil.png` dan `gambar/versi-lama/homepage.png`.

State Before dan After Project 08 tersedia di `perbaikan/mockup/project8/image1.png` untuk PR01 Before, `image2.png` untuk PR01 After, `image3.png` untuk PR02 Before, `image4.png` untuk PR02 After, `image5.png` untuk PR03 Before, dan `image6.png` untuk PR03 After. Mockup gabungannya ada di `mockup/redesign/State After - Project 08 (PR01-PR04).png`.

Dokumentasi hi-fi Project 10-12 mencakup hero flow di `gambar/Hero Flow Lengkap Revisi (Happy Path).png`, 17 screenshot alur prototipe di `mockup/hero-flow/`, 17 mockup per fitur Project 10 di `gambar/project10/`, 29 gambar perbandingan desain lama vs prototipe baru di `perbaikan/mockup/project11/`, dan 4 bukti visual Project 12 di `perbaikan/mockup/project12/`.

### Detailed UI flow dan functionality

Alur utama dimulai dari Beranda yang memuat kartu hero Tiket Kelas, tombol Top Up, seksi Kelas untuk kamu, dan bottom navigation lima tab. Pengguna lalu membuka Kelas untuk memakai filter Tanggal dan Kategori, menekan Cari Jadwal, dan melihat daftar kartu kelas. Pengguna memilih Detail Kelas yang memuat foto studio, badge Sisa tempat dengan jumlah orang, akordeon Ketentuan Kelas, dan tombol Daftar menempel. Setelah itu muncul layar Konfirmasi Pendaftaran dengan judul Kelas Berhasil Didaftarkan, ringkasan kelas, kartu status tiket berisi 1 tiket dipesan. 5 tiket lagi masih bebas., aturan batal, dan tombol Lihat Jadwal Saya. Alur berakhir di Jadwal Saya yang memuat daftar Jadwal dan Selesai.

Cabang Top Up dimulai dari pemilihan paket Starter, Basic, Pro, Superior, atau Hacker. Pengguna memilih metode Virtual Account atau QRIS lalu melihat status bayar, berhasil atau gagal, dan dapat mengunduh QR. Cabang Riwayat memuat tab Kelas Diikuti dengan tombol Pesan Lagi dgn Coach Ini serta tab Top Up dengan bukti QRIS. Halaman Jadwal Saya juga memiliki empty state.

Tautan pendukung tersedia di <https://www.figma.com/design/VXDnjYsFPhBwpTxoOLCNTH/PRPL---Nasi-Cumi-Pak-Kris?node-id=1465-885> untuk Figma design, <https://www.figma.com/board/teFcQZ8aoF4qaH9GnXXp3w/Hero-Flow?node-id=0-1> untuk Figma board hero-flow, <https://canva.link/i5hxa0bd05iwhcd> untuk slide deck, dan <https://drive.google.com/drive/folders/140B_M8RFJJ4c-vmeH9NL1TRo09sgpK0t?usp=sharing> untuk video pitch.

Bukti visual Project 12 ditampilkan pada gambar berikut.

![Bukti visual Project 12 - 1](perbaikan/mockup/project12/image1.png)
![Bukti visual Project 12 - 2](perbaikan/mockup/project12/image2.png)
![Bukti visual Project 12 - 3](perbaikan/mockup/project12/image3.png)
![Bukti visual Project 12 - 4](perbaikan/mockup/project12/image4.png)

## Contribution

Rekap kontribusi tiap project terdapat pada tabel kontribusi masing-masing file project dari `perbaikan/project1.md` sampai `perbaikan/project12.md`. Pada Project 01-08 dan 10-12, keempat anggota tercatat masing-masing 25%. Pada Project 09 pembagiannya mengikuti data tim.

| NIM | Nama | Kontribusi Project 09 | Persentase |
|---|---|---|---|
| 103022400003 | Rifky Muhammad Prayudhi | Batasan Bisnis | 29,16% |
| 103022400073 | Muhamad Naufal Nabillansyah | Batasan Teknis, Perubahan Konsep Berdasarkan Batasan | 29,16% |
| 103022400114 | Joanne Agnesia Nempung | Batasan Teknis | 12,5% |
| 103022430015 | Aruna Jannu Rezasyah | Validasi dan Tautan | 29,16% |

Total persentase Project 09 adalah 99,98% karena pembulatan. Peran utama tim terbagi menjadi empat. Rifky menangani Project Lead, UI/UX, analisis predisposition dan insight, prototype interaktif, dan draft pitch deck. Naufal menangani Maze setup, metodologi riset, angka baseline, design specification dan effort, serta hasil pengukuran. Aruna menangani interview, scenario design, output riset, perbandingan fitur kunci, dan prototype test report. Joanne menangani experience model, rekrutmen partisipan, jadwal, checklist, serta relevansi temuan dan rekomendasi.

Catatan MoM yang tersedia di arsip saat ini adalah MoM pengujian awal di `pengujianAwal.md` untuk 28-31 Mei 2026. Dokumen MoM lengkap seluruh project belum terkumpul dalam satu berkas sehingga bagian ini perlu dilengkapi dari arsip tim sebelum ekspor final docx.
