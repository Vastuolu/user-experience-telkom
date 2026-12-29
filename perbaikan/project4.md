**Project 04 — Insight Statements & Design Opportunities**

## Insight Tiap Predisposition

##### Predisposition 1: Fungsi inti Danta Yoga (daftar kelas, top-up, dan pembatalan) sudah mudah digunakan, sehingga redesain difokuskan meningkatkan kualitas pengalaman, bukan mengubah alur utama.

|  |  |  |
| --- | --- | --- |
| **No.** | **Observation Statement** | **Sumber Data** |
| 1.1 | Seluruh 8 partisipan berhasil melakukan top-up kuota dengan success rate 100% dan skor opinion 5,0/5 (100% rated 5), dengan misclick 35,5% dan durasi 35,6 detik. | Maze Data (Task 4) |
| 1.2 | Seluruh 8 partisipan mengecek kelas yang sudah dibooking dalam rata-rata 12,3 detik dengan skor 5,0/5 dan misclick 18,5%, alur tercepat sekaligus benchmark. | Maze Data (Task 1) |
| 1.3 | Seluruh partisipan berhasil mengecek riwayat transaksi (100%, skor 4,9/5), namun P2 menyatakan "saya bingung cari kemana". | Maze Data (Task 3), Kuesioner P2 |
| 1.4 | Task mendaftar kelas menjadi satu-satunya task dengan success rate di bawah 100% (87,5%); P3 abandon setelah halaman "Daftar" dead-end ("Tidak ada tombol eksekusi"), yang menandakan masalah prototipe dan bukan konsep alur. | Maze Data (Task 2), Transkrip & Kuesioner P3 |
| 1.5 | Rata-rata SUS 77,8 (di atas patokan 68) dengan rentang lebar 65,0 sampai 95,0, dan P2, P6, serta P7 berada di bawah 68. | Kuesioner SUS |
| 1.6 | Dimensi pragmatik semantic differential konsisten tinggi (Kejelasan 5,9, Kepraktisan 6,0, Prediktif 6,3). | Kuesioner Semantic Differential |

##### Insight Statement

|  |  |  |  |
| --- | --- | --- | --- |
| **No.** | **Insight Statement** | **Be-/Do-/Motor-Goals Terkait** | **Universal Psychological Need Terkait** |
| I1 | Karena pengecekan jadwal berhasil 100% dengan skor sempurna 5,0/5 dan waktu tercepat (12,3 detik), sementara top-up juga unggul pada kepuasan (5,0/5) meski misclick-nya 35,5%, kemungkinan pengguna sudah memiliki mental model yang matang dan berulang pada alur transaksi inti, sehingga yang mereka harapkan lebih pada konsistensi kualitas di seluruh aplikasi daripada perubahan alur, sebab hal ini terkait dengan do-goal "top-up dan melihat jadwal" dan motor-goal "memilih paket, metode bayar, dan memindai QRIS", serta kebutuhan Competence (merasa mampu menyelesaikan transaksi tanpa hambatan). | Do-goal: top-up & melihat jadwal. Motor-goal: memilih paket/metode bayar, memindai QRIS. | Competence, Security |
| I2 | Karena task riwayat transaksi berhasil 100% tetapi P2 tetap "bingung cari kemana", kemungkinan keberhasilan pengguna lebih ditopang oleh penjelajahan (trial-and-error) daripada pemahaman struktur menu, sebab hal ini terkait dengan do-goal "mengecek sisa kuota dan riwayat" dan be-goal "percaya diri mengatur kuota", serta kebutuhan Competence (mampu menemukan tanpa usaha berlebih) dan Autonomy (merasa memegang kendali atas alurnya sendiri). | Do-goal: mengecek riwayat & sisa kuota. Be-goal: percaya diri mengatur kuota. | Competence, Autonomy |
| I3 | Karena satu-satunya kegagalan task (booking, 87,5%) berasal dari dead-end pada prototipe, kemungkinan konsep alur pendaftaran kelas sudah sesuai harapan pengguna sehingga redesain tidak perlu menyentuh alur itu, sebab hal ini terkait dengan do-goal "mendaftar kelas" dan motor-goal "menekan tombol Daftar", serta kebutuhan Competence (rasa berhasil menyelesaikan pendaftaran). | Do-goal: mendaftar kelas. Motor-goal: menekan tombol Daftar. | Competence |
| I4 | Karena skor SUS bervariasi lebar (65,0 sampai 95,0) dengan 3 dari 8 partisipan di bawah 68, kemungkinan rasa mahir (fluency) belum merata dan bergantung pada latar belakang segmen, sehingga sebagian pengguna masih merasa perlu usaha ekstra untuk menguasai aplikasi, sebab hal ini terkait dengan be-goal "percaya diri mengatur kuota dan pembayaran", serta kebutuhan Competence dan Autonomy (tidak bergantung pada bantuan orang lain). | Be-goal: percaya diri mengatur kuota & pembayaran. | Competence, Autonomy |
| I5 | Karena dimensi pragmatik tinggi (5,9 sampai 6,3) sementara dimensi hedonic jauh lebih rendah, kemungkinan pengguna menilai aplikasi berfungsi baik secara kognitif tetapi tidak memperoleh dorongan emosional untuk kembali memakainya, sebab hal ini terkait dengan be-goal "merasa tenang dan senang saat memakai", serta kebutuhan Stimulation (rangsangan/kebaruan) yang belum terpenuhi meski fungsionalitas sudah aman. | Be-goal: merasa tenang/nyaman saat memakai. | Stimulation |

##### Predisposition 2: Istilah "kuota" yang ambigu dan menu yang terlalu banyak di bagian atas membuat pengguna sulit menemukan informasi kuota dan bernavigasi, sehingga redesain perlu memperjelas terminologi dan menyederhanakan struktur navigasi.

|  |  |  |
| --- | --- | --- |
| **No.** | **Observation Statement** | **Sumber Data** |
| 2.1 | 7 dari 8 partisipan (87,5%) mengartikan "kuota kelas" sebagai "batas jumlah peserta dalam satu kelas", bukan jatah pertemuan milik pengguna; hanya P3 yang menjawab benar di kuesioner, dan pemahaman P3 pun tidak stabil karena di wawancara pembuka ia sempat menjawab "pembatasan jumlah aplikan yang boleh ikut". | Kuesioner & Transkrip (semua partisipan) |
| 2.2 | P1 memahami istilah dengan tebak-menebak ("Kuota di aplikasi ini, batas jumlah. Oh, atau ini nggak sih?") dan baru paham arti yang dimaksud setelah diberi penjelasan/konteks. | Transkrip P1 (Maze & Wawancara Akhiran) |
| 2.3 | Pengguna lama (P3, IRT) dan pengguna melek digital (P4 yang di transkrip menjelaskan interpretasinya bergeser dua kali; P5 "batas member untuk kelas"; P6 "Kota yang berkelas?"; P7 dan P8 keduanya "batas jumlah peserta dalam satu kelas") juga salah mengartikan istilah ini. | Transkrip P3, P4, P5, P6, dan Kuesioner P7, P8 |
| 2.4 | Task melihat kuota memiliki misclick rate 32,8% dan durasi rata-rata 43,8 detik, salah satu yang tertinggi dan terlama meskipun success rate 100%. | Maze Data (Task 5) |
| 2.5 | P2 (IRT) mengeluhkan navigasi atas: "cukup repot kalau harus tekan tombol yang di atas buat pindah-pindah". | Kuesioner P2 |
| 2.6 | P3 menilai fitur top-up di halaman Profil dan di tombol bawah saling redundant. | Kuesioner P3 |

##### Insight Statement

|  |  |  |  |
| --- | --- | --- | --- |
| No | Insight Statement | Be-/Do-/Motor-Goals Terkait | Universal Psychological Need Terkait |
| I1 | Karena 87,5% partisipan mengartikan "kuota" sebagai batas peserta kelas, kemungkinan pengguna otomatis memetakan kata "kuota" ke makna yang paling familiar dari konteks lain (kapasitas peserta) lantaran antarmuka tidak menyediakan konteks penjelas yang meluruskan maknanya, sebab hal ini terkait dengan do-goal "mengecek sisa kuota" dan be-goal "percaya diri mengatur kuota", serta kebutuhan Competence (memahami informasi dengan benar tanpa salah tafsir). | Do-goal: mengecek sisa kuota. Be-goal: percaya diri mengatur kuota. | Competence, Autonomy |
| I2 | Karena P1 baru memahami arti "kuota" setelah diberi penjelasan verbal oleh fasilitator, kemungkinan antarmuka mengandalkan recall atas istilah internal dan bukan recognition lewat penamaan yang akrab, sehingga pemahaman tidak dapat dicapai secara mandiri, sebab hal ini terkait dengan be-goal "merasa tenang dan percaya diri" dan kebutuhan Competence (tidak merasa bodoh saat memakai aplikasi). | Be-goal: percaya diri saat mengatur kuota. | Competence |
| I3 | Karena pengguna lama maupun pengguna melek digital (P3, P4, P5, P6, P7, P8) ikut salah mengartikan, kemungkinan istilah itu sendiri tidak self-explanatory, terlepas dari seberapa berpengalaman penggunanya, sebab hal ini terkait dengan do-goal "mengecek sisa kuota" dan kebutuhan Competence (istilah seharusnya dapat dipahami siapa pun, termasuk pengguna baru). | Do-goal: mengecek sisa kuota. | Competence |
| I4 | Karena task melihat kuota mencatat misclick 32,8% dan durasi 43,8 detik meski akhirnya berhasil, kemungkinan pengguna menemukan informasi kuota lewat coba-coba di beberapa tempat dan bukan melalui jalur yang mudah diprediksi, sebab hal ini terkait dengan do-goal "mengecek sisa kuota", motor-goal "mengetuk menu navigasi", serta kebutuhan Autonomy (kendali atas jalur pencarian) dan Competence (efisiensi). | Do-goal: mengecek sisa kuota. Motor-goal: mengetuk menu navigasi/Profil. | Autonomy, Competence |
| I5 | Karena P2 mengeluhkan navigasi atas yang repot sementara P3 menyoroti fitur top-up yang muncul di dua lokasi (Profil dan tombol bawah), kemungkinan pengguna membawa mental model navigasi dari aplikasi lain (bottom navigation) dan mengharapkan satu jalur tunggal yang konsisten, sebab hal ini terkait dengan motor-goal "mengetuk menu navigasi" dan be-goal "percaya diri mengatur kuota dan pembayaran", serta kebutuhan Autonomy (pilihan jalur yang jelas) dan Competence (navigasi tanpa usaha berlebih). | Motor-goal: mengetuk menu navigasi/Profil. Be-goal: percaya diri mengatur kuota. | Autonomy, Competence |

##### Predisposition 3: Tampilan visual yang lebih menarik, konsisten, dan responsif akan membuat pengalaman memesan kelas lebih menyenangkan dan mendorong pengguna kembali menggunakan Danta Yoga.

| **No.** | **Observation Statement** | **Sumber Data** |
| --- | --- | --- |
| 3.1 | Dimensi "Inovatif Design" memperoleh skor terendah pada semantic differential, rata-rata hanya 4,0/7, dengan P4 memberi 1/7 dan P2 memberi 2/7. | Kuesioner Semantic Differential |
| 3.2 | P4 memberi skor Ketertarikan 1/7 dan menyebut "Terlalu membosankan, cari UI design yang cocok buat target audience tapi tetap bagus". | Kuesioner P4 |
| 3.3 | P1 menyebut tampilan "Bagus, tapi terlalu polos" dan "Kurang berwarna aja", serta menyarankan adanya logo dan elemen warna tambahan. | Transkrip Wawancara Akhiran P1 |
| 3.4 | P2 menyebut tampilan "terlalu banyak teks". | Kuesioner P2 |
| 3.5 | P5 menyebut "Warnanya adem" dan memberi Ketertarikan 7/7. | Kuesioner & Transkrip P5 |
| 3.6 | Terdapat gap antara dimensi pragmatik (5,9 sampai 6,3/7) dan hedonic (Ketertarikan 5,1, Kesan 5,5, Inovatif 4,0). | Kuesioner Semantic Differential |
| 3.7 | P3 mengaitkan tampilan dengan kepercayaan: "Kalau aplikasinya aja udah kayak bodoh, ya kita nggak percaya lah. Look smart, look kayak bisa dipercaya gitu." | Kuesioner P3 |

##### Insight Statement

| **No.** | **Insight Statement** | **Be-/Do-/Motor-Goals Terkait** | **Universal Psychological**  **Need Terkait** |
| --- | --- | --- | --- |
| I1 | Karena skor "Inovatif Design" paling rendah (4,0/7) di antara semua dimensi, kemungkinan tampilan dinilai tidak menawarkan kebaruan visual sehingga gagal membangun keterikatan emosional dengan pengguna, sebab hal ini terkait dengan be-goal "merasa senang dan ingin kembali memakai aplikasi" dan kebutuhan Stimulation (rangsangan/kebaruan) yang belum terpenuhi. | Be-goal: merasa senang & ingin kembali. | Stimulation |
| I2 | Karena P4 (mahasiswa melek digital) memberi 1/7 untuk Ketertarikan dan menilai tampilan "terlalu membosankan", kemungkinan segmen dengan eksposur aplikasi modern yang tinggi membandingkan Danta Yoga dengan standar visual aplikasi lain, sehingga produk ini terasa kurang meyakinkan bagi mereka, sebab hal ini terkait dengan be-goal "merasa memakai produk yang meyakinkan" dan kebutuhan Stimulation serta Popularity/Influence (kesan produk yang mutakhir dan layak dibanggakan). | Be-goal: merasa memakai produk meyakinkan. | Stimulation, Popularity/Influence |
| I3 | Karena P1 menyebut "terlalu polos" dan "kurang berwarna" sementara P2 menyebut "terlalu banyak teks", kemungkinan pengguna merasakan kekurangan isyarat visual (ilustrasi, hierarki tipografi, kontras) sehingga halaman terasa berat dan monoton untuk dipindai, sebab hal ini terkait dengan be-goal "merasa nyaman saat memakai" dan kebutuhan Physical Thriving (kenyamanan visual) serta Stimulation. | Be-goal: merasa nyaman saat memakai. | Physical Thriving, Stimulation |
| I4 | Karena gap antara dimensi pragmatik (5,9-6,3) dan hedonic (4,0 sampai 5,5) cukup lebar, kemungkinan usability yang baik belum otomatis menghasilkan pengalaman yang menyenangkan, sehingga pengguna memandang aplikasi sekadar sebagai alat fungsional dan tidak menemukan makna atau kenikmatan dalam menggunakannya, sebab hal ini terkait dengan be-goal "merasa senang dan ingin kembali memakai aplikasi" dan kebutuhan Self-actualization/Meaning serta Stimulation. | Be-goal: merasa senang & ingin kembali. | Self-actualization/  Meaning, Stimulation |
| I5 | Karena P3 mengaitkan tampilan yang tampak "bodoh" dengan hilangnya kepercayaan, sementara P5 justru mengapresiasi warna pink sebagai "adem", kemungkinan pengguna memakai estetika sebagai isyarat kredibilitas (halo effect), terutama dalam konteks transaksi, dan warna pink brand sudah menjadi fondasi yang tepat sehingga yang dibutuhkan adalah variasi tone, sebab hal ini terkait dengan be-goal "merasa tenang, aman, dan percaya diri saat transaksi" dan kebutuhan Security serta Physical Thriving. | Be-goal: merasa tenang, aman & percaya diri saat transaksi. | Security, Physical Thriving |

## Rangkuman Insight & Problem Space

**Statement Insight Menyeluruh (kesimpulan lintas-Predisposition):**

Hasil riset menunjukkan bahwa aplikasi Danta Yoga telah mampu mendukung kebutuhan fungsional pengguna, tetapi pengalaman pengguna belum sepenuhnya memberikan rasa percaya diri, kenyamanan, dan ketertarikan untuk menggunakannya kembali. Hal ini terlihat dari rata-rata skor SUS sebesar 77,8 dan keberhasilan tinggi pada sebagian besar task, tetapi 87,5% partisipan masih salah mengartikan istilah "kuota kelas" sebagai batas jumlah peserta, bukan jumlah sesi kelas yang dimiliki pengguna. Selain itu, struktur navigasi yang kurang konsisten membuat pengguna membutuhkan waktu dan percobaan lebih banyak untuk menemukan informasi kuota dan riwayat transaksi. Dari sisi visual, skor inovasi desain yang hanya 4,0/7 menunjukkan bahwa aplikasi dinilai cukup fungsional, tetapi belum cukup menarik dan berkesan. Riset juga menemukan kurangnya transparansi feedback mengenai konsekuensi pembatalan kelas, terlihat dari 62,5% partisipan (5 dari 8) yang menjawab "hangus" atau tidak tahu, padahal aturannya pertemuan dikembalikan.

Dengan demikian, peluang redesain terletak pada peningkatan kejelasan informasi, kemudahan menemukan fitur, daya tarik visual, serta transparansi status dan konsekuensi tindakan, tanpa mengubah alur utama yang sudah berjalan baik. Perbaikan ini diharapkan dapat meningkatkan rasa mampu (Competence), kendali pengguna (Autonomy), keamanan (Security), dan ketertarikan (Stimulation) dalam menggunakan aplikasi Danta Yoga.

#### Problem Space

|  |  |  |  |
| --- | --- | --- | --- |
| No | Problem Space | Insight/Predisposition Yang Mendasari | Bagian Desain Lama yang Terkait |
| 1 | Kejelasan terminologi dan informasi kuota - Pengguna kesulitan memahami makna kuota sebagai jumlah sesi kelas yang dimiliki, sehingga membutuhkan penjelasan tambahan untuk memahami informasi tersebut dengan benar. | PD2 Insight I1, I2, I3, I4 | Penamaan menu kuota, halaman informasi kuota, dan tampilan sisa sesi kelas. |
| 2 | Kemudahan menemukan fitur dan konsistensi navigasi - Pengguna membutuhkan waktu dan percobaan lebih banyak untuk menemukan kuota dan riwayat transaksi karena struktur navigasi kurang sesuai dengan ekspektasi mereka dan terdapat fitur yang berulang di beberapa lokasi. | PD2  Insight I4, I5 | Struktur menu navigasi atas, menu Profil, navigasi bawah, serta akses ke kuota dan riwayat transaksi. |
| 3 | Kualitas visual dan hierarki informasi - Tampilan yang terlalu polos, monoton, dan didominasi teks membuat aplikasi kurang menarik serta menyulitkan pengguna memindai informasi dengan nyaman. | PD3  Insight I1, I3, I4 | Palet warna, kontras, tipografi, tata letak konten, dan elemen visual pada halaman aplikasi. |
| 4 | Persepsi kredibilitas dan rasa aman pengguna - Pengguna dapat menjadikan kualitas visual sebagai petunjuk untuk menilai kredibilitas aplikasi, terutama ketika melakukan transaksi. Tampilan yang kurang meyakinkan berpotensi mengurangi kepercayaan mereka. | PD3  Insight I5 | Tampilan halaman top-up, informasi transaksi, dan konsistensi visual antarmuka. |
| 5 | Konsistensi pengalaman pada fungsi yang sudah berjalan baik - Meskipun fungsi inti relatif mudah digunakan, variasi skor SUS menunjukkan bahwa pengalaman belum konsisten bagi semua pengguna dan beberapa hambatan masih muncul pada navigasi serta interaksi. | PD1 Insight I2, I3, I4 | Alur pendaftaran kelas, akses fitur berulang, interaksi tombol Profil, dan konsistensi komponen antarmuka. |

## Design Opportunities (Jobs-to-be-Done)

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| No. | Jobs-to-be-Done Statement | Be-/Do-/Motor-Goal Terkait | Psychological Need Terkait | Problem Space Terkait |
| 1. | Ketika melakukan top-up dan melihat jadwal, saya ingin pola interaksi dan respons diseluruh aplikasi konsisten, sehingga saya bisa menyelesaikan aktivitas tanpa hambatan. | **Do-goal:** Melakukan top-up dan melihat jadwal.  **Motor-goal:** Memilih paket, metode pembayaran, dan memindai QRIS.  **Be-goal:** Menjadi pengguna yang merasa kompeten dan percaya diri saat bertransaksi. | Competence: Pengguna merasa mampu menyelesaikan transaksi secara mandiri dan tanpa hambatan. | Konsistensi pengalaman pada fungsi yang sudah berjalan baik. |
| 2. | Ketika ingin melihat riwayat transaksi, saya ingin menemukan informasi tersebut melalui navigasi yang jelas dan mudah dipahami, sehingga saya bisa menyelesaikan satu aktivitas tanpa perlu menjelajah seluruh aplikasi. | **Do-goal:** Mengecek sisa kuota dan riwayat transaksi.  **Motor-goal:** Memilih menu riwayat, membuka detail transaksi, dan memeriksa informasi kuota.  Be-goal: Menjadi pengguna yang percaya diri dalam mengelola kuota. | Competence: Pengguna dapat menemukan informasi dengan mudah tanpa usaha berlebih.    Autonomy: Pengguna merasa memiliki kendali atas navigasi dan proses pencarian informasi. | Kemudahan menemukan fitur dan konsistensi navigasi. |
| 3. | Ketika ingin mendaftar sebuah kelas, saya ingin alur pendaftaran hingga transaksi jelas, sehingga saya bisa memesan dan mendapatkan konfirmasi keberhasilan pesanan. | **Do-goal:** Mendaftar kelas.  **Motor-goal:** Menekan tombol Daftar dan melanjutkan langkah pendaftaran hingga selesai.  **Be-goal:** Menjadi pengguna yang yakin bahwa proses pendaftarannya berhasil. | Competence: Pengguna merasakan keberhasilan dan memahami bahwa tindakannya telah menghasilkan keluaran yang diharapkan. | Konsistensi pengalaman pada fungsi yang sudah berjalan baik (alur pendaftaran dan umpan baliknya). |
| 4. | Ketika menggunakan aplikasi dan menghadapi fitur yang belum familiar, saya ingin mendapatkan petunjuk dan umpan balik yang mudah dipahami, sehingga saya bisa memahami aplikasi dengan bertahap dan tidak bergantung pada bantuan orang lain. | **Do-goal:** Mengelola kuota dan menyelesaikan pembayaran.  **Motor-goal:** Menavigasi menu, memahami instruksi, mengisi informasi, dan menyelesaikan transaksi.  **Be-goal:** Menjadi pengguna yang mahir dan mandiri dalam menggunakan aplikasi. | Competence: Pengguna merasa mampu memahami dan mengoperasikan aplikasi.  Autonomy: Pengguna mampu menyelesaikan tugas tanpa selalu membutuhkan bantuan eksternal. | Kejelasan terminologi dan informasi kuota. |
| 5. | Ketika melakukan transaksi atau mengelola kuota dalam aktivitas sehari-hari, saya ingin memiliki kesan dan pengalaman yang menyenangkan, sehingga saya bisa merasa nyaman untuk menggunakan aplikasinya kembali. | **Do-goal**: Melakukan transaksi dan mengelola kuota secara rutin.  **Motor-goal:** Berinteraksi dengan elemen antarmuka, menyelesaikan transaksi, dan melihat umpan balik keberhasilan.  **Be-goal:** Menjadi pengguna yang merasa nyaman, senang, dan terhubung dengan pengalaman penggunaan aplikasi. | Stimulation: Pengguna memperoleh pengalaman yang menarik, variasi, dan kebaruan tanpa mengorbankan kemudahan penggunaan | Kualitas visual dan hierarki informasi; Persepsi kredibilitas dan rasa aman pengguna. |

### Aktivitas/Kontribusi Masing-masing Anggota

|  |  |  |  |
| --- | --- | --- | --- |
| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| 103022400003 | Rifky Muhammad Prayudhi | Revisi Project 3 dan dukungan pengumpulan data tambahan P7–P8 sehingga data lengkap menjadi 8 partisipan | 25 |
| 103022400073 | Muhamad Naufal Nabillansyah | Insight untuk setiap Predisposition | 25 |
| 103022400114 | Joanne Agnesia Nempung | Jobs-to-be-Done | 25 |
| 103022430015 | Aruna Jannu Rezasyah | Insight & Problem Space | 25 |
