**Project 06 — Concept Exploration & Concept Test Plan**

## Eksplorasi Konsep

#### Overview Metode 10+10

##### Step 1: Design Challenge

**Design Challenge Statement:**

Bagaimana kita bisa membantu pengguna memahami informasi penting dan istilah di dalam aplikasi secara mandiri lewat navigasi yang intuitif, sehingga mereka dapat menyelesaikan transaksi maupun pengelolaan kelas dengan nyaman, percaya diri, dan tanpa ketergantungan pada bantuan admin?

**Opportunity & Tomorrow's Narrative yang diprioritaskan (ringkas dari Project 05):**

**Sumber Data:** Project 05 (O1, O2, O3 dan Tomorrow’s Narrative), Project 04 (JTBD #2, #4, #5).

**Design Opportunity 1:** Navigasi (JTBD #2). Pengguna harus menjelajah halaman satu per satu untuk menemukan riwayat transaksi dan sisa pertemuan. Kalau jalur ini dibereskan, harapannya pengguna berhenti menebak dan langsung sampai pada informasi yang dicari.

*Tomorrow’s Narrative:*pengguna menemukan riwayat transaksi atau sisa pertemuan lewat satu jalur navigasi yang jelas, misalnya navigasi bawah seperti aplikasi lain yang sudah akrab, tanpa menu ganda dan tanpa membuka beberapa halaman lebih dulu. Dalam satu atau dua ketukan mereka sudah sampai, lalu menyelesaikan aktivitasnya tanpa menjelajah seluruh aplikasi.

**Design Opportunity 2:** Terminologi dan onboarding (JTBD #4). Istilah “kuota” tidak menjelaskan dirinya sendiri. Pengguna baru paham setelah fasilitator menjelaskan, dan pengguna lama pun ikut salah arti. Kalau istilah dan petunjuknya diperbaiki, harapannya pengguna bisa belajar sendiri tanpa bertanya ke admin.

*Tomorrow’s Narrative:*aplikasi memperkenalkan satu istilah setiap kali istilah itu relevan, bukan menumpuk panduan di awal. Kartu “Sisa Pertemuan” menjelaskan bahwa satu kelas memakai satu pertemuan, sedangkan kapasitas kelas ditulis terpisah sebagai “Sisa tempat: 16 orang”. Setiap petunjuk bisa ditutup, tidak muncul lagi setelah dibaca, dan penjelasan yang sama dipakai di Pusat Bantuan serta Notifikasi.

**Design Opportunity 3:** Visual dan hedonic (JTBD #5). Aplikasi dinilai berfungsi, tetapi belum memberi alasan emosional untuk dibuka lagi. Kalau kualitas visualnya dinaikkan tanpa meninggalkan pink, harapannya pengguna merasa nyaman dan ingin kembali.

*Tomorrow’s Narrative****:*** tampilan tetap berwarna pink khas Danta Yoga, tetapi lebih hidup lewat variasi tone, ilustrasi ringan, dan hierarki huruf. Ketentuan kelas yang panjang diringkas menjadi poin pendek yang bisa dibuka bila perlu. Setelah berhasil mendaftar atau top-up, muncul konfirmasi yang jelas sehingga transaksi terasa aman.

**Asumsi yang digunakan dalam eksplorasi konsep:**

| **No** | **Asumsi** | **Alasan** |
| --- | --- | --- |
| 1 | Alur daftar kelas, top-up, dan pembatalan tidak diubah | PD1 dan skor task 4,9 sampai 5,0 pada pengujian awal. Perubahan pada alur ini berisiko menurunkan SUS 77,8. |
| 2 | Navigasi bawah memakai maksimal empat tab | I5 menunjukkan pengguna membawa mental model navigasi bawah. Lebih dari empat tab membuat label menyempit di layar ponsel. |
| 3 | “Sisa Pertemuan” dipakai sebagai istilah kerja, belum final | Masih perlu rapat. Konsep harus bisa mengganti label di satu tempat tanpa membongkar tata letak. |
| 4 | Pink tetap warna utama, tanpa warna brand baru | PD3-I5 dan komentar P5 (“adem”). Yang ditambah adalah variasi tone, bukan identitas baru. |
| 5 | Tidak menambah fitur di luar O1 sampai O3 | Ruang lingkup Project 05. Konsep yang menambah fitur tidak diuji pada siklus ini. |
| 6 | Semua konsep harus bisa dipahami tanpa fasilitator | PD2-I2: pemahaman baru tercapai setelah dijelaskan verbal. Konsep yang masih butuh penjelasan dianggap gagal. |
| 7 | Prototipe konsep harus punya tombol yang benar-benar berfungsi | Keberhasilan daftar kelas hanya 87,5% pada pengujian sebelumnya (1 dari 8 drop-off) dan penyebabnya dead-end prototipe, bukan salah pengguna. |
| 8 | Angka di sketsa adalah contoh tampilan | Nilai seperti 6 pertemuan atau 16 orang hanya ilustrasi, bukan data pengguna sungguhan. |
| 9 | Data 8 partisipan (P1 sampai P8), tetapi tanpa segmen remaja | Komposisi aktual 6 mahasiswa dan 2 ibu rumah tangga. Konsep tidak diklaim tervalidasi untuk segmen remaja 16 sampai 18 tahun karena tidak ada satu pun partisipan remaja. |

**Bagian Desain Lama yang menjadi konteks:**

* **Halaman Profil & Beranda**
  Kartu *"Kuota: 0 Pertemuan"* pada halaman Profil yang menggunakan istilah ambigu sehingga memicu salah tafsir pada 87,5% partisipan, tidak tersedianya informasi sisa pertemuan langsung di Beranda (mencatat *misclick* 32,8% dan durasi 43,8 detik), serta adanya tombol *Top-up* ganda yang redundant (di Profil dan tombol bawah)
* **Daftar & Detail Kelas**
  Kartu kelas yang mencampur penulisan *"1 Kuota"*, *"Sisa untuk 16 orang"*, dan *"Kelas sudah penuh"* tanpa pembeda visual, serta tombol *"Daftar"* pada halaman Detail Kelas yang menutupi bagian bawah teks ketentuan
* **Pilih Paket (Top-Up) & Alur Transaksi/Pembatalan**
  Penggunaan istilah ganda dan inkonsisten (*"kuota"*, *"pertemuan"*, dan *"sesi"*), serta dialog konfirmasi pembatalan yang tidak menampilkan aturan pengembalian maupun dampaknya pada sisa pertemuan pengguna.
* **Tampilan Visual & Hierarki Informasi Beranda / Pusat Bantuan**
  Banner promo bernuansa merah-hitam yang bertolak belakang dengan palet *pink* brand, antarmuka yang monoton dan polos tanpa ilustrasi (skor *Inovative Design* rendah yaitu 4,0/7), serta penyajian syarat & ketentuan berbentuk teks panjang bertumpuk yang sulit dipindai.

##### Step 2: Elaborate Sepuluh Eksplorasi Konsep

Sepuluh konsep di bawah ini berbeda pada masalah yang diselesaikan dan cara menyelesaikannya, bukan sekadar variasi warna atau jarak antar elemen. Konsep 1 sampai 3 memperbaiki jalur navigasi, konsep 4 sampai 7 memperbaiki pemahaman istilah, dan konsep 8 sampai 10 memperbaiki kualitas visual serta umpan balik. Sketsa dibuat sebagai wireframe lo-fi digital supaya tetap terbaca saat ditempel ke dokumen. Setiap kotak bernomor dijelaskan pada kolom Penjelasan Konsep.

**Catatan tentang gambar.** Semua sketsa di bawah ini adalah gambar hasil generate AI, bukan wireframe yang digambar manual maupun desain final. Gambar ini sengaja dibuat **low fidelity** dan **low effort**, tujuannya hanya membantu membayangkan bentuk dan alur, bukan menunjukkan kualitas tampilan akhir. Proporsi, jarak, warna, dan detail masih kasar dan akan berubah pada tahap prototipe. Angka yang muncul di sketsa, misalnya 6 pertemuan atau 16 orang, hanya contoh tampilan.

|  |  |  |  |
| --- | --- | --- | --- |
| No. | Sketsa (deskripsi/foto) | Penjelasan Konsep | Perbedaan Substansial dari Konsep Lain |
| 1 | ![](data:image/png;base64...) | **Empat Tab, Satu Jalur.**  Bottom navigation empat tab dengan sisa pertemuan selalu terlihat di Beranda.   1. Kartu sisa pertemuan di Beranda, satu tempat dan bisa diketuk untuk rincian. 2. Kapasitas kelas ditulis terpisah sebagai “Sisa tempat: 16 orang”. 3. Empat tab: Beranda, Kelas, Jadwal Saya, Profil. 4. Tab aktif ditandai pil pink dan label tebal. 5. Top Up hanya satu pintu, di dalam kartu sisa pertemuan. 6. Riwayat top-up menjadi pintasan di Jadwal Saya, bukan tab kelima. | Konsep ini menambah lapisan navigasi yang sudah dikenal, bukan menyusun ulang isi Beranda. Pengguna tidak perlu mempelajari pola baru karena posisi tab tetap di semua halaman. |
| 2 | ![](data:image/png;base64...) | **Papan Tugas.**  Beranda berubah menjadi empat kartu tugas besar, tanpa bottom navigation.   1. Satu kalimat status di atas: “Kamu punya 6 pertemuan tersisa”. 2. Empat kartu tugas: cek pertemuan, daftar kelas, jadwal saya, riwayat top-up. 3. Angka atau status tampil langsung di kartu, sehingga kartu juga menjadi ringkasan. 4. Semua aktivitas berangkat dari Beranda, kembali lewat tombol kembali. 5. Tombol bantuan “?” di kanan atas membuka penjelasan halaman. | Konsep ini menghapus navigation bar dan memusatkan semua jalur di satu layar. Berbeda dari konsep 1, pengguna tidak bisa berpindah dari halaman mana pun; setiap perjalanan dimulai ulang dari Beranda. |
| 3 | ![](data:image/png;base64...) | **Pil Melayang.**  Pil “6 pertemuan” menempel di semua layar dan membuka rincian lewat bottom sheet.   1. Pil selalu terlihat, termasuk saat daftar kelas digulir. 2. Posisinya digeser agar tidak menutupi tombol aksi utama. 3. Ketuk pil membuka bottom sheet berisi rincian, riwayat, dan pintasan top-up. 4. Tidak ada navigation bar, sehingga layar terasa lebih lega. | Konsep ini memisahkan informasi dari navigasi. Pengguna tidak berpindah halaman untuk melihat sisa pertemuan, tetapi tetap harus memakai tombol kembali untuk berpindah layar. |
| 4 | ![](data:image/png;base64...) | **Sisa Pertemuan, Dijelaskan di Tempat.**  Istilah baru, satu kalimat penjelas, contoh angka, dan pemisahan dari sisa tempat.   1. Istilah baru menjadi judul kartu, bukan kata “kuota”. 2. Contoh angka langsung di bawahnya: “6 pertemuan = bisa ikut 6 kelas”. 3. Sisa tempat kelas ditulis di baris terpisah dengan kata “orang”. 4. Ikon “?” di samping istilah membuka penjelasan tanpa meninggalkan halaman. 5. Bottom sheet membandingkan dua istilah yang sering tertukar. 6. Kalimat yang sama dipakai di Pusat Bantuan dan Notifikasi. | Konsep ini tidak mengubah navigasi sama sekali. Perbaikannya berada di bahasa dan susunan informasi pada kartu, sehingga bisa diterapkan lebih dulu tanpa menunggu redesain menyeluruh. |
| 5 | ![](data:image/png;base64...) | **Tur Satu Langkah.**  Petunjuk muncul satu per satu tepat saat pertama relevan.   1. Petunjuk pertama muncul di kartu sisa pertemuan saat Beranda pertama kali dibuka. 2. Satu kalimat dengan tombol “Mengerti” dan “Lewati”, tidak menghalangi langkah berikutnya. 3. Petunjuk kedua muncul di Detail Kelas, saat istilah “sisa tempat” relevan. 4. Status “sudah dibaca” disimpan, sehingga tur tidak muncul lagi setelah dilewati. | Konsep ini menunda penjelasan sampai momen yang tepat. Berbeda dari konsep 4 yang menaruh penjelasan permanen di kartu, konsep ini menghilangkan penjelasan setelah dibaca. |
| 6 | ![](data:image/png;base64...) | **Glosarium Ketuk.**  Satu ikon “?” yang konsisten di samping istilah, membuka kamus mini.   1. Ikon “?” selalu di posisi yang sama di samping istilah. 2. Bottom sheet memuat tiga istilah yang paling sering tertukar. 3. Setiap entri berisi satu kalimat dan satu contoh angka. 4. Ada tautan ke Pusat Bantuan untuk aturan lengkap. | Konsep ini memusatkan semua penjelasan di satu tempat yang bisa dipanggil dari mana saja. Berbeda dari konsep 4, penjelasan tidak terlihat sampai pengguna mengetuk ikon. |
| 7 | ![](data:image/png;base64...) | **Mode Bahasa Sederhana.** Sakelar di Profil yang mengganti istilah teknis menjadi kalimat sehari-hari.   1. Sakelar “Bahasa sederhana” di halaman Profil, bukan onboarding yang memaksa. 2. Saat mati, aplikasi memakai istilah standar “Sisa Pertemuan”. 3. Saat hidup, istilah diganti kalimat sehari-hari di seluruh layar. 4. Contoh: “Sisa Pertemuan” menjadi “Jatah kelas kamu”. 5. Istilah kapasitas ikut dipermudah menjadi “Kursi kosong: 16 orang”. 6. Preferensi tersimpan dan bisa dimatikan kapan saja. | Konsep ini memberi pilihan kepada pengguna alih-alih memilih satu istilah untuk semua orang. Berbeda dari konsep 4 sampai 6, beban penjelasan dipindahkan ke preferensi pribadi. |
| 8 | ![](data:image/png;base64...) | **Pink Bertingkat.**  Tiga tone pink, hierarki tipografi, ilustrasi garis, latar bertekstur halus, dan animasi yang lembut.   1. Blush untuk latar, rose untuk kartu, deep untuk tombol dan aksen. 2. Hierarki tiga tingkat: judul halaman, judul kartu, meta kecil. 3. Kartu kelas memakai tone berbeda dari latar, sehingga batas kartu terbaca tanpa garis tebal. 4. Latar bertekstur halus berupa pola titik tipis, bukan putih rata. 5. Animasi masuk yang lembut: kartu bergeser naik dan teks muncul pelan, 200ms ease-out. 6. Nav bawah tetap pink tua agar tidak tenggelam di latar blush. 7. Ilustrasi garis di titik kosong, bukan foto stok. 8. Gerak dijaga singkat dan tidak berulang, kontras teks minimal 4,5:1. | Konsep ini bekerja pada sistem visual, bukan pada alur atau istilah. Perubahannya terasa di semua layar, tetapi tidak mengubah cara pengguna menyelesaikan tugas. |
| 9 | ![](data:image/png;base64...) | **Kartu Kelas Bercerita.**  Setiap kelas punya ilustrasi pose, ringkasan tiga baris, dan badge sisa tempat yang kontras.   1. Ilustrasi pose per kelas sebagai penanda visual. 2. Ringkasan tiga baris: nama, jadwal, durasi. 3. Badge “Sisa tempat” selalu di posisi yang sama di setiap kartu. 4. Detail kelas memisahkan “pertemuan terpakai” dari “sisa tempat” dalam dua baris. 5. Tombol Daftar menempel di bawah dan tidak menutupi ketentuan. | Konsep ini memusatkan perubahan pada kartu kelas dan halaman detail. Berbeda dari konsep 8 yang menyentuh seluruh sistem warna, konsep ini lebih sempit dan lebih cepat diuji. |
| 10 | ![](data:image/png;base64...) | **Momen Berkesan.** Micro-interaction dan konfirmasi pada momen daftar, top-up, dan batal.   1. Ilustrasi konfirmasi muncul setelah daftar. 2. Kalimat konfirmasi menyebut dampaknya: “1 pertemuan terpakai, sisa 7”. 3. Toast top-up menyebut jumlah yang bertambah. 4. Progres pertemuan terpakai memberi gambaran pemakaian. 5. State tombol jelas saat menunggu, sehingga pengguna tidak menekan dua kali. | Konsep ini tidak menyentuh navigasi, istilah, atau palet. Seluruh perhatian diberikan pada umpan balik setelah tindakan, terutama di momen transaksi. |

##### Step 3 & 4: Pilih Dua - Tiga Konsep yang Menjanjikan

|  |  |  |
| --- | --- | --- |
| No. | No Sketsa Terpilih | Justifikasi Pemilihan (kaitkan ke Value/Be-Goals & desain lama) |
| 1 | Konsep 1: Empat Tab, Satu Jalur (O1) | Konsep ini menjawab I4 dan I5 secara langsung. Pengguna membawa mental model navigasi bawah dari aplikasi lain, dan task melihat kuota mencatat misclick 32,8% dengan durasi 43,8 detik meski berhasil 100%. Bottom navigation memberi satu jalur yang bisa ditebak tanpa mengubah isi halaman. Dampaknya pada Value/Be-Goals: pengguna merasa memegang kendali atas jalur pencarian (Autonomy) dan tidak perlu menjelajah untuk informasi yang sama (Competence). Trade-off-nya, nav bawah memakan tinggi layar dan menambah satu tujuan navigasi. Karena itu Riwayat tidak dijadikan tab kelima, melainkan pintasan di Jadwal Saya. Desain lama tidak punya navigation bar sama sekali, sehingga konsep ini menutup jarak terbesar dengan biaya perubahan paling kecil. |
| 2 | Konsep 4: Sisa Pertemuan, Dijelaskan di Tempat (O2) | Konsep ini menyasar akar masalah istilah: 7 dari 8 partisipan (87,5%) mengartikan "kuota" sebagai batas peserta, dan P1 baru paham setelah dijelaskan fasilitator (I1, I2, I3). Perbaikannya hanya menyentuh label, satu kalimat penjelas, contoh angka, dan pemisahan “sisa tempat”, sehingga tidak berisiko pada alur top-up yang sudah bernilai 5,0. Dampaknya pada Value/Be-Goals: pengguna merasa mampu membaca informasinya sendiri (Competence) dan tidak merasa bodoh saat memakai aplikasi. Trade-off-nya, kartu menjadi lebih tinggi karena memuat satu baris penjelasan. Baris itu harus dijaga tetap satu kalimat, dan istilahnya masih sementara, sehingga label harus mudah diganti. |
| 3 | Konsep 8: Pink Bertingkat (O3) | Konsep ini menjawab I1, I3, I4, dan I5 pada PD3. Skor Inovatif Design 4,0/7 adalah yang terendah, sementara dimensi pragmatik bertahan di 5,9-6,3. Artinya, aplikasi dinilai berfungsi tetapi tidak berkesan. Variasi tone, hierarki tipografi, dan ilustrasi garis bisa diterapkan bertahap tanpa mengubah struktur halaman. Dampaknya pada Value/Be-Goals: pengguna merasa nyaman dan senang saat memakai (Stimulation, Physical Thriving), serta memakai estetika sebagai isyarat kredibilitas saat transaksi (Security). Trade-off-nya, pekerjaan visual sulit diukur dengan satu angka dan berisiko melebar ke seluruh layar. Karena itu konsep ini dibatasi oleh kontras 4,5:1 dan diuji lewat semantic differential, bukan lewat selera tim. |

##### Step 5: Elaborate Variasi/Detail Konsep Terpilih

Setiap konsep terpilih dielaborasi menjadi sepuluh variasi, sehingga total ada 30 panel variasi dalam tiga lembar. Setiap panel mewakili satu **keputusan** desain yang diuji, misalnya letak informasi, cara menjelaskan istilah, atau state tombol. Panel yang dipilih untuk prototipe lanjut ditulis di akhir setiap bagian.

**Catatan tentang gambar.** Sama seperti sketsa pada Step 2, lembar variasi di bawah ini juga dihasilkan oleh AI dan bersifat **low fidelity** serta **low effort**. Setiap panel adalah gambar cepat untuk membandingkan keputusan desain, seperti letak informasi, pilihan istilah, atau keadaan tombol, bukan desain final. Yang perlu dinilai adalah idenya, bukan tingkat kerapian gambarnya, karena tampilan akhir masih akan berubah.

**Konsep Terpilih 1**

**Nama/Judul Konsep: Empat Tab, Satu Jalur (Bottom Navigation Bar)**

**Ringkasan:** Bottom navigation empat tab menjadi jalur utama, sementara sisa pertemuan selalu terlihat di Beranda dan bisa dibuka untuk rincian. Variasi di bawah menguji letak informasi, penanda tab aktif, jumlah tab, dan keadaan saat pertemuan habis.

![](data:image/png;base64...)

| **Panel** | **Variasi** | **Yang diuji** |
| --- | --- | --- |
| v1 | Chip sisa pertemuan di header Beranda | Apakah informasi sekecil ini cukup terlihat tanpa kartu besar. |
| v2 | Sisa pertemuan pindah ke dalam kartu hero | Apakah kartu besar lebih mudah ditemukan daripada chip. |
| v3 | Tab aktif memakai pil pink | Apakah penanda aktif berbentuk pil lebih cepat dikenali daripada garis bawah. |
| v4 | Badge angka di tab Profil | Apakah angka di nav lebih baik daripada informasi di Beranda. |
| v5 | Lima tab, Riwayat menjadi tab | Apakah menambah tab mempermudah atau justru menyempitkan label. |
| v6 | Urutan tab: Jadwal di posisi kedua | Apakah Jadwal Saya lebih sering dipakai daripada Kelas. |
| v7 | Ikon saja tanpa label | Apakah ikon cukup jelas tanpa teks. |
| v8 | State sisa pertemuan habis (0) | Bagaimana nav dan kartu berperilaku saat pengguna tidak punya pertemuan. |
| v9 | Deep link dari notifikasi | Apakah tab aktif menyala dan pengguna tahu posisinya setelah masuk dari luar. |
| v10 | Tombol Top Up mengambang di atas nav | Apakah tombol mengambang menutupi tab atau mempercepat top-up. |

**Konsep Terpilih 2**

**Nama/Judul Konsep: Sisa Pertemuan, Dijelaskan di Tempat (On-Boarding)**

**Ringkasan:** Istilah baru ditempatkan bersama penjelasan singkat, contoh angka, dan pembeda yang jelas dari “kuota”. Variasi di bawah menguji dua istilah alternatif, “Tiket Kelas” dan “Kuota Booking Kelas”, berapa banyak penjelasan yang perlu terlihat, kapan penjelasan muncul, dan bagaimana istilah yang sama dipakai di Pusat Bantuan.

![](data:image/png;base64...)

| **Panel** | **Variasi** | **Yang diuji** |
| --- | --- | --- |
| v1 | Istilah “Tiket Kelas” | Apakah kata “tiket” lebih mudah dipahami daripada “kuota”. |
| v2 | Istilah “Kuota Booking Kelas” (diperjelas) | Apakah “kuota” tetap terbaca bila langsung diikuti kata “booking kelas”. |
| v3 | Tiga baris: label, angka, penjelasan | Apakah satu baris penjelasan permanen cukup. |
| v4 | Ikon “?” inline, arti di sheet | Apakah penjelasan bisa disembunyikan tanpa kehilangan pemahaman. |
| v5 | Contoh angka langsung di kartu | Apakah contoh “6 pertemuan = 6 kelas” lebih cepat dipahami daripada definisi. |
| v6 | Dua kolom: milikmu vs kelas | Apakah pemisahan dua istilah lebih jelas bila berdampingan. |
| v7 | Progress 6 dari 10 pertemuan | Apakah progres membantu atau menambah beban angka. |
| v8 | Coach mark sekali di kunjungan pertama | Apakah penjelasan sesaat lebih efektif daripada penjelasan permanen. |
| v9 | Pusat Bantuan versi tiga poin | Apakah kalimat yang sama bisa dipakai di halaman bantuan. |
| v10 | Microcopy setelah daftar atau batal | Apakah dampak tindakan pada sisa pertemuan perlu disebut langsung. |

**Konsep Terpilih 3**

**Nama/Judul Konsep: Pink Bertingkat**

**Ringkasan:** Sistem visual memakai tiga tone pink, hierarki tipografi, ilustrasi garis, latar bertekstur halus, dan animasi yang lembut, dengan kontras yang aman. Variasi di bawah menguji kekuatan tone, bentuk kartu, cara meringkas ketentuan, dan umpan balik di momen transaksi.

![](data:image/png;base64...)

| **Panel** | **Variasi** | **Yang diuji** |
| --- | --- | --- |
| v1 | Palet tiga tone, kartu putih | Apakah tone pink sudah cukup membedakan lapisan tanpa garis tebal. |
| v2 | Kartu kelas dengan ilustrasi | Apakah ilustrasi membantu pengenalan kelas atau hanya hiasan. |
| v3 | Hierarki tipografi tiga tingkat | Apakah mata langsung menemukan judul, lalu meta. |
| v4 | Ketentuan kelas menjadi accordion | Apakah ringkasan lebih mudah dipindai daripada teks penuh. |
| v5 | Empty state berilustrasi | Apakah halaman kosong tetap terasa selesai. |
| v6 | Tombol dengan state loading | Apakah pengguna tahu pembayaran sedang diproses. |
| v7 | Kartu sisa pertemuan menjadi hero | Apakah informasi utama cukup kuat tanpa kartu lain. |
| v8 | Konfirmasi setelah daftar | Apakah umpan balik visual mengurangi keraguan setelah mendaftar. |
| v9 | Badge sisa tempat kontras tinggi | Apakah badge terbaca di atas tone kartu. |
| v10 | Detail kelas dengan CTA menempel | Apakah tombol menutupi ketentuan seperti desain lama. |

## Pemetaan Konsep ke Insight

|  |
| --- |
| ![](data:image/png;base64...) |

| **Predisposition** | **Insight** | **Opportunity** | **Concept** |
| --- | --- | --- | --- |
| PD2. Istilah “kuota” yang ambigu dan menu yang terlalu banyak di bagian atas membuat pengguna sulit menemukan informasi kuota dan bernavigasi, sehingga redesain perlu memperjelas terminologi dan menyederhanakan struktur navigasi. | **I1.** Karena 87,5% partisipan mengartikan "kuota" sebagai batas peserta kelas, kemungkinan pengguna otomatis memetakan kata "kuota" ke makna yang paling familiar dari konteks lain (kapasitas peserta) lantaran antarmuka tidak menyediakan konteks penjelas yang meluruskan maknanya, sebab hal ini terkait dengan do-goal “mengecek sisa kuota” dan be-goal “percaya diri mengatur kuota”, serta kebutuhan Competence (memahami informasi dengan benar tanpa salah tafsir). | O2. Istilah jatah kelas yang jelas, sehingga pengguna memahami sisa pertemuannya tanpa perlu dijelaskan orang lain. | C2 Sisa Pertemuan, Dijelaskan di Tempat |
| **I2.** Karena P1 baru memahami arti “kuota” setelah diberi penjelasan verbal oleh fasilitator, kemungkinan antarmuka mengandalkan recall atas istilah internal dan bukan recognition lewat penamaan yang akrab, sehingga pemahaman tidak dapat dicapai secara mandiri, sebab hal ini terkait dengan be-goal “merasa tenang dan percaya diri” dan kebutuhan Competence (tidak merasa bodoh saat memakai aplikasi). |
| **I3.** Karena pengguna lama maupun pengguna melek digital (P3, P5, P6) ikut salah mengartikan, kemungkinan istilah itu sendiri tidak self-explanatory, terlepas dari seberapa berpengalaman penggunanya, sebab hal ini terkait dengan do-goal “mengecek sisa kuota” dan kebutuhan Competence (istilah seharusnya dapat dipahami siapa pun, termasuk pengguna baru). |
| **I4.** Karena task melihat kuota mencatat misclick 32,8% dan durasi 43,8 detik meski akhirnya berhasil, kemungkinan pengguna menemukan informasi kuota lewat coba-coba di beberapa tempat dan bukan melalui jalur yang mudah diprediksi, sebab hal ini terkait dengan do-goal “mengecek sisa kuota”, motor-goal “mengetuk menu navigasi”, serta kebutuhan Autonomy (kendali atas jalur pencarian) dan Competence (efisiensi). | O1. Satu jalur navigasi yang bisa ditebak, sehingga sisa pertemuan dan riwayat transaksi ditemukan tanpa menjelajah seluruh aplikasi. | C1 Empat Tab, Satu Jalur |
| **I5.** Karena P2 mengeluhkan navigasi atas yang repot sementara P3 menyoroti fitur top-up yang muncul di dua lokasi (Profil dan tombol bawah), kemungkinan pengguna membawa mental model navigasi dari aplikasi lain (bottom navigation) dan mengharapkan satu jalur tunggal yang konsisten, sebab hal ini terkait dengan motor-goal “mengetuk menu navigasi” dan be-goal “percaya diri mengatur kuota dan pembayaran”, serta kebutuhan Autonomy (pilihan jalur yang jelas) dan Competence (navigasi tanpa usaha berlebih). |
| PD3. Tampilan visual yang lebih menarik, konsisten, dan responsif akan membuat pengalaman memesan kelas lebih menyenangkan dan mendorong pengguna kembali menggunakan Danta Yoga. | **I1.** Karena skor "Inovatif Design" paling rendah (4,0/7) di antara semua dimensi, kemungkinan tampilan dinilai tidak menawarkan kebaruan visual sehingga gagal membangun keterikatan emosional dengan pengguna, sebab hal ini terkait dengan be-goal “merasa senang dan ingin kembali memakai aplikasi” dan kebutuhan Stimulation (rangsangan/kebaruan) yang belum terpenuhi. | O3. Pengalaman visual yang berkesan tanpa meninggalkan pink, sehingga aplikasi terasa hidup, nyaman, dan terpercaya. | C3 Pink Bertingkat |
| **I3.** Karena P1 menyebut “terlalu polos” dan “kurang berwarna” sementara P2 menyebut “terlalu banyak teks”, kemungkinan pengguna merasakan kekurangan isyarat visual (ilustrasi, hierarki tipografi, kontras) sehingga halaman terasa berat dan monoton untuk dipindai, sebab hal ini terkait dengan be-goal “merasa nyaman saat memakai” dan kebutuhan Physical Thriving (kenyamanan visual) serta Stimulation. |
| **I4.** Karena gap antara dimensi pragmatik (5,9-6,3) dan hedonic (4,0 sampai 5,5) cukup lebar, kemungkinan usability yang baik belum otomatis menghasilkan pengalaman yang menyenangkan, sehingga pengguna memandang aplikasi sekadar sebagai alat fungsional dan tidak menemukan makna atau kenikmatan dalam menggunakannya, sebab hal ini terkait dengan be-goal “merasa senang dan ingin kembali memakai aplikasi” dan kebutuhan Self-actualization/Meaning serta Stimulation. |
| **I5.** Karena P3 mengaitkan tampilan yang tampak “bodoh” dengan hilangnya kepercayaan, sementara P5 justru mengapresiasi warna pink sebagai “adem”, kemungkinan pengguna memakai estetika sebagai isyarat kredibilitas (halo effect), terutama dalam konteks transaksi, dan warna pink brand sudah menjadi fondasi yang tepat sehingga yang dibutuhkan adalah variasi tone, sebab hal ini terkait dengan be-goal “merasa tenang, aman, dan percaya diri saat transaksi” dan kebutuhan Security serta Physical Thriving. |

***Catatan****: PD1 (fungsi inti sudah baik) tidak menjadi opportunity, melainkan Batasan. alur inti tidak diubah dan SUS tidak boleh turun di bawah 77,5. Nomor insight mengikuti Project 04.*

**C1 menjawab dua insight sekaligus.** I4 berbicara tentang jalur yang tidak bisa diprediksi, I5 tentang pola navigasi yang sudah dikenal. Bottom navigation mengubah keduanya tanpa menyentuh isi halaman. Efek yang diharapkan muncul pada angka, bukan pada komentar: misclick cek sisa pertemuan turun dan durasi memendek.

**C2 memindahkan penjelasan ke titik keputusan.** Selama ini penjelasan datang dari fasilitator atau dari halaman Pusat Bantuan yang jauh dari istilahnya. Konsep ini menaruh satu kalimat dan satu contoh angka tepat di bawah istilah, lalu mengulang kalimat yang sama di Pusat Bantuan dan Notifikasi. Dengan begitu pemahaman tidak bergantung pada ingatan.

**C3 menyasar penilaian emosional.** Skor pragmatik 6,0 menunjukkan aplikasi sudah dianggap jelas dan praktis. Yang rendah adalah **dimensi** hedonik, terutama Inovatif Design 4,0/7. Konsep ini tidak menjanjikan skor tertentu, tetapi mengubah bahan yang dinilai: tone, hierarki, ilustrasi, dan gerak ringan.

## Concept Test Plan

**Focus dan Scope Pengujian Konsep:**

**Sumber Data:** temuan Project 03 dan 04, kebutuhan psikologis (Competence, Autonomy, Stimulation, Physical Thriving), dan tiga goals pada Project 05.

**Focus pengujian:**

1. Apakah C1 menurunkan misclick dan durasi saat mencari sisa pertemuan, tanpa menambah beban visual pada layar kecil.
2. Apakah C2 membuat pengguna mengartikan “Kuota” dengan benar tanpa dijelaskan fasilitator.
3. Apakah C3 menaikkan skor Inovatif Design dan menyempitkan gap antara dimensi pragmatik dan hedonik.
4. Apakah ketiga konsep menjaga alur daftar kelas, top-up, dan pembatalan tetap di nilai semula, dengan SUS tidak turun di bawah 77,5.

**Scope pengujian:** target di bawah ini adalah rencana, bukan hasil. Angka baseline berasal dari pengujian 6 partisipan, kecuali 32,4% yang diambil dari pengujian awal sebagai pembanding tambahan.

**Rencana Pengambilan Data:**

|  |  |  |
| --- | --- | --- |
| Metode | Deskripsi Pelaksanaan | Data yang Ingin Diperoleh |
| Usability walkthrough dengan think-aloud | Sesi 25 menit bersama satu partisipan. Fasilitator membacakan skenario T1 sampai T6, partisipan mengerjakan sendiri sambil berbicara. Layar dan suara direkam. Fasilitator tidak menjelaskan istilah selama task berlangsung. | Success rate per task, misclick, durasi, jalur klik, titik berhenti, dan kutipan alasan. |
| Comprehension check | Setelah task selesai, partisipan ditanya “Apa arti Sisa Pertemuan?” dan “Apa bedanya dengan sisa tempat?” sebelum fasilitator memberi penjelasan apa pun. | Jawaban benar atau salah, alasan jawaban, dan istilah yang dipakai partisipan sendiri. |
| Kuesioner SUS | Sepuluh item skala 1 sampai 5, diisi setelah seluruh task. | Skor SUS 0 sampai 100 untuk dibandingkan dengan 77,5 dan patokan 68. |
| Semantic differential | Lima dimensi skala 1 sampai 7: Kejelasan, Kepraktisan, Prediktif, Ketertarikan, Inovatif Design. | Skor per dimensi untuk melihat gap pragmatik dan hedonik. |
| Wawancara singkat | Sepuluh menit setelah kuesioner. Pertanyaan tentang bagian yang paling membantu, bagian yang membingungkan, dan kesediaan memakai aplikasi lagi. | Alasan di balik angka dan kalimat yang bisa dikutip di laporan. |

Rundown sesi 60 menit: pembukaan 5 menit, walkthrough dan think-aloud 25 menit, comprehension check 5 menit, SUS dan semantic differential 10 menit, wawancara 10 menit, penutupan 5 menit.

Hal yang perlu dijaga saat pengambilan data:

* Partisipan memakai perangkat dan jenis browser yang sama seperti pengujian sebelumnya, agar perbandingan tetap apple-to-apple.
* Fasilitator yang sama memandu semua sesi, dengan naskah pembuka yang dibacakan, bukan diimprovisasi.
* Prototipe diuji sampai semua tombol berfungsi. Dead-end pada tombol daftar harus hilang sebelum sesi dimulai.
* Rekaman layar disimpan dengan kode partisipan, bukan nama asli.
* Jawaban comprehension check dicatat sebelum fasilitator menjelaskan, supaya bantuan tidak mengubah hasil.

**Kriteria Partisipan:**

|  |  |  |
| --- | --- | --- |
| Kriteria Partisipan | Be-Goal Terkait | Do-Goal Terkait |
| Ibu rumah tangga 30 sampai 50 tahun, literasi digital menengah, 1 sampai 2 orang pengguna baru | Menjadi pengguna yang percaya diri mengatur kuota dan pembayaran | Mengecek sisa pertemuan, melakukan top-up, membatalkan kelas |
| Mahasiswa 18 sampai 23 tahun, terbiasa aplikasi modern, 1 sampai 2 orang pengguna lama | Menjadi pengguna yang mahir dan mandiri | Mendaftar kelas, melihat riwayat transaksi, mengelola pertemuan |
| Remaja 16 sampai 18 tahun, peka visual, 2 orang | Menjadi pengguna yang nyaman dan yakin dengan produk | Mencari kelas, mendaftar dengan izin orang tua, melihat jadwal |

**Alat Ukur dan Metrics:**

|  |  |  |
| --- | --- | --- |
| Alat Ukur | Metric/Dimensi yang Diukur | Alasan Pemilihan (kaitkan ke target Project 05) |
| Maze atau prototipe terukur | Success rate, misclick, durasi per task | Satu-satunya alat yang punya pembanding langsung dari pengujian sebelumnya, sehingga perubahan C1 bisa dibaca sebagai angka. |
| SUS 10 item | Skor 0 sampai 100 | Menjaga guardrail PD1. SUS 77,8 tidak boleh turun, dan patokan industri 68 tetap dipakai sebagai garis bawah. |
| Semantic differential | Kejelasan, Kepraktisan, Prediktif, Ketertarikan, Inovatif Design (1 sampai 7) | Mengukur klaim C3 secara langsung. Tanpa alat ini, perbaikan visual hanya bisa dinilai dengan selera. |
| Pertanyaan pemahaman | Jawaban benar atau salah, alasan, istilah yang dipakai | Menguji C2 tanpa bergantung pada penjelasan fasilitator, sesuai temuan PD2-I2. |
| Think-aloud dan wawancara | Kutipan, titik ragu, jalur klik | Menjelaskan mengapa angka berubah, dan menangkap masalah yang tidak terlihat di metrik. |
| Maze atau prototipe terukur | Success rate, misclick, durasi per task | Satu-satunya alat yang punya pembanding langsung dari pengujian sebelumnya, sehingga perubahan C1 bisa dibaca sebagai angka. |

### Aktivitas/Kontribusi Masing-masing Anggota

|  |  |  |  |
| --- | --- | --- | --- |
| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| 103022400003 | Rifky Muhammad Prayudhi | Tomorrow’s Narrative (Step 1), ide konsep (Step 2), Konsep 2 (Step 5), kriteria partisipan (Concept Test Plan) | 25 |
| 103022400073 | Muhamad Naufal Nabillansyah | Asumsi (Step 1), ide konsep (Step 2), pemilihan konsep (Step 3 dan 4), pemetaan konsep ke insight, alat ukur (Concept Test Plan) | 25 |
| 103022430015 | Aruna Jannu Rezasyah | Bagian desain lama (Step 1), ide konsep (Step 2), Konsep 3 (Step 5), focus dan scope (Concept Test Plan) | 25 |
| 103022400114 | Joanne Agnesia Nempung | Design challenge (Step 1), ide konsep (Step 2), Konsep 1 (Step 5), rencana pengambilan data (Concept Test Plan) | 25 |
