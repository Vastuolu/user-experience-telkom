**Project 05 — Design Opportunities, Value/Be-Goals & Design Principles**

## Value / Be-Goals Menyeluruh

*Sebelum menentukan opportunity per masalah, rumuskan dulu Value/Be-Goals menyeluruh yang ingin disasar redesain ini secara keseluruhan (nilai besar apa yang ingin dirasakan pengguna setelah redesain (mis. "pengguna merasa percaya diri dan tidak ragu saat bertransaksi")).*

**Value / Be-Goals Menyeluruh (Redesain):**

Redesain Danta Yoga bertujuan membuat pengguna merasa percaya diri, tenang, dan memegang kendali saat mengelola pertemuan kelas dan pembayaran, serta merasa senang dan yakin dengan produk sehingga ingin kembali memakainya. Nilai ini diturunkan dari *be-goal* pengguna, yaitu menjadi pengguna yang mahir dan mandiri, percaya diri mengatur kuota dan pembayaran, serta merasa nyaman, senang, dan yakin saat memakai aplikasi. *Be-goal* tersebut dicapai lewat *do-goal* mengecek sisa kuota dan riwayat transaksi, mengelola kuota, melakukan top-up, serta melakukan transaksi secara rutin. *Do-goal* ini dijalankan melalui *motor-goal* mengetuk menu navigasi, memahami instruksi dan istilah, memilih paket dan metode bayar, serta melihat umpan balik keberhasilan.

Riset Project 04 menunjukkan bahwa fungsi inti sudah baik (SUS 77,8), tetapi pengalaman belum mendukung *be-goal* tersebut. Pengguna menemukan riwayat dan sisa kuota lewat coba-coba (misclick sisa kuota 32,8%, durasi 43,8 detik), sebanyak 87,5% partisipan salah mengartikan "kuota" sebagai batas peserta kelas, dan skor *Inovatif Design* hanya 4,0/7. Gap yang lebar antara dimensi pragmatik (5,9 sampai 6,3) dan hedonik (4,0 sampai 5,5) menunjukkan bahwa aplikasi dinilai berfungsi baik secara kognitif, tetapi belum memberi dorongan emosional dan rasa yakin untuk dipakai kembali.

Kesenjangan ini terkait dengan empat kebutuhan psikologis universal. Autonomy (memegang kendali atas jalur navigasi) dan Competence (mampu memahami istilah dan menyelesaikan aktivitas tanpa bantuan orang lain) menjadi fokus untuk kemudahan menemukan fitur dan kejelasan istilah. Stimulation (pengalaman yang segar dan berkesan) serta Physical Thriving (kenyamanan dan rasa yakin saat memindai tampilan) menjadi fokus untuk kualitas visual dan keterikatan emosional.

Kebutuhan tersebut dirumuskan dalam tiga *Jobs-to-be-Done*. Pertama, ketika ingin melihat riwayat transaksi, pengguna ingin menemukannya lewat navigasi yang jelas tanpa menjelajah seluruh aplikasi. Kedua, ketika menghadapi fitur yang belum familiar, pengguna ingin petunjuk dan umpan balik yang mudah dipahami agar belajar bertahap tanpa bergantung pada orang lain. Ketiga, ketika bertransaksi atau mengelola kuota, pengguna ingin kesan dan pengalaman yang menyenangkan sehingga nyaman memakai aplikasi kembali.

## Design Opportunities (Jobs-to-be-Done)

*Dari seluruh Design Opportunities yang telah Anda hasilkan di Project 04, pilih minimum 2 opportunity terbaik untuk dikembangkan lebih lanjut. Anda boleh menyalin ulang JTBD statement-nya di sini (tidak perlu membuat JTBD baru), lalu jelaskan alasan pemilihannya.*

#### Opportunity 1

**JTBD Statement:**

Ketika ingin melihat riwayat transaksi, saya ingin menemukan informasi tersebut melalui navigasi yang jelas dan mudah dipahami, sehingga saya bisa menyelesaikan satu aktivitas tanpa perlu menjelajah seluruh aplikasi.

**Alasan Pemilihan (tekankan Value/Be-Goals yang disasar):**

* **Fakta/Latar Belakang Masalah:**

Task riwayat transaksi berhasil 100% tetapi P2 tetap "bingung cari kemana", kemungkinan keberhasilan pengguna lebih ditopang oleh penjelajahan (trial-and-error). Hal tersebut memengaruhi nilai dimensi pragmatik semantic differential yang tetap tinggi (Kejelasan 5,9, Kepraktisan 6,0, Prediktif 6,3), sementara pengguna tidak memperoleh dorongan emosional untuk kembali memakainya.

* **Alasan:**

Tidak adanya tombol navigasi utama membuat pengguna harus menjelajahi halaman satu per satu untuk menemukan menu yang diinginkan. Kondisi ini membuka peluang untuk menghadirkan *bottom navigation bar* agar pengguna dapat menemukan fitur secara langsung, sehingga keberhasilan tugas terasa lancar dan menyenangkan.

**Bagian Desain Lama yang Disasar:**

Berdasarkan alasan pemilihan tersebut, kami memperbaiki halaman Homepage dengan penambahan *bottom navigation bar*.

**Target Peningkatan yang Diharapkan (mis. kenaikan skor SUS item tertentu, atau indikator lainnya):**

Dari permasalahan tersebut, kami berharap bisa memenuhi kebutuhan Autonomy dan Competence sehingga pengguna merasa nyaman ketika menggunakan aplikasi serta meningkatkan kemudahan bernavigasi untuk melihat beranda, jadwal kelas, melakukan pemesanan kelas, riwayat transaksi, dan profile.

#### Opportunity 2

**JTBD Statement:**

Ketika menggunakan aplikasi dan menghadapi fitur yang belum familiar, saya ingin mendapatkan petunjuk dan umpan balik yang mudah dipahami, sehingga saya bisa memahami aplikasi dengan bertahap dan tidak bergantung pada bantuan orang lain.

**Alasan Pemilihan (tekankan Value/Be-Goals yang disasar):**

* **Fakta/Latar Belakang Masalah:**

Sebanyak 7 dari 8 partisipan mengartikan "kuota kelas" sebagai "batas jumlah peserta dalam satu kelas", bukan jatah pertemuan milik pengguna. Hal tersebut mengakibatkan 87,5% partisipan belum memahami maksud aplikasi dengan baik.

* **Alasan:**

Kurangnya sosialisasi dan ambiguitas pemilihan kata membuat pengetahuan pengguna salah arti terhadap jadwalnya sendiri. Kondisi ini membuka peluang untuk menghadirkan *onboarding* bagi pengguna baru dan fitur informasi pada istilah "kuota" di aplikasi.

**Bagian Desain Lama yang Disasar:**

Berdasarkan alasan pemilihan tersebut, kami menyasari halaman Profile, Riwayat Transaksi, Notifikasi, Pusat Bantuan(Pembatalan Kelas, Pendaftaran Kelas, Pembayaran dan Top Up), dan Daftar Kelas.

**Target Peningkatan yang Diharapkan (mis. kenaikan skor SUS item tertentu, atau indikator lainnya):**

Perbaikan diharapkan bisa meningkatkan nilai kebutuhan Competence, yaitu rasa tenang dan percaya diri dalam penyelesaian aktivitas, serta membuat pengguna dapat memahami "kuota" sebagai jatah pertemuan pengguna secara mandiri.

#### Opportunity 3

**JTBD Statement:**

Ketika melakukan transaksi atau mengelola kuota dalam aktivitas sehari-hari, saya ingin memiliki kesan dan pengalaman yang menyenangkan, sehingga saya bisa merasa nyaman untuk menggunakan aplikasinya kembali.

**Alasan Pemilihan (tekankan Value/Be-Goals yang disasar):**

* **Fakta/Latar Belakang Masalah:**

Dimensi "Inovatif Design" memperoleh skor terendah pada semantic differential dengan rata-rata hanya 4,0/7, karena dinilai tidak menawarkan kebaruan visual sehingga gagal membangun keterikatan emosional. Gap yang cukup lebar antara dimensi pragmatik (5,9-6,3) dan hedonik (4,0 sampai 5,5) menunjukkan bahwa usability yang baik belum otomatis menghasilkan pengalaman yang menyenangkan, sehingga aplikasi dipandang sekadar alat fungsional.

* **Alasan:**

Masalah ini membuka peluang untuk memperbaiki desain melalui inovasi kebaruan visual serta pengalaman pengguna yang lebih baik untuk membangun keterikatan emosial. Rendahnya skor ini membuktikan kurang nyamannya aplikasi untuk digunakan berulang.

**Bagian Desain Lama yang Disasar:**

Berdasarkan alasan pemilihan tersebut, kami mengubah dan mereview kembali semua halaman.

**Target Peningkatan yang Diharapkan (mis. kenaikan skor SUS item tertentu, atau indikator lainnya):**

Perbaikan diharapkan bisa meningkatkan skor "Inovatif Design" dan memperkecil gap dimensi pragmatic & hedonic merasa senang & ingin kembali serta merasa yakin dengan produk.

## PRInCiPleS Diagram

*Kaitkan design opportunities diatas dengan Predisposition dan Insight Statement. Sampaikan dalam bentuk PRInCiPleS diagram: Predisposition → Insight → Opportunity.*

![PRInCiPleS Diagram](../gambar/principles-diagram.png)

| **Predisposition** | **Insight** | **Opportunity** |
| --- | --- | --- |
| PD2. Istilah "kuota" yang ambigu dan menu yang terlalu banyak di bagian atas membuat pengguna sulit menemukan informasi kuota dan bernavigasi, sehingga redesain perlu memperjelas terminologi dan menyederhanakan struktur navigasi. | **I1.** Karena 87,5% partisipan mengartikan "kuota" sebagai batas peserta kelas, kemungkinan pengguna otomatis memetakan kata "kuota" ke makna yang paling familiar dari konteks lain (kapasitas peserta) lantaran antarmuka tidak menyediakan konteks penjelas yang meluruskan maknanya, sebab hal ini terkait dengan do-goal "mengecek sisa kuota" dan be-goal "percaya diri mengatur kuota", serta kebutuhan Competence (memahami informasi dengan benar tanpa salah tafsir). | O2. Istilah jatah kelas yang jelas, sehingga pengguna memahami Tiket Kelas miliknya tanpa perlu dijelaskan orang lain. |
|  | **I2.** Karena P1 baru memahami arti "kuota" setelah diberi penjelasan verbal oleh fasilitator, kemungkinan antarmuka mengandalkan recall atas istilah internal dan bukan recognition lewat penamaan yang akrab, sehingga pemahaman tidak dapat dicapai secara mandiri, sebab hal ini terkait dengan be-goal "merasa tenang dan percaya diri" dan kebutuhan Competence (tidak merasa bodoh saat memakai aplikasi). |  |
|  | **I3.** Karena pengguna lama maupun pengguna melek digital (P3, P4, P5, P6, P7, P8) ikut salah mengartikan, kemungkinan istilah itu sendiri tidak self-explanatory, terlepas dari seberapa berpengalaman penggunanya, sebab hal ini terkait dengan do-goal "mengecek sisa kuota" dan kebutuhan Competence (istilah seharusnya dapat dipahami siapa pun, termasuk pengguna baru). |  |
|  | **I4.** Karena task melihat kuota mencatat misclick 32,8% dan durasi 43,8 detik meski akhirnya berhasil, kemungkinan pengguna menemukan informasi kuota lewat coba-coba di beberapa tempat dan bukan melalui jalur yang mudah diprediksi, sebab hal ini terkait dengan do-goal "mengecek sisa kuota", motor-goal "mengetuk menu navigasi", serta kebutuhan Autonomy (kendali atas jalur pencarian) dan Competence (efisiensi). | O1. Satu jalur navigasi yang bisa ditebak, sehingga Tiket Kelas dan riwayat transaksi ditemukan tanpa menjelajah seluruh aplikasi. |
|  | **I5.** Karena P2 mengeluhkan navigasi atas yang repot sementara P3 menyoroti fitur top-up yang muncul di dua lokasi (Profil dan tombol bawah), kemungkinan pengguna membawa mental model navigasi dari aplikasi lain (bottom navigation) dan mengharapkan satu jalur tunggal yang konsisten, sebab hal ini terkait dengan motor-goal "mengetuk menu navigasi" dan be-goal "percaya diri mengatur kuota dan pembayaran", serta kebutuhan Autonomy (pilihan jalur yang jelas) dan Competence (navigasi tanpa usaha berlebih). |  |
| PD3. Tampilan visual yang lebih menarik, konsisten, dan responsif akan membuat pengalaman memesan kelas lebih menyenangkan dan mendorong pengguna kembali menggunakan Danta Yoga. | **I1.** Karena skor "Inovatif Design" paling rendah (4,0/7) di antara semua dimensi, kemungkinan tampilan dinilai tidak menawarkan kebaruan visual sehingga gagal membangun keterikatan emosional dengan pengguna, sebab hal ini terkait dengan be-goal "merasa senang dan ingin kembali memakai aplikasi" dan kebutuhan Stimulation (rangsangan/kebaruan) yang belum terpenuhi. | O3. Pengalaman visual yang berkesan tanpa meninggalkan pink, sehingga aplikasi terasa hidup, nyaman, dan terpercaya. |
|  | **I3.** Karena P1 menyebut "terlalu polos" dan "kurang berwarna" sementara P2 menyebut "terlalu banyak teks", kemungkinan pengguna merasakan kekurangan isyarat visual (ilustrasi, hierarki tipografi, kontras) sehingga halaman terasa berat dan monoton untuk dipindai, sebab hal ini terkait dengan be-goal "merasa nyaman saat memakai" dan kebutuhan Physical Thriving (kenyamanan visual) serta Stimulation. |  |
|  | **I4.** Karena gap antara dimensi pragmatik (5,9-6,3) dan hedonic (4,0 sampai 5,5) cukup lebar, kemungkinan usability yang baik belum otomatis menghasilkan pengalaman yang menyenangkan, sehingga pengguna memandang aplikasi sekadar sebagai alat fungsional dan tidak menemukan makna atau kenikmatan dalam menggunakannya, sebab hal ini terkait dengan be-goal "merasa senang dan ingin kembali memakai aplikasi" dan kebutuhan Self-actualization/Meaning serta Stimulation. |  |
|  | **I5.** Karena P3 mengaitkan tampilan yang tampak "bodoh" dengan hilangnya kepercayaan, sementara P5 justru mengapresiasi warna pink sebagai "adem", kemungkinan pengguna memakai estetika sebagai isyarat kredibilitas (halo effect), terutama dalam konteks transaksi, dan warna pink brand sudah menjadi fondasi yang tepat sehingga yang dibutuhkan adalah variasi tone, sebab hal ini terkait dengan be-goal "merasa tenang, aman, dan percaya diri saat transaksi" dan kebutuhan Security serta Physical Thriving. |  |

Catatan:

* **PD1** (fungsi inti sudah baik) tidak menjadi opportunity, melainkan batasan: alur inti tidak diubah dan SUS tidak boleh turun di bawah 77,8.
* Nomor insight mengikuti Project 04. I2 dipakai di O2 (pemahaman istilah hanya tercapai setelah dijelaskan); I4 terkait dua problem space dan dipetakan ke O1 karena menyangkut jalur pencarian.

### Tomorrow's Narrative & Design Principles per Opportunity

#### Opportunity 1

**Tomorrow’s Narrative:**

Saat pengguna ingin melihat riwayat transaksi atau mengecek Tiket Kelas, mereka menemukannya lewat satu jalur navigasi yang jelas dan mudah ditebak, misalnya di navigasi bawah seperti aplikasi lain yang sudah akrab, tanpa menu ganda dan tanpa membuka beberapa halaman dulu. Dalam satu atau dua ketukan mereka sudah sampai di informasi yang dicari, lalu menyelesaikan aktivitasnya tanpa menjelajah seluruh aplikasi.

**Design Principle:**

**DP1.1 Satu jalur yang bisa ditebak.** Aplikasi Danta Yoga harus menawarkan satu jalur navigasi utama yang konsisten dan bisa diprediksi dari halaman mana pun, tanpa menu ganda dan tanpa membuka beberapa halaman dulu, sehingga pengguna menyelesaikan aktivitasnya tanpa menjelajah seluruh aplikasi. (kebutuhan Autonomy dan Competence)

**DP1.2 Satu tempat yang bisa ditebak.** Aplikasi Danta Yoga harus menawarkan satu lokasi informasi Tiket Kelas yang dapat diprediksi dan mudah dijangkau dari navigasi utama sesuai pola aplikasi yang sudah akrab, tanpa jalur ganda, serta menampilkannya kembali saat pengguna mendaftar, membatalkan, atau top-up, sehingga pengguna tidak perlu menjelajah dan tetap merasa memegang kendali. (kebutuhan Autonomy dan Competence)

#### Opportunity 2

**Tomorrow’s Narrative:**

Saat pengguna baru pertama kali membuka Danta Yoga, aplikasi tidak langsung menjejali mereka dengan panduan panjang. Sambil memakai aplikasi, mereka diperkenalkan pada satu hal setiap kali hal itu relevan. Pertama bahwa satu kelas yang diikuti memakai satu Tiket Kelas, lalu bahwa "Sisa tempat" di kartu kelas berbeda dari "Tiket Kelas" milik mereka sendiri, dan bahwa top-up hanya menambah Tiket Kelas, bukan menambah kursi di kelas. Setiap petunjuk singkat bisa ditutup atau dilewati, tidak muncul lagi setelah dibaca, dan tidak menghalangi langkah berikutnya.

Ketika pengguna menemukan istilah yang belum jelas di halaman lain, penjelasannya ada tepat di samping istilah itu, tanda tanya kecil di sebelah "Tiket Kelas: 6" membuka dua baris penjelasan beserta contoh angka, sedangkan di Pusat Bantuan aturan pembatalan dan pendaftaran dijelaskan dengan kalimat pendek dan contoh. Isi Pusat Bantuan dan Notifikasi memakai kata yang sama seperti di seluruh aplikasi, sehingga jawaban tidak berubah saat dicari di tempat berbeda. Setelah beberapa kali memakai aplikasi, petunjuk itu berhenti muncul dengan sendirinya. Pengguna baru pun tidak perlu menebak arti istilah yang dibacanya, dan bisa menyelesaikan pendaftaran pertamanya sendiri tanpa bertanya ke admin.

**Design Principle:**

**DP2.1 Belajar sambil jalan.** Aplikasi Danta Yoga harus menawarkan pengenalan istilah dan alur satu per satu tepat saat pertama kali relevan, bukan menumpuk panduan di awal, dengan setiap petunjuk bisa dilewati dan tidak muncul lagi setelah dipahami, sehingga pengguna baru memahami aplikasi secara bertahap tanpa merasa dibanjiri. (kebutuhan Competence)

**DP2.2 Penjelasan selalu satu ketukan dari istilahnya.** Aplikasi Danta Yoga harus menawarkan penjelasan singkat yang dapat dibuka tepat di samping istilah yang berpotensi disalahartikan, ditulis dengan kata yang biasa dipakai pengguna sehari-hari dan disertai contoh angka, serta memakai kalimat yang sama di Pusat Bantuan dan Notifikasi, sehingga pengguna tidak perlu menebak atau bertanya ke admin. (kebutuhan Competence dan Autonomy)

#### Opportunity 3

**Tomorrow’s Narrative:**

Saat pengguna melakukan transaksi atau mengelola pertemuan dalam aktivitas sehari-hari, mereka melihat tampilan yang tetap berwarna pink khas Danta Yoga tetapi lebih hidup: tone pink yang bervariasi untuk membedakan judul, kartu, dan tombol aksi, ilustrasi ringan di halaman yang kosong, serta hierarki huruf yang membuat informasi penting terbaca sekilas. Ketentuan kelas yang panjang diringkas menjadi poin-poin pendek yang bisa dibuka bila ingin membaca selengkapnya, jadi halaman tidak lagi terasa penuh teks.

Setelah berhasil mendaftar kelas atau membayar top-up, muncul animasi singkat yang ceria dan konfirmasi yang jelas, sehingga transaksi terasa aman dan menyenangkan. Mahasiswa yang terbiasa dengan aplikasi modern merasa aplikasi ini rapi dan bisa dipercaya, sedangkan ibu rumah tangga merasa nyaman melihatnya. Pengguna merasa senang memakainya, sehingga mau membuka Danta Yoga lagi pada pertemuan berikutnya.

**Design Principle:**

**DP3.1 Pink yang hidup.** Aplikasi Danta Yoga harus menawarkan tampilan yang tetap berwarna pink khas brand tetapi lebih hidup lewat variasi tone, kontras, ilustrasi, dan gerak ringan pada momen penting misalnya setelah berhasil mendaftar kelas, sehingga pengalaman terasa segar dan berkesan, bukan sekadar berfungsi. (kebutuhan Stimulation)

**DP3.2 Sekali pandang, terpercaya.** Aplikasi Danta Yoga harus menawarkan hierarki tipografi dan tata letak yang jelas dengan teks seperlunya, informasi panjang diringkas atau dilipat, sehingga halaman nyaman dipindai dan tampil rapi serta meyakinkan, terutama saat pengguna bertransaksi. (Physical Thriving)

### Design Critique terhadap Desain Lama

| Bagian Desain Lama (layar/elemen) | Design Principle yang Relevan | Catatan Kritik (bagaimana desain lama melanggar/belum memenuhi prinsip) |
| --- | --- | --- |
| Halaman Profil: kartu "Kuota: 0 Pertemuan" dan tombol Topup | DP2.2 Penjelasan selalu satu ketukan dari istilahnya | Dua istilah ("Kuota" dan "Pertemuan") bersanding tanpa penjelasan, sehingga pengguna harus menebak maknanya. Di pengujian, 87,5% partisipan mengartikan "kuota" sebagai batas jumlah peserta, dan P1 baru paham setelah dijelaskan fasilitator. |
| Daftar Kelas: kartu kelas ("1 Kuota", "Sisa untuk 16 orang", "Kelas sudah penuh") | DP2.2 Penjelasan selalu satu ketukan dari istilahnya | Kata "kuota" dipakai untuk jatah yang terpakai per kelas, sementara kapasitas peserta ditulis dengan kata lain di kartu yang sama tanpa pembeda visual. Dua makna bertemu di satu tempat, sehingga pemetaan "kuota = kapasitas peserta" mudah terjadi. |
| Pilih Paket (top-up): "Top-up kuota untuk 10 sesi" | DP2.2 Penjelasan selalu satu ketukan dari istilahnya | Hal yang sama disebut "kuota" di kartu kelas, "pertemuan" di Profil, dan "sesi" di paket. Tiga istilah untuk satu hal membuat pengguna tidak yakin bahwa semuanya merujuk ke jatah yang sama. |
| Alur pertama kali membuka aplikasi: tidak ada pengenalan bertahap istilah dan alur | DP2.1 Belajar sambil jalan | Pengguna baru harus menebak arti "kuota" dan istilah lain sendirian; tidak ada petunjuk singkat yang muncul tepat saat pertama relevan dan dapat ditutup atau dilewati. |
| Penjelasan istilah dan aturan batal hanya ada di Pusat Bantuan, jauh dari titik keputusan | DP2.2 Penjelasan selalu satu ketukan dari istilahnya | Tidak ada penjelasan singkat di samping istilah "kuota" dan aturan batal H-2 pukul 11.00 tidak muncul saat pengguna mendaftar atau membatalkan. |
| Letak informasi Tiket Kelas dan top-up (Beranda, Profil, navigasi) | DP1.2 Satu tempat yang bisa ditebak | Tiket Kelas hanya terlihat di Profil dan tidak muncul di Beranda, sedangkan top-up ada di Profil sekaligus di tombol bawah (P3 menilainya redundant). Task melihat kuota mencatat misclick 32,8% dan durasi 43,8 detik meski berhasil 100%, dan P2 menyebut navigasi atas repot, sehingga pengguna menemukan informasi lewat coba-coba. |
| Alur Batalkan Kelas: tombol Batalkan dan dialog konfirmasi | DP1.2 Satu tempat yang bisa ditebak | Dialog konfirmasi hanya menanyakan yakin atau tidak. Aturan pembatalan (maksimal H-2 pukul 11.00, tiket dikembalikan) hanya ada di halaman Pusat Bantuan, bukan di titik keputusan, sehingga pengguna tidak melihat dampak ke sisa Tiket Kelasnya saat membatalkan. |
| Beranda: banner promo, teks, dan galeri | DP3.1 Pink yang hidup | Banner promo bernuansa merah-hitam tidak selaras dengan palet pink brand, teks "Lorem ipsum" masih tampil, dan tidak ada ilustrasi atau variasi tone sebagai pendukung. Ini sejalan dengan komentar P1 ("terlalu polos", "kurang berwarna"), P4 ("terlalu membosankan"), P8 ("terlalu simpel"), dan skor Inovatif 4,0/7. |
| Halaman Syarat & Ketentuan, Pusat Bantuan, dan Detail Kelas (daftar ketentuan) | DP3.2 Sekali pandang, terpercaya | Sepuluh butir ketentuan ditampilkan sebagai teks penuh tanpa ringkasan atau hierarki, dan di Detail Kelas tombol "Daftar" menutupi bagian bawah daftar. Halaman sulit dipindai, sesuai komentar P2 ("terlalu banyak teks"). |

### Aktivitas/Kontribusi Masing-masing Anggota

|  |  |  |  |
| --- | --- | --- | --- |
| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| 103022400003 | Rifky Muhammad Prayudhi | Value/Be-Goals menyeluruh, Opportunity 1 dan Design Principle DP1.1-DP1.2, review seluruh bagian | 25 |
| 103022400073 | Muhamad Naufal Nabillansyah | Fakta/latar belakang dan target peningkatan Opportunity 1 dan 2, pembaruan angka ke 8 partisipan | 25 |
| 103022400114 | Joanne Agnesia Nempung | PRInCiPleS diagram dan tabel, Design Principle DP2.1-DP2.2 | 25 |
| 103022430015 | Aruna Jannu Rezasyah | Opportunity 3, Tomorrow's Narrative dan Design Principle DP3.1-DP3.2, Design Critique | 25 |
