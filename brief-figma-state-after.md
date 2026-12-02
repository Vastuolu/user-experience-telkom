# Danta Yoga Studio: Brief Perancangan Figma + Konteks Lengkap Project 01-08

> Dokumen ini satu paket untuk perancangan visual **State After** Project 08 di Figma. Bagian 1 adalah brief yang harus diikuti. Bagian 2 sampai 9 memuat isi `project1.md` sampai `project8.md` apa adanya sebagai bukti dan konteks desain. Kalau ada perbedaan angka atau keputusan antara Bagian 1 dan dokumen lama, **Bagian 1 dan `project8.md` yang berlaku**, karena memuat keputusan terbaru hasil concept test (18 November 2026).

---

## Bagian 1. Brief perancangan (WAJIB DIIKUTI)

### 1.1 Tugas

Buat rangkaian frame aplikasi ponsel Danta Yoga (hi-fi, 360 x 800 px per frame) yang menampilkan **State After** dari empat poin rekomendasi Project 08 (PR01 sampai PR04). Hasil akhirnya dipakai sebagai gambar lampiran bagian "State After" pada `project8.md`, jadi tiap poin rekomendasi harus punya minimal satu frame sebagai bukti perubahannya. Ekspor frame menjadi PNG per nomor di daftar 1.4.

### 1.2 Ringkasan produk

Danta Yoga Studio adalah aplikasi pemesanan kelas yoga: pengguna melihat sisa tiket kelasnya, mendaftar kelas, membatalkan kelas, melakukan top-up, dan melihat riwayat transaksi. Konsep final adalah gabungan tiga konsep teruji di Project 07 yang dikombinasikan jadi satu sistem: navigasi lima tab (C1 refined), istilah "Tiket Kelas" dengan penjelasan berlapis (C2 refined), dan gaya visual Pink Bertingkat yang bersih (C3 refined). Penggunanya dua segmen utama: ibu rumah tangga 30-50 tahun dan mahasiswa 18-23 tahun.

### 1.3 Keputusan visual dan bahasa yang mengikat

| Elemen | Keputusan | Sumber |
| --- | --- | --- |
| Latar halaman | blush polos `#FBF0F4`, tanpa pola titik | project8, PR03 |
| Kartu hero | deep rose `#9E2A55`, teks putih | project8, PR03 |
| Tone rose menengah | satu tone tambahan di antara blush dan deep rose, untuk kartu biasa dan aksen | PR03 menyebut tiga tone tanpa nilai hex; pilih satu nilai di antara dua hex di atas, jangan menambah warna lain |
| Kontras teks | minimal 4,5:1 | project8, PR03 |
| Target sentuh | minimal 48 dp (44 pt) untuk tiap elemen navigasi dan tombol | project8, PR01 |
| Penanda tab aktif | pil pink dengan label teks, bukan garis bawah, bukan ikon tanpa tulisan | project7 soal 16 dan project8 PR01 |
| Istilah jatah kelas | "Tiket Kelas" (istilah final, keputusan D9) | project8, PR02 |
| Istilah kapasitas kelas | "Sisa tempat: N kursi", dipisah tegas dari tiket pengguna | project8, PR02 |
| Kata "kuota" | tidak dipakai di layar mana pun | project8, PR02 |
| Ilustrasi | ilustrasi garis seperlunya saja (empty state, layar konfirmasi); kartu kelas memakai foto suasana studio | project8, PR03 |
| Hierarki tulisan | tiga tingkat: judul halaman, judul kartu, meta kecil | project7 v3 lolos 6-2 |
| Navigasi bawah | 5 tab: Beranda, Kelas, Jadwal, Riwayat, Profil | project8, PR01 |

Microcopy wajib sama persis dengan kutipan berikut (dari `project8.md`, jangan diedit ulang):

* Judul kartu: "TIKET KELAS KAMU: 6 tiket aktif"
* Penjelasan di kartu: "1 kelas = 1 tiket, bisa ikut 6 kelas"
* Keterangan paket: "Sistem paket tanpa langganan bulanan"
* Kapasitas kelas: "Sisa tempat: 16 kursi"
* Konfirmasi daftar: "1 tiket dipesan, sisa 5 tiket" dengan subteks "Tiket terpakai saat kelas dimulai. Batal maks. H-2 pukul 11.00: tiket kembali."
* State nol: "0 tiket aktif", lalu "Tiket habis. Top up untuk mulai booking kelas lagi." dan tombol "Top Up Sekarang"
* Empty state Jadwal Saya: "Belum ada jadwal kelas" dengan tombol "Cari Kelas"
* Tombol saat pembayaran: "Memproses pembayaran..." dalam keadaan nonaktif, disertai catatan bahwa bukti transaksi otomatis tersimpan di tab Riwayat
* Layar konfirmasi: tombol "Lihat Jadwal Saya"
* Tab Riwayat: filter "Kelas Diikuti" dan "Top Up", tombol "Pesan Lagi dgn Coach Ini" pada kelas yang pernah diikuti, tautan bukti pembayaran QRIS

### 1.4 Daftar frame yang harus dibuat

Nama frame mengikuti kode di kolom pertama supaya mudah dicocokkan saat ekspor.

| Kode frame | Poin | Isi frame |
| --- | --- | --- |
| PR01-A1 | PR01 | Beranda dengan bottom navigation 5 tab (Beranda, Kelas, Jadwal, Riwayat, Profil), tab aktif Beranda berpil pink berlabel teks, tanpa badge angka di tab Profil, tanpa tombol Top Up mengambang. Kartu hero Tiket Kelas memuat satu pintu Top Up di dalam kartu |
| PR01-A2 | PR01 | Tab Riwayat: dua filter ("Kelas Diikuti" dan "Top Up"), daftar kelas yang pernah diikuti dengan tombol "Pesan Lagi dgn Coach Ini", dan tautan bukti pembayaran QRIS |
| PR02-B1 | PR02 | Detail kartu Tiket Kelas: judul + ikon ? kecil + kalimat permanen berisi contoh angka + satu baris info sistem paket. Tanpa bar progres, tanpa tampilan dua kolom |
| PR02-B2 | PR02 | Detail Kelas: baris "Sisa tempat: 16 kursi" beserta catatan kecil pembedanya, ketentuan kelas dalam akordeon, tombol Daftar menempel di bawah layar |
| PR02-B3 | PR02 | Bottom sheet yang muncul saat ikon ? diketuk: rincian istilah dengan bahasa yang sama seperti kartu dan Pusat Bantuan |
| PR02-B4 | PR02 | Coach mark sekali muncul di kunjungan pertama: satu kalimat pendek di atas kartu Tiket Kelas dengan tombol "Mengerti" |
| PR02-B5 | PR02 | Pusat Bantuan tiga poin: aturan tiket, aturan sisa tempat, dan aturan batal H-2 pukul 11.00 |
| PR03-C1 | PR03 | Beranda penuh dengan latar blush polos, kartu hero deep rose, foto suasana studio di kartu kelas, hierarki tulisan tiga tingkat. Bisa satu frame bareng PR01-A1 kalau sudah memenuhi |
| PR03-C2 | PR03 | Detail Kelas dengan foto suasana studio di bagian atas, badge sisa tempat kontras tinggi, jarak antarelemen yang lega |
| PR04-D1 | PR04 | State nol: kartu hero menampilkan "0 tiket aktif" dengan warna peringatan yang jelas, teks "Tiket habis. Top up untuk mulai booking kelas lagi.", tombol "Top Up Sekarang" |
| PR04-D2 | PR04 | Empty state Jadwal Saya: ilustrasi garis yoga ringan, kalimat "Belum ada jadwal kelas", tombol "Cari Kelas" |
| PR04-D3 | PR04 | Detail tombol pembayaran saat memproses: nonaktif bertuliskan "Memproses pembayaran..." disertai catatan bukti transaksi di tab Riwayat |
| PR04-D4 | PR04 | Layar konfirmasi pascadaftar: ikon centang hijau kontras tinggi, detail kelas, kotak status "1 tiket dipesan, sisa 5 tiket" lengkap dengan aturan batal, tombol "Lihat Jadwal Saya" |

### 1.5 Aturan yang tidak boleh dilanggar

* Alur inti (daftar kelas, top-up, batal) tidak diubah. Yang berubah hanya tampilan, istilah, dan penjelasannya.
* Semua tombol yang digambar harus punya fungsi nyata yang disebut di brief ini. Jangan menambah tombol atau menu dekoratif.
* Jangan memakai kata "kuota" di layar mana pun.
* Jangan membuat angka statistik, testimoni, logo partner, rating toko, atau klaim apa pun yang tidak ada di dokumen ini.
* Foto suasana studio yang asli belum tersedia. Gunakan placeholder kosong berlabel `[FOTO STUDIO ASLI]` daripada mengarang foto orang atau ruangan.
* Angka pada layar (6 tiket aktif, 16 kursi, sisa 5 tiket) adalah contoh tampilan. Pakai yang sama di semua frame agar konsisten.
* Status dan pesan selalu memakai gabungan warna, ikon atau bentuk, dan teks. Jangan mengandalkan warna saja.
* Setiap layar yang memuat data wajib punya tiga keadaan yang terlihat jelas di frame tersendiri bila relevan: normal, kosong (empty state), dan sedang memproses atau gagal.

### 1.6 Referensi visual yang tersedia di folder ini

* Sketsa konsep yang diuji (sebelum perbaikan): `gambar/project6_concept_01.png` (C1), `gambar/project6_concept_04.png` (C2), `gambar/project6_concept_08.png` (C3)
* Lembar 10 panel variasi per konsep: `gambar/project6_variasi_1.png` sampai `gambar/project6_variasi_3.png`, potongan per panel di `gambar/variasi/c1/v1.png` sampai `gambar/variasi/c3/v10.png`
* Tangkapan layar desain lama sebagai pembanding: `gambar/versi-lama/profil.png`, `gambar/versi-lama/homepage.png`

Catatan penomoran butir: `project7.md` memakai penomoran Google Form (1-55) untuk merujuk soal pengujian; pemetaannya ada di `Gform/PEMETAAN-NOMOR-BUTIR.md`. Tidak perlu dipakai untuk mendesain, cukup tahu saat membaca temuan.

---
---

## Bagian 2. Project 01 (isi `project1.md`, apa adanya)

---
---
**Project 01 — Baseline & Predispositions**

### Rekap Skor UAT Lama

|  |  |  |  |
| --- | --- | --- | --- |
| Rata-rata Skor UAT | Kategori | Item Terlemah (jika ada) | Temuan Pendukung |
| 4,84/5 (Skala Opini) | Mendekati “Sangat Mudah” | Scenario 1 - menemukan halaman kuota kelas: 4,6/5 | Task melihat kuota memiliki **misclick rate 47,1%** dan **completion time 98,7 detik,** menunjukkan adanya hambatan pada discoverability/navigasi |

### Analisis Arah Predisposition

* [ ] Arah Perbaikan Usability [?] Arah Elevate [ ] Arah Extend [ ] Arah Scale/Pivot Strategis

### Alasan Pemilihan Arah Predisposition

Arah Elevate dipilih karena hasil UAT menunjukkan bahwa usability dasar produk sudah tergolong baik, dengan rata-rata opinion scale kemudahan penggunaan sebesar 4,84/5 dan seluruh task memiliki success rate 100%. Namun, tingginya misclick rate dan completion time pada task tertentu menunjukkan masih terdapat kekurangan pada aspek discoverability dan navigasi. Juga masih terdapat beberapa peluang peningkatan pada pengalaman pengguna, terutama dalam menemukan informasi kuota dan jadwal, memahami terminologi, serta konsistensi dan daya tarik visual. Oleh karena itu, redesign diarahkan bukan untuk mengubah fungsi utama produk secara keseluruhan, tetapi untuk meningkatkan kualitas pengalaman dan memperjelas interaksi pada bagian yang masih menimbulkan kebingungan.

### Predisposition Statement

|  |  |
| --- | --- |
| No. | Predisposition Statement |
| 1 | Kami meyakini bahwa fungsi inti Danta Yoga (daftar kelas, top-up, dan pembatalan) sudah mudah digunakan, sehingga redesain difokuskan meningkatkan kualitas pengalaman, bukan mengubah alur utama. |
| 2 | Kami meyakini bahwa istilah "kuota" yang ambigu dan menu yang terlalu banyak di bagian atas membuat pengguna, terutama pengguna baru, sulit menemukan informasi kuota dan bernavigasi, sehingga redesain perlu memperjelas terminologi dan menyederhanakan struktur navigasi. |
| 3 | Kami meyakini bahwa tampilan visual yang lebih menarik, konsisten, dan responsif akan membuat pengalaman memesan kelas lebih menyenangkan dan mendorong pengguna untuk kembali menggunakan Danta Yoga. |

### Experience Model Produk Sebelumnya

|  |  |
| --- | --- |
| Pragmatic Quality | Hedonic Quality |
| Pengguna salah mengartikan istilah “kuota”. | Kesalahan aksi akibat istilah yang ambigu membuat pengguna merasa tidak kompeten. |
| Pengguna membutuhkan 90.7 detik untuk menemukan jumlah kuota. | Ketidakjelasan lokasi fitur membuat penyelesaian *task* terasa berat dan membosankan. |
| Tidak memiliki navigation bar antar halaman fitur utama. | Ekspolarsi aplikasi terasa membingungkan karena tidak ada navigation bar antar halaman fitur utama. |
| Tidak ada konfirmasi setelah pembatalan kuota. | Pengguna merasa tidak aman dan cemas terkait keberhasilan aksi. |

### Peta Klasifikasi Masalah/Peluang Redesain

|  |  |
| --- | --- |
| Kategori Masalah/Peluang | Contoh Temuan Terkait |
| Terminologi & Kejelasan Istilah (Masalah) | Responden menyebut istilah “kuota” ambigu. Responded mengira istilah “kuota” merujuk pada jumlah maksimal peserta kelas, padahal maksudnya jatah pertemuan milik user. Tugas menemukan halaman kuota kelas juga jadi item dengan skor terendah (4,6 dengan 1 dari 5 responden memberi skor 3). |
| Navigasi & Struktur Menu (Masalah) | Pengguna baru dinilai agak sulit bernavigasi, dan responden menyarankan login/sign up diletakkan di posisi yang lazim. Ada juga komentar bahwa menu di bagian atas terlalu banyak dan bisa disesuaikan lagi. Menemukan halaman kelas yang sudah dibooking mendapat skor rata-rata 4.7/5, dengan 2 dari 7 responden memberi skor 4. |
| Daya Tarik Visual & Emosional (Peluang) | Warna pink adalah identitas brand Danta Yoga dan dipertahankan. Responden menilai warnanya nyaman dan tidak menabrak, tetapi ada satu komentar bahwa pemilihan warnanya masih kurang menarik. Peluangnya ada pada pengolahan visual di dalam palet brand seperti variasi tone, kontras, ilustrasi, tipografi, dan mikro-interaksi, bukan mengganti warna. |
| Responsivitas & Umpan Balik Sistem (Masalah) | Seorang responden menyebut tombol profile terasa lag terus saat diklik. |
| Konsistensi Antarmuka (Masalah) | Dari inspeksi desain Figma, istilah “Kuota”, “Top up”, dan “Topup” bercampur, nominal notifikasi “kuota +4” tidak sinkron dengan riwayat “Kuota +6”, dan label BNI di pilihan Virtual Account tertulis “Bank Rakyat Indonesia”. |

### Aktivitas/Kontribusi Masing-masing Anggota

|  |  |  |  |
| --- | --- | --- | --- |
| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| 103022400003 | Rifky Muhammad Prayudhi | Analisis Predisposition Statement & Klarifikasi Masalah/Peluang Redesign | 25% |
| 10302240007 | Muhamad Naufal Nabillansyah | Analisis Predisposition | 25% |
| 103022400114 | Joanne Agnesia Nempung | Experience Model Produk | 25% |
| 103022430015 | Aruna Jannu Rezasyah | Rekapitulasi Skor UAT berdasarkan hasil Maze | 25% |


---

## Bagian 3. Project 02 (isi `project2.md`, apa adanya)

---

**Project 02 — Problem Framing dan Design Research Plan**

### Problem Framing Statement

**Template***: "[Segmen pengguna] mengalami [masalah/hambatan] ketika [konteks penggunaan], yang berdampak pada [konsekuensi/akibat]. Redesain ini berfokus pada [ruang lingkup yang akan digarap], di luar [hal yang sengaja tidak diubah]."*

**Contoh***: "Pengguna baru (first-time user) mengalami kebingungan navigasi ketika mencari menu riwayat transaksi, yang berdampak pada waktu penyelesaian task yang lama dan skor SUS rendah pada item navigasi. Redesain ini berfokus pada penataan ulang information architecture menu utama, di luar sistem pembayaran yang sudah terintegrasi."*

1. Pengguna baru Danta Yoga mengalami kebingungan memahami istilah "kuota" ketika mencari tahu sisa kuota kelas mereka (ada yang mengira kuota adalah batas jumlah peserta kelas, bukan jatah pertemuan miliknya), yang berdampak pada informasi yang mudah salah dipahami dan skor terendah di baseline untuk halaman kuota (4,6/5, dimana 1 dari 10 responden memberi skor 3). Redesain ini berfokus pada penyeragaman istilah dan cara informasi kuota ditampilkan, di luar alur top-up dan pembayaran yang sudah berjalan baik (skor 5,0/5).
2. Pengguna baru mengalami kesulitan bernavigasi ketika pertama kali membuka aplikasi dan mencari login/sign up serta menu yang mereka butuhkan, karena letak login/sign up belum sesuai pola yang sudah akrab dan menu di bagian atas dirasa terlalu banyak, yang berdampak pada lamanya mereka beradaptasi dan kesan aplikasi yang kurang ramah bagi pendatang baru. Redesain ini berfokus pada penataan ulang struktur navigasi dan posisi pintu masuk login/sign up, di luar fitur daftar dan batal kelas yang sudah mudah dipakai (skor 5,0 dan 4,9).
3. Pengguna yang rutin memakai aplikasi mengalami hambatan kecil ketika mencari kelas yang sudah dibooking dan memakai tombol profil, karena akses ke Jadwal Saya, riwayat, dan kuota ada di beberapa tempat (navigasi bawah dan halaman Profil) serta tombol profil terasa nge-leg, yang berdampak pada skor 4,7/5 untuk menemukan kelas yang sudah dibooking dan pemakaian yang tidak semulus fitur lain. Redesain ini berfokus pada penyederhanaan jalur ke Jadwal Saya, riwayat, dan kuota serta respons interaksi yang lebih cepat, di luar fitur pembatalan kelas dan pembelian paket yang tidak diubah.
4. Pengguna Danta Yoga mengalami pengalaman visual yang kurang berkesan ketika memesan kelas, karena tampilan yang sudah sederhana dan nyaman dinilai masih kurang menarik dalam pengolahan warnanya, yang berdampak pada aplikasi yang terasa berfungsi tetapi belum membuat orang senang atau ingin kembali memakainya. Redesain ini berfokus pada penguatan sisi hedonic (variasi tone, kontras, tipografi, ilustrasi, dan mikro-interaksi) di dalam palet pink brand, di luar logo dan warna utama brand yang tetap dipertahankan.

### Design Research Plan

#### Tujuan

Lewat riset ini kami ingin tahu bagaimana Yogi, baik yang baru maupun yang sudah terbiasa, memahami informasi kuota, menemukan fitur yang mereka cari, dan merasakan tampilan Danta Yoga. Hasilnya kami pakai untuk menentukan fokus redesain dengan arah Elevate.

Latar belakangnya dari Project 01. Saat prototipe lama dievaluasi lewat Maze, rata-rata opinion scale-nya 4,84/5 (6 pertanyaan, 47 jawaban) dan semua alur inti berhasil diselesaikan, jadi usability dasarnya sudah kuat. Yang paling lemah adalah menemukan halaman kuota kelas (4,6/5, dimana 1 dari 10 responden memberi skor 3), lalu menemukan halaman kelas yang sudah dibooking (4,7/5). Di komentar terbuka, responden menyebut istilah "kuota" membingungkan, menu bagian atas terlalu banyak, warnanya kurang menarik, dan tombol profil terasa nge-leg. Karena kami tidak memakai kuesioner SUS, angka Maze inilah yang menjadi baseline kuantitatif.

Jadi riset ini sengaja diarahkan ke penyebab di balik temuan tersebut pada desain lama, bukan riset umum seperti untuk membuat produk baru.

#### Focus and Topics

Riset ini kami fokuskan pada cara Yogi memahami informasi kuota, menemukan fitur yang mereka butuhkan, dan menilai tampilan aplikasi Danta Yoga. Alasannya, hasil Maze menunjukkan fungsi utamanya sudah berjalan baik, jadi yang tersisa tinggal kejelasan informasi, kemudahan menemukan fitur, dan kesan saat memakainya.

Beberapa hal yang ingin kami dalami antara lain:

1. Tujuan dan situasi pemakaian.

Apa yang biasanya ingin dilakukan Yogi saat membuka aplikasi (daftar kelas, cek sisa kuota, top-up, lihat jadwal), dan dalam situasi apa, misalnya sambil sibuk dan hanya lewat ponsel. Dengan begini redesain mengikuti kebutuhan yang nyata, bukan tebakan tim.

1. Cara pengguna mengartikan istilah.

Bagaimana Yogi mengartikan "kuota", "pertemuan", dan "sesi". Ini yang paling mendesak, karena kata "kuota" sempat dikira batas jumlah peserta kelas dan halaman kuota menjadi item dengan skor terendah (4,6/5).

1. Jalur navigasi dan hambatan saat memakai.

Menu mana yang pertama kali diketuk pengguna baru maupun lama, di mana mereka ragu, menu mana yang terasa kebanyakan, dan kapan aplikasi terasa lambat (seperti tombol profil yang nge-leg). Hasilnya jadi bahan untuk menata ulang menu.

1. Kesan terhadap tampilan.

Bagaimana pengguna merasakan warna, tata letak, dan kenyamanan tampilan, tanpa meninggalkan identitas pink brand. Arah Elevate memang menuntut kami memahami sisi ini, bukan hanya apakah fiturnya berfungsi.

#### Activities and Method

Kami menjalankan tiga kegiatan berurutan dalam satu sesi dengan satu partisipan:

1. Wawancara semi-terstruktur (± 10 menit).

Kami pilih wawancara dibanding survei karena Maze sudah memberi tahu bagian mana yang terasa sulit, tetapi belum menjelaskan alasannya. Lewat wawancara kami bisa menggali kenapa istilah kuota membingungkan dan bagaimana kebiasaan pengguna sehari-hari. Yang kami kumpulkan antara lain seperti tujuan pengguna, pemahaman mereka atas istilah, pengalaman dengan aplikasi booking atau top-up lain, dan kebutuhan mereka.

1. Usability walkthrough dengan think-aloud pada prototipe Figma lama (± 25 menit).

Dibanding FGD, menurut kami cara ini lebih jujur karena kami dapat melihat langsung apa yang dilakukan pengguna di layar dan jawabannya tidak terpengaruh peserta lain. Yang kami catat: berhasil atau tidaknya tiap task, waktu penyelesaian, kesalahan atau momen tersendat, dan komentar spontan peserta.

1. Kuesioner setelah sesi (± 10 menit).

Isinya opinion scale 1-5 untuk tiap task (skala yang sama dengan Maze), SUS 10 item, dan beberapa pertanyaan semantic differential singkat soal kesan pragmatic dan hedonic, seperti membosankan-menarik. Dengan ini skornya bisa dibandingkan dengan baseline dan kesan tampilan ikut terukur.

Kami tidak memakai diary study karena waktunya terbatas dan masalah yang kami cari sudah cukup jelas pada alur yang bisa diamati langsung.

#### Evaluasi Desain Lama (Redesain)

Riset ini mencakup evaluasi langsung terhadap prototipe Figma lama melalui usability walkthrough. Task yang diujikan disamakan dengan skenario Maze di Project 01 agar hasilnya dapat dibandingkan:

|  |  |  |
| --- | --- | --- |
| **Kode** | **Skenario Task** | **Baseline Maze (skor/n)** |
| T1 | Temukan halaman untuk melihat kuota kelas yang Anda miliki | 4,6 (n=10) |
| T2 | Lakukan top-up atau pembelian kuota kelas (pilih paket dan metode pembayaran) | 5,0 (n=8) |
| T3 | Temukan halaman riwayat top-up/pembelian kuota kelas | 4,9 (n=8) |
| T4 | Daftar ke suatu kelas yoga | 5,0 (n=7) |
| T5 | Temukan halaman kelas yang sudah dibooking/didaftar (Jadwal Saya) | 4,7 (n=7) |
| T6 | Batalkan kelas yang sudah dibooking/didaftar | 4,9 (n=7) |

Khusus partisipan pengguna baru, ditambahkan T0: membuka aplikasi dan masuk/mendaftar akun, karena komentar baseline menyoroti posisi login dan sign up.

Cara membandingkan dengan baseline:

1. Skor opinion scale 1-5 per task dihitung rata-ratanya dan dibandingkan dengan nilai baseline di table, dimana task dengan rata-rata di bawah 4,5 atau selisih lebih dari 0,5 dari baseline diprioritaskan
2. Success rate, waktu penyelesaian, dan jumlah kesalahan dicatat dan dibandingkan dengan baseline success rate 100%
3. Skor SUS yang dikumpulkan dalam riset ini menjadi baseline kuantitatif formal (patokan rata-rata 68) karena Project 01 belum memakai SUS.

Dengan 8 partisipan, hasil dibaca sebagai indikasi arah, bukan angka statistik.

#### Participants and Context

Jumlah partisipan adalah 2 x jumlah anggota kelompok (4 orang), jadi **8 partisipan**. Kriteria umumnya: pernah atau mungkin akan ikut kelas yoga atau olahraga, dan terbiasa memakai ponsel untuk transaksi digital. Komposisinya mengikuti persona di project sebelumnya:

|  |  |  |
| --- | --- | --- |
| **Segmen** | **Jumlah** | **Karakteristik dan pengalaman dengan produk** |
| Ibu rumah tangga, 30-50 tahun (persona utama) | 3 | Aktif berkegiatan di luar rumah tetapi waktunya terbatas, ingin proses yang praktis dan aman. Literasi digital menengah dan terbiasa QRIS. 1-2 orang belum pernah memakai aplikasi Danta Yoga. |
| Mahasiswa aktif, 18-23 tahun | 3 | Literasi digital tinggi, terbiasa dompet digital dan sistem serba otomatis, butuh proses yang efisien. 1-2 orang pernah memakai Danta Yoga. |
| Remaja, 16-18 tahun | 2 | Calon anggota baru yang terbiasa dengan aplikasi responsif dan peka terhadap visual, serta tidak sabar dengan proses yang lambat. Perlu izin orang tua. |

Setidaknya 4 dari 8 partisipan adalah pengguna baru yang belum pernah memakai aplikasi Danta Yoga, dan sisanya sudah pernah, supaya temuan soal navigasi dan istilah terlihat dari dua sisi.

* Be-goal: merasa tenang, aman, dan percaya diri saat mengatur kuota dan pembayaran.
* Do-goal: mendaftar kelas, mengecek sisa kuota, top-up, serta melihat dan membatalkan jadwal.
* Motor-goal: mengetuk menu navigasi atau Profil, memilih paket dan metode bayar, memindai QRIS, dan menekan tombol Daftar atau Batalkan.

Setiap partisipan diamati satu per satu oleh fasilitator dan notetaker. Sesi dilakukan tatap muka di ruang yang tenang di area kampus Telkom University Bandung (6 partisipan) dan lewat Microsoft Teams dengan berbagi layar (2 partisipan yang sulit hadir). Secara konteks pemakaian, aplikasi ini dipakai di ponsel dalam keseharian, yaitu mencari jadwal dan mengurus kuota di sela aktivitas, jadi sebisa mungkin prototipe dibuka di ponsel partisipan sendiri.

#### Schedule

Jadwalnya kami susun dalam 5 hari kerja (hari-harinya bisa disesuaikan dengan tanggal pelaksanaan). Tiap sesi berdurasi 60 menit, dengan jeda 30 menit antarsesi untuk merapikan catatan dan menyiapkan perangkat.

|  |  |  |
| --- | --- | --- |
| **Hari** | **Waktu** | **Aktifitas** |
| Hari 1 (Persiapan) | 09.00-12.00 | Finalisasi discussion guide, daftar task, dan link prototipe Figma |
| Hari 1 (Persiapan) | 13.00-15.00 | Menyiapkan perlengkapan: ponsel dan charger/power bank, perekam layar dan suara, formulir consent, template catatan, formulir SUS, dan snack sebagai ucapan terima kasih |
| Hari 1 (Persiapan) | 15.00-17.00 | Pilot test dengan 1 orang di luar partisipan, lalu revisi guide |
| Hari 2 (Rekrutmen) | 09.00-12.00 | Menyebar ajakan partisipasi dan formulir penyaringan (screening) sesuai kriteria tiap segmen |
| Hari 2 (Rekrutmen) | 13.00-16.00 | Mengonfirmasi 8 partisipan, mengirim jadwal dan pengingat, serta meminta izin orang tua untuk partisipan remaja |
| Hari 3 (Sesi 1) | 08.00-09.00 | Persiapan dan perjalanan ke lokasi, uji koneksi dan rekaman |
| Hari 3 (Sesi 1) | 09.00-10.00 | Sesi partisipan 1 |
| Hari 3 (Sesi 1) | 10.30-11.30 | Sesi partisipan 2 |
| Hari 3 (Sesi 1) | 13.00-14.00 | Sesi partisipan 3 |
| Hari 3 (Sesi 1) | 14.30-15.30 | Sesi partisipan 4 |
| Hari 3 (Sesi 1) | 15.30-16.30 | Debrief tim dan merapikan catatan hari pertama |
| Hari 4 (Sesi 2) | 08.00-09.00 | Persiapan dan perjalanan ke lokasi, uji koneksi dan rekaman |
| Hari 4 (Sesi 2) | 09.00-10.00 | Sesi partisipan 5 |
| Hari 4 (Sesi 2) | 13.00-14.00 | Sesi partisipan 7 (daring via Teams) |
| Hari 4 (Sesi 2) | 14.30-15.30 | Sesi partisipan 8 (daring via Teams) |
| Hari 4 (Sesi 2) | 15.30-16.30 | Debrief tim dan merapikan catatan hari kedua |
| Hari 5 (Analisis) | 09.00-12.00 | Menyalin catatan dan rekaman, lalu menghitung metrik (success rate, waktu, skor per task, SUS) |
| Hari 5 (Analisis) | 13.00-15.00 | Affinity diagramming untuk mengelompokkan pain points dan kebutuhan |
| Hari 5 (Analisis) | 15.00-16.30 | Membandingkan hasil dengan baseline Maze, lalu menyusun ringkasan temuan dan design opportunities |

Pembagian waktu satu sesi (60 menit):

* Pembukaan 5 menit
* Wawancara 10 menit
* Task walkthrough 25 menit
* Kuesioner 10 menit
* Penutupan 5 menit

#### Discussion Guide / Script

1. Pembukaan dan perkenalan (5 menit). Fasilitator menyapa, memperkenalkan diri dan notetaker, lalu mempersilakan partisipan duduk dengan nyaman. Contohnya seperti "Halo Kak, terima kasih sudah mau meluangkan waktu. Saya [nama], ini [nama] yang akan membantu mencatat. Sebelum mulai, boleh kenalan dulu? Sehari-hari kegiatannya apa, dan biasanya olahraga apa?"

2. Menjelaskan tujuan dan meminta persetujuan. "Hari ini kami ingin tahu pengalaman Kakak memakai aplikasi Danta Yoga untuk daftar kelas dan mengurus kuota. Yang kami uji adalah aplikasinya, bukan Kakak, jadi tidak ada jawaban benar atau salah. Silakan jujur, termasuk kalau ada yang kurang nyaman. Sesi ini sekitar satu jam, layar dan suara akan direkam hanya untuk keperluan tugas ini, dan Kakak boleh berhenti kapan saja. Boleh kami mulai?" Partisipan menyetujui consent; untuk remaja, izin orang tua sudah diminta sebelumnya.

3. Wawancara pembuka (10 menit). Pertanyaan yang kami ajukan:

1. "Seberapa sering Kakak ikut kelas yoga atau olahraga di studio? Biasanya daftarnya bagaimana?"
2. "Pernah pakai aplikasi booking atau top-up lain? Apa yang Kakak suka dan tidak suka dari situ?"
3. "Kalau dengar kata 'kuota kelas', menurut Kakak artinya apa?" (jawabannya tidak dikoreksi)
4. "Apa yang paling Kakak pentingkan waktu mendaftar atau membayar kelas?"

4. Instruksi task dan think-aloud (25 menit). "Sekarang Kakak akan mencoba prototipe aplikasinya. Sambil jalan, tolong ucapkan apa yang Kakak lihat, pikirkan, dan bingungkan. Saya tidak akan membantu, supaya kami tahu bagian mana yang perlu diperbaiki. Skenarionya saya bacakan satu per satu." Fasilitator membacakan T0 (khusus pengguna baru) lalu T1-T6, sementara notetaker mencatat berhasil atau tidaknya, waktu, kesalahan, dan komentar. Setelah tiap task, fasilitator bertanya, "Dari 1 sampai 5, seberapa mudah task tadi?" lalu "Apa yang bikin Kakak memberi nilai itu?" Kalau perlu menggali lebih dalam, pertanyaannya dibuat netral, misalnya "Tadi Kakak berhenti di layar ini, apa yang ada di pikiran Kakak?" atau "Menurut Kakak, seharusnya di sini ada apa?"

5. Kuesioner setelah sesi (10 menit). Partisipan mengisi SUS 10 item dan semantic differential (misalnya membosankan-menarik, rumit-sederhana, biasa saja-berkesan). Lalu dua pertanyaan penutup "Kalau boleh mengubah satu hal di aplikasi ini, apa itu?" dan "Bagaimana kesan Kakak soal warna dan tampilannya?"

6. Menutup sesi (5 menit). Fasilitator bertanya, "Ada hal lain yang ingin Kakak sampaikan?", lalu mengucapkan terima kasih dan memberikan snack. Fasilitator juga menegaskan bahwa datanya dipakai secara anonim dan menawarkan ringkasan hasil kalau partisipan berminat.

#### Expected Research Output

Dari riset ini kami ingin mendapat gambaran yang jelas tentang apa yang sebenarnya dibutuhkan Yogi dan di bagian mana aplikasi masih menyulitkan mereka. Hasilnya berupa:

1. User goals. Apa yang ingin dicapai tiap segmen persona saat membuka aplikasi, mulai dari be-goal, do-goal, sampai motor-goal.
2. Pain points. Hal-hal yang membuat pengguna bingung atau tersendat, terutama soal istilah kuota, menu yang terlalu banyak, sulitnya menemukan jadwal dan riwayat, serta tombol yang lambat merespons.
3. User needs. Apa yang mereka perlukan supaya lebih nyaman, misalnya informasi kuota yang jelas, pintu masuk login/sign up yang akrab bagi pengguna baru, dan tampilan yang enak dilihat.
4. Temuan perilaku. Cara pengguna benar-benar bergerak di aplikasi: jalur yang mereka pilih, titik mereka mulai ragu, dan arti "kuota" menurut mereka sendiri.
5. Perbandingan dengan baseline. Skor tiap task, success rate, waktu, jumlah kesalahan, dan skor SUS kami bandingkan dengan hasil Maze di Project 01, supaya kelihatan bagian mana yang memang bermasalah.
6. Design opportunities. Peluang untuk redesain, terutama cara membuat tampilan lebih berkesan tanpa keluar dari palet pink brand.

Semua temuan ini kami kelompokkan dengan affinity diagram, lalu kami urutkan berdasarkan dampaknya ke pengguna dan kecocokannya dengan arah Elevate. Prioritas teratas menjadi fokus redesain. Kalau hasilnya ternyata berbeda dari dugaan awal, problem framing statement kami sesuaikan.

### Aktivitas/Kontribusi Masing-masing Anggota

|  |  |  |  |
| --- | --- | --- | --- |
| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| 103022400003 | Rifky Muhammad Prayudhi | Menyusun Problem Framing Statement, Tujuan Riset, dan Evaluasi Design Lama, serta menggabungkan dan mereview seluruh bagian. | 25% |
| 103022400073 | Muhamad Naufal Nabillansyah | Menyusun Focus and Topics dan Activities and Method (pemilihan metode wawancara, usability walkthrough, dan kuesioner). | 25% |
| 103022430005 | Aruna Jannu Rezasyah | Menyusun Discussion Guide/Script dan Expected Research Output. | 25% |
| 103022400114 | Joanne Agnesia Nempung | Menyusun Participants and Context (kriteria dan komposisi partisipan, be/do/motor goals) dan Schedule riset. | 25% |


---

## Bagian 4. Project 03 (isi `project3.md`, apa adanya)

---

**Project 03 — Design Research Report**

## Latar Belakang

**Topik Design Research:** Memahami Pemaknaan Kuota, Navigasi, dan Kesan Visual Yogi di Aplikasi Danta Yoga.

**Apa yang ingin ditemukan/dipahami dari riset ini:**

Hasil Maze menunjukkan fungsi inti sudah berjalan baik (rata-rata 4,84/5, success rate 100%). Karena itu riset ini mencari penyebab di balik bagian yang masih lemah, dan membuktikan apakah tiga predisposition statement tim benar.

1. **Tujuan dan situasi pemakaian.** Apa yang ingin dilakukan tiap segmen saat membuka aplikasi (daftar kelas, cek kuota, top-up, lihat atau batalkan jadwal), dan dalam kondisi apa (di sela aktivitas, lewat ponsel). Ini menghasilkan be-goal, do-goal, dan motor-goal tiap persona.
2. **Pemaknaan istilah “kuota”.** Apakah pengguna benar mengira “kuota” berarti batas peserta kelas, bukan jatah pertemuan miliknya, dan bagaimana mereka menyebutnya dengan kata sendiri. Ini sekaligus menguji Predisposition 2 dan menjelaskan skor 4,6/5 pada T1.
3. **Navigasi dan hambatan.** Menu mana yang pertama diketuk, di mana pengguna ragu, apakah menu atas dirasa terlalu banyak, apakah posisi login/sign up menyulitkan pengguna baru (T0), mengapa T5 (Jadwal Saya) hanya 4,7/5, dan kapan tombol profil terasa nge-lag. Ini juga menjelaskan *misclick rate* 47,1% dan waktu penyelesaian yang lama pada task melihat kuota.
4. **Kesan terhadap tampilan.** Bagaimana pengguna merasakan warna, tata letak, tipografi, dan kenyamanan tampilan di dalam palet pink brand, dan apakah tampilan yang lebih menarik dan konsisten membuat mereka ingin kembali.
5. **Perbandingan dengan baseline.** Apakah skor *opinion scale, success rate*, waktu, dan jumlah kesalahan per task (T0-T6) sejalan dengan Maze, serta berapa skor SUS-nya terhadap patokan 68.

**Catatan (Redesain):**

|  |  |  |
| --- | --- | --- |
| **Subtopik riset** | **Predisposition (Project 01)** | **Problem Framing (Project 02)** |
| Tujuan dan situasi pemakaian | fungsi inti sudah mudah dipakai, redesain fokus pada kualitas pengalaman (P1) | pengguna rutin kesulitan mencari kelas yang sudah dibooking (Jadwal Saya, riwayat, kuota) |
| Pemaknaan istilah | istilah “kuota” ambigu (P2) | pengguna baru bingung dengan istilah “kuota” |
| Navigasi dan hambatan | menu atas terlalu banyak, pengguna baru sulit bernavigasi (P2) | login/sign up dan menu atas; PF 3: jalur ke Jadwal Saya dan tombol profil yang nge-lag |
| Kesan terhadap tampilan | tampilan lebih menarik, konsisten, dan responsif mendorong pengguna kembali (P3) | pengalaman visual kurang berkesan, di dalam palet pink brand |

Pada produk lama belum punya skor SUS, masih digunakan Maze dengan *opinion* *scale* 1-5, jadi tidak ada angka SUS yang bisa menjadi *baseline*. Namun, skor SUS dari riset ini akan menjadi *baseline* formal, setelah dibandingkan didapatkan skor dengan patokan rata-rata 68.

## Prosedur Design Research

#### Metodologi

**Metode Observasi yang digunakan dan alasan pemilihan:**

Kami memakai pendekatan deskriptif-kualitatif yang didukung data kuantitatif sederhana. Deskriptif karena tujuan riset ini menggambarkan bagaimana pengguna nyata memahami dan memakai desain Danta Yoga yang lama, bukan menguji hipotesis. Kualitatif karena yang kami cari adalah alasan di balik kebingungan pengguna, yang tidak terjawab oleh skor Maze di Project 01. Data kuantitatif (skor 1-5, SUS, success rate, dan waktu) kami pakai untuk membandingkan hasilnya dengan baseline tersebut.

Desain risetnya berupa evaluasi desain yang sudah ada sebelum redesain. Kami melibatkan 8 partisipan, masing-masing dalam sesi individual 60 menit dengan urutan wawancara, walkthrough, lalu kuesioner. Wawancara dilakukan lebih dulu supaya jawaban tentang arti “kuota kelas” belum terpengaruh oleh tampilan prototipe, dan kuesioner di akhir supaya skor mencerminkan seluruh pengalaman partisipan.

**Pertanyaan Interview/Survey (kesesuaian dengan Discussion Guide pada Project 02):**

* Wawancara pembuka: “Seberapa sering Kakak ikut kelas yoga atau olahraga di studio? Biasanya daftarnya bagaimana?”
* “Pernah pakai aplikasi booking atau top-up lain? Apa yang Kakak suka dan tidak suka dari situ?”
* “Kalau dengar kata ‘kuota kelas’, menurut Kakak artinya apa?” Jawaban tidak dikoreksi.
* “Apa yang paling Kakak pentingkan waktu mendaftar atau membayar kelas?”
* Instruksi think-aloud: “Sekarang Kakak akan mencoba prototipe aplikasinya. Sambil jalan, tolong ucapkan apa yang Kakak lihat, pikirkan, dan bingungkan. Saya tidak akan membantu, supaya kami tahu bagian mana yang perlu diperbaiki. Skenarionya saya bacakan satu per satu.”
* Setelah tiap task: “Dari 1 sampai 5, seberapa mudah task tadi?” dan “Apa yang bikin Kakak memberi nilai itu?” Probe netral: “Tadi Kakak berhenti di layar ini, apa yang ada di pikiran Kakak?” atau “Menurut Kakak, seharusnya di sini ada apa?”
* Kuesioner: SUS 10 item; semantic differential (membosankan–menarik, rumit–sederhana, biasa saja–berkesan); “Kalau boleh mengubah satu hal di aplikasi ini, apa itu?”; “Bagaimana kesan Kakak soal warna dan tampilannya?”
* Penutupan: “Ada hal lain yang ingin Kakak sampaikan?”

**Sumber pencarian Literature Review (database/situs/jurnal):**

Penelitian ini berfokus pada tiga permasalahan utama dalam penggunaan aplikasi Danta Yoga, yaitu pemahaman istilah kuota, kemudahan menemukan fitur, dan persepsi terhadap tampilan visual. Dykes (2026) menjelaskan bahwa microcopy yang jelas dan relevan membantu pengguna memahami informasi serta menentukan tindakan yang tepat. Prinsip ini relevan untuk mengevaluasi penggunaan istilah “kuota” agar maknanya sebagai jumlah sesi kelas pribadi dapat dipahami oleh pengguna baru.

Selanjutnya, Cardello (2014) menjelaskan bahwa kesulitan menemukan fitur dapat berkaitan dengan struktur informasi maupun desain navigasi. Hal ini mendukung evaluasi terhadap susunan menu dan penamaan halaman pada aplikasi Danta Yoga, khususnya saat pengguna mencari informasi kuota dan jadwal kelas. Sementara itu, Lavie dan Tractinsky (2004) mengkaji persepsi estetika visual pada situs web dan mengidentifikasi dua dimensi utama, yaitu *classical aesthetics*, yang menekankan keteraturan dan kejelasan tampilan, serta *expressiv aesthetics*, yang menekankan kreativitas dan keunikan desain. Kedua dimensi ini relevan untuk mengevaluasi tampilan Danta Yoga, termasuk penggunaan warna, kontras, tipografi, dan karakter visual, agar aplikasi tidak hanya mudah digunakan tetapi juga lebih menarik dan berkesan bagi pengguna.

*Dykes (2026) - The 3 C’s of Informational Microcopy*

*Cardello (2014) - Low Findability and Discoverability: Four Testing Methods to Identify the Causes*

*Lavie, & Tractinsky, N. (2004). Assessing dimensions of perceived visual aesthetics of web sites.*

**Catatan (Redesain):** *Apakah metodologi ini juga mencakup usability walkthrough/heuristic evaluation terhadap prototipe Figma lama? Jika ya, jelaskan task/skenario yang diujikan pada desain lama.*

Topik riset ini didasarkan pada tiga predisposition dari Project 01. Predisposition pertama (PD1) adalah dugaan bahwa pengguna rutin masih mengalami hambatan kecil saat mencari fitur yang sering digunakan, seperti Jadwal Saya, riwayat transaksi, dan kuota. Predisposition kedua (PD2) adalah dugaan bahwa pengguna baru mengalami kebingungan dalam memahami istilah “kuota” serta menemukan navigasi awal dan menu login/sign up. Predisposition ketiga (PD3) adalah dugaan bahwa tampilan visual aplikasi masih kurang menarik dan berkesan meskipun fungsi utamanya sudah berjalan dengan baik.

Ketiga predisposition tersebut selaras dengan empat problem framing pada Project 02, yaitu :

(1) memperjelas istilah dan tampilan informasi kuota agar tidak disalahartikan sebagai kapasitas peserta kelas;

(2) menyederhanakan navigasi awal dan memperjelas posisi login/sign up bagi pengguna baru;

(3) mempermudah akses ke Jadwal Saya, riwayat transaksi, dan kuota serta meningkatkan responsivitas tombol Profil;

(4) meningkatkan daya tarik visual melalui pengolahan warna, kontras, tipografi, ilustrasi, dan micro-interaction dengan tetap mempertahankan identitas warna pink Danta Yoga.

Sebagai konteks, evaluasi Maze pada Project 01 menunjukkan rata-rata opinion scale sebesar 4,84/5 dan success rate 100%. Namun, halaman kuota memperoleh skor 4,6/5 dan halaman Jadwal Saya memperoleh skor 4,7/5. Komentar pengguna juga menunjukkan bahwa istilah “kuota” membingungkan, menu bagian atas terlalu banyak, warna kurang menarik, dan tombol Profil terasa lambat. Skor SUS untuk desain lama belum tersedia karena evaluasi Project 01 menggunakan Maze opinion scale, bukan SUS. Oleh karena itu, riset pada Project 03 dilakukan untuk menguji kembali predisposition tersebut melalui wawancara, usability walkthrough dengan metode think-aloud, serta kuesioner setelah sesi. Hasilnya akan digunakan untuk menentukan prioritas perbaikan desain Elevate berdasarkan kebutuhan dan pengalaman pengguna.

#### Partisipan

|  |  |  |  |
| --- | --- | --- | --- |
| No. | Kode/Inisial Partisipan | Profil Singkat | Relevansi dengan Fokus/ Predisposition |
| 1 | P1 | Ibu rumah tangga (30-50 tahun), belum pernah memakai aplikasi Danta Yoga | Persona utama dan pengguna baru, paling peka terhadap istilah "kuota" dan penataan menu (PD2, PF1, PF2) |
| 2 | P2 | Ibu rumah tangga (30-50 tahun), belum pernah memakai aplikasi Danta Yoga | Mengecek apakah kebingungan istilah dan navigasi juga muncul pada pengguna baru lain dari segmen utama (PD2, PF1, PF2) |
| 3 | P3 | Ibu rumah tangga (30-50 tahun), sudah pernah memakai Danta Yoga | Mewakili pemakaian berulang: mencari jadwal, riwayat, dan kuota (PD1, PF3) |
| 4 | P4 | Mahasiswa (18-23 tahun), belum pernah memakai aplikasi Danta Yoga | Melek digital dan terbiasa dompet digital, membandingkan dengan aplikasi lain dari sudut pandang pengguna baru (PD2, PD3, PF2, PF4) |
| 5 | P5 | Mahasiswa (18-23 tahun), sudah pernah memakai Danta Yoga | Membandingkan dengan pengalaman sebelumnya, relevan untuk akses jadwal dan kesan tampilan (PD3, PF3, PF4) |
| 6 | P6 | Mahasiswa (18-23 tahun), sudah pernah memakai Danta Yoga | Menuntut proses yang efisien dan responsif, relevan untuk tombol profil dan alur berulang (PD1, PD3, PF3) |
| 7 | P7 | Remaja (16-18 tahun), calon anggota baru. Sesi daring via Teams dengan izin orang tua | Peka terhadap visual dan tidak sabar dengan proses lambat, relevan untuk kesan tampilan dan titik masuk (PD3, PF2, PF4) |
| 8 | P8 | Remaja (16-18 tahun), calon anggota baru, sesi daring via Teams dengan izin orang tua | Menguji kesan visual dan kejelasan alur pada calon anggota termuda (PD3, PF4) |

Semua partisipan adalah pengguna nyata atau calon pengguna Danta Yoga, bukan responden acak. Tiga dari delapan orang (P3, P5, P6) sudah pernah memakai Danta Yoga, sedangkan lima lainnya (P1, P2, P4, P7, P8) belum pernah tetapi sesuai dengan persona calon anggota. Pengguna yang sudah pernah memakai membantu kami melihat hambatan pada pemakaian berulang (jadwal, riwayat, kuota, responsivitas), sedangkan pengguna baru memperlihatkan hambatan pada pemahaman istilah dan navigasi, dua hal yang ditandai di baseline Maze.

#### Pelaksanaan Research

**Tools interaksi (mis. Zoom, tatap muka, link prototipe Figma):**

Tools:

* Maze : <https://app.maze.co/report/New-Maze/Mb1QzBqUW5qQqhsWUcvWFUybSairRJ2T/intro>
* Figma: <https://www.figma.com/design/VXDnjYsFPhBwpTxoOLCNTH/PRPL---Nasi-Cumi-Pak-Kris?node-id=0-1&t=Z0C3McETjq9KEn8f-1>
* Gforms:
* Form: <https://docs.google.com/forms/d/1pKc3UrtxelOd3P89sOTdLRaLZvapP1K28fVIy1Zr1xA/preview>
* Respon: <https://docs.google.com/spreadsheets/d/1RAqsm2jedvp7OwzNkXPFnaoDAVALN8bgOzogYyQplzE/edit?usp=sharing>

**Rundown Sesi**

|  |  |  |
| --- | --- | --- |
| Waktu/Durasi | Tahapan Sesi | Catatan |
| 5 menit | Pembukaan dan perkenalan |  |
| 10 menit | Wawancara pembuka |  |
| 25 menit | Instruksi task dan think-aloud |  |
| 10 menit | Kuesioner setelah sesi |  |
| 5 menit | Menutup sesi |  |

**Pembagian Peran Tim**

|  |  |
| --- | --- |
| Nama Anggota | Peran (Pewawancara/Pencatatan/Observer) |
| Aruna Jannu Rezasyah | Pewawancara |
| Rifky Muhammad Prayudhi | Observer |
| Muhamad Naufal Nabillansyah | Observer |
| Joanne Agnesia Nempung | Pencatatan |

## Temuan (Findings)

#### Observation Statement

**Predisposition 1: Fungsi inti sudah mudah digunakan, redesain fokus meningkatkan kualitas pengalaman**

| **No.** | **Observation Statement** | **Sumber Data** |
| --- | --- | --- |
| 1.1 | Ketika diminta melakukan top-up kuota kelas, seluruh 6 partisipan berhasil menyelesaikan task dengan success rate 100% dan skor opinion 5.0/5 (100% rated 5), yang mengindikasikan bahwa alur transaksi finansial sudah sangat intuitif dan tidak memerlukan perubahan mendasar. | Maze Data (Task 4) |
| 1.2 | Ketika diminta mengecek jadwal kelas yang sudah dibooking, seluruh partisipan menyelesaikan task dalam waktu rata-rata 12.4 detik dengan skor 5.0/5, yang mengindikasikan bahwa alur ini adalah yang paling efisien dan menjadi benchmark untuk fitur lain. | Maze Data (Task 1) |
| 1.3 | Ketika diminta mengecek riwayat transaksi, seluruh partisipan berhasil (100%) dengan skor 4.8/5, namun P2 menyatakan "saya bingung cari kemana" untuk menemukan riwayat top-up, yang mengindikasikan bahwa meskipun task berhasil, navigasinya masih bisa lebih intuitif. | Maze Data (Task 3), Kuesioner P2 |
| 1.4 | Ketika diminta mendaftar kelas yoga, P3 (Ibu Rumah Tangga) gagal menyelesaikan task dan menyatakan "Tidak ada tombol eksekusi" setelah klik tombol daftar, yang mengindikasikan adanya masalah prototype (block/dead-end) bukan masalah pemahaman alur namun ini satu-satunya task dengan success rate < 100% (83.3%). | Maze Data (Task 2), Transkrip P3, Kuesioner P3 |
| 1.5 | Ketika P3 mencoba mendaftar kelas di Maze, ia meng-klik tombol "Daftar" tetapi halaman setelahnya tidak memiliki elemen interaktif ("Tapi di bawahnya abis. Enggak ada apa-apa. Enggak ada klik."), sehingga ia abandon task dan memberi skor 1 yang menurunkan rata-rata task ini ke 4.2, yang mengindikasikan bahwa masalah ini bersifat teknis pada prototype, bukan pada konsep alur pendaftaran. | Transkrip Think-aloud P3 (Maze) |
| 1.6 | Ketika mengisi kuesioner SUS, rata-rata skor SUS dari 6 partisipan adalah 77.5 (di atas patokan 68), namun dengan rentang lebar 67.5–95.0, yang mengindikasikan bahwa pengalaman penggunaan tidak merata partisipan tertentu (P2, P6) masih menemui hambatan yang cukup untuk menjatuhkan skor mereka di bawah 68. | Kuesioner SUS |
| 1.7 | Ketika diminta menilai aplikasi secara keseluruhan pada semantic differential, dimensi pragmatik (Kejelasan=6.0, Kepraktisan=6.0, Prediktif=6.2) mendapat skor konsisten tinggi, yang mengindikasikan bahwa fungsionalitas dasar aplikasi sudah dipercaya dan dipahami oleh pengguna mendukung keputusan bahwa redesain tidak perlu mengubah alur utama. | Kuesioner Semantic Differential |

**Predisposition 2: Istilah "kuota" ambigu dan menu terlalu banyak perlu perjelas terminologi dan sederhanakan navigasi**

| **No.** | **Observation Statement** | **Sumber Data** |
| --- | --- | --- |
| 2.1 | Ketika ditanya "Kalau dengar kata 'kuota kelas', menurut Kakak artinya apa?", 5 dari 6 partisipan (83.3%) menjawab "batas jumlah peserta dalam satu kelas", bukan jatah pertemuan milik pengguna, yang mengindikasikan bahwa istilah "kuota" secara konsisten disalahartikan oleh mayoritas pengguna. | Kuesioner (semua partisipan) |
| 2.2 | Ketika diminta mencari kuota kelas di Maze, P1 awalnya menyatakan "Kuota di aplikasi ini, batas jumlah. Oh, atau ini nggak sih?" lalu baru kemudian menyadari bahwa "jumlah pertemuan yang masih bisa saya ikuti", yang mengindikasikan bahwa pemahaman istilah membutuhkan proses tebak-menebak yang seharusnya tidak perlu terjadi. | Transkrip P1 (Maze/Wawancara Akhiran) |
| 2.3 | Ketika diwawancarai setelah sesi, P1 menyatakan kesan awal "kuota" sebagai "batas peserta misalnya kuota 32, berarti batasnya sampai 32 dong", namun setelah diberi penjelasan baru memahami bahwa "kuotanya tinggal berapa ya, berarti itu jumlah kelas yang masih bisa diikutin gitu", yang mengindikasikan bahwa istilah tersebut hanya dipahami setelah edukasi/penjelasan, bukan secara mandiri. | Transkrip Wawancara Akhiran P1 |
| 2.4 | Ketika P3 (Ibu Rumah Tangga) ditanya di wawancara pembuka tentang arti "kuota kelas", ia menjawab "Pembatasan jumlah aplikan yang ikut, yang boleh ikut", yang mengindikasikan bahwa bahkan partisipan yang familiar dengan aplikasi booking pun salah mengartikan istilah ini. | Transkrip Think-aloud P3 (Wawancara) |
| 2.5 | Ketika P5 (Mahasiswa) ditanya arti "kuota kelas", ia menjawab "batas member untuk kelas", yang mengindikasikan bahwa mahasiswa dengan literasi digital tinggi pun tidak terlepas dari salah interpretasi istilah ini. | Transkrip P5 |
| 2.6 | Ketika P6 (Mahasiswa) ditanya arti "kuota kelas", ia menjawab dengan bercanda "Kota yang berkelas? Berkelas", yang mengindikasikan bahwa istilah ini bahkan tidak langsung terpahami secara serius oleh pengguna muda istilah tersebut tidak mengarahkan ke arti yang dimaksud. | Transkrip P6 |
| 2.7 | Ketika diminta menemukan kuota kelas (Task 5), task ini memiliki misclick rate 35.7% dan waktu rata-rata 42.2 detik salah satu yang tertinggi dan terlama di antara semua task, yang mengindikasikan bahwa meskipun success rate 100%, pengguna harus mencari-cari di beberapa tempat sebelum menemukan informasi kuota. | Maze Data (Task 5) |
| 2.8 | Ketika P2 (Ibu Rumah Tangga) menyebutkan task tersulit adalah "menemukan riwayat top-up" karena "saya bingung cari kemana", dan juga menyarankan perbaikan bahwa "cukup repot kalau harus tekan tombol yang di atas buat pindah-pindah", yang mengindikasikan bahwa navigasi atas (navigation drawer) tidak sesuai mental model pengguna dari segmen utama (ibu rumah tangga). | Kuesioner P2 |
| 2.9 | Ketika P3 menyarankan bahwa "Fitur top up yang ada di profil dengan yang ada di tombol bawahnya redundant", yang mengindikasikan bahwa fitur yang sama tersedia di dua tempat berbeda dan membuat informasi architecture membingungkan pengguna mengharapkan satu jalur yang konsisten. | Kuesioner P3 |

**Predisposition 3: Tampilan visual lebih menarik, konsisten, dan responsif tingkatkan hedonic quality**

| **No.** | **Observation Statement** | **Sumber Data** |
| --- | --- | --- |
| 3.1 | Ketika diminta menilai dimensi "Inovatif Design" pada semantic differential, rata-rata skor hanya 3.8/7 (terendah dari seluruh dimensi), dengan P4 memberi 1/7 dan P2 memberi 2/7, yang mengindikasikan bahwa tampilan aplikasi dianggap tidak inovatif/tidak segar oleh pengguna. | Kuesioner Semantic Differential |
| 3.2 | Ketika diminta menilai "Ketertarikan" (membosankan–menarik), P4 memberi skor 1/7 dan berkomentar "Terlalu membosankan cari UI design yang cocok buat target audience tapi tetap bagus", yang mengindikasikan bahwa setidaknya segmen mahasiswa melek digital merasa tampilan saat ini gagal menarik perhatian mereka. | Kuesioner P4, Semantic Differential |
| 3.3 | Ketika P1 mengomentari tampilan dalam wawancara akhir, ia menyatakan "Bagus, tapi terlalu polos menurut aku" dan menyarankan "harusnya ada tampilan yang kayak logo-logo apa gitu, warna-warna apa", yang mengindikasikan bahwa pengguna merasa layout terlalu minimalis dan membutuhkan elemen visual tambahan seperti ilustrasi atau variasi warna. | Transkrip Wawancara Akhiran P1 |
| 3.4 | Ketika P1 memberikan komentar penutup, ia menyatakan "Kurang berwarna aja", yang mengindikasikan bahwa palet pink monokrom terasa terlalu monoton dan membutuhkan variasi tone/aksen warna. | Transkrip Wawancara Akhiran P1 |
| 3.5 | Ketika P5 diminta mengomentari warna dan tampilan, ia menyatakan "Warnanya adem" dan memberi skor Ketertarikan 7/7, yang mengindikasikan bahwa warna pink sebagai identitas brand tidak perlu diubah tetapi diapresiasi sebagai "adem" redesain bisa menambahkan variasi tone tanpa menghilangkan kesan ini. | Kuesioner P5, Transkrip P5 |
| 3.6 | Ketika P2 memberikan kesan tampilan, ia menyatakan "terlalu banyak teks", yang mengindikasikan bahwa hierarki tipografi kurang baik konten yang terlalu banyak teks tanpa visual pendukung membuat halaman terasa berat. | Kuesioner P2 |
| 3.7 | Ketika P4 menyarankan satu hal yang ingin diubah, ia menyatakan "Ku bakal nyari desainer untuk membikin penampakan aplikasi ini lebih menarik", yang mengindikasikan bahwa ekspektasi visual mahasiswa melek digital belum terpenuhi dan ini berdampak pada kesan keseluruhan. | Kuesioner P4 |
| 3.8 | Ketika seluruh partisipan menilai dimensi pragmatik (rata-rata 6.0-6.2/7) namun dimensi hedonic lebih rendah (Ketertarikan=5.3, Kesan=5.5, Inovatif=3.8), gap ini mengindikasikan bahwa aplikasi dianggap "berfungsi dengan baik" tetapi belum "menyenangkan untuk dipakai" persis sesuai hipotesis Elevate. | Kuesioner Semantic Differential |

#### Key Findings

| **Predisposition** | **Tema Umum / Key Finding** |
| --- | --- |
| **PD1: Fungsi inti sudah baik** | **Terkonfirmasi.** Rata-rata SUS 77.5 (di atas 68), semua task utama (top-up, cek jadwal, cek riwayat) mencapai success rate 100% dengan skor opinion 4.5+. Dimensi pragmatik pada semantic differential konsisten tinggi (6.0+). Satu-satunya kegagalan (Task Booking, 83.3%) bersifat teknis pada prototype, bukan pada konsep alur. Redesain memang sebaiknya fokus pada kualitas pengalaman, bukan mengubah alur utama. |
| **PD2: Istilah "kuota" ambigu & navigasi membingungkan** | **Terkonfirmasi kuat.** 83.3% (5/6) partisipan salah mengartikan "kuota" sebagai batas peserta kelas, bukan jatah pertemuan milik pengguna. Task "Melihat Kuota" tetap menjadi salah satu dengan misclick rate dan durasi tertinggi (35.7%, 42.2s). Pengguna IRT (P2) mengeluhkan navigasi atas yang repot dan lebih mengharapkan navigasi bawah yang familiar. Redundansi fitur top-up di dua lokasi (profil dan tombol bawah) membingungkan. |
| **PD3: Tampilan visual kurang menarik** | **Terkonfirmasi.** Skor "Inovatif Design" paling rendah (3.8/7). P4 memberi skor 1/7 untuk Ketertarikan dan menyebut tampilan "terlalu membosankan." P1 menyebut "terlalu polos" dan "kurang berwarna." Gap antara dimensi pragmatik (6.0+) dan hedonic (3.8-5.5) mengonfirmasi bahwa aplikasi fungsional tapi belum menyenangkan sesuai arah Elevate. Namun, P5 menyebut "warnanya adem" bisa berarti identitas pink tetap diapresiasi, redesain cukup menambah variasi tone, ilustrasi, dan hierarki tipografi. |
| **Emergent: Feedback sistem tidak transparan** | **Temuan baru.** Tidak ada konsensus tentang konsekuensi pembatalan kelas (hangus vs dikembalikan). P4 memberi skor terendah (2/5) untuk rasa tenang saat transaksi. P3 menyatakan "Tidak ada tombol eksekusi." Ini menunjukkan masalah feedback/konfirmasi yang belum teridentifikasi secara eksplisit di predisposition awal namun berdampak langsung pada be-goal "merasa tenang, aman, dan percaya diri." |

## Lampiran

#### Bukti Primary dan Secondary Research

**Tautan/lampiran bukti primary research (transkrip, rekaman, catatan):**

<https://docs.google.com/document/d/1mr4N0BHhmDGxxfUcgyzwuTt0Ne9jNm7x/edit?usp=sharing&ouid=109856610513174630641&rtpof=true&sd=true>

<https://docs.google.com/document/d/1EAmjwqg2y-oj7Oe-Ltb1MZvfLoQEev6_/edit?usp=drive_link&ouid=109856610513174630641&rtpof=true&sd=true>

<https://drive.google.com/file/d/1htypXiEinaSqUi8_pY2S7yaGAL0q20ZT/view?usp=drive_link>

<https://drive.google.com/file/d/1kY1L2tl1VN1ehWj452jeEX-UzazG7f56/view?usp=sharing>

<https://drive.google.com/file/d/14K6zsg1ZlBN-KyI_sPYWAq81z9_LmzKE/view?usp=drive_link>

<https://drive.google.com/file/d/1-EL4ZduGkkjsbNnoxpVHGMqeliiP9h7A/view?usp=drive_link>

![](data:image/png;base64...)

**Tautan/lampiran bukti secondary research (ringkasan literatur):**

#### Kutipan Partisipan

| **Partisipan** | **Kutipan (Quotes)** | **Key Finding** |
| --- | --- | --- |
| P1 (Mahasiswa) | "Kuota di aplikasi ini, batas jumlah. Oh, atau ini nggak sih? ... Ya ini, jumlah pertemuan yang masih bisa saya ikuti." | Istilah "kuota" membingungkan awalnya ditafsirkan sebagai batas peserta, baru kemudian dipahami setelah melihat konteks (PD2) |
| P1 (Mahasiswa) | "Tadi yang kuota itu apa sih kepikirannya? Batas peserta. Ya kan misalnya kuota 32, berarti batasnya sampai 32 dong." | Konfirmasi salah interpretasi "kuota" = kapasitas kelas (PD2) |
| P1 (Mahasiswa) | "Bagus, tapi terlalu polos menurut aku. Harusnya agak, ada tampilan yang kayak logo-logo apa gitu, warna-warna apa." | Tampilan terlalu minimalis, perlu elemen visual tambahan (PD3) |
| P1 (Mahasiswa) | "Kurang berwarna aja." | Palet monokrom terasa monoton (PD3) |
| P2 (IRT) | "Cukup repot kalau harus tekan tombol yang di atas buat pindah-pindah." | Navigasi atas (navigation drawer) tidak sesuai mental model pengguna IRT (PD2) |
| P2 (IRT) | "Terlalu banyak teks." | Hierarki tipografi kurang baik, konten terasa berat (PD3) |
| P3 (IRT) | "Pembatasan jumlah aplikan yang ikut, yang boleh ikut." *(tentang arti "kuota kelas")* | Bahkan pengguna familiar dengan booking salah arti (PD2) |
| P3 (IRT) | "Kalau aplikasinya aja udah kayak bodoh, ya kita nggak percaya lah. Look smart, look kayak bisa dipercaya gitu." | Tampilan mempengaruhi kepercayaan pengguna (PD3) |
| P3 (IRT) | "Tapi di bawahnya abis. Enggak ada apa-apa. Enggak ada klik. ... Ini apaan lah ini. Gak bisa malah nge-refresh terus." | Dead-end pada prototype pendaftaran kelas (Emergent) |
| P3 (IRT) | "Fitur top up yang ada di profil dengan yang ada di tombol bawahnya redundant." | Redundansi fitur membingungkan information architecture (PD2) |
| P4 (Mahasiswa) | "Terlalu membosankan cari UI design yang cocok buat target audience tapi tetap bagus." | Visual tidak memenuhi ekspektasi segmen melek digital (PD3) |
| P4 (Mahasiswa) | "Tidak tahu, aplikasi tidak menjelaskan." *(tentang kuota setelah pembatalan)* | Feedback pembatalan tidak transparan (Emergent) |
| P5 (Mahasiswa) | "Batas member untuk kelas." *(tentang arti "kuota kelas")* | Mahasiswa literasi digital tinggi pun salah arti (PD2) |
| P5 (Mahasiswa) | "Warnanya adem." | Warna pink brand diapresiasi tapi bukan karena inovatif (PD3) |
| P6 (Mahasiswa) | "Kota yang berkelas? Berkelas." *(tentang arti "kuota kelas")* | Istilah tidak mengarahkan pemahaman sama sekali (PD2) |
| P6 (Mahasiswa) | "Oh ini batalkan. Aku nyari-nyari kok." | Fitur pembatalan kurang visible, perlu pencarian (Emergent) |

#### Bukti Visual

![](data:image/png;base64...)![](data:image/png;base64...)

![](data:image/png;base64...)

#### Referensi Literatur

| **No.** | **Referensi** | **Sumber** | **Relevansi** |
| --- | --- | --- | --- |
| 1 | Nielsen, J. (1994). Usability Engineering | Academic Press | Framework heuristik usability terutama H1 (Visibility of System Status) dan H2 (Match Between System and Real World) yang relevan dengan masalah terminologi "kuota" dan feedback pembatalan |
| 2 | Brooke, J. (1996). SUS: A Quick and Dirty Usability Scale | Usability Evaluation in Industry | Dasar perhitungan SUS; patokan skor 68 sebagai threshold "acceptable" |
| 3 | Kurosu, M. & Kashimura, K. (1995). Apparent Usability vs. Inherent Usability | CHI '95 Conference | Hubungan tampilan visual dengan persepsi usability mendukung temuan P3 ("Look smart, look kayak bisa dipercaya") |
| 4 | Hassenzahl, M. (2004). The Interplay of Beauty, Goodness, and Usability in Interactive Products | Human-Computer Interaction | Konsep pragmatic vs hedonic quality mendukung gap yang ditemukan di semantic differential |
| 5 | Budiu, R. (2014). Memory Recognition and Recall in User Interfaces | Nielsen Norman Group | Relevansi istilah yang familiar (recognition over recall) mendukung rekomendasi penggantian "kuota" ke istilah yang lebih dikenal |

#### Perbandingan dengan temuan riset dengan skor SUS sebelumnya

1. **Skor SUS sebagai baseline baru**

Project 01 belum memakai SUS, jadi skor SUS rata-rata 77.5 dari riset ini menjadi baseline kuantitatif formal pertama. Dengan skor ini, aplikasi berada di kategori Good namun masih 23 poin di bawah rata-rata Excellent (100). Dua partisipan (P2 dan P6) berada di bawah patokan 68, menandakan bahwa pengalaman belum konsisten untuk semua segmen.

1. **Opinion scale task-level**

Rata-rata opinion scale riset ini (4.70/5) sedikit lebih rendah dari baseline Project 01 (4.84/5), perbedaan -0.14 poin. Penurunan ini terutama disebabkan oleh Task Mendaftar Kelas (4.2 vs 5.0 baseline) yang dipengaruhi masalah prototype. Bila task tersebut dikecualikan, rata-rata menjadi 4.80/5 hampir identik dengan baseline.

1. **Konfirmasi masalah yang sama**

* Istilah "kuota" tetap menjadi masalah terbesar bahkan lebih terkonfirmasi (83.3% salah arti vs temuan kualitatif di Project 01).
* Melihat Kuota tetap menjadi task dengan misclick rate dan durasi tinggi (35.7%, 42.2s), meskipun membaik dibanding baseline (47.1%, 98.7s).
* Navigasi tetap membingungkan untuk segmen IRT.

1. **Temuan baru yang melengkapi baseline**

* Feedback pembatalan tidak pernah teridentifikasi eksplisit di Project 01, namun riset ini mengungkap bahwa 50% partisipan tidak tahu konsekuensi pembatalan.
* Gap hedonic vs pragmatic terkuantifikasi untuk pertama kali lewat semantic differential.
* Redundansi fitur (top-up di profil vs tombol bawah) teridentifikasi sebagai masalah information architecture baru.

1. **Tidak ada temuan yang membantah baseline**

Seluruh temuan memperkuat dan memperdalam baseline, bukan membantahnya. Arah Elevate semakin terkonfirmasi karena fungsionalitas dasar sudah kuat (SUS 77.5, success rate 100% untuk 5/6 task) namun aspek hedonic (Inovatif 3.8/7), terminologi, dan feedback sistem masih perlu perbaikan signifikan.

### Aktivitas/Kontribusi Masing-masing Anggota

|  |  |  |  |
| --- | --- | --- | --- |
| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| 103022430015 | Aruna Jannu Rezasyah | Pertanyaan Interview/Survey, Sumber pencarian Literature Review | 25 |
| 103022400003 | Rifky Muhammad Prayudhi | Metodologi, Bukti Secondary | 25 |
| 103022400073 | Muhamad Naufal Nabilansyah | Temuan/Findings, Partisipan, Catatan(Redesign) | 25 |
| 103022400114 | Joanne Agnesia Nempung | Latar Belakang, Perbandingan Temuan Riset dengan skor SUS Seelumnya | 25 |


---

## Bagian 5. Project 04 (isi `project4.md`, apa adanya)

---

**Project 04 — Insight Statements & Design Opportunities**

## Insight Tiap Predisposition

##### Predisposition 1: Fungsi inti Danta Yoga (daftar kelas, top-up, dan pembatalan) sudah mudah digunakan, sehingga redesain difokuskan meningkatkan kualitas pengalaman, bukan mengubah alur utama.

|  |  |  |
| --- | --- | --- |
| **No.** | **Observation Statement** | **Sumber Data** |
| 1.1 | Seluruh 6 partisipan berhasil melakukan top-up kuota dengan success rate 100% dan skor opinion 5.0/5 (100% rated 5). | Maze Data (Task 4) |
| 1.2 | Seluruh partisipan mengecek kelas yang sudah dibooking dalam rata-rata 12.4 detik dengan skor 5.0/5, alur tercepat sekaligus benchmark. | Maze Data (Task 1) |
| 1.3 | Seluruh partisipan berhasil mengecek riwayat transaksi (100%, skor 4.8/5), namun P2 menyatakan "saya bingung cari kemana". | Maze Data (Task 3), Kuesioner P2 |
| 1.4 | Task mendaftar kelas menjadi satu-satunya task dengan success rate di bawah 100% (83.3%); P3 abandon setelah halaman "Daftar" dead-end ("Tidak ada tombol eksekusi"), yang menandakan masalah prototipe dan bukan konsep alur. | Maze Data (Task 2), Transkrip & Kuesioner P3 |
| 1.5 | Rata-rata SUS 77.5 (di atas patokan 68) dengan rentang lebar 67.5 sampai 95.0, dan P2 serta P6 berada di bawah 68. | Kuesioner SUS |
| 1.6 | Dimensi pragmatik semantic differential konsisten tinggi (Kejelasan 6.0, Kepraktisan 6.0, Prediktif 6.2). | Kuesioner Semantic Differential |

##### Insight Statement

|  |  |  |  |
| --- | --- | --- | --- |
| **No.** | **Insight Statement** | **Be-/Do-/Motor-Goals Terkait** | **Universal Psychological Need Terkait** |
| I1 | Karena top-up dan pengecekan jadwal berhasil 100% dengan skor sempurna 5.0/5 serta waktu tercepat (12.4 detik), kemungkinan pengguna sudah memiliki mental model yang matang dan berulang pada alur transaksi inti, sehingga yang mereka harapkan lebih pada konsistensi kualitas di seluruh aplikasi daripada perubahan alur, sebab hal ini terkait dengan do-goal "top-up dan melihat jadwal" dan motor-goal "memilih paket, metode bayar, dan memindai QRIS", serta kebutuhan Competence (merasa mampu menyelesaikan transaksi tanpa hambatan). | Do-goal: top-up & melihat jadwal. Motor-goal: memilih paket/metode bayar, memindai QRIS. | Competence, Security |
| I2 | Karena task riwayat transaksi berhasil 100% tetapi P2 tetap "bingung cari kemana", kemungkinan keberhasilan pengguna lebih ditopang oleh penjelajahan (trial-and-error) daripada pemahaman struktur menu, sebab hal ini terkait dengan do-goal "mengecek sisa kuota dan riwayat" dan be-goal "percaya diri mengatur kuota", serta kebutuhan Competence (mampu menemukan tanpa usaha berlebih) dan Autonomy (merasa memegang kendali atas alurnya sendiri). | Do-goal: mengecek riwayat & sisa kuota. Be-goal: percaya diri mengatur kuota. | Competence, Autonomy |
| I3 | Karena satu-satunya kegagalan task (booking, 83.3%) berasal dari dead-end pada prototipe, kemungkinan konsep alur pendaftaran kelas sudah sesuai harapan pengguna sehingga redesain tidak perlu menyentuh alur itu, sebab hal ini terkait dengan do-goal "mendaftar kelas" dan motor-goal "menekan tombol Daftar", serta kebutuhan Competence (rasa berhasil menyelesaikan pendaftaran). | Do-goal: mendaftar kelas. Motor-goal: menekan tombol Daftar. | Competence |
| I4 | Karena skor SUS bervariasi lebar (67.5 sampai 95.0) dengan 2 dari 6 partisipan di bawah 68, kemungkinan rasa mahir (fluency) belum merata dan bergantung pada latar belakang segmen, sehingga sebagian pengguna masih merasa perlu usaha ekstra untuk menguasai aplikasi, sebab hal ini terkait dengan be-goal "percaya diri mengatur kuota dan pembayaran", serta kebutuhan Competence dan Autonomy (tidak bergantung pada bantuan orang lain). | Be-goal: percaya diri mengatur kuota & pembayaran. | Competence, Autonomy |
| I5 | Karena dimensi pragmatik tinggi (6.0 sampai 6.2) sementara dimensi hedonic jauh lebih rendah, kemungkinan pengguna menilai aplikasi berfungsi baik secara kognitif tetapi tidak memperoleh dorongan emosional untuk kembali memakainya, sebab hal ini terkait dengan be-goal "merasa tenang dan senang saat memakai", serta kebutuhan Stimulation (rangsangan/kebaruan) yang belum terpenuhi meski fungsionalitas sudah aman. | Be-goal: merasa tenang/nyaman saat memakai. | Stimulation |

##### Predisposition 2: Istilah "kuota" yang ambigu dan menu yang terlalu banyak di bagian atas membuat pengguna sulit menemukan informasi kuota dan bernavigasi, sehingga redesain perlu memperjelas terminologi dan menyederhanakan struktur navigasi.

|  |  |  |
| --- | --- | --- |
| **No.** | **Observation Statement** | **Sumber Data** |
| 2.1 | 5 dari 6 partisipan (83.3%) mengartikan "kuota kelas" sebagai "batas jumlah peserta dalam satu kelas", bukan jatah pertemuan milik pengguna; hanya P3 yang menjawab benar di kuesioner, padahal di wawancara pembuka P3 juga menjawab "pembatasan jumlah aplikan yang boleh ikut". | Kuesioner & Transkrip (semua partisipan) |
| 2.2 | P1 memahami istilah dengan tebak-menebak ("Kuota di aplikasi ini, batas jumlah. Oh, atau ini nggak sih?") dan baru paham arti yang dimaksud setelah diberi penjelasan/konteks. | Transkrip P1 (Maze & Wawancara Akhiran) |
| 2.3 | Pengguna lama (P3, IRT) dan pengguna melek digital (P5 "batas member untuk kelas"; P6 "Kota yang berkelas?") juga salah mengartikan istilah ini. | Transkrip P3, P5, P6 |
| 2.4 | Task melihat kuota memiliki misclick rate 35.7% dan durasi rata-rata 42.2 detik, salah satu yang tertinggi dan terlama meskipun success rate 100%. | Maze Data (Task 5) |
| 2.5 | P2 (IRT) mengeluhkan navigasi atas: "cukup repot kalau harus tekan tombol yang di atas buat pindah-pindah". | Kuesioner P2 |
| 2.6 | P3 menilai fitur top-up di halaman Profil dan di tombol bawah saling redundant. | Kuesioner P3 |

##### Insight Statement

|  |  |  |  |
| --- | --- | --- | --- |
| No | Insight Statement | Be-/Do-/Motor-Goals Terkait | Universal Psychological Need Terkait |
| I1 | Karena 83.3% partisipan mengartikan "kuota" sebagai batas peserta kelas, kemungkinan pengguna otomatis memetakan kata "kuota" ke makna yang paling familiar dari konteks lain (kapasitas peserta) lantaran antarmuka tidak menyediakan konteks penjelas yang meluruskan maknanya, sebab hal ini terkait dengan do-goal "mengecek sisa kuota" dan be-goal "percaya diri mengatur kuota", serta kebutuhan Competence (memahami informasi dengan benar tanpa salah tafsir). | Do-goal: mengecek sisa kuota. Be-goal: percaya diri mengatur kuota. | Competence, Autonomy |
| I2 | Karena P1 baru memahami arti "kuota" setelah diberi penjelasan verbal oleh fasilitator, kemungkinan antarmuka mengandalkan recall atas istilah internal dan bukan recognition lewat penamaan yang akrab, sehingga pemahaman tidak dapat dicapai secara mandiri, sebab hal ini terkait dengan be-goal "merasa tenang dan percaya diri" dan kebutuhan Competence (tidak merasa bodoh saat memakai aplikasi). | Be-goal: percaya diri saat mengatur kuota. | Competence |
| I3 | Karena pengguna lama maupun pengguna melek digital (P3, P5, P6) ikut salah mengartikan, kemungkinan istilah itu sendiri tidak self-explanatory, terlepas dari seberapa berpengalaman penggunanya, sebab hal ini terkait dengan do-goal "mengecek sisa kuota" dan kebutuhan Competence (istilah seharusnya dapat dipahami siapa pun, termasuk pengguna baru). | Do-goal: mengecek sisa kuota. | Competence |
| I4 | Karena task melihat kuota mencatat misclick 35.7% dan durasi 42.2 detik meski akhirnya berhasil, kemungkinan pengguna menemukan informasi kuota lewat coba-coba di beberapa tempat dan bukan melalui jalur yang mudah diprediksi, sebab hal ini terkait dengan do-goal "mengecek sisa kuota", motor-goal "mengetuk menu navigasi", serta kebutuhan Autonomy (kendali atas jalur pencarian) dan Competence (efisiensi). | Do-goal: mengecek sisa kuota. Motor-goal: mengetuk menu navigasi/Profil. | Autonomy, Competence |
| I5 | Karena P2 mengeluhkan navigasi atas yang repot sementara P3 menyoroti fitur top-up yang muncul di dua lokasi (Profil dan tombol bawah), kemungkinan pengguna membawa mental model navigasi dari aplikasi lain (bottom navigation) dan mengharapkan satu jalur tunggal yang konsisten, sebab hal ini terkait dengan motor-goal "mengetuk menu navigasi" dan be-goal "percaya diri mengatur kuota dan pembayaran", serta kebutuhan Autonomy (pilihan jalur yang jelas) dan Competence (navigasi tanpa usaha berlebih). | Motor-goal: mengetuk menu navigasi/Profil. Be-goal: percaya diri mengatur kuota. | Autonomy, Competence |

##### Predisposition 3: Tampilan visual yang lebih menarik, konsisten, dan responsif akan membuat pengalaman memesan kelas lebih menyenangkan dan mendorong pengguna kembali menggunakan Danta Yoga.

| **No.** | **Observation Statement** | **Sumber Data** |
| --- | --- | --- |
| 3.1 | Dimensi "Inovatif Design" memperoleh skor terendah pada semantic differential, rata-rata hanya 3.8/7, dengan P4 memberi 1/7 dan P2 memberi 2/7. | Kuesioner Semantic Differential |
| 3.2 | P4 memberi skor Ketertarikan 1/7 dan menyebut "Terlalu membosankan, cari UI design yang cocok buat target audience tapi tetap bagus". | Kuesioner P4 |
| 3.3 | P1 menyebut tampilan "Bagus, tapi terlalu polos" dan "Kurang berwarna aja", serta menyarankan adanya logo dan elemen warna tambahan. | Transkrip Wawancara Akhiran P1 |
| 3.4 | P2 menyebut tampilan "terlalu banyak teks". | Kuesioner P2 |
| 3.5 | P5 menyebut "Warnanya adem" dan memberi Ketertarikan 7/7. | Kuesioner & Transkrip P5 |
| 3.6 | Terdapat gap antara dimensi pragmatik (6.0 sampai 6.2/7) dan hedonic (Ketertarikan 5.3, Kesan 5.5, Inovatif 3.8). | Kuesioner Semantic Differential |
| 3.7 | P3 mengaitkan tampilan dengan kepercayaan: "Kalau aplikasinya aja udah kayak bodoh, ya kita nggak percaya lah. Look smart, look kayak bisa dipercaya gitu." | Kuesioner P3 |

##### Insight Statement

| **No.** | **Insight Statement** | **Be-/Do-/Motor-Goals Terkait** | **Universal Psychological**  **Need Terkait** |
| --- | --- | --- | --- |
| I1 | Karena skor "Inovatif Design" paling rendah (3.8/7) di antara semua dimensi, kemungkinan tampilan dinilai tidak menawarkan kebaruan visual sehingga gagal membangun keterikatan emosional dengan pengguna, sebab hal ini terkait dengan be-goal "merasa senang dan ingin kembali memakai aplikasi" dan kebutuhan Stimulation (rangsangan/kebaruan) yang belum terpenuhi. | Be-goal: merasa senang & ingin kembali. | Stimulation |
| I2 | Karena P4 (mahasiswa melek digital) memberi 1/7 untuk Ketertarikan dan menilai tampilan "terlalu membosankan", kemungkinan segmen dengan eksposur aplikasi modern yang tinggi membandingkan Danta Yoga dengan standar visual aplikasi lain, sehingga produk ini terasa kurang meyakinkan bagi mereka, sebab hal ini terkait dengan be-goal "merasa memakai produk yang meyakinkan" dan kebutuhan Stimulation serta Popularity/Influence (kesan produk yang mutakhir dan layak dibanggakan). | Be-goal: merasa memakai produk meyakinkan. | Stimulation, Popularity/Influence |
| I3 | Karena P1 menyebut "terlalu polos" dan "kurang berwarna" sementara P2 menyebut "terlalu banyak teks", kemungkinan pengguna merasakan kekurangan isyarat visual (ilustrasi, hierarki tipografi, kontras) sehingga halaman terasa berat dan monoton untuk dipindai, sebab hal ini terkait dengan be-goal "merasa nyaman saat memakai" dan kebutuhan Physical Thriving (kenyamanan visual) serta Stimulation. | Be-goal: merasa nyaman saat memakai. | Physical Thriving, Stimulation |
| I4 | Karena gap antara dimensi pragmatik (6.0) dan hedonic (3.8 sampai 5.5) cukup lebar, kemungkinan usability yang baik belum otomatis menghasilkan pengalaman yang menyenangkan, sehingga pengguna memandang aplikasi sekadar sebagai alat fungsional dan tidak menemukan makna atau kenikmatan dalam menggunakannya, sebab hal ini terkait dengan be-goal "merasa senang dan ingin kembali memakai aplikasi" dan kebutuhan Self-actualization/Meaning serta Stimulation. | Be-goal: merasa senang & ingin kembali. | Self-actualization/  Meaning, Stimulation |
| I5 | Karena P3 mengaitkan tampilan yang tampak "bodoh" dengan hilangnya kepercayaan, sementara P5 justru mengapresiasi warna pink sebagai "adem", kemungkinan pengguna memakai estetika sebagai isyarat kredibilitas (halo effect), terutama dalam konteks transaksi, dan warna pink brand sudah menjadi fondasi yang tepat sehingga yang dibutuhkan adalah variasi tone, sebab hal ini terkait dengan be-goal "merasa tenang, aman, dan percaya diri saat transaksi" dan kebutuhan Security serta Physical Thriving. | Be-goal: merasa tenang, aman & percaya diri saat transaksi. | Security, Physical Thriving |

## Rangkuman Insight & Problem Space

**Statement Insight Menyeluruh (kesimpulan lintas-Predisposition):**

Hasil riset menunjukkan bahwa aplikasi Danta Yoga telah mampu mendukung kebutuhan fungsional pengguna, tetapi pengalaman pengguna belum sepenuhnya memberikan rasa percaya diri, kenyamanan, dan ketertarikan untuk menggunakannya kembali. Hal ini terlihat dari rata-rata skor SUS sebesar 77,5 dan keberhasilan tinggi pada sebagian besar task, tetapi 83,3% partisipan masih salah mengartikan istilah “kuota kelas” sebagai batas jumlah peserta, bukan jumlah sesi kelas yang dimiliki pengguna. Selain itu, struktur navigasi yang kurang konsisten membuat pengguna membutuhkan waktu dan percobaan lebih banyak untuk menemukan informasi kuota dan riwayat transaksi. Dari sisi visual, skor inovasi desain yang hanya 3,8/7 menunjukkan bahwa aplikasi dinilai cukup fungsional, tetapi belum cukup menarik dan berkesan. Riset juga menemukan kurangnya transparansi feedback mengenai konsekuensi pembatalan kelas.

Dengan demikian, peluang redesain terletak pada peningkatan kejelasan informasi, kemudahan menemukan fitur, daya tarik visual, serta transparansi status dan konsekuensi tindakan, tanpa mengubah alur utama yang sudah berjalan baik. Perbaikan ini diharapkan dapat meningkatkan rasa mampu (Competence), kendali pengguna (Autonomy), keamanan (Security), dan ketertarikan (Stimulation) dalam menggunakan aplikasi Danta Yoga.

#### Problem Space

|  |  |  |  |
| --- | --- | --- | --- |
| No | Problem Space | Insight/Predisposition Yang Mendasari | Bagian Desain Lama yang Terkait |
| 1 | Kejelasan terminologi dan informasi kuota - Pengguna kesulitan memahami makna kuota sebagai jumlah sesi kelas yang dimiliki, sehingga membutuhkan penjelasan tambahan untuk memahami informasi tersebut dengan benar. | PD2  Insight I1, I3, I4 | Penamaan menu kuota, halaman informasi kuota, dan tampilan sisa sesi kelas. |
| 2 | Kemudahan menemukan fitur dan konsistensi navigasi - Pengguna membutuhkan waktu dan percobaan lebih banyak untuk menemukan kuota dan riwayat transaksi karena struktur navigasi kurang sesuai dengan ekspektasi mereka dan terdapat fitur yang berulang di beberapa lokasi. | PD2  Insight I4, I5 | Struktur menu navigasi atas, menu Profil, navigasi bawah, serta akses ke kuota dan riwayat transaksi. |
| 3 | Kualitas visual dan hierarki informasi - Tampilan yang terlalu polos, monoton, dan didominasi teks membuat aplikasi kurang menarik serta menyulitkan pengguna memindai informasi dengan nyaman. | PD3  Insight I1, I3, I4 | Palet warna, kontras, tipografi, tata letak konten, dan elemen visual pada halaman aplikasi. |
| 4 | Persepsi kredibilitas dan rasa aman pengguna - Pengguna dapat menjadikan kualitas visual sebagai petunjuk untuk menilai kredibilitas aplikasi, terutama ketika melakukan transaksi. Tampilan yang kurang meyakinkan berpotensi mengurangi kepercayaan mereka. | PD3  Insight I5 | Tampilan halaman top-up, informasi transaksi, dan konsistensi visual antarmuka. |
| 5 | Konsistensi pengalaman pada fungsi yang sudah berjalan baik - Meskipun fungsi inti relatif mudah digunakan, variasi skor SUS menunjukkan bahwa pengalaman belum konsisten bagi semua pengguna dan beberapa hambatan masih muncul pada navigasi serta interaksi. | PD1  Insight I2, I3, I4, I5 | Alur pendaftaran kelas, akses fitur berulang, interaksi tombol Profil, dan konsistensi komponen antarmuka. |

## Design Opportunities (Jobs-to-be-Done)

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| No. | Jobs-to-be-Done Statement | Be-/Do-/Motor-Goal Terkait | Psychological Need Terkait | Problem Space Terkait |
| 1. | Ketika melakukan top-up dan melihat jadwal, saya ingin pola interaksi dan respons diseluruh aplikasi konsisten, sehingga saya bisa menyelesaikan aktivitas tanpa hambatan. | **Do-goal:** Melakukan top-up dan melihat jadwal.  **Motor-goal:** Memilih paket, metode pembayaran, dan memindai QRIS.  **Be-goal:** Menjadi pengguna yang merasa kompeten dan percaya diri saat bertransaksi. | Competence: Pengguna merasa mampu menyelesaikan transaksi secara mandiri dan tanpa hambatan. | Konsistensi pengalaman pada fungsi yang sudah berjalan baik. |
| 2. | Ketika ingin melihat riwayat transaksi, saya ingin menemukan informasi tersebut melalui navigasi yang jelas dan mudah dipahami, sehingga saya bisa menyelesaikan satu aktivitas tanpa perlu menjelajah seluruh aplikasi. | **Do-goal:** Mengecek sisa kuota dan riwayat transaksi.  **Motor-goal:** Memilih menu riwayat, membuka detail transaksi, dan memeriksa informasi kuota.  Be-goal: Menjadi pengguna yang percaya diri dalam mengelola kuota. | Competence: Pengguna dapat menemukan informasi dengan mudah tanpa usaha berlebih.    Autonomy: Pengguna merasa memiliki kendali atas navigasi dan proses pencarian informasi. | Kemudahan menemukan fitur dan konsistensi navigasi. |
| 3. | Ketika ingin mendaftar sebuah kelas, saya ingin alur pendaftaran hingga transaksi jelas, sehingga saya bisa memesan dan mendapatkan konfirmasi keberhasilan pesanan. | **Do-goal:** Mendaftar kelas.  **Motor-goal:** Menekan tombol Daftar dan melanjutkan langkah pendaftaran hingga selesai.  **Be-goal:** Menjadi pengguna yang yakin bahwa proses pendaftarannya berhasil. | Competence: Pengguna merasakan keberhasilan dan memahami bahwa tindakannya telah menghasilkan keluaran yang diharapkan. | Transparansi feedback dan konsekuensi tindakan. |
| 4. | Ketika menggunakan aplikasi dan menghadapi fitur yang belum familiar, saya ingin mendapatkan petunjuk dan umpan balik yang mudah dipahami, sehingga saya bisa memahami aplikasi dengan bertahap dan tidak bergantung pada bantuan orang lain. | **Do-goal:** Mengelola kuota dan menyelesaikan pembayaran.  **Motor-goal:** Menavigasi menu, memahami instruksi, mengisi informasi, dan menyelesaikan transaksi.  **Be-goal:** Menjadi pengguna yang mahir dan mandiri dalam menggunakan aplikasi. | Competence: Pengguna merasa mampu memahami dan mengoperasikan aplikasi.  Autonomy: Pengguna mampu menyelesaikan tugas tanpa selalu membutuhkan bantuan eksternal. | Kejelasan terminologi dan informasi kuota. |
| 5. | Ketika melakukan transaksi atau mengelola kuota dalam aktivitas sehari-hari, saya ingin memiliki kesan dan pengalaman yang menyenangkan, sehingga saya bisa merasa nyaman untuk menggunakan aplikasinya kembali. | **Do-goal**: Melakukan transaksi dan mengelola kuota secara rutin.  **Motor-goal:** Berinteraksi dengan elemen antarmuka, menyelesaikan transaksi, dan melihat umpan balik keberhasilan.  **Be-goal:** Menjadi pengguna yang merasa nyaman, senang, dan terhubung dengan pengalaman penggunaan aplikasi. | Stimulation: Pengguna memperoleh pengalaman yang menarik, variasi, dan kebaruan tanpa mengorbankan kemudahan penggunaan | Kualitas visual dan hierarki informasi. |

### Aktivitas/Kontribusi Masing-masing Anggota

|  |  |  |  |
| --- | --- | --- | --- |
| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| 103022400003 | Rifky Muhammad Prayudhi | Revisi Project 3, Wawancara tambahan (untuk memenuhi requirements 8 orang yang kemarin kurang) | 25 |
| 103022400073 | Muhamad Naufal Nabilansyah | Insight untuk setiap Predisposition | 25 |
| 103022400114 | Joanne Agnesia Nempung | Jobs-to-be-Done | 25 |
| 103022430015 | Aruna Jannu Rezasyah | Insight & Problem Space | 25 |


---

## Bagian 6. Project 05 (isi `project5.md`, apa adanya)

---

**Project 05 — Design Opportunities, Value/Be-Goals & Design Principles**

## Value / Be-Goals Menyeluruh

*Sebelum menentukan opportunity per masalah, rumuskan dulu Value/Be-Goals menyeluruh yang ingin disasar redesain ini secara keseluruhan (nilai besar apa yang ingin dirasakan pengguna setelah redesain (mis. "pengguna merasa percaya diri dan tidak ragu saat bertransaksi")).*

**Value / Be-Goals Menyeluruh (Redesain):**

Redesain Danta Yoga bertujuan membuat pengguna merasa percaya diri, tenang, dan memegang kendali saat mengelola pertemuan kelas dan pembayaran, serta merasa senang dan yakin dengan produk sehingga ingin kembali memakainya. Nilai ini diturunkan dari *be-goal* pengguna, yaitu menjadi pengguna yang mahir dan mandiri, percaya diri mengatur kuota dan pembayaran, serta merasa nyaman, senang, dan yakin saat memakai aplikasi. *Be-goal* tersebut dicapai lewat *do-goal* mengecek sisa kuota dan riwayat transaksi, mengelola kuota, melakukan top-up, serta melakukan transaksi secara rutin. *Do-goal* ini dijalankan melalui *motor-goal* mengetuk menu navigasi, memahami instruksi dan istilah, memilih paket dan metode bayar, serta melihat umpan balik keberhasilan.

Riset Project 04 menunjukkan bahwa fungsi inti sudah baik (SUS 77,5), tetapi pengalaman belum mendukung *be-goal* tersebut. Pengguna menemukan riwayat dan sisa kuota lewat coba-coba (misclick 35,7%, durasi 42,2 detik), sebanyak 83,3% partisipan salah mengartikan “kuota” sebagai batas peserta kelas, dan skor *Inovatif Design* hanya 3,8/7. Gap yang lebar antara dimensi pragmatik (6,0) dan hedonik (3,8 sampai 5,5) menunjukkan bahwa aplikasi dinilai berfungsi baik secara kognitif, tetapi belum memberi dorongan emosional dan rasa yakin untuk dipakai kembali.

Kesenjangan ini terkait dengan empat kebutuhan psikologis universal. Autonomy (memegang kendali atas jalur navigasi) dan Competence (mampu memahami istilah dan menyelesaikan aktivitas tanpa bantuan orang lain) menjadi fokus untuk kemudahan menemukan fitur dan kejelasan istilah. Stimulation (pengalaman yang segar dan berkesan) serta Physical Thriving (kenyamanan dan rasa yakin saat memindai tampilan) menjadi fokus untuk kualitas visual dan keterikatan emosional.

Kebutuhan tersebut dirumuskan dalam tiga *Jobs-to-be-Done*. Pertama, ketika ingin melihat riwayat transaksi, pengguna ingin menemukannya lewat navigasi yang jelas tanpa menjelajah seluruh aplikasi. Kedua, ketika menghadapi fitur yang belum familiar, pengguna ingin petunjuk dan umpan balik yang mudah dipahami agar belajar bertahap tanpa bergantung pada orang lain. Ketiga, ketika bertransaksi atau mengelola kuota, pengguna ingin kesan dan pengalaman yang menyenangkan sehingga nyaman memakai aplikasi kembali.

## Design Opportunities (Jobs-to-be-Done)

*Dari seluruh Design Opportunities yang telah Anda hasilkan di Project 04, pilih minimum 2 opportunity terbaik untuk dikembangkan lebih lanjut. Anda boleh menyalin ulang JTBD statement-nya di sini (tidak perlu membuat JTBD baru), lalu jelaskan alasan pemilihannya.*

#### Opportunity 1

**JTBD Statement:**

Ketika ingin melihat riwayat transaksi, saya ingin menemukan informasi tersebut melalui navigasi yang jelas dan mudah dipahami, sehingga saya bisa menyelesaikan satu aktivitas tanpa perlu menjelajah seluruh aplikasi.

**Alasan Pemilihan (tekankan Value/Be-Goals yang disasar):**

* **Fakta/Latar Belakang Masalah:**

Task riwayat transaksi berhasil 100% tetapi P2 tetap "bingung cari kemana", kemungkinan keberhasilan pengguna lebih ditopang oleh penjelajahan (trial-and-error). Hal tersebut memengaruhi nilai dimensi pragmatik semantic differential konsisten tinggi (Kejelasan 6.0, Kepraktisan 6.0, Prediktif 6.2), kemungkinan pengguna menilai aplikasi berfungsi baik secara kognitif tetapi tidak memperoleh dorongan emosional untuk kembali memakainya.

* **Alasan:**

Tidak adanya tombol navigasi utama membuat pengguna harus menjelajahi halaman satu per satu untuk menemukan menu yang diinginkan. Kondisi ini membuka peluang untuk menghadirkan *bottom navigation bar* agar pengguna dapat menemukan fitur secara langsung, sehingga keberhasilan tugas terasa lancar dan menyenangkan.

**Bagian Desain Lama yang Disasar:**

Berdasarkan alasan pemilihan tersebut, kami memperbaiki halaman Homepage dengan penambahan *bottom navigation bar*.

**Target Peningkatan yang Diharapkan (mis. kenaikan skor SUS item tertentu, atau indikator lainnya):**

Dari permasalahan tersebut, kami berharap bisa memperbaiki kebutuhan Stimulation sehingga merasa nyaman ketika menggunakan aplikasi serta meningkatkan kemudahan bernavigasi untuk melihat beranda, jadwal kelas, melakukan pemesanan kelas, riwayat transaksi, dan profile.

#### Opportunity 2

**JTBD Statement:**

Ketika menggunakan aplikasi dan menghadapi fitur yang belum familiar, saya ingin mendapatkan petunjuk dan umpan balik yang mudah dipahami, sehingga saya bisa memahami aplikasi dengan bertahap dan tidak bergantung pada bantuan orang lain.

**Alasan Pemilihan (tekankan Value/Be-Goals yang disasar):**

* **Fakta/Latar Belakang Masalah:**

Sebanyak 5 dari 6 partisipan mengartikan "kuota kelas" sebagai "batas jumlah peserta dalam satu kelas", bukan jatah pertemuan milik pengguna. Hal tersebut mengakibatkan 83.3% partisipan belum memahami maksud aplikasi dengan baik.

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

Dimensi “Inovatif Design” memperoleh skor terendah pada semantic differential dengan rata-rata hanya 3,8/7, karena dinilai tidak menawarkan kebaruan visual sehingga gagal membangun keterikatan emosional. Gap yang cukup lebar antara dimensi pragmatik (6,0) dan hedonik (3,8 sampai 5,5) menunjukkan bahwa usability yang baik belum otomatis menghasilkan pengalaman yang menyenangkan, sehingga aplikasi dipandang sekadar alat fungsional.

* **Alasan:**

Masalah ini membuka peluang untuk memperbaiki desain melalui inovasi kebaruan visual serta pengalaman pengguna yang lebih baik untuk membangun keterikatan emosial. Rendahnya skor ini membuktikan kurang nyamannya aplikasi untuk digunakan berulang.

**Bagian Desain Lama yang Disasar:**

Berdasarkan alasan pemilihan tersebut, kami mengubah dan mereview kembali semua halaman.

**Target Peningkatan yang Diharapkan (mis. kenaikan skor SUS item tertentu, atau indikator lainnya):**

Perbaikan diharapkan bisa meningkatkan skor "Inovatif Design" dan memperkecil gap dimensi pragmatic & hedonic merasa senang & ingin kembali serta merasa yakin dengan produk.

## PRInCiPleS Diagram

*Kaitkan design opportunities diatas dengan Predisposition dan Insight Statement. Sampaikan dalam bentuk PRInCiPleS diagram: Predisposition → Insight → Opportunity.*

![PRInCiPleS Diagram](gambar/principles-diagram.png)

| **Predisposition** | **Insight** | **Opportunity** |
| --- | --- | --- |
| PD2. Istilah "kuota" yang ambigu dan menu yang terlalu banyak di bagian atas membuat pengguna sulit menemukan informasi kuota dan bernavigasi, sehingga redesain perlu memperjelas terminologi dan menyederhanakan struktur navigasi. | **I1.** Karena 83.3% partisipan mengartikan "kuota" sebagai batas peserta kelas, kemungkinan pengguna otomatis memetakan kata "kuota" ke makna yang paling familiar dari konteks lain (kapasitas peserta) lantaran antarmuka tidak menyediakan konteks penjelas yang meluruskan maknanya, sebab hal ini terkait dengan do-goal "mengecek sisa kuota" dan be-goal "percaya diri mengatur kuota", serta kebutuhan Competence (memahami informasi dengan benar tanpa salah tafsir). | O2. Istilah jatah kelas yang jelas, sehingga pengguna memahami sisa pertemuannya tanpa perlu dijelaskan orang lain. |
|  | **I2.** Karena P1 baru memahami arti "kuota" setelah diberi penjelasan verbal oleh fasilitator, kemungkinan antarmuka mengandalkan recall atas istilah internal dan bukan recognition lewat penamaan yang akrab, sehingga pemahaman tidak dapat dicapai secara mandiri, sebab hal ini terkait dengan be-goal "merasa tenang dan percaya diri" dan kebutuhan Competence (tidak merasa bodoh saat memakai aplikasi). |  |
|  | **I3.** Karena pengguna lama maupun pengguna melek digital (P3, P5, P6) ikut salah mengartikan, kemungkinan istilah itu sendiri tidak self-explanatory, terlepas dari seberapa berpengalaman penggunanya, sebab hal ini terkait dengan do-goal "mengecek sisa kuota" dan kebutuhan Competence (istilah seharusnya dapat dipahami siapa pun, termasuk pengguna baru). |  |
|  | **I4.** Karena task melihat kuota mencatat misclick 35.7% dan durasi 42.2 detik meski akhirnya berhasil, kemungkinan pengguna menemukan informasi kuota lewat coba-coba di beberapa tempat dan bukan melalui jalur yang mudah diprediksi, sebab hal ini terkait dengan do-goal "mengecek sisa kuota", motor-goal "mengetuk menu navigasi", serta kebutuhan Autonomy (kendali atas jalur pencarian) dan Competence (efisiensi). | O1. Satu jalur navigasi yang bisa ditebak, sehingga sisa pertemuan dan riwayat transaksi ditemukan tanpa menjelajah seluruh aplikasi. |
|  | **I5.** Karena P2 mengeluhkan navigasi atas yang repot sementara P3 menyoroti fitur top-up yang muncul di dua lokasi (Profil dan tombol bawah), kemungkinan pengguna membawa mental model navigasi dari aplikasi lain (bottom navigation) dan mengharapkan satu jalur tunggal yang konsisten, sebab hal ini terkait dengan motor-goal "mengetuk menu navigasi" dan be-goal "percaya diri mengatur kuota dan pembayaran", serta kebutuhan Autonomy (pilihan jalur yang jelas) dan Competence (navigasi tanpa usaha berlebih). |  |
| PD3. Tampilan visual yang lebih menarik, konsisten, dan responsif akan membuat pengalaman memesan kelas lebih menyenangkan dan mendorong pengguna kembali menggunakan Danta Yoga. | **I1.** Karena skor "Inovatif Design" paling rendah (3.8/7) di antara semua dimensi, kemungkinan tampilan dinilai tidak menawarkan kebaruan visual sehingga gagal membangun keterikatan emosional dengan pengguna, sebab hal ini terkait dengan be-goal "merasa senang dan ingin kembali memakai aplikasi" dan kebutuhan Stimulation (rangsangan/kebaruan) yang belum terpenuhi. | O3. Pengalaman visual yang berkesan tanpa meninggalkan pink, sehingga aplikasi terasa hidup, nyaman, dan terpercaya. |
|  | **I3.** Karena P1 menyebut "terlalu polos" dan "kurang berwarna" sementara P2 menyebut "terlalu banyak teks", kemungkinan pengguna merasakan kekurangan isyarat visual (ilustrasi, hierarki tipografi, kontras) sehingga halaman terasa berat dan monoton untuk dipindai, sebab hal ini terkait dengan be-goal "merasa nyaman saat memakai" dan kebutuhan Physical Thriving (kenyamanan visual) serta Stimulation. |  |
|  | **I4.** Karena gap antara dimensi pragmatik (6.0) dan hedonic (3.8 sampai 5.5) cukup lebar, kemungkinan usability yang baik belum otomatis menghasilkan pengalaman yang menyenangkan, sehingga pengguna memandang aplikasi sekadar sebagai alat fungsional dan tidak menemukan makna atau kenikmatan dalam menggunakannya, sebab hal ini terkait dengan be-goal "merasa senang dan ingin kembali memakai aplikasi" dan kebutuhan Self-actualization/Meaning serta Stimulation. |  |
|  | **I5.** Karena P3 mengaitkan tampilan yang tampak "bodoh" dengan hilangnya kepercayaan, sementara P5 justru mengapresiasi warna pink sebagai "adem", kemungkinan pengguna memakai estetika sebagai isyarat kredibilitas (halo effect), terutama dalam konteks transaksi, dan warna pink brand sudah menjadi fondasi yang tepat sehingga yang dibutuhkan adalah variasi tone, sebab hal ini terkait dengan be-goal "merasa tenang, aman, dan percaya diri saat transaksi" dan kebutuhan Security serta Physical Thriving. |  |

Catatan:

* **PD1** (fungsi inti sudah baik) tidak menjadi opportunity, melainkan batasan: alur inti tidak diubah dan SUS tidak boleh turun di bawah 77,5.
* Nomor insight mengikuti Project 04. I2 dipakai di O2 (pemahaman istilah hanya tercapai setelah dijelaskan); I4 terkait dua problem space dan dipetakan ke O1 karena menyangkut jalur pencarian.

### Tomorrow's Narrative & Design Principles per Opportunity

Contoh Design Principles:

![](data:image/png;base64...)

#### Opportunity 1

**Tomorrow’s Narrative:**

Saat pengguna ingin melihat riwayat transaksi atau mengecek sisa pertemuan, mereka menemukannya lewat satu jalur navigasi yang jelas dan mudah ditebak, misalnya di navigasi bawah seperti aplikasi lain yang sudah akrab, tanpa menu ganda dan tanpa membuka beberapa halaman dulu. Dalam satu atau dua ketukan mereka sudah sampai di informasi yang dicari, lalu menyelesaikan aktivitasnya tanpa menjelajah seluruh aplikasi.

Saat pengguna bertemu istilah atau fitur yang belum familiar, aplikasi langsung memberi petunjuk singkat di tempat yang sama. Kartu "Sisa Pertemuan", misalnya, menjelaskan dalam satu kalimat bahwa setiap kelas yang diikuti memakai 1 pertemuan, sedangkan jumlah tempat tersisa di sebuah kelas ditulis terpisah ("Sisa tempat: 16 orang"). Setiap kali mendaftar atau membatalkan kelas, aplikasi memberi umpan balik yang jelas ("1 pertemuan terpakai, sisa 7"). Pengguna baru pun memahami aplikasi sedikit demi sedikit tanpa bertanya ke admin atau bergantung pada orang lain, dan merasa percaya diri mengelola pertemuannya.

**Design Principle:**

**DP1.1 Satu istilah, satu makna.** Aplikasi Danta Yoga harus menawarkan istilah jatah kelas yang langsung dipahami siapa pun tanpa penjelasan lisan, ditulis konsisten di seluruh layar dan dipisahkan jelas dari kapasitas peserta kelas, sehingga pengguna merasa mampu membaca informasinya sendiri. (kebutuhan Competence)

**DP1.2 Satu tempat yang bisa ditebak.** Aplikasi Danta Yoga harus menawarkan satu lokasi sisa pertemuan yang dapat diprediksi dan mudah dijangkau dari navigasi utama sesuai pola aplikasi yang sudah akrab, tanpa jalur ganda, serta menampilkannya kembali saat pengguna mendaftar, membatalkan, atau top-up, sehingga pengguna tidak perlu menjelajah dan tetap merasa memegang kendali. (kebutuhan Autonomy dan Competence)

#### Opportunity 2

**Tomorrow’s Narrative:**

Saat pengguna baru pertama kali membuka Danta Yoga, aplikasi tidak langsung menjejali mereka dengan panduan panjang. Sambil memakai aplikasi, mereka diperkenalkan pada satu hal setiap kali hal itu relevan. pertama bahwa satu kelas yang diikuti memakai satu pertemuan, lalu bahwa "sisa tempat" di kartu kelas berbeda dari "sisa pertemuan" milik mereka sendiri, dan bahwa top-up hanya menambah jatah pertemuan, bukan menambah kursi di kelas. Setiap petunjuk singkat bisa ditutup atau dilewati, tidak muncul lagi setelah dibaca, dan tidak menghalangi langkah berikutnya.

Ketika pengguna menemukan istilah yang belum jelas di halaman lain, penjelasannya ada tepat di samping istilah itu, tanda tanya kecil di sebelah "Sisa Pertemuan: 6" membuka dua baris penjelasan beserta contoh angka, sedangkan di Pusat Bantuan aturan pembatalan dan pendaftaran dijelaskan dengan kalimat pendek dan contoh. Isi Pusat Bantuan dan Notifikasi memakai kata yang sama seperti di seluruh aplikasi, sehingga jawaban tidak berubah saat dicari di tempat berbeda. Setelah beberapa kali memakai aplikasi, petunjuk itu berhenti muncul dengan sendirinya. Pengguna baru pun tidak perlu menebak arti istilah yang dibacanya, dan bisa menyelesaikan pendaftaran pertamanya sendiri tanpa bertanya ke admin.

**Design Principle:**

**DP2.1 Belajar sambil jalan.** Aplikasi Danta Yoga harus menawarkan pengenalan istilah dan alur satu per satu tepat saat pertama kali relevan, bukan menumpuk panduan di awal, dengan setiap petunjuk bisa dilewati dan tidak muncul lagi setelah dipahami, sehingga pengguna baru memahami aplikasi secara bertahap tanpa merasa dibanjiri. (kebutuhan Competence)

**DP2.2 Penjelasan selalu satu ketukan dari istilahnya.** Aplikasi Danta Yoga harus menawarkan penjelasan singkat yang dapat dibuka tepat di samping istilah yang berpotensi disalahartikan, ditulis dengan kata yang biasa dipakai pengguna sehari-hari dan disertai contoh angka, serta memakai kalimat yang sama di Pusat Bantuan dan Notifikasi, sehingga pengguna tidak perlu menebak atau bertanya ke admin. (kebutuhan Competence dan Autonomy)

#### Opportunity 3

**Tomorrow’s Narrative:**

Saat pengguna melakukan transaksi atau mengelola pertemuan dalam aktivitas sehari-hari, mereka melihat tampilan yang tetap berwarna pink khas Danta Yoga tetapi lebih hidup: tone pink yang bervariasi untuk membedakan judul, kartu, dan tombol aksi, ilustrasi ringan di halaman yang kosong, serta hierarki huruf yang membuat informasi penting terbaca sekilas. Ketentuan kelas yang panjang diringkas menjadi poin-poin pendek yang bisa dibuka bila ingin membaca selengkapnya, jadi halaman tidak lagi terasa penuh teks.

Setelah berhasil mendaftar kelas atau membayar top-up, muncul animasi singkat yang ceria dan konfirmasi yang jelas, sehingga transaksi terasa aman dan menyenangkan. Mahasiswa yang terbiasa dengan aplikasi modern merasa aplikasi ini rapi dan bisa dipercaya, sedangkan ibu rumah tangga merasa nyaman melihatnya. Pengguna merasa senang memakainya, sehingga mau membuka Danta Yoga lagi pada pertemuan berikutnya.

**Design Principle:**

**DP2.1 Pink yang hidup.** Aplikasi Danta Yoga harus menawarkan tampilan yang tetap berwarna pink khas brand tetapi lebih hidup lewat variasi tone, kontras, ilustrasi, dan gerak ringan pada momen penting misalnya setelah berhasil mendaftar kelas, sehingga pengalaman terasa segar dan berkesan, bukan sekadar berfungsi. (kebutuhan Stimulation)

**DP2.2 Sekali pandang, terpercaya.** Aplikasi Danta Yoga harus menawarkan hierarki tipografi dan tata letak yang jelas dengan teks seperlunya, informasi panjang diringkas atau dilipat, sehingga halaman nyaman dipindai dan tampil rapi serta meyakinkan, terutama saat pengguna bertransaksi. (Physical Thriving)

### Design Critique terhadap Desain Lama

| Bagian Desain Lama (layar/elemen) | Design Principle yang Relevan | Catatan Kritik (bagaimana desain lama melanggar/belum memenuhi prinsip) |
| --- | --- | --- |
| Halaman Profil: kartu "Kuota: 0 Pertemuan" dan tombol Topup | DP1.1 Satu istilah, satu makna | Dua istilah ("Kuota" dan "Pertemuan") bersanding tanpa penjelasan, sehingga pengguna harus menebak maknanya. Di pengujian, 83,3% partisipan mengartikan "kuota" sebagai batas jumlah peserta, dan P1 baru paham setelah dijelaskan fasilitator. |
| Daftar Kelas: kartu kelas ("1 Kuota", "Sisa untuk 16 orang", "Kelas sudah penuh") | DP1.1 Satu istilah, satu makna | Kata "kuota" dipakai untuk jatah yang terpakai per kelas, sementara kapasitas peserta ditulis dengan kata lain di kartu yang sama tanpa pembeda visual. Dua makna bertemu di satu tempat, sehingga pemetaan "kuota = kapasitas peserta" mudah terjadi. |
| Pilih Paket (top-up): "Top-up kuota untuk 10 sesi" | DP1.1 Satu istilah, satu makna | Hal yang sama disebut "kuota" di kartu kelas, "pertemuan" di Profil, dan "sesi" di paket. Tiga istilah untuk satu hal membuat pengguna tidak yakin bahwa semuanya merujuk ke jatah yang sama. |
| Letak informasi sisa pertemuan dan top-up (Beranda, Profil, navigasi) | DP1.2 Satu tempat yang bisa ditebak | Sisa pertemuan hanya terlihat di Profil dan tidak muncul di Beranda, sedangkan top-up ada di Profil sekaligus di tombol bawah (P3 menilainya redundant). Task melihat kuota mencatat misclick 35,7% dan durasi 42,2 detik meski berhasil 100%, dan P2 menyebut navigasi atas repot, sehingga pengguna menemukan informasi lewat coba-coba. |
| Alur Batalkan Kelas: tombol Batalkan dan dialog konfirmasi | DP1.2 Satu tempat yang bisa ditebak | Dialog konfirmasi hanya menanyakan yakin atau tidak. Aturan pembatalan (maksimal H-2 pukul 11.00, pertemuan dikembalikan) hanya ada di halaman Pusat Bantuan, bukan di titik keputusan, sehingga pengguna tidak melihat dampak ke sisa pertemuannya saat membatalkan. |
| Beranda: banner promo, teks, dan galeri | DP2.1 Pink yang hidup | Banner promo bernuansa merah-hitam tidak selaras dengan palet pink brand, teks "Lorem ipsum" masih tampil, dan tidak ada ilustrasi atau variasi tone sebagai pendukung. Ini sejalan dengan komentar P1 ("terlalu polos", "kurang berwarna"), P4 ("terlalu membosankan"), dan skor Inovatif 3,8/7. |
| Halaman Syarat & Ketentuan, Pusat Bantuan, dan Detail Kelas (daftar ketentuan) | DP2.2 Sekali pandang, terpercaya | Sepuluh butir ketentuan ditampilkan sebagai teks penuh tanpa ringkasan atau hierarki, dan di Detail Kelas tombol "Daftar" menutupi bagian bawah daftar. Halaman sulit dipindai, sesuai komentar P2 ("terlalu banyak teks"). |

### Aktivitas/Kontribusi Masing-masing Anggota

|  |  |  |  |
| --- | --- | --- | --- |
| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| 103022400003 | Rifky Muhammad Prayudhi |  | 25 |
| 103022400073 | Muhamad Naufal Nabilansyah |  | 25 |
| 103022400114 | Joanne Agnesia Nempung |  | 25 |
| 103022430015 | Aruna Jannu Rezasyah |  | 25 |


---

## Bagian 7. Project 06 (isi `project6.md`, apa adanya)

---

**Project 06 - Concept Exploration & Concept Test Plan**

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
| 1 | Alur daftar kelas, top-up, dan pembatalan tidak diubah | PD1 dan skor task 4,9 sampai 5,0 pada pengujian awal. Perubahan pada alur ini berisiko menurunkan SUS 77,5. |
| 2 | Navigasi bawah memakai maksimal empat tab | I5 menunjukkan pengguna membawa mental model navigasi bawah. Lebih dari empat tab membuat label menyempit di layar ponsel. |
| 3 | “Sisa Pertemuan” dipakai sebagai istilah kerja, belum final | Masih perlu rapat. Konsep harus bisa mengganti label di satu tempat tanpa membongkar tata letak. |
| 4 | Pink tetap warna utama, tanpa warna brand baru | PD3-I5 dan komentar P5 (“adem”). Yang ditambah adalah variasi tone, bukan identitas baru. |
| 5 | Tidak menambah fitur di luar O1 sampai O3 | Ruang lingkup Project 05. Konsep yang menambah fitur tidak diuji pada siklus ini. |
| 6 | Semua konsep harus bisa dipahami tanpa fasilitator | PD2-I2: pemahaman baru tercapai setelah dijelaskan verbal. Konsep yang masih butuh penjelasan dianggap gagal. |
| 7 | Prototipe konsep harus punya tombol yang benar-benar berfungsi | Kegagalan daftar kelas 83,3% di pengujian sebelumnya berasal dari dead-end prototipe, bukan dari salah pengguna. |
| 8 | Angka di sketsa adalah contoh tampilan | Nilai seperti 6 pertemuan atau 16 orang hanya ilustrasi, bukan data pengguna sungguhan. |
| 9 | Data tetap 6 partisipan, P7 dan P8 belum di olah dan dimasukkan | Konsep tidak diklaim tervalidasi untuk segmen remaja 16 sampai 18 tahun. |

**Bagian Desain Lama yang menjadi konteks:**

* **Halaman Profil & Beranda**
  Kartu *"Kuota: 0 Pertemuan"* pada halaman Profil yang menggunakan istilah ambigu sehingga memicu salah tafsir pada 83,3% partisipan, tidak tersedianya informasi sisa pertemuan langsung di Beranda (mencatat *misclick* 35,7% dan durasi 42,2 detik), serta adanya tombol *Top-up* ganda yang redundant (di Profil dan tombol bawah)
* **Daftar & Detail Kelas**
  Kartu kelas yang mencampur penulisan *"1 Kuota"*, *"Sisa untuk 16 orang"*, dan *"Kelas sudah penuh"* tanpa pembeda visual, serta tombol *"Daftar"* pada halaman Detail Kelas yang menutupi bagian bawah teks ketentuan
* **Pilih Paket (Top-Up) & Alur Transaksi/Pembatalan**
  Penggunaan istilah ganda dan inkonsisten (*"kuota"*, *"pertemuan"*, dan *"sesi"*), serta dialog konfirmasi pembatalan yang tidak menampilkan aturan pengembalian maupun dampaknya pada sisa pertemuan pengguna.
* **Tampilan Visual & Hierarki Informasi Beranda / Pusat Bantuan**
  Banner promo bernuansa merah-hitam yang bertolak belakang dengan palet *pink* brand, antarmuka yang monoton dan polos tanpa ilustrasi (skor *Inovative Design* rendah yaitu 3,8/7), serta penyajian syarat & ketentuan berbentuk teks panjang bertumpuk yang sulit dipindai.

##### Step 2: Elaborate Sepuluh Eksplorasi Konsep

Sepuluh konsep di bawah ini berbeda pada masalah yang diselesaikan dan cara menyelesaikannya, bukan sekadar variasi warna atau jarak antar elemen. Konsep 1 sampai 3 memperbaiki jalur navigasi, konsep 4 sampai 7 memperbaiki pemahaman istilah, dan konsep 8 sampai 10 memperbaiki kualitas visual serta umpan balik. Sketsa dibuat sebagai wireframe lo-fi digital supaya tetap terbaca saat ditempel ke dokumen. Setiap kotak bernomor dijelaskan pada kolom Penjelasan Konsep.

**Catatan tentang gambar.** Semua sketsa di bawah ini adalah gambar hasil generate AI, bukan wireframe yang digambar manual maupun desain final. Gambar ini sengaja dibuat **low fidelity** dan **low effort**, tujuannya hanya membantu membayangkan bentuk dan alur, bukan menunjukkan kualitas tampilan akhir. Proporsi, jarak, warna, dan detail masih kasar dan akan berubah pada tahap prototipe. Angka yang muncul di sketsa, misalnya 6 pertemuan atau 16 orang, hanya contoh tampilan.

|  |  |  |  |
| --- | --- | --- | --- |
| No. | Sketsa (deskripsi/foto) | Penjelasan Konsep | Perbedaan Substansial dari Konsep Lain |
| 1 | ![Sketsa konsep 1: Empat Tab, Satu Jalur](gambar/project6_concept_01.png) | **Empat Tab, Satu Jalur.**  Bottom navigation empat tab dengan sisa pertemuan selalu terlihat di Beranda.   1. Kartu sisa pertemuan di Beranda, satu tempat dan bisa diketuk untuk rincian. 2. Kapasitas kelas ditulis terpisah sebagai “Sisa tempat: 16 orang”. 3. Empat tab: Beranda, Kelas, Jadwal Saya, Profil. 4. Tab aktif ditandai pil pink dan label tebal. 5. Top Up hanya satu pintu, di dalam kartu sisa pertemuan. 6. Riwayat top-up menjadi pintasan di Jadwal Saya, bukan tab kelima. | Konsep ini menambah lapisan navigasi yang sudah dikenal, bukan menyusun ulang isi Beranda. Pengguna tidak perlu mempelajari pola baru karena posisi tab tetap di semua halaman. |
| 2 | ![Sketsa konsep 2: Papan Tugas](gambar/project6_concept_02.png) | **Papan Tugas.**  Beranda berubah menjadi empat kartu tugas besar, tanpa bottom navigation.   1. Satu kalimat status di atas: “Kamu punya 6 pertemuan tersisa”. 2. Empat kartu tugas: cek pertemuan, daftar kelas, jadwal saya, riwayat top-up. 3. Angka atau status tampil langsung di kartu, sehingga kartu juga menjadi ringkasan. 4. Semua aktivitas berangkat dari Beranda, kembali lewat tombol kembali. 5. Tombol bantuan “?” di kanan atas membuka penjelasan halaman. | Konsep ini menghapus navigation bar dan memusatkan semua jalur di satu layar. Berbeda dari konsep 1, pengguna tidak bisa berpindah dari halaman mana pun; setiap perjalanan dimulai ulang dari Beranda. |
| 3 | ![Sketsa konsep 3: Pil Melayang](gambar/project6_concept_03.png) | **Pil Melayang.**  Pil “6 pertemuan” menempel di semua layar dan membuka rincian lewat bottom sheet.   1. Pil selalu terlihat, termasuk saat daftar kelas digulir. 2. Posisinya digeser agar tidak menutupi tombol aksi utama. 3. Ketuk pil membuka bottom sheet berisi rincian, riwayat, dan pintasan top-up. 4. Tidak ada navigation bar, sehingga layar terasa lebih lega. | Konsep ini memisahkan informasi dari navigasi. Pengguna tidak berpindah halaman untuk melihat sisa pertemuan, tetapi tetap harus memakai tombol kembali untuk berpindah layar. |
| 4 | ![Sketsa konsep 4: Sisa Pertemuan, Dijelaskan di Tempat](gambar/project6_concept_04.png) | **Sisa Pertemuan, Dijelaskan di Tempat.**  Istilah baru, satu kalimat penjelas, contoh angka, dan pemisahan dari sisa tempat.   1. Istilah baru menjadi judul kartu, bukan kata “kuota”. 2. Contoh angka langsung di bawahnya: “6 pertemuan = bisa ikut 6 kelas”. 3. Sisa tempat kelas ditulis di baris terpisah dengan kata “orang”. 4. Ikon “?” di samping istilah membuka penjelasan tanpa meninggalkan halaman. 5. Bottom sheet membandingkan dua istilah yang sering tertukar. 6. Kalimat yang sama dipakai di Pusat Bantuan dan Notifikasi. | Konsep ini tidak mengubah navigasi sama sekali. Perbaikannya berada di bahasa dan susunan informasi pada kartu, sehingga bisa diterapkan lebih dulu tanpa menunggu redesain menyeluruh. |
| 5 | ![Sketsa konsep 5: Tur Satu Langkah](gambar/project6_concept_05.png) | **Tur Satu Langkah.**  Petunjuk muncul satu per satu tepat saat pertama relevan.   1. Petunjuk pertama muncul di kartu sisa pertemuan saat Beranda pertama kali dibuka. 2. Satu kalimat dengan tombol “Mengerti” dan “Lewati”, tidak menghalangi langkah berikutnya. 3. Petunjuk kedua muncul di Detail Kelas, saat istilah “sisa tempat” relevan. 4. Status “sudah dibaca” disimpan, sehingga tur tidak muncul lagi setelah dilewati. | Konsep ini menunda penjelasan sampai momen yang tepat. Berbeda dari konsep 4 yang menaruh penjelasan permanen di kartu, konsep ini menghilangkan penjelasan setelah dibaca. |
| 6 | ![Sketsa konsep 6: Glosarium Ketuk](gambar/project6_concept_06.png) | **Glosarium Ketuk.**  Satu ikon “?” yang konsisten di samping istilah, membuka kamus mini.   1. Ikon “?” selalu di posisi yang sama di samping istilah. 2. Bottom sheet memuat tiga istilah yang paling sering tertukar. 3. Setiap entri berisi satu kalimat dan satu contoh angka. 4. Ada tautan ke Pusat Bantuan untuk aturan lengkap. | Konsep ini memusatkan semua penjelasan di satu tempat yang bisa dipanggil dari mana saja. Berbeda dari konsep 4, penjelasan tidak terlihat sampai pengguna mengetuk ikon. |
| 7 | ![Sketsa konsep 7: Mode Bahasa Sederhana](gambar/project6_concept_07.png) | **Mode Bahasa Sederhana.** Sakelar di Profil yang mengganti istilah teknis menjadi kalimat sehari-hari.   1. Sakelar “Bahasa sederhana” di halaman Profil, bukan onboarding yang memaksa. 2. Saat mati, aplikasi memakai istilah standar “Sisa Pertemuan”. 3. Saat hidup, istilah diganti kalimat sehari-hari di seluruh layar. 4. Contoh: “Sisa Pertemuan” menjadi “Jatah kelas kamu”. 5. Istilah kapasitas ikut dipermudah menjadi “Kursi kosong: 16 orang”. 6. Preferensi tersimpan dan bisa dimatikan kapan saja. | Konsep ini memberi pilihan kepada pengguna alih-alih memilih satu istilah untuk semua orang. Berbeda dari konsep 4 sampai 6, beban penjelasan dipindahkan ke preferensi pribadi. |
| 8 | ![Sketsa konsep 8: Pink Bertingkat](gambar/project6_concept_08.png) | **Pink Bertingkat.**  Tiga tone pink, hierarki tipografi, ilustrasi garis, latar bertekstur halus, dan animasi yang lembut.   1. Blush untuk latar, rose untuk kartu, deep untuk tombol dan aksen. 2. Hierarki tiga tingkat: judul halaman, judul kartu, meta kecil. 3. Kartu kelas memakai tone berbeda dari latar, sehingga batas kartu terbaca tanpa garis tebal. 4. Latar bertekstur halus berupa pola titik tipis, bukan putih rata. 5. Animasi masuk yang lembut: kartu bergeser naik dan teks muncul pelan, 200ms ease-out. 6. Nav bawah tetap pink tua agar tidak tenggelam di latar blush. 7. Ilustrasi garis di titik kosong, bukan foto stok. 8. Gerak dijaga singkat dan tidak berulang, kontras teks minimal 4,5:1. | Konsep ini bekerja pada sistem visual, bukan pada alur atau istilah. Perubahannya terasa di semua layar, tetapi tidak mengubah cara pengguna menyelesaikan tugas. |
| 9 | ![Sketsa konsep 9: Kartu Kelas Bercerita](gambar/project6_concept_09.png) | **Kartu Kelas Bercerita.**  Setiap kelas punya ilustrasi pose, ringkasan tiga baris, dan badge sisa tempat yang kontras.   1. Ilustrasi pose per kelas sebagai penanda visual. 2. Ringkasan tiga baris: nama, jadwal, durasi. 3. Badge “Sisa tempat” selalu di posisi yang sama di setiap kartu. 4. Detail kelas memisahkan “pertemuan terpakai” dari “sisa tempat” dalam dua baris. 5. Tombol Daftar menempel di bawah dan tidak menutupi ketentuan. | Konsep ini memusatkan perubahan pada kartu kelas dan halaman detail. Berbeda dari konsep 8 yang menyentuh seluruh sistem warna, konsep ini lebih sempit dan lebih cepat diuji. |
| 10 | ![Sketsa konsep 10: Momen Berkesan](gambar/project6_concept_10.png) | **Momen Berkesan.** Micro-interaction dan konfirmasi pada momen daftar, top-up, dan batal.   1. Ilustrasi konfirmasi muncul setelah daftar. 2. Kalimat konfirmasi menyebut dampaknya: “1 pertemuan terpakai, sisa 7”. 3. Toast top-up menyebut jumlah yang bertambah. 4. Progres pertemuan terpakai memberi gambaran pemakaian. 5. State tombol jelas saat menunggu, sehingga pengguna tidak menekan dua kali. | Konsep ini tidak menyentuh navigasi, istilah, atau palet. Seluruh perhatian diberikan pada umpan balik setelah tindakan, terutama di momen transaksi. |

##### Step 3 & 4: Pilih Dua - Tiga Konsep yang Menjanjikan

|  |  |  |
| --- | --- | --- |
| No. | No Sketsa Terpilih | Justifikasi Pemilihan (kaitkan ke Value/Be-Goals & desain lama) |
| 1 | Konsep 1: Empat Tab, Satu Jalur (O1) | Konsep ini menjawab I4 dan I5 secara langsung. Pengguna membawa mental model navigasi bawah dari aplikasi lain, dan task melihat kuota mencatat misclick 35,7% dengan durasi 42,2 detik meski berhasil 100%. Bottom navigation memberi satu jalur yang bisa ditebak tanpa mengubah isi halaman. Dampaknya pada Value/Be-Goals: pengguna merasa memegang kendali atas jalur pencarian (Autonomy) dan tidak perlu menjelajah untuk informasi yang sama (Competence). Trade-off-nya, nav bawah memakan tinggi layar dan menambah satu tujuan navigasi. Karena itu Riwayat tidak dijadikan tab kelima, melainkan pintasan di Jadwal Saya. Desain lama tidak punya navigation bar sama sekali, sehingga konsep ini menutup jarak terbesar dengan biaya perubahan paling kecil. |
| 2 | Konsep 4: Sisa Pertemuan, Dijelaskan di Tempat (O2) | Konsep ini menyasar akar masalah istilah: 5 dari 6 partisipan (83,3%) mengartikan “kuota” sebagai batas peserta, dan P1 baru paham setelah dijelaskan fasilitator (I1, I2, I3). Perbaikannya hanya menyentuh label, satu kalimat penjelas, contoh angka, dan pemisahan “sisa tempat”, sehingga tidak berisiko pada alur top-up yang sudah bernilai 5,0. Dampaknya pada Value/Be-Goals: pengguna merasa mampu membaca informasinya sendiri (Competence) dan tidak merasa bodoh saat memakai aplikasi. Trade-off-nya, kartu menjadi lebih tinggi karena memuat satu baris penjelasan. Baris itu harus dijaga tetap satu kalimat, dan istilahnya masih sementara, sehingga label harus mudah diganti. |
| 3 | Konsep 8: Pink Bertingkat (O3) | Konsep ini menjawab I1, I3, I4, dan I5 pada PD3. Skor Inovatif Design 3,8/7 adalah yang terendah, sementara dimensi pragmatik bertahan di 6,0. Artinya, aplikasi dinilai berfungsi tetapi tidak berkesan. Variasi tone, hierarki tipografi, dan ilustrasi garis bisa diterapkan bertahap tanpa mengubah struktur halaman. Dampaknya pada Value/Be-Goals: pengguna merasa nyaman dan senang saat memakai (Stimulation, Physical Thriving), serta memakai estetika sebagai isyarat kredibilitas saat transaksi (Security). Trade-off-nya, pekerjaan visual sulit diukur dengan satu angka dan berisiko melebar ke seluruh layar. Karena itu konsep ini dibatasi oleh kontras 4,5:1 dan diuji lewat semantic differential, bukan lewat selera tim. |

##### Step 5: Elaborate Variasi/Detail Konsep Terpilih

Setiap konsep terpilih dielaborasi menjadi sepuluh variasi, sehingga total ada 30 panel variasi dalam tiga lembar. Setiap panel mewakili satu **keputusan** desain yang diuji, misalnya letak informasi, cara menjelaskan istilah, atau state tombol. Panel yang dipilih untuk prototipe lanjut ditulis di akhir setiap bagian.

**Catatan tentang gambar.** Sama seperti sketsa pada Step 2, lembar variasi di bawah ini juga dihasilkan oleh AI dan bersifat **low fidelity** serta **low effort**. Setiap panel adalah gambar cepat untuk membandingkan keputusan desain, seperti letak informasi, pilihan istilah, atau keadaan tombol, bukan desain final. Yang perlu dinilai adalah idenya, bukan tingkat kerapian gambarnya, karena tampilan akhir masih akan berubah.

**Konsep Terpilih 1**

**Nama/Judul Konsep: Empat Tab, Satu Jalur (Bottom Navigation Bar)**

**Ringkasan:** Bottom navigation empat tab menjadi jalur utama, sementara sisa pertemuan selalu terlihat di Beranda dan bisa dibuka untuk rincian. Variasi di bawah menguji letak informasi, penanda tab aktif, jumlah tab, dan keadaan saat pertemuan habis.

![Lembar variasi konsep 1: Empat Tab, Satu Jalur](gambar/project6_variasi_1.png)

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

![Lembar variasi konsep 2: Sisa Pertemuan, Dijelaskan di Tempat](gambar/project6_variasi_2.png)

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

![Lembar variasi konsep 3: Pink Bertingkat](gambar/project6_variasi_3.png)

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
| ![Diagram PRInCiPleS dengan kolom Concept](gambar/principles-diagram-concept.png) |

| **Predisposition** | **Insight** | **Opportunity** | **Concept** |
| --- | --- | --- | --- |
| PD2. Istilah “kuota” yang ambigu dan menu yang terlalu banyak di bagian atas membuat pengguna sulit menemukan informasi kuota dan bernavigasi, sehingga redesain perlu memperjelas terminologi dan menyederhanakan struktur navigasi. | **I1.** Karena 83.3% partisipan mengartikan “kuota” sebagai batas peserta kelas, kemungkinan pengguna otomatis memetakan kata “kuota” ke makna yang paling familiar dari konteks lain (kapasitas peserta) lantaran antarmuka tidak menyediakan konteks penjelas yang meluruskan maknanya, sebab hal ini terkait dengan do-goal “mengecek sisa kuota” dan be-goal “percaya diri mengatur kuota”, serta kebutuhan Competence (memahami informasi dengan benar tanpa salah tafsir). | O2. Istilah jatah kelas yang jelas, sehingga pengguna memahami sisa pertemuannya tanpa perlu dijelaskan orang lain. | C2 Sisa Pertemuan, Dijelaskan di Tempat |
| **I2.** Karena P1 baru memahami arti “kuota” setelah diberi penjelasan verbal oleh fasilitator, kemungkinan antarmuka mengandalkan recall atas istilah internal dan bukan recognition lewat penamaan yang akrab, sehingga pemahaman tidak dapat dicapai secara mandiri, sebab hal ini terkait dengan be-goal “merasa tenang dan percaya diri” dan kebutuhan Competence (tidak merasa bodoh saat memakai aplikasi). |
| **I3.** Karena pengguna lama maupun pengguna melek digital (P3, P5, P6) ikut salah mengartikan, kemungkinan istilah itu sendiri tidak self-explanatory, terlepas dari seberapa berpengalaman penggunanya, sebab hal ini terkait dengan do-goal “mengecek sisa kuota” dan kebutuhan Competence (istilah seharusnya dapat dipahami siapa pun, termasuk pengguna baru). |
| **I4.** Karena task melihat kuota mencatat misclick 35.7% dan durasi 42.2 detik meski akhirnya berhasil, kemungkinan pengguna menemukan informasi kuota lewat coba-coba di beberapa tempat dan bukan melalui jalur yang mudah diprediksi, sebab hal ini terkait dengan do-goal “mengecek sisa kuota”, motor-goal “mengetuk menu navigasi”, serta kebutuhan Autonomy (kendali atas jalur pencarian) dan Competence (efisiensi). | O1. Satu jalur navigasi yang bisa ditebak, sehingga sisa pertemuan dan riwayat transaksi ditemukan tanpa menjelajah seluruh aplikasi. | C1 Empat Tab, Satu Jalur |
| **I5.** Karena P2 mengeluhkan navigasi atas yang repot sementara P3 menyoroti fitur top-up yang muncul di dua lokasi (Profil dan tombol bawah), kemungkinan pengguna membawa mental model navigasi dari aplikasi lain (bottom navigation) dan mengharapkan satu jalur tunggal yang konsisten, sebab hal ini terkait dengan motor-goal “mengetuk menu navigasi” dan be-goal “percaya diri mengatur kuota dan pembayaran”, serta kebutuhan Autonomy (pilihan jalur yang jelas) dan Competence (navigasi tanpa usaha berlebih). |
| PD3. Tampilan visual yang lebih menarik, konsisten, dan responsif akan membuat pengalaman memesan kelas lebih menyenangkan dan mendorong pengguna kembali menggunakan Danta Yoga. | **I1.** Karena skor “Inovatif Design” paling rendah (3.8/7) di antara semua dimensi, kemungkinan tampilan dinilai tidak menawarkan kebaruan visual sehingga gagal membangun keterikatan emosional dengan pengguna, sebab hal ini terkait dengan be-goal “merasa senang dan ingin kembali memakai aplikasi” dan kebutuhan Stimulation (rangsangan/kebaruan) yang belum terpenuhi. | O3. Pengalaman visual yang berkesan tanpa meninggalkan pink, sehingga aplikasi terasa hidup, nyaman, dan terpercaya. | C3 Pink Bertingkat |
| **I3.** Karena P1 menyebut “terlalu polos” dan “kurang berwarna” sementara P2 menyebut “terlalu banyak teks”, kemungkinan pengguna merasakan kekurangan isyarat visual (ilustrasi, hierarki tipografi, kontras) sehingga halaman terasa berat dan monoton untuk dipindai, sebab hal ini terkait dengan be-goal “merasa nyaman saat memakai” dan kebutuhan Physical Thriving (kenyamanan visual) serta Stimulation. |
| **I4.** Karena gap antara dimensi pragmatik (6.0) dan hedonic (3.8 sampai 5.5) cukup lebar, kemungkinan usability yang baik belum otomatis menghasilkan pengalaman yang menyenangkan, sehingga pengguna memandang aplikasi sekadar sebagai alat fungsional dan tidak menemukan makna atau kenikmatan dalam menggunakannya, sebab hal ini terkait dengan be-goal “merasa senang dan ingin kembali memakai aplikasi” dan kebutuhan Self-actualization/Meaning serta Stimulation. |
| **I5.** Karena P3 mengaitkan tampilan yang tampak “bodoh” dengan hilangnya kepercayaan, sementara P5 justru mengapresiasi warna pink sebagai “adem”, kemungkinan pengguna memakai estetika sebagai isyarat kredibilitas (halo effect), terutama dalam konteks transaksi, dan warna pink brand sudah menjadi fondasi yang tepat sehingga yang dibutuhkan adalah variasi tone, sebab hal ini terkait dengan be-goal “merasa tenang, aman, dan percaya diri saat transaksi” dan kebutuhan Security serta Physical Thriving. |

***Catatan****: PD1 (fungsi inti sudah baik) tidak menjadi opportunity, melainkan Batasan. alur inti tidak diubah dan SUS tidak boleh turun di bawah 77,5. Nomor insight mengikuti Project 04.*

**C1 menjawab dua insight sekaligus.** I4 berbicara tentang jalur yang tidak bisa diprediksi, I5 tentang pola navigasi yang sudah dikenal. Bottom navigation mengubah keduanya tanpa menyentuh isi halaman. Efek yang diharapkan muncul pada angka, bukan pada komentar: misclick cek sisa pertemuan turun dan durasi memendek.

**C2 memindahkan penjelasan ke titik keputusan.** Selama ini penjelasan datang dari fasilitator atau dari halaman Pusat Bantuan yang jauh dari istilahnya. Konsep ini menaruh satu kalimat dan satu contoh angka tepat di bawah istilah, lalu mengulang kalimat yang sama di Pusat Bantuan dan Notifikasi. Dengan begitu pemahaman tidak bergantung pada ingatan.

**C3 menyasar penilaian emosional.** Skor pragmatik 6,0 menunjukkan aplikasi sudah dianggap jelas dan praktis. Yang rendah adalah **dimensi** hedonik, terutama Inovatif Design 3,8/7. Konsep ini tidak menjanjikan skor tertentu, tetapi mengubah bahan yang dinilai: tone, hierarki, ilustrasi, dan gerak ringan.

## Concept Test Plan

**Focus dan Scope Pengujian Konsep:**

**Sumber Data:** temuan Project 03 dan 04 dengan data 8 partisipan (`temuan/Hasil Maze Usability Testing - Sheet1.csv` dan `temuan/Hasil Kuisioner.csv`), kebutuhan psikologis (Competence, Autonomy, Stimulation, Physical Thriving), tiga goals pada Project 05, serta arahan pengujian konsep: yang diuji adalah konsep dan variasinya dalam bentuk sketsa low fidelity, bukan prototipe interaktif.

**Perubahan cakupan pengujian.** Pengujian ini berjalan pada konsep low fidelity (sketsa), bukan prototipe yang bisa diklik. Karena itu pengukuran Maze (misclick, durasi, success rate) dan skor SUS tidak dipakai di sini. Keduanya masuk ke prototype testing (usability testing v2) setelah prototipe hi-fi jadi, dan di sanalah hasilnya dibandingkan dengan baseline Maze 4,84/5 dan SUS 77,8. Metrik pengujian konsep tidak harus sama dengan metrik pengujian sebelumnya karena objeknya berbeda: sekarang konsep, dulu prototipe yang sudah berfungsi. Hasil pengujian sebelumnya dipakai sebagai konteks pembanding, bukan sebagai target peningkatan. Satu-satunya jembatan langsung adalah pemahaman istilah: temuan bahwa 7 dari 8 partisipan (87,5%) salah mengartikan "kuota" menjadi pembanding bagi jawaban micro-check partisipan nanti.

**Focus pengujian:**

1. Apakah C1 membuat jalur yang pengguna tebak sesuai rancangan: sisa pertemuan ada di kartu Beranda, dan riwayat top-up menjadi pintasan di Jadwal Saya.
2. Apakah C2 membuat pengguna mengartikan istilah jatah kelas dengan benar tanpa penjelasan tambahan, dan istilah mana di antara "Sisa Pertemuan", "Tiket Kelas", dan "Kuota Booking Kelas" yang paling langsung dipahami (bahan penentuan istilah final).
3. Apakah C3 terlihat lebih menarik dan lebih hidup daripada tampilan lama di mata pengguna, sebagai indikasi arah sebelum diukur pada prototipe.
4. Apakah ketiga konsep dinilai menarik, menjawab masalah pengguna, kredibel, dan berbeda dari aplikasi lain.

**Scope pengujian:** pengujian berjalan pada tiga tingkat. Tingkat panel menjawab "keputusan mana yang dipakai", tingkat konsep menjawab "konsep mana yang layak dilanjutkan", tingkat gaya menjawab "apakah arah visualnya terasa lebih baik". Susunan butir dan stimulus per tingkat mengikuti instrumen pengujian (Lampiran 1).

| Tingkat | Objek yang diuji | Metode | Hasil |
| --- | --- | --- | --- |
| Panel (30 panel, dikelompokkan menjadi kluster keputusan per konsep) | C1: letak informasi sisa pertemuan, penanda tab aktif, susunan tab, state dan skenario. C2: pilihan istilah, bentuk penjelasan, microcopy. C3: tone dan kartu, hierarki dan ringkasan, momen umpan balik. | A/B dan ranking pasangan di dalam kluster alternatif, satu pertanyaan "perlu atau tidak" untuk panel tambahan, dan pertanyaan singkat untuk panel state. | Pemenang tiap keputusan dan panel yang dibawa ke prototipe. |
| Konsep | C1, C2, dan C3 sebagai concept board (sketsa plus 1 sampai 2 kalimat manfaat). | Concept screening: skor 1 sampai 5 untuk menarik, relevan, kredibel, dan unik, ditambah top-box "pasti akan dipakai". | Peringkat tiga konsep beserta alasannya. |
| Gaya visual | Sketsa C3 dibandingkan sketsa bergaya lama sebagai pembanding. | Semantic differential 1 sampai 7: membosankan-menarik, polos-berwarna, kuno-modern, biasa-inovatif, berantakan-rapi. | Indikasi arah perbaikan visual. |

**Ambang baca hasil (ditetapkan sebelum pengujian, bukan hasil):**

| Metrik | Pembanding pengujian sebelumnya | Ambang yang disasar | Alat ukur |
| --- | --- | --- | --- |
| Pemahaman istilah jatah kelas | 7 dari 8 (87,5%) salah arti, hanya 1 dari 8 benar | minimal 6 dari 8 benar pada kandidat istilah terpilih, tanpa penjelasan fasilitator | micro-check istilah (soal 5 sampai 11) |
| Kesesuaian tebakan jalur | tidak ada pembanding setara (misclick 32,8% dan durasi 43,8 detik milik prototipe) | minimal 5 dari 8 partisipan menebak jalur sesuai rancangan C1 | skrining panel (soal 13 sampai 21) |
| Penilaian konsep | tidak ada pembanding setara | rata-rata minimal 4 dari 5 pada "menjawab masalah saya", dan "pasti akan dipakai" minimal 5 dari 8 ya | concept screening (soal 31 sampai 46) |
| Reaksi visual C3 | Inovatif Design 4,0/7, diukur pada aplikasi bukan pada sketsa | C3 unggul di sisi positif pada 5 pasangan lawan makna | semantic differential (soal 47 sampai 51), dibaca sebagai indikasi |

**Rencana Pengambilan Data:**

Pengumpulan data berupa survei mandiri daring (unmoderated, self-administered) di atas sketsa: instrumen Google Form 54 butir (Lampiran 1) dibagikan lewat pesan pribadi bersama kode partisipan, lalu diisi sendiri oleh partisipan pada perangkatnya dalam waktu 20-25 menit. Tidak ada fasilitator yang memandu, tidak ada rekaman, dan tidak ada transkrip. Jawaban terbuka pada form dan unggahan voice note opsional menjadi bahan kutipan.

| Metode | Deskripsi Pelaksanaan | Data yang Ingin Diperoleh |
| --- | --- | --- |
| Micro-check istilah | Kartu istilah ditampilkan satu per satu tanpa penjelasan. Partisipan menulis arti tiap kartu dengan kata sendiri, lalu memilih istilah paling jelas di antara tiga kandidat. | Jawaban benar atau salah per kandidat istilah, istilah pilihan, dan alasannya. |
| Skrining panel | Pasangan A/B ditampilkan dalam satu gambar berdampingan (label Kiri/Kanan). Partisipan memilih mana yang lebih jelas dan menulis alasannya. Panel tambahan ditanya perlu atau tidak. Panel state ditanya ekspektasinya. | Pemenang tiap keputusan A/B, keputusan perlu/tidak perlu, dan kesesuaian ekspektasi state dengan rancangan. |
| Concept screening | Tiga concept board diperlihatkan bergantian. Partisipan memberi skor 1 sampai 5 untuk empat hal: menarik, menjawab masalah saya, masuk akal dan bisa dipercaya, berbeda dari aplikasi lain. Lalu menjawab "kalau ide ini jadi, pasti akan dipakai?" dan pertanyaan terbuka perbandingan. | Skor tiap konsep, top-box "pasti akan dipakai", dan jawaban perbandingan antarkonsep. |
| Semantic differential atas sketsa | Sketsa C3 dan sketsa bergaya lama dinilai pada lima pasangan lawan makna skala 1 sampai 7. | Skor per dimensi sebagai indikasi arah, bukan angka pembanding. |
| Pertanyaan terbuka dan voice note opsional | Partisipan menulis apa yang berubah dari tampilan lama ke konsep dan mana yang lebih baik, bagian yang paling membantu, yang membingungkan, dan kesediaan memakai. Voice note 1-2 menit bisa diunggah sebagai pengganti rekaman. | Alasan di balik skor, daftar perubahan yang terbaca oleh pengguna, dan kalimat yang bisa dikutip di laporan. |

Perkiraan waktu pengisian 20-25 menit, dapat dilakukan kapan saja selama jendela pengumpulan. Urutan bagian dikunci oleh struktur Google Form; arti istilah tidak pernah dijelaskan sebelum micro-check selesai.

Hal yang perlu dijaga saat pengambilan data:

* Urutan soal di bagian istilah dijaga tetap: jawaban singkat lebih dulu, pilihan istilah paling akhir.
* Stimulus A/B digabung dalam satu gambar supaya partisipan bisa membandingkan berdampingan di layar ponsel.
* Butir wajib dijaga supaya partisipan tidak melewati pertanyaan penting tanpa mengisi.
* Sketsa tidak diberi tanda "pilihan tim", supaya partisipan tidak merasa harus setuju.
* Kode partisipan dibagikan lewat pesan pribadi, bukan di grup, dan data disimpan dengan kode, bukan nama asli.

**Kriteria Partisipan:**

| Kriteria Partisipan | Be-Goal Terkait | Do-Goal Terkait |
| --- | --- | --- |
| Ibu rumah tangga 30 sampai 50 tahun, literasi digital menengah, 2 orang, belum pernah memakai Danta Yoga | Menjadi pengguna yang percaya diri mengatur kuota dan pembayaran | Mengecek sisa pertemuan, melakukan top-up, membatalkan kelas |
| Mahasiswa 18 sampai 23 tahun, terbiasa aplikasi modern, 4 orang, belum pernah memakai Danta Yoga | Menjadi pengguna yang mahir dan mandiri | Mendaftar kelas, melihat riwayat transaksi, mengelola pertemuan |
| Remaja 16 sampai 18 tahun, peka visual, 2 orang, dengan izin orang tua | Menjadi pengguna yang nyaman dan yakin dengan produk | Mencari kelas, mendaftar dengan izin orang tua, melihat jadwal |

Total 8 partisipan (2 kali jumlah anggota tim, konsisten dengan ketentuan Project 02) dengan minimal 6 bila waktu rekrutmen tidak mencukupi. Semua partisipan adalah orang yang belum pernah ikut pengujian sebelumnya: pada sesi Project 03 arti "kuota" sudah pernah dijelaskan fasilitator, sehingga P1 sampai P8 tidak lagi murni untuk micro-check istilah. Bagian remaja adalah target yang belum pernah terwakili pada pengujian sebelumnya (komposisi aktual di sana 6 mahasiswa dan 2 ibu rumah tangga). Kalau partisipan remaja tidak terpenuhi, laporan menyebut jumlahnya apa adanya dan tidak mengklaim segmen 16 sampai 18 tahun.

**Alat Ukur dan Metrics:**

| Alat Ukur | Metric/Dimensi yang Diukur | Alasan Pemilihan (kaitkan ke target Project 05) |
| --- | --- | --- |
| Micro-check istilah | Jawaban benar atau salah atas makna tiap kartu istilah, pemenang kandidat istilah, dan istilah yang dipakai partisipan sendiri | Menguji klaim C2 bahwa istilah bisa dipahami tanpa penjelasan tambahan (PD2-I2) sekaligus menentukan istilah final. Pembandingnya 1 dari 8 benar pada pengujian sebelumnya. |
| Skrining panel | Pemenang tiap keputusan A/B, keputusan perlu atau tidak, dan kesesuaian ekspektasi state dengan rancangan | Menentukan detail dari 30 panel sekaligus menguji C1: jalur yang dirancang bisa ditebak (PD2-I4 dan I5). |
| Concept screening | Skor 1 sampai 5 untuk menarik, relevan, kredibel, dan unik, serta top-box "pasti akan dipakai" | Membandingkan C1, C2, dan C3 secara setara pada ukuran yang sama, supaya pemilihan konsep bukan berdasarkan selera tim. |
| Semantic differential atas sketsa | Lima pasangan lawan makna skala 1 sampai 7 | Mengukur klaim C3 pada tahap konsep. Hasilnya indikasi arah; angka pembanding Inovatif Design 4,0/7 baru dihitung ulang saat prototipe. |
| Pertanyaan terbuka dan voice note opsional | Jawaban tertulis tentang alasan pilihan, daftar perubahan yang terbaca, kejanggalan, dan kesediaan memakai; voice note 1-2 menit opsional | Menjelaskan apa yang ada di balik skor dan menangkap masalah yang tidak terlihat sebagai angka. |

Metrik perilaku Maze (misclick, durasi, success rate) dan skor SUS tidak diukur pada tahap ini karena stimulus berupa sketsa statis dan yang diuji adalah konsep, bukan prototipe. Keduanya menjadi bagian prototype testing, dan di sanalah perbandingan dengan baseline dilakukan. Low fidelity memang bisa juga diukur dengan UEQ atau SUS, tetapi karena fokus tahap ini konsep dan keputusan desain, bukan aplikasi jadi, kami memilih alat di atas. Hasil semantic differential atas sketsa tidak disamakan dengan semantic differential pada aplikasi; keduanya berdiri sendiri.

**FGD sebagai alternatif.** Metode diskusi kelompok kecil di atas sketsa juga layak dipakai untuk tahap ini, misalnya untuk memilih istilah bersama beberapa pengguna sekaligus. Kami memilih sesi individual karena pendapat partisipan tidak saling memengaruhi dan jawaban micro-check istilah tetap murni. FGD bisa dipakai kalau waktu rekrutmen terbatas, dengan syarat bagian micro-check dikerjakan tertulis per orang.

### Aktivitas/Kontribusi Masing-masing Anggota

|  |  |  |  |
| --- | --- | --- | --- |
| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| 103022400003 | Rifky Muhammad Prayudhi | Tomorrow’s Narrative (Step 1), ide konsep (Step 2), Konsep 2 (Step 5), kriteria partisipan (Concept Test Plan) | 25 |
| 103022400073 | Muhamad Naufal Nabillansyah | Asumsi (Step 1), ide konsep (Step 2), pemilihan konsep (Step 3 dan 4), pemetaan konsep ke insight, alat ukur (Concept Test Plan) | 25 |
| 103022430015 | Aruna Jannu Rezasyah | Bagian desain lama (Step 1), ide konsep (Step 2), Konsep 3 (Step 5), focus dan scope (Concept Test Plan) | 25 |
| 103022400114 | Joanne Agnesia Nempung | Design challenge (Step 1), ide konsep (Step 2), Konsep 1 (Step 5), rencana pengambilan data (Concept Test Plan) | 25 |


---

## Bagian 8. Project 07 (isi `project7.md`, apa adanya)

---

# Project 07 - Concept Test Report

_Catatan: pengujian konsep dilaksanakan pada 18 November 2026; bagian Temuan, Rekomendasi, dan Kutipan Partisipan diisi dari 8 respons (kode P001-P008). Ekspor respons tersimpan di `temuan/Concept Test - Danta Yoga Studio (Jawaban) - Form Responses 1.csv`. Jumlah responden 8 orang; target 12-16 tidak tercapai dan kuota remaja 16-18 tahun tidak terisi._
_Metode diperbarui 18 November 2026: pengisian memakai survei mandiri daring, dengan opsi didampingi fasilitator untuk partisipan yang membutuhkan._

## Latar Belakang

**Topik Pengujian Konsep:**

Pengujian konsep tiga solusi low fidelity pada aplikasi pemesanan kelas yoga Danta Yoga: (1) konsep navigasi **"Empat Tab, Satu Jalur"**: bottom navigation empat tab dengan kartu sisa pertemuan di Beranda; (2) konsep terminologi **"Sisa Pertemuan, Dijelaskan di Tempat"**: penamaan jatah kelas beserta satu kalimat penjelas, contoh angka, dan pemisahan dari "sisa tempat"; serta (3) konsep visual **"Pink Bertingkat"**: sistem tiga tone pink, hierarki tipografi, ilustrasi garis, dan umpan balik pada momen transaksi. Yang diuji adalah **konsep dan 26 keputusan variasinya dalam bentuk sketsa**, bukan prototipe interaktif.

Danta Yoga berfungsi untuk melihat dan mendaftar kelas yoga, mengelola jatah pertemuan kelas (yang pada desain lama disebut "kuota"), melakukan top-up, melihat jadwal dan riwayat transaksi, serta membatalkan kelas. Pengujian sebelumnya (Maze dan kuesioner, 8 partisipan, 14 dan 21 Oktober 2026) menunjukkan fungsi inti sudah baik (opinion scale 4,67/5, SUS 77,8), tetapi tiga kelemahan tetap ada: 7 dari 8 partisipan (87,5%) mengartikan "kuota" sebagai batas peserta kelas, task melihat kuota memperoleh skor 4,4/5 dengan *misclick* 32,8% dan durasi 43,8 detik, serta dimensi *Inovatif Design* hanya 4,0/7 (terendah) dengan gap pragmatik (5,9-6,3) dan hedonik (4,0-5,5) yang lebar. Tiga konsep di atas adalah jawaban terpilih (Project 06, Step 3 & 4) atas ketiga kelemahan itu, dan pengujian ini memastikan konsepnya benar-benar diterima pengguna **sebelum** tim menyusun prototipe.

**Sumber Data:**

* Project 06 (Step 3 & 4): C1-C3 dan 26 keputusan dari 30 panel variasi.
* Project 06 (Step 1: design challenge statement & bagian desain lama yang menjadi konteks).
* Project 03-05: temuan pengujian Maze dan kuesioner terhadap 8 partisipan (P1-P8): `temuan/Hasil Maze Usability Testing - Sheet1.csv` (8 respons per task) dan `temuan/Hasil Kuisioner.csv` (8 baris), diperkuat transkrip think-aloud dan wawancara termasuk `temuan/P7.txt` dan `temuan/P8.txt`. Angka 6 partisipan yang lama sudah diganti dan diarsipkan di `temuan/Arsip Hasil Maze Usability Testing (6 partisipan).csv`.

**Apa yang ingin ditemukan/divalidasi dari pengujian ini:**

Pengujian ini memvalidasi empat hal, satu untuk tiap key question di bagian Temuan. **Pertama**, apakah konsep C2 membuat pengguna memahami istilah jatah kelas secara mandiri, diuji lewat micro-check istilah yang dijawab sebelum ada penjelasan apa pun, dan diuji pula kandidat mana di antara "Sisa Pertemuan", "Tiket Kelas", dan "Kuota Booking Kelas" yang paling langsung dipahami sebagai bahan penentuan istilah final. **Kedua**, apakah pengguna dapat menebak jalur yang dirancang C1, sisa pertemuan di kartu Beranda dan riwayat top-up di pintasan Jadwal Saya, diukur dari pilihan A/B panel dan ekspektasi mereka terhadap state "sisa pertemuan 0", bukan dari misclick karena stimulusnya sketsa statis. **Ketiga**, apakah C3 terasa lebih hidup dan menarik daripada tampilan lama, diukur dengan skala 1-7 atas sketsa sebagai **indikasi arah**; angka pembanding *Inovatif Design* 4,0/7 yang setara baru dihitung pada prototype testing karena objek dan instrumennya berbeda. **Keempat**, keputusan variasi mana dari 26 keputusan panel yang layak dibawa ke prototipe. Selain itu, soal pembuka menampilkan layar versi lama ("Kuota : 0 Pertemuan") dan menanyakan artinya, ini mereplikasi temuan 87,5% pada sampel segar sekaligus menjawab pertanyaan "apakah dibandingkan dengan pengujian sebelumnya": metriknya memang tidak harus sama karena yang diuji konsep, dan pembandingnya adalah replikasi temuan lama beserta refleksi perubahan dari tampilan lama ke konsep, bukan perbandingan skor setara.

**Asumsi yang digunakan dalam eksplorasi konsep:**

| **No** | **Asumsi** | **Alasan** |
| --- | --- | --- |
| 1 | Alur daftar kelas, top-up, dan pembatalan tidak diubah | PD1 dan skor task 4,9 sampai 5,0 pada pengujian awal. Perubahan pada alur ini berisiko menurunkan SUS 77,8. |
| 2 | Navigasi bawah memakai maksimal empat tab | I5 menunjukkan pengguna membawa mental model navigasi bawah. Lebih dari empat tab membuat label menyempit di layar ponsel. |
| 3 | "Sisa Pertemuan" dipakai sebagai istilah kerja, belum final | Masih menunggu keputusan tim. Konsep harus bisa mengganti label di satu tempat tanpa membongkar tata letak, dan pengujian ini justru menguji kandidat istilahnya. |
| 4 | Pink tetap warna utama, tanpa warna brand baru | PD3-I5 dan komentar P5 ("adem"). Yang ditambah adalah variasi tone, bukan identitas baru. |
| 5 | Tidak menambah fitur di luar O1 sampai O3 | Ruang lingkup Project 05. Konsep yang menambah fitur tidak diuji pada siklus ini. |
| 6 | Semua konsep harus bisa dipahami tanpa penjelasan tambahan | PD2-I2: pemahaman baru tercapai setelah dijelaskan verbal. Konsep yang masih butuh penjelasan dianggap gagal; aturan ini dipakai langsung pada micro-check istilah, sementara penjelasan konsep di Bagian 4 adalah bagian dari stimulus dan tidak pernah menyentuh arti istilah. |
| 7 | Prototipe pada tahap berikutnya harus punya tombol yang benar-benar berfungsi | Kegagalan pada task daftar kelas (success 87,5%, 1 dari 8 drop-off) berasal dari dead-end prototipe, bukan dari salah pengguna. |
| 8 | Angka di sketsa adalah contoh tampilan | Nilai seperti 6 pertemuan atau 16 orang hanya ilustrasi, bukan data pengguna sungguhan. |
| 9 | Data pengujian sebelumnya 8 partisipan (P1-P8), tetapi tanpa segmen remaja | Komposisi aktual 6 mahasiswa dan 2 ibu rumah tangga. Konsep tidak diklaim tervalidasi untuk segmen remaja 16-18 tahun dari data pengujian sebelumnya. |

**Ruang lingkup & environment concept test:** survei mandiri daring (unmoderated, self-administered) lewat Google Form 54 butir (Lampiran 1) yang diisi partisipan pada perangkatnya sendiri, dengan estimasi 20-25 menit. Nomor butir dalam dokumen ini memakai penomoran otomatis Google Form (1-55); penomoran skrip generator (Code.gs) berbeda karena sub-pertanyaan dan baris grid dihitung sebagai item terpisah (pemetaan lengkap di `Gform/PEMETAAN-NOMOR-BUTIR.md`). Untuk partisipan yang membutuhkan pendampingan, form yang sama diisi bersama fasilitator yang membacakan pertanyaan dan mengetikkan jawaban apa adanya; mode dicatat per partisipan. Stimulus berupa sketsa statis low fidelity beserta tangkapan layar versi lama sebagai pembanding. Tanpa rekaman dan tanpa transkrip; jawaban terbuka pada form dan voice note opsional menjadi bahan kutipan. Di luar ruang lingkup: pengukuran perilaku klik (misclick, durasi, success rate), skor SUS/UEQ atas prototipe, dan pengujian segmen remaja yang belum terpenuhi.

**Rantai PRInCiPleS yang melandasi konsep yang diuji (Predisposition - Insight - Opportunity - Concept):**

Tabel di bawah memuat rantai Predisposition, Insight, Opportunity, dan Concept untuk konsep yang diuji. Insight dikutip dari Project 04 dengan angka disesuaikan dengan data 8 partisipan, dan kolom Concept menunjukkan konsep yang menjadi objek pengujian ini.

| Predisposition | Insight (verbatim) | Opportunity | Concept yang diuji |
| --- | --- | --- | --- |
| PD2. Istilah “kuota” yang ambigu dan menu yang terlalu banyak di bagian atas membuat pengguna sulit menemukan informasi kuota dan bernavigasi, sehingga redesain perlu memperjelas terminologi dan menyederhanakan struktur navigasi. | **I1.** Karena 87,5% partisipan mengartikan "kuota" sebagai batas peserta kelas, kemungkinan pengguna otomatis memetakan kata "kuota" ke makna yang paling familiar dari konteks lain (kapasitas peserta) lantaran antarmuka tidak menyediakan konteks penjelas yang meluruskan maknanya, sebab hal ini terkait dengan do-goal “mengecek sisa kuota” dan be-goal “percaya diri mengatur kuota”, serta kebutuhan Competence (memahami informasi dengan benar tanpa salah tafsir). | O2. Istilah jatah kelas yang jelas, sehingga pengguna memahami sisa pertemuannya tanpa perlu dijelaskan orang lain. | C2 Sisa Pertemuan, Dijelaskan di Tempat |
|  | **I2.** Karena P1 baru memahami arti “kuota” setelah diberi penjelasan verbal oleh fasilitator, kemungkinan antarmuka mengandalkan recall atas istilah internal dan bukan recognition lewat penamaan yang akrab, sehingga pemahaman tidak dapat dicapai secara mandiri, sebab hal ini terkait dengan be-goal “merasa tenang dan percaya diri” dan kebutuhan Competence (tidak merasa bodoh saat memakai aplikasi). |  |  |
|  | **I3.** Karena pengguna lama maupun pengguna melek digital (P3, P5, P6) ikut salah mengartikan, kemungkinan istilah itu sendiri tidak self-explanatory, terlepas dari seberapa berpengalaman penggunanya, sebab hal ini terkait dengan do-goal “mengecek sisa kuota” dan kebutuhan Competence (istilah seharusnya dapat dipahami siapa pun, termasuk pengguna baru). |  |  |
|  | **I4.** Karena task melihat kuota mencatat misclick 32,8% dan durasi 43,8 detik meski akhirnya berhasil, kemungkinan pengguna menemukan informasi kuota lewat coba-coba di beberapa tempat dan bukan melalui jalur yang mudah diprediksi, sebab hal ini terkait dengan do-goal “mengecek sisa kuota”, motor-goal “mengetuk menu navigasi”, serta kebutuhan Autonomy (kendali atas jalur pencarian) dan Competence (efisiensi). | O1. Satu jalur navigasi yang bisa ditebak, sehingga sisa pertemuan dan riwayat transaksi ditemukan tanpa menjelajah seluruh aplikasi. | C1 Empat Tab, Satu Jalur |
|  | **I5.** Karena P2 mengeluhkan navigasi atas yang repot sementara P3 menyoroti fitur top-up yang muncul di dua lokasi (Profil dan tombol bawah), kemungkinan pengguna membawa mental model navigasi dari aplikasi lain (bottom navigation) dan mengharapkan satu jalur tunggal yang konsisten, sebab hal ini terkait dengan motor-goal “mengetuk menu navigasi” dan be-goal “percaya diri mengatur kuota dan pembayaran”, serta kebutuhan Autonomy (pilihan jalur yang jelas) dan Competence (navigasi tanpa usaha berlebih). |  |  |
| PD3. Tampilan visual yang lebih menarik, konsisten, dan responsif akan membuat pengalaman memesan kelas lebih menyenangkan dan mendorong pengguna kembali menggunakan Danta Yoga. | **I1.** Karena skor "Inovatif Design" paling rendah (4,0/7) di antara semua dimensi, kemungkinan tampilan dinilai tidak menawarkan kebaruan visual sehingga gagal membangun keterikatan emosional dengan pengguna, sebab hal ini terkait dengan be-goal “merasa senang dan ingin kembali memakai aplikasi” dan kebutuhan Stimulation (rangsangan/kebaruan) yang belum terpenuhi. | O3. Pengalaman visual yang berkesan tanpa meninggalkan pink, sehingga aplikasi terasa hidup, nyaman, dan terpercaya. | C3 Pink Bertingkat |
|  | **I3.** Karena P1 menyebut “terlalu polos” dan “kurang berwarna” sementara P2 menyebut “terlalu banyak teks”, kemungkinan pengguna merasakan kekurangan isyarat visual (ilustrasi, hierarki tipografi, kontras) sehingga halaman terasa berat dan monoton untuk dipindai, sebab hal ini terkait dengan be-goal “merasa nyaman saat memakai” dan kebutuhan Physical Thriving (kenyamanan visual) serta Stimulation. |  |  |
|  | **I4.** Karena gap antara dimensi pragmatik (5,9-6,3) dan hedonic (4,0 sampai 5,5) cukup lebar, kemungkinan usability yang baik belum otomatis menghasilkan pengalaman yang menyenangkan, sehingga pengguna memandang aplikasi sekadar sebagai alat fungsional dan tidak menemukan makna atau kenikmatan dalam menggunakannya, sebab hal ini terkait dengan be-goal “merasa senang dan ingin kembali memakai aplikasi” dan kebutuhan Self-actualization/Meaning serta Stimulation. |  |  |
|  | **I5.** Karena P3 mengaitkan tampilan yang tampak “bodoh” dengan hilangnya kepercayaan, sementara P5 justru mengapresiasi warna pink sebagai “adem”, kemungkinan pengguna memakai estetika sebagai isyarat kredibilitas (halo effect), terutama dalam konteks transaksi, dan warna pink brand sudah menjadi fondasi yang tepat sehingga yang dibutuhkan adalah variasi tone, sebab hal ini terkait dengan be-goal “merasa tenang, aman, dan percaya diri saat transaksi” dan kebutuhan Security serta Physical Thriving. |  |  |

Catatan: PD1 (fungsi inti sudah baik) tidak menjadi opportunity, melainkan batasan atau guardrail: alur inti tidak diubah dan SUS tidak boleh turun di bawah 77,8. Nomor insight mengikuti Project 04. ![Diagram PRInCiPleS dengan kolom Concept](gambar/principles-diagram-concept.png)

**Target peningkatan terukur (dari Project 05):**

Kutipan pada kolom kedua diambil apa adanya dari bagian "Target Peningkatan yang Diharapkan" pada tiap opportunity di Project 05. Kolom ketiga menerjemahkan target tersebut menjadi ukuran yang dapat dibaca pada pengujian konsep.

| Opportunity | Target Peningkatan yang Diharapkan (Project 05) | Indikator terukur |
| --- | --- | --- |
| **O1 Navigasi** | Dari permasalahan tersebut, kami berharap bisa memperbaiki kebutuhan Stimulation sehingga merasa nyaman ketika menggunakan aplikasi serta meningkatkan kemudahan bernavigasi untuk melihat beranda, jadwal kelas, melakukan pemesanan kelas, riwayat transaksi, dan profile. | Porsi partisipan yang menebak jalur sesuai rancangan C1 pada soal 13 sampai 21, termasuk kesesuaian ekspektasi pada soal 20 (state sisa pertemuan habis). |
| **O2 Terminologi & onboarding** | Perbaikan diharapkan bisa meningkatkan nilai kebutuhan Competence, yaitu rasa tenang dan percaya diri dalam penyelesaian aktivitas, serta membuat pengguna dapat memahami "kuota" sebagai jatah pertemuan pengguna secara mandiri. | Jumlah jawaban benar pada micro-check istilah (soal 5 sampai 9) dan pemenang kandidat istilah (soal 10); pembandingnya satu dari delapan jawaban benar pada pengujian sebelumnya (87,5% salah arti). |
| **O3 Visual & hedonic** | Perbaikan diharapkan bisa meningkatkan skor "Inovatif Design" dan memperkecil gap dimensi pragmatic & hedonic merasa senang & ingin kembali serta merasa yakin dengan produk. | Arah skor lima pasangan lawan makna pada soal 47 sampai 51 dan keputusan panel C3 pada soal 26 sampai 30; pembandingnya Inovatif Design 4,0/7 serta gap pragmatik 5,9-6,3 dengan hedonik 4,0-5,5. |

Ambang baca hasil per indikator, misalnya minimal 75% jawaban benar untuk kandidat istilah terpilih, ditetapkan pada tabel Ambang Baca Hasil di Concept Test Plan Project 06. Rincian alat ukurnya ada pada bagian Methodology, dan hasil pelaksanaannya dicatat pada tabel Dimensi/Parameter yang Diukur di bagian Temuan.

## Prosedur Pengujian Konsep

#### Methodology

**Alat Ukur & Metrics yang digunakan:**

| Alat Ukur | Metric/Dimensi yang Diukur | Cara Pengolahan | Kaitan ke Target Project 05 / Key Question |
| --- | --- | --- | --- |
| Micro-check istilah (soal 5-11) | Jawaban benar/salah atas makna tiap kartu istilah ("kuota" lama, "Sisa Pertemuan", "Tiket Kelas", "Kuota Booking Kelas", "sisa tempat"), istilah yang dipakai partisipan sendiri, dan pilihan istilah paling jelas | Dikunci benar = "jatah/sisa kelas yang masih bisa diikuti"; meleset = "batas peserta/batas booking". Dihitung % benar per kandidat dari seluruh responden, dipisah per mode pengisian, lalu dibandingkan 12,5% benar (87,5% salah arti) pada pengujian sebelumnya | O2 (Competence), penentuan istilah final, dan Key Question 1-2 |
| Skrining panel (soal 13-30) | Pemenang pasangan A/B, keputusan perlu/tidak perlu untuk panel tambahan, dan kesesuaian ekspektasi state "sisa pertemuan 0" dengan rancangan | Suara terbanyak per keputusan (dari seluruh responden) + alasan dominan dari jawaban tertulis | O1 (Autonomy/Competence), O2 (DP2.1-DP2.2), O3 (DP3.1-DP3.2) + Key Question 3 |
| Concept screening (soal 31-46) | Skor 1-5 untuk menarik, menjawab masalah saya, masuk akal & kredibel, berbeda dari aplikasi lain; plus top-box "pasti akan dipakai" (ya/ragu/tidak) per konsep | Rata-rata per dimensi per konsep (C1/C2/C3) + jumlah top-box; ditriangulasi dengan soal 46 | Membandingkan tiga konsep secara setara, lihat Key Question 5 |
| Semantic differential atas sketsa (soal 47-51) | 5 pasangan lawan makna skala 1-7: membosankan-menarik, polos-berwarna, kuno-modern, biasa-inovatif, berantakan-rapi | Rata-rata per pasangan untuk C3, dibandingkan kesan terhadap gaya lama sebagai stimulus sebelum | O3 (Stimulation, Physical Thriving), lihat Key Question 4, **sebagai indikasi arah** |
| Pertanyaan terbuka penutup (soal 12, 46, dan 52-54) | Alasan pilihan, daftar perubahan yang terbaca dari "sebelum dan sesudah", kejanggalan, kesediaan memakai | Analisis tematik atas jawaban tertulis dan voice note; kutipan dipetakan ke key finding | Menjelaskan angka sekaligus memeriksa apakah perubahan terbaca sebagai perbaikan |
| Mode pengisian (opsional) | Diisi sendiri atau didampingi pendamping | Dipakai memisahkan hasil micro-check per mode; tidak digabung bila berbeda | Menjaga agar Key Question 1-2 tetap terbaca |


**Yang sengaja tidak dipakai beserta alasannya:** metrik perilaku Maze (misclick, durasi, success rate) tidak diukur karena stimulus berupa sketsa statis dan yang diuji adalah konsep, bukan prototipe interaktif. Metrik pengujian konsep tidak harus sama dengan metrik pengujian sebelumnya. Skor SUS tidak dipakai: instrumen ini sama sekali tidak memuat sepuluh butir SUS (skala persetujuan 1-5), dan skor SUS di atas sketsa lo-fi akan menyesatkan bila dibandingkan dengan SUS 77,8 yang diukur pada aplikasi. Untuk UEQ, yang tidak dipakai adalah **UEQ penuh** (26 pasang lawan makna, 6 skala); yang dipakai adalah **semantic differential singkat 5 pasang skala 1-7** khusus untuk C3 (soal 47-51). Formatnya sekelas UEQ dan sama dengan instrumen 1-7 yang dulu menghasilkan *Inovatif Design* 4,0/7, jadi keduanya boleh dilihat berdampingan sebagai arah. Low fidelity memang *boleh* diukur UEQ/SUS tanpa prototipe interaktif, tetapi karena fokus tahap ini konsep dan keputusan desain, kami memilih ukuran yang langsung menguji klaim tiap konsep. Pembanding dengan pengujian sebelumnya ditempuh lewat replikasi soal "kuota" (soal 5) dan refleksi perubahan (soal 52), bukan lewat perbandingan skor setara. Seluruh metrik perilaku serta skor SUS dan UEQ penuh menjadi milik **prototype testing** setelah prototipe hi-fi jadi. Karena instrumen diisi mandiri, tidak ada observasi fasilitator dan tidak ada rekaman; reaksi spontan yang biasa tertangkap pada sesi termoderasi tidak tersedia, dan itu diakui sebagai keterbatasan.

**Metode Pengujian Konsep:**

Pengujian konsep dilakukan sebagai **survei mandiri daring di atas sketsa low fidelity**. Partisipan menerima satu tautan Google Form berisi 54 butir (Lampiran 1) lewat pesan pribadi bersama kode partisipannya, lalu mengisi sendiri pada perangkatnya. Setiap bagian dibuka dengan pengantar tertulis yang menggantikan peran fasilitator: apa yang sedang diuji, apa yang harus dilakukan, dan penegasan bahwa tidak ada jawaban benar atau salah. Urutan bagian dikunci, arti istilah tidak pernah dijelaskan sebelum micro-check selesai, dan penjelasan konsep baru muncul pada Bagian 4. Pengisian memakan waktu 20-25 menit dan dapat dilakukan kapan saja selama jendela pengumpulan.

Untuk partisipan yang membutuhkan pendampingan, form yang sama diisi bersama fasilitator yang membacakan pertanyaan dan mengetikkan jawaban apa adanya. Fasilitator tidak menjelaskan arti istilah, tidak memberi contoh, dan tidak mengoreksi sebelum soal 11 selesai. Mode pengisian dicatat pada butir tersendiri dan hasil micro-check dilaporkan terpisah per mode, karena kondisi pengisian memengaruhi bagian itu dan tidak memengaruhi bagian lain.

**Justifikasi dan trade-off metode:**

* **Survei mandiri, bukan sesi termoderasi.** Jawaban tetap terstruktur dan siap rekap (skor, pilihan, suara), pengisian bisa dilakukan kapan saja, jangkauan partisipan lebih luas, dan bias fasilitator hilang karena tidak ada yang memandu. Trade-off-nya tidak ada probe untuk menggali alasan, tidak ada observasi reaksi spontan, urutan membaca tidak dapat dipastikan, dan partisipan bisa berhenti di tengah. Dikendalikan dengan penguncian urutan bagian, butir wajib, stimulus A/B yang digabung dalam satu gambar, dan uji coba instrumen sebelum disebar.
* **Mode campuran bila diperlukan.** Partisipan yang membutuhkan pendampingan tetap dilayani dengan form yang sama. Tiga aturan yang dipegang: satu partisipan memakai satu mode dari awal sampai akhir; mode dijaga agar tidak menempel pada satu segmen; hasil micro-check dilaporkan terpisah per mode, tidak digabung.
* **Pengisian per orang, bukan FGD.** Micro-check istilah (bahan penentuan istilah final) harus murni tanpa pengaruh antar peserta; pada FGD peserta bisa terkontaminasi jawaban peserta lain. Trade-off-nya butuh jangkauan pesan pribadi dan waktu tunggu pengisian lebih panjang; FGD tetap tercatat sebagai alternatif kalau waktu mendesak, dengan syarat bagian micro-check dikerjakan tertulis per orang.
* **Tanpa prototipe interaktif/Maze.** Yang diuji adalah konsep dan variasinya; pada stimulus statis, misclick dan durasi tidak bermakna. Trade-off-nya tidak ada angka perilaku, digantikan oleh guessability jalur (ekspektasi state dan pilihan A/B) yang lebih sesuai untuk level konsep. Pengukuran perilaku klik tetap dilakukan pada prototype testing, dan di sanalah hasilnya dibandingkan dengan baseline Maze 4,84/5 dan SUS 77,8.
* **Tanpa UEQ penuh.** Yang dipakai hanya semantic differential singkat 5 pasang 1-7 (lihat di atas), bukan UEQ 26 pasang. Trade-off-nya laporan ini tidak punya skor SUS dan tidak punya enam skala UEQ untuk dibandingkan, itu memang bukan pertanyaan tahap ini.
* **Menampilkan stimulus versi lama ("sebelum")** pada soal 5 dan 47-52, supaya partisipan bisa melihat perubahan di mana dan tim memperoleh pembanding langsung dengan temuan lama dalam satu instrumen yang sama.

**Keterbatasan metode yang diakui:**

* Tidak ada probing dan tidak ada observasi, sehingga alasan di balik pilihan lebih tipis dibanding sesi termoderasi.
* Urutan membaca tidak dapat dipastikan; partisipan bisa kembali ke bagian sebelumnya. Dikendalikan dengan instruksi dan urutan bagian, bukan dicegah.
* Google Form tidak menyimpan jawaban parsial, sehingga partisipan yang berhenti di tengah tidak terhitung dan tingkat putus di tengah hanya bisa diperkirakan.
* Mode campuran berpotensi membuat jawaban istilah tidak sebanding; karena itu hasilnya dilaporkan per mode.
* Tidak ada rekaman, sehingga kutipan bergantung pada jawaban tertulis dan voice note sukarela.
* Butir metadata "Mode sesi" tidak menjadi kolom pada ekspor respons, sehingga mode pengisian tidak dapat dilaporkan per partisipan dan hasil micro-check terpaksa digabung untuk semua responden.
* Butir kesediaan memakai penutup (nomor form 55) tidak muncul pada ekspor; kesediaan memakai dibaca dari top-box tiap konsep (nomor form 35, 40, dan 45).
* Tidak ada kolom unggahan voice note pada ekspor, sehingga bahan kutipan hanya jawaban tertulis.

**Metodenya atau alatnya:** Google Form (instrumen 54 butir, terhubung otomatis ke Google Sheets untuk rekap) yang dibagikan sebagai tautan lewat pesan pribadi, perangkat partisipan sendiri (ponsel atau komputer), gambar stimulus yang tertanam di dalam form, dan unggahan voice note opsional sebagai pengganti rekaman. Seluruh butir beserta teks pengantar tiap bagian terdokumentasi dalam instrumen pengujian pada Lampiran 1.

#### Task / Skenario / Pertanyaan untuk Partisipan

| No. | Task/Skenario/Pertanyaan (nomor butir instrumen pengujian) | Tujuan Task |
| --- | --- | --- |
| 1 | Persetujuan & data partisipan (soal 1-4): persetujuan, kode partisipan, segmen, pengalaman memakai Danta Yoga, dan mode pengisian | Administrasi anonim (kode, bukan nama) dan konteks profil. Relevansi: menjaga temuan bisa dipetakan ke segmen tanpa membuka identitas |
| 2 | Pembanding istilah lama: layar Profil versi lama ("Kuota : 0 Pertemuan"), lalu ditanya "menurut Anda, 'kuota' pada tulisan itu isinya apa?" (soal 5) | Mereplikasi temuan 87,5% salah arti pada sampel segar sebagai pembanding langsung pengujian sebelumnya. Relevansi: PD2-I1; sekaligus jawaban atas pertanyaan "apakah dibandingkan dengan hasil pengujian sebelumnya" |
| 3 | Micro-check tiga kandidat istilah: "Sisa Pertemuan: 6", "Tiket Kelas: 6", "Kuota Booking Kelas: 6", lalu ditanya "isinya apa menurut Anda?" (soal 6-8) | Mengukur pemahaman mandiri tiap kandidat tanpa penjelasan tambahan (asumsi 6). Relevansi: PD2-I2-I3, O2, dan penentuan istilah final |
| 4 | Kartu pembanding "Sisa tempat: 16 orang", lalu ditanya isinya apa dan apa bedanya (soal 9) | Menguji pemisahan dua makna yang pada desain lama bertemu dalam satu kartu (DP1.1). Relevansi: PD2-I1 |
| 5 | Memilih istilah paling jelas dari tiga kandidat + alasan (soal 10-11) | Menentukan istilah final berbasis pemahaman, bukan selera; sengaja ditempatkan setelah jawaban murni tercatat |
| 6 | Skrining panel C1 (soal 13-21): A/B letak informasi (chip vs kartu hero), penanda tab aktif (pil vs garis), susunan tab (lima vs empat), perlu/tidak badge angka & ikon tanpa label, ekspektasi state "sisa pertemuan 0", perlu/tidak deep link & tombol Top Up mengambang | Memilih keputusan navigasi sekaligus menguji guessability jalur sesuai rancangan. Relevansi: PD2-I4-I5, O1 |
| 7 | Skrining panel C2 (soal 22-25): A/B bentuk penjelasan (kalimat permanen vs ikon tanya), perlu/tidak contoh angka, dua kolom, bar progres, coach mark, Pusat Bantuan tiga poin, microcopy setelah daftar/batal | Memilih bentuk dan isi penjelasan kontekstual. Relevansi: O2, DP2.1 Belajar sambil jalan, DP2.2 Penjelasan satu ketukan |
| 8 | Skrining panel C3 (soal 26-30): A/B tiga tone vs datar, perlu/tidak ilustrasi, hierarki tiga tingkat, ketentuan accordion, empty state berilustrasi, tombol loading, kartu hero, konfirmasi setelah daftar, badge kontras, CTA menempel | Memilih keputusan visual dan umpan balik momen transaksi. Relevansi: PD3-I1-I5, O3, DP3.1-DP3.2 |
| 9 | Concept screening C1, C2, C3 (soal 31-46): skor 1-5 untuk menarik / menjawab masalah saya / masuk akal & kredibel / berbeda dari aplikasi lain + top-box "pasti akan dipakai" | Membandingkan tiga konsep secara setara pada ukuran yang sama, bukan selera tim. Relevansi: ketiga opportunity, be-goal "ingin kembali" |
| 10 | Perbandingan antarkonsep (soal 46): yang paling menarik, paling membingungkan, dan yang kurang | Menangkap tensi antar konsep dan alasan kualitatif di balik skor |
| 11 | Semantic differential sketsa (soal 47-51): 5 pasangan lawan makna 1-7, tampilan sesudah (C3) vs tampilan sebelum | Indikasi arah reaksi visual, khususnya dimensi inovatif & menarik. Relevansi: PD3, O3 |
| 12 | Refleksi perubahan (soal 52): "dari sebelum ke sesudah, apa yang berubah dan mana yang lebih baik?" | Membandingkan kesan tampilan lama dan konsep baru menurut partisipan sendiri, bukan klaim tim. Karena peserta baru, hasilnya dibaca sebagai kesan pembanding, bukan refleksi pengalaman memakai |
| 13 | Pertanyaan penutup (soal 53-55): konsep paling membantu, yang membingungkan/janggal, kesediaan memakai | Alasan di balik skor, kejanggalan yang tidak tertangkap angka, dan motivasi pemakaian ulang |

**Artifak Konsep yang Diuji (fidelity) & tautan/lampiran gambar:**

Seluruh artefak berupa **wireframe lo-fi digital (low fidelity, low effort)**, bukan wireframe manual dan bukan desain final. Kesederhanaan ini disengaja: yang dinilai adalah keputusan konsep, bukan kerapian visual. Angka pada sketsa (6 pertemuan, 16 orang) hanya contoh tampilan (asumsi 8).

| Konsep | Penjelasan singkat | Sketsa konsep | Lembar 10 panel variasi |
| --- | --- | --- | --- |
| **C1 Empat Tab, Satu Jalur** | Bottom navigation empat tab (Beranda, Kelas, Jadwal Saya, Profil) menjadi satu jalur; kartu sisa pertemuan selalu terlihat di Beranda; Top Up satu pintu di dalam kartu; riwayat top-up menjadi pintasan di Jadwal Saya | ![Sketsa C1](gambar/project6_concept_01.png) | ![Variasi C1](gambar/project6_variasi_1.png) |
| **C2 Sisa Pertemuan, Dijelaskan di Tempat** | Istilah jatah kelas tampil bersama satu kalimat penjelas dan contoh angka ("6 pertemuan = bisa ikut 6 kelas"), dipisahkan tegas dari "Sisa tempat: 16 orang", dengan kalimat yang sama di Pusat Bantuan dan Notifikasi | ![Sketsa C2](gambar/project6_concept_04.png) | ![Variasi C2](gambar/project6_variasi_2.png) |
| **C3 Pink Bertingkat** | Tiga tone pink (blush, rose, deep), hierarki tipografi tiga tingkat, ilustrasi garis, latar bertekstur halus, dan gerak ringan setelah mendaftar/top-up, dengan kontras minimal 4,5:1 | ![Sketsa C3](gambar/project6_concept_08.png) | ![Variasi C3](gambar/project6_variasi_3.png) |
| **Stimulus "sebelum"** | Tangkapan layar desain lama untuk perbandingan: halaman Profil ("Kuota : 0 Pertemuan") dan Homepage (banner merah-hitam, teks lorem ipsum) | ![Profil lama](gambar/versi-lama/profil.png) | ![Homepage lama](gambar/versi-lama/homepage.png) |

Susunan 54 butir lengkap dengan stimulus dan teks pengantar tiap bagian ada pada Lampiran 1 (instrumen pengujian). Naskah sesi lisan tidak lagi dipakai karena pengisian dilakukan mandiri; teks pengantar di dalam form menggantikannya.

#### Partisipan

| No. | Kode/Inisial Partisipan | Profil Singkat | Pengalaman memakai Danta Yoga | Relevansi dengan Fokus/Predisposition |
| --- | --- | --- | --- | --- |
| 1 | P001 | Mahasiswa 18-23 tahun | Pernah | Pembanding ekspektasi visual dan kecepatan proses (PD2, PD3) |
| 2 | P002 | Ibu rumah tangga 30-50 tahun | Belum pernah | Persona utama yang paling terdampak istilah dan navigasi (PD2, PD3) |
| 3 | P003 | Ibu rumah tangga 30-50 tahun | Belum pernah | Persona utama yang paling terdampak istilah dan navigasi (PD2, PD3) |
| 4 | P004 | Mahasiswa 18-23 tahun | Pernah | Pembanding ekspektasi visual dan kecepatan proses (PD2, PD3) |
| 5 | P005 | Mahasiswa 18-23 tahun | Belum pernah | Pembanding ekspektasi visual dan kecepatan proses (PD2, PD3) |
| 6 | P006 | Mahasiswa 18-23 tahun | Belum pernah | Pembanding ekspektasi visual dan kecepatan proses (PD2, PD3) |
| 7 | P007 | Mahasiswa 18-23 tahun | Belum pernah | Pembanding ekspektasi visual dan kecepatan proses (PD2, PD3) |
| 8 | P008 | Mahasiswa 18-23 tahun | Belum pernah | Pembanding ekspektasi visual dan kecepatan proses (PD2, PD3) |

Tabel di atas adalah komposisi aktual 8 responden yang mengumpulkan jawaban pada 18 November 2026, diambil apa adanya dari kolom segmen dan pengalaman pada ekspor. Kode partisipan ternyata tidak lagi mengikuti urutan kelompok seperti rencana awal (P001-P002 ibu rumah tangga dan seterusnya), jadi pemetaan aktual yang dipakai. Komposisi akhir: 6 mahasiswa 18-23 tahun dan 2 ibu rumah tangga 30-50 tahun. **Kuota remaja 16-18 tahun tidak terisi (0 responden)**, sehingga sesuai aturan rekrutmen pada paragraf berikutnya, segmen 16-18 tahun tidak diklaim terwakili. Dua responden (P001 dan P004) pernah memakai aplikasi Danta Yoga, tetapi keduanya bukan bagian dari pengujian sebelumnya mengikuti kode yang dibagikan.

**Keputusan rekrutmen:** seluruh partisipan concept test adalah **orang yang belum pernah ikut pengujian sebelumnya**. Alasannya metodologis: pada sesi Project 03, arti "kuota" sudah dijelaskan fasilitator di akhir sesi (PD2-I2), sehingga P1-P8 kini sudah tahu jawabannya, mengundang mereka kembali akan merusak kesucian micro-check istilah (soal 5-8). Dengan sampel segar, soal 5 menjadi replikasi langsung temuan 87,5% yang bisa dibandingkan apple-to-apple. Trade-off-nya tidak ada perspektif pengguna berulang pada tahap ini; itu bukan hal yang diuji concept test (kemampuan belajar pengguna lama diuji pada prototype testing dengan P1-P8). Alternatif kalau rekrutmen 8 orang baru sulit: undang kembali P1-P8 dengan catatan wajib bahwa jawaban soal 5 mereka terkontaminasi penjelasan sesi sebelumnya dan tidak boleh dihitung ke dalam replikasi.

Jumlah partisipan minimal 8 orang, dengan target 12-16 responden agar tiap segmen terisi. Hasil tetap dibaca sebagai indikasi arah, bukan angka statistik. Pelaksanaan: tepat 8 responden mengumpulkan jawaban, jadi batas minimal terpenuhi tetapi target 12-16 tidak tercapai dan segmen remaja kosong. Kriteria di atas disusun berdasarkan Kriteria Partisipan pada Concept Test Plan Project 06 dengan penyesuaian: partisipan pengguna lama tidak diikutsertakan karena alasan kontaminasi di atas, dan segmen remaja merupakan target yang belum pernah terpenuhi pada pengujian sebelumnya.

**Kuota dan cara pengisian.** Target komposisi 2-4 ibu rumah tangga, 6-8 mahasiswa, dan 2-4 remaja 16-18 tahun. Kode partisipan dibagikan lewat pesan pribadi, satu kode untuk satu orang, dan tautan form yang sama dipakai untuk semua peserta. Partisipan yang membutuhkan pendampingan diisi bersama fasilitator memakai form yang sama; mode pengisian dicatat per partisipan dan dijaga agar tidak menempel pada satu segmen. Pada pelaksanaan, butir "Mode sesi" tidak menjadi kolom pada ekspor respons, sehingga mode pengisian ternyata tidak tercatat dan laporan terpisah per mode tidak dapat dibuat (lihat Keterbatasan metode).

#### Pelaksanaan Pengujian

**Tools interaksi (kanal dan perangkat):**

* **Google Form** (instrumen 54 butir, Lampiran 1) dibagikan sebagai tautan lewat pesan pribadi; partisipan mengisi pada ponsel atau komputernya sendiri.
* **Google Sheets** yang terhubung ke form untuk rekap otomatis, dengan kolom mengikuti urutan butir.
* Untuk mode pendampingan: form yang sama dibuka pendamping di perangkatnya, pertanyaan dibacakan, jawaban diketikkan apa adanya sesuai yang diucapkan partisipan.
* Stimulus sudah tertanam di dalam form: sketsa konsep, lembar variasi, dan tangkapan layar versi lama.
* Tidak ada rekaman sesi; jawaban terbuka dan unggahan voice note opsional menjadi bahan kutipan.

**Alur Pengisian Form (estimasi 25 menit):**

| Perkiraan waktu | Bagian | Isi |
| --- | --- | --- |
| 0-2 menit | Bagian 1 - Persetujuan dan data | Persetujuan, kode partisipan, segmen, pengalaman memakai, mode pengisian. Tidak ada penjelasan konsep di bagian ini |
| 2-6 menit | Bagian 2 - Arti beberapa tulisan | Lima kartu (satu istilah lama, tiga kandidat, "sisa tempat") dijawab dengan kata sendiri **sebelum** ada penjelasan apa pun |
| 6-8 menit | Bagian 3 - Pilih istilah paling jelas | Ketiga kandidat boleh dilihat berdampingan, lalu dipilih satu beserta alasannya |
| 8-11 menit | Bagian 4 - Penjelasan tiga ide | Penjelasan tertulis C1, C2, C3 beserta concept board; satu kolom opsional untuk hal yang belum jelas |
| 11-20 menit | Bagian 5-7 - Skrining panel C1-C3 | Pilihan A/B, perlu/tidak perlu, dan ekspektasi state "sisa pertemuan 0" |
| 20-25 menit | Bagian 8 - Penilaian dan penutup | Skor 1-5 per konsep, top-box, semantic differential 1-7, empat pertanyaan terbuka, voice note opsional |

Jendela pengumpulan lima hari kerja. Pengingat dikirim pada hari ketiga hanya ke kode partisipan yang belum masuk, tanpa menyebut isi jawaban peserta lain. Karena form tidak menyimpan jawaban parsial, partisipan yang berhenti di tengah dihitung sebagai tidak mengumpulkan dan tidak dikejar dengan pertanyaan mengenai isi form.

## Temuan Pengujian Konsep

_Tabel berikut memuat kerangka dan cara analisis yang ditetapkan sebelum pengujian dimulai, kini lengkap dengan hasil dari 8 respons pada 18 November 2026. Seluruh angka dapat ditelusuri ke ekspor respons di `temuan/`._

#### Hipotesis (Key Questions)

| Hipotesis / Key Question | Alat Ukur Terkait | Be-/Do-/Motor-Goal Terkait | Hasil Uji (Terbukti/Terbukti Sebagian/Tidak Terbukti) |
| --- | --- | --- | --- |
| 1. C2 membuat pengguna mengartikan istilah jatah kelas dengan benar **tanpa penjelasan tambahan** (asumsi 6) | Micro-check soal 6-9 (dikunci benar/meleset), dilaporkan terpisah per mode pengisian | Do-goal: mengecek sisa pertemuan. Be-goal: percaya diri mengatur kuota dan pembayaran. (Competence) | **Terbukti.** "Sisa Pertemuan" dan "Tiket Kelas" masing-masing 7 dari 8 benar (87,5%) tanpa penjelasan, melewati ambang 75%; kartu "Sisa tempat" benar 8 dari 8 dan perbedaannya dijelaskan sendiri oleh semua responden. Catatan: 1 responden (P003) menjawab "Sisa?" dan "Oke masuk" sehingga tidak terkode, dan mode pengisian tidak tercatat sehingga hasil tidak bisa dipisah per mode. |
| 2. Terdapat satu kandidat istilah ("Sisa Pertemuan" / "Tiket Kelas" / "Kuota Booking Kelas") yang paling langsung dipahami dan paling sedikit memicu makna "batas peserta" | Micro-check soal 6-8 + pemilihan soal 10 | Motor-goal: memahami instruksi dan istilah. Be-goal: merasa tenang dan percaya diri. (Competence, Autonomy) | **Terbukti sebagian.** Dua kandidat sejajar paling langsung dipahami ("Sisa Pertemuan" dan "Tiket Kelas", masing-masing 7 dari 8 benar, 0 makna "batas peserta"), sehingga tidak ada satu kandidat yang unggul. Kandidat paling disukai justru paling lemah pemahamannya: "Kuota Booking Kelas" dipilih 5 dari 8 (soal 10) tetapi hanya 4 dari 8 (50%) benar maknanya dan satu-satunya kartu yang memicu makna "batas peserta". |
| 3. Pengguna menebak jalur yang dirancang C1: sisa pertemuan di kartu Beranda dan riwayat di pintasan Jadwal Saya, tanpa dibebani layar kecil | Skrining panel soal 13-21 (pilihan A/B + ekspektasi state 0) | Do-goal: menemukan riwayat transaksi dan sisa pertemuan. Motor-goal: mengetuk menu navigasi. (Autonomy, Competence) | **Terbukti sebagian.** Sisa pertemuan di kartu Beranda ditebak 8 dari 8 (kartu hero vs chip kecil, soal 13) dan ekspektasi state "sisa pertemuan 0" selaras rancangan pada 6 dari 8 (menghendaki ajakan top-up). Namun riwayat di pintasan Jadwal Saya hanya ditebak 1 dari 8; 6 dari 8 memilih lima tab dengan Riwayat sebagai tab sendiri (soal 17). |
| 4. C3 terasa lebih hidup dan menarik daripada gaya lama, sebagai indikasi arah sebelum diukur pada prototipe | Semantic differential soal 47-51 (5 pasangan 1-7) | Be-goal: merasa senang dan ingin kembali memakai. (Stimulation, Physical Thriving) | **Terbukti sebagai indikasi arah.** 8 dari 8 memilih tampilan bertingkat (soal 26) dan kelima pasangan lawan makna berada di sisi kanan (rerata 5,0 sampai 6,4 dari 7). Dimensi biasa saja-inovatif tetap terendah (5,0) dan 1 responden (P001) memilih sisi kiri pada dua pasangan. Pembanding setara dengan Inovatif Design 4,0/7 tetap dihitung pada prototype testing. |
| 5. Ketiga konsep dinilai menarik, menjawab masalah pengguna, kredibel, dan berbeda, sehingga layak dilanjutkan ke prototipe | Concept screening soal 31-46 (skor 1-5 + top-box) | Seluruh tiga goals (be/do/motor) pada level konsep | **Terbukti sebagian.** "Menjawab masalah saya" 4,4 sampai 4,5 dan "masuk akal dan bisa dipercaya" 4,1 sampai 4,8 pada ketiga konsep; top-box "pasti akan dipakai" 8 dari 8 (C2 dan C3) serta 7 dari 8 (C1). Namun "berbeda dari aplikasi lain" rendah (C1 2,9; C2 3,4; C3 3,6), kebaruan belum terasa. |

Asumsi yang langsung teruji: **asumsi 6** (konsep bisa dipahami tanpa penjelasan tambahan dari tim) lewat Key Question 1-2, dan **asumsi 8** (angka sketsa hanya contoh) dicek lewat jawaban terbuka apakah partisipan menganggapnya data sungguhan. Asumsi 1-5, 7, dan 9 bersifat guardrail desain dan ruang lingkup, bukan yang diuji; pelanggarannya dicatat sebagai temuan bila muncul.

#### Dimensi/Parameter yang Diukur

Tabel di bawah memuat 8 responden yang benar-benar masuk (P001-P008) sesuai urutan kode. Kolom catatan tidak memuat mode pengisian karena butir metadata "Mode sesi" tidak menjadi kolom pada ekspor respons (lihat Keterbatasan metode); kode **B** (benar) dan **M** (meleset) dijelaskan pada rekap di bawah Parameter 1.

**Parameter 1**: Pemahaman Istilah (Comprehension): bisakah makna istilah dipahami mandiri, dan istilah mana yang paling langsung dipahami? (Key Question 1-2)

| Partisipan | Task | Skor/Nilai | Catatan |
| --- | --- | --- | --- |
| P001 | Micro-check soal 5-11 | kuota lama B; Sisa Pertemuan B; Tiket Kelas B; Kuota Booking Kelas B; Sisa tempat B. Pilih: "Kuota Booking Kelas" |  |
| P002 | Micro-check soal 5-11 | kuota lama B; Sisa Pertemuan B; Tiket Kelas B; Kuota Booking Kelas M; Sisa tempat B. Pilih: "Tiket Kelas" | Kuota Booking Kelas dibaca bingung: "ada yang pesan bookingan?" |
| P003 | Micro-check soal 5-11 | kuota lama B; Sisa Pertemuan M; Tiket Kelas M; Kuota Booking Kelas M; Sisa tempat B. Pilih: "Kuota Booking Kelas" | Tiga jawaban tidak terkode: "Sisa?", "Oke masuk", "Ga masuk akal" |
| P004 | Micro-check soal 5-11 | kuota lama M; Sisa Pertemuan B; Tiket Kelas B; Kuota Booking Kelas B; Sisa tempat B. Pilih: "Tiket Kelas" | Kuota lama dibaca sebagai yang terpakai ("yang sudah diikuti"), arah terbalik |
| P005 | Micro-check soal 5-11 | kuota lama B; Sisa Pertemuan B; Tiket Kelas B; Kuota Booking Kelas B; Sisa tempat B. Pilih: "Kuota Booking Kelas" |  |
| P006 | Micro-check soal 5-11 | kuota lama B; Sisa Pertemuan B; Tiket Kelas B; Kuota Booking Kelas M; Sisa tempat B. Pilih: "Kuota Booking Kelas" | Satu-satunya yang membaca kartu sebagai kapasitas kelas: "1 kelas cuman bisa nerima 6 (slot) booking lagi" |
| P007 | Micro-check soal 5-11 | kuota lama B; Sisa Pertemuan B; Tiket Kelas B; Kuota Booking Kelas B; Sisa tempat B. Pilih: "Kuota Booking Kelas" |  |
| P008 | Micro-check soal 5-11 | kuota lama B; Sisa Pertemuan B; Tiket Kelas B; Kuota Booking Kelas M; Sisa tempat B. Pilih: "Tiket Kelas" | Kuota Booking Kelas dibaca sebagai yang terpakai ("udah di booking"), arah terbalik |

Skor/Nilai berisi kode **B** = benar (jatah atau sisa kelas milik pengguna yang masih bisa diikuti) dan **M** = meleset (makna "batas peserta/batas booking", arah terbalik "yang sudah dipakai", atau jawaban yang tidak bisa dikodekan), dengan urutan kartu: "kuota" lama, "Sisa Pertemuan", "Tiket Kelas", "Kuota Booking Kelas", "Sisa tempat". Rekap % benar per kandidat dari 8 responden: "kuota" lama 87,5% (7 dari 8), "Sisa Pertemuan" 87,5% (7 dari 8; 8 dari 8 bila jawaban "Sisa?" dihitung longgar), "Tiket Kelas" 87,5% (7 dari 8), "Kuota Booking Kelas" 50% (4 dari 8), "Sisa tempat" 100% (8 dari 8). Pembanding pengujian sebelumnya (1 dari 8 benar, 87,5% salah arti "batas peserta") **tidak terulang pada sampel ini**: tidak ada satu pun responden yang membaca kartu "kuota" lama sebagai batas peserta, dan yang meleset hanya P004 dengan arah terbalik (dibaca sebagai pertemuan yang sudah diikuti). Satu-satunya makna "batas peserta" muncul pada kandidat "Kuota Booking Kelas" (P006). Pada kartu "Sisa tempat", 8 dari 8 menjawab benar sekaligus menyebut perbedaannya dengan kartu pertemuan, misalnya P007: "kalau ini lebih ke batas siswa di kelasnya, kalau sebelumnya lebih ke batas user fiksasi booking kelas". Karena butir mode sesi tidak tercatat pada ekspor, persentase per mode tidak dapat dihitung; seluruh hasil digabung dan ini dicatat sebagai keterbatasan.

**Parameter 2**: Penilaian Konsep (Concept Screening): apakah konsep menarik, relevan, kredibel, dan unik bagi pengguna? (Key Question 5)

| Partisipan | Task | Skor/Nilai | Catatan |
| --- | --- | --- | --- |
| P001 | Skor 1-5 C1/C2/C3 (soal 31-46) | C1 3/4/4/4 (Ya); C2 5/5/5/5 (Ya); C3 5/5/5/5 (Ya) | Skor C1 paling rendah dari responden lain |
| P002 | Skor 1-5 C1/C2/C3 (soal 31-46) | C1 5/5/5/2 (Ya); C2 5/4/5/2 (Ya); C3 5/4/3/2 (Ya) | "Berbeda dari aplikasi lain" 1-2 pada ketiga konsep |
| P003 | Skor 1-5 C1/C2/C3 (soal 31-46) | C1 5/5/5/4 (Ya); C2 5/5/5/5 (Ya); C3 5/4/3/3 (Ya) |  |
| P004 | Skor 1-5 C1/C2/C3 (soal 31-46) | C1 5/3/4/3 (Ya); C2 4/4/5/3 (Ya); C3 5/4/3/5 (Ya) | C3 dinilai paling berbeda (5) |
| P005 | Skor 1-5 C1/C2/C3 (soal 31-46) | C1 5/5/5/3 (Ya); C2 5/5/5/3 (Ya); C3 5/5/5/3 (Ya) |  |
| P006 | Skor 1-5 C1/C2/C3 (soal 31-46) | C1 4/4/5/3 (Ragu); C2 5/4/4/4 (Ya); C3 5/5/5/5 (Ya) | Satu-satunya "Ragu" pada top-box C1, konsisten dengan komentar "C1 membingungkan" |
| P007 | Skor 1-5 C1/C2/C3 (soal 31-46) | C1 4/4/4/3 (Ya); C2 4/4/4/3 (Ya); C3 5/4/4/3 (Ya) |  |
| P008 | Skor 1-5 C1/C2/C3 (soal 31-46) | C1 5/5/5/1 (Ya); C2 3/5/5/2 (Ya); C3 5/5/5/3 (Ya) | "Berbeda" C1 diberi 1, terendah seluruh data |

Skor/Nilai diisi: 4 dimensi (menarik, menjawab masalah, kredibel, berbeda dari aplikasi lain) x 3 konsep + top-box "pasti akan dipakai". Rekap rerata per dimensi (urutan menarik/menjawab/kredibel/berbeda): C1 4,5 / 4,4 / 4,6 / 2,9 dengan top-box 7 "Ya" dan 1 "Ragu"; C2 4,5 / 4,5 / 4,8 / 3,4 dengan top-box 8 "Ya"; C3 5,0 / 4,5 / 4,1 / 3,6 dengan top-box 8 "Ya". Dimensi "berbeda dari aplikasi lain" menjadi yang terendah pada ketiga konsep, sementara "masuk akal dan bisa dipercaya" tertinggi untuk C2 (4,8). Relevansi dengan metrics: skor 1-5 dari concept screening, dirata-ratakan per konsep.

**Parameter 3**: Reaksi Visual (Skala 1-7): apakah C3 terasa lebih menarik, berwarna, modern, inovatif, dan rapi daripada gaya lama? (Key Question 4)

| Partisipan | Task | Skor/Nilai | Catatan |
| --- | --- | --- | --- |
| P001 | 5 pasangan lawan makna (soal 47-51) | 2 / 5 / 7 / 2 / 5 | Nilai terendah data; dua pasangan di sisi kiri meski memilih tampilan bertingkat |
| P002 | 5 pasangan lawan makna (soal 47-51) | 6 / 7 / 6 / 4 / 6 |  |
| P003 | 5 pasangan lawan makna (soal 47-51) | 6 / 6 / 5 / 5 / 5 |  |
| P004 | 5 pasangan lawan makna (soal 47-51) | 7 / 6 / 7 / 6 / 7 |  |
| P005 | 5 pasangan lawan makna (soal 47-51) | 7 / 7 / 7 / 7 / 7 | Serba 7 |
| P006 | 5 pasangan lawan makna (soal 47-51) | 7 / 7 / 7 / 6 / 7 |  |
| P007 | 5 pasangan lawan makna (soal 47-51) | 6 / 6 / 6 / 5 / 7 |  |
| P008 | 5 pasangan lawan makna (soal 47-51) | 7 / 5 / 5 / 5 / 7 |  |

Urutan Skor/Nilai: membosankan-menarik / polos-berwarna / kuno-modern / biasa saja-inovatif / berantakan-rapi. Rekap rerata (skala 1-7): 6,0 / 6,1 / 6,3 / 5,0 / 6,4 dengan rentang berturut-turut 2-7, 5-7, 5-7, 2-7, 5-7. Seluruh rerata berada di sisi kanan, tetapi dimensi biasa saja-inovatif tetap yang terendah (5,0), sejajar dengan pola dimensi pada pengujian sebelumnya meskipun angkanya tidak sebanding.

**Peringatan pembacaan:** format skalanya sama dengan pengukuran sebelumnya (semantic differential 1-7), sehingga "Biasa saja - inovatif" 5,0/7 boleh dilihat berdampingan dengan *Inovatif Design* 4,0/7 sebagai perbandingan arah. Namun keduanya **tidak diperlakukan sebagai selisih presisi**: label dan jumlah pasangan lawan maknanya berbeda, dan objeknya berbeda (sketsa lo-fi vs aplikasi jadi). Hasilnya tetap dibaca sebagai indikasi arah; pembanding setara dihitung pada prototype testing.

**Parameter 4**: Keputusan Variasi Panel, keputusan desain mana dari 26 keputusan panel yang dibawa ke prototipe? (Key Question 3 + pendukung 1-2, 4)

| Panel (keputusan) | Keputusan terpilih | Suara (dari responden) | Alasan dominan |
| --- | --- | --- | --- |
| C1 · letak informasi sisa pertemuan (v1 chip vs v2 kartu hero) | v2 kartu hero di Beranda | 8-0 | "lebih besar", angka terlihat dan tidak terlewat (P008); chip dinilai "terlalu kecil" (P004) |
| C1 · penanda tab aktif (v3 pil vs garis bawah) | v3 pil pink | 8-0 | Warna lebih mencolok dan rapi; "eyescatching" (P001), "sudah cukup menandai dan tidak too much" (P007) |
| C1 · susunan tab (v5 lima tab vs v6 empat tab & urutan) | v5 lima tab dengan Riwayat sebagai tab | 6-1-1 | Lima tab: "biar ga nyari lagi" (P001), "lebih informatif" (P008); varian empat tab sesuai rancangan (Jadwal ketiga) hanya 1 suara (P007: alur kelas lalu jadwal), varian empat tab Jadwal kedua 1 suara (P005: "Jangan terlalu banyak button") |
| C1 · v4 badge angka di tab Profil | Tidak perlu | 3-5 | Tanpa alasan tertulis (butir grid); selisih 2 suara, ditandai tidak konklusif |
| C1 · v7 ikon tanpa label | Tidak perlu | 2-6 | Tanpa alasan tertulis (butir grid) |
| C1 · v8 ekspektasi state "sisa pertemuan 0" | Ajakan top-up (isi ulang) | 6 dari 8 selaras | "harus beli lagi" (P001), "tombol topup biar bisa langsung topup" (P008), "pemberitahuan untuk segera isi ulang" (P002); 2 jawaban tidak spesifik ("It's ok aja." P003; "Sama seperti yg digambar" P005) |
| C1 · v9 deep link dari notifikasi | Perlu | 7-1 | Tanpa alasan tertulis (butir grid) |
| C1 · v10 tombol Top Up mengambang | Perlu | 5-3 | Tanpa alasan tertulis (butir grid); selisih 2 suara, ditandai tidak konklusif |
| C2 · kandidat istilah (v1 "Tiket Kelas" vs v2 "Kuota Booking Kelas" vs "Sisa Pertemuan") | Pemahaman: "Sisa Pertemuan" dan "Tiket Kelas" (7-8 masing-masing). Preferensi: "Kuota Booking Kelas" | pemahaman 7-8 / 4-8 / 7-8; preferensi 3-5-0 | Alasan preferensi "Kuota Booking Kelas": "kuota lbh jls" (P001), "make sense" (P003), "tidak rancu dan mudah dipahami" (P007); "Tiket Kelas": "to the point" (P008), "lebih masuk akal kalau perlu menunjukkan tiket anda" (P004). "Sisa Pertemuan" tidak dipilih satu pun meski pemahamannya tertinggi |
| C2 · bentuk penjelasan (v3 kalimat permanen vs v4 ikon tanya) | v3 kalimat permanen | 5-2-1 | "lebih jelas dan gaperlu cari cari artinya lagi" (P006), "lebih singkat alurnya" (P007), "ga ribet" (P003); pilihan keduanya: kalimat untuk ringkasan, ikon untuk rincian (P004) |
| C2 · v5 contoh angka di kartu | Perlu | 5-3 | Tanpa alasan tertulis (butir grid); selisih 2 suara, ditandai tidak konklusif |
| C2 · v6 dua kolom milikmu vs kelas | Tidak perlu | 1-7 | Tanpa alasan tertulis (butir grid) |
| C2 · v7 bar progres | Tidak konklusif | 4-4 | Terbagi rata; kedua varian dibawa ke prototipe |
| C2 · v8 coach mark sekali kunjungan | Perlu | 6-2 | Tanpa alasan tertulis (butir grid) |
| C2 · v9 Pusat Bantuan tiga poin | Perlu | 7-1 | Tanpa alasan tertulis (butir grid) |
| C2 · v10 microcopy setelah daftar/batal | Perlu | 6-2 | Kritik isi: "1 pertemuan terpakai" dinilai belum tepat saat kelas belum berjalan (P003); ditolak P001 dan P002 |
| C3 · kekuatan warna (v1 tiga tone vs tampilan datar) | v1 tiga tone | 8-0 | "lebih berwarna jadi cerahh" (P005), "ga bikin bosen liatnya" (P007), "lebih variatif dan enak dilihat" (P002) |
| C3 · v2 ilustrasi di kartu kelas | Perlu | 6-2 | Tanpa alasan tertulis (butir grid) |
| C3 · v3 hierarki tiga tingkat | Perlu | 6-2 | Tanpa alasan tertulis (butir grid) |
| C3 · v4 ketentuan accordion | Perlu | 6-2 | Tanpa alasan tertulis (butir grid) |
| C3 · v5 empty state berilustrasi | Perlu | 7-1 | Tanpa alasan tertulis (butir grid) |
| C3 · v6 tombol state loading | Perlu | 6-2 | Tanpa alasan tertulis (butir grid) |
| C3 · v7 kartu sisa pertemuan hero | Perlu | 8-0 | Tanpa alasan tertulis (butir grid); konsisten dengan A/B letak informasi |
| C3 · v8 konfirmasi setelah daftar | Perlu | 7-1 | Tanpa alasan tertulis (butir grid); lihat kritik isi microcopy dari P003 |
| C3 · v9 badge sisa tempat kontras tinggi | Perlu | 7-1 | Tanpa alasan tertulis (butir grid) |
| C3 · v10 CTA menempel di bawah | Perlu | 8-0 | Tanpa alasan tertulis (butir grid) |

Catatan pembacaan: kolom Suara memuat hitungan suara terbanyak dari 8 responden (untuk tiga pilihan, ditulis urut sesuai pilihan pada kolom sebelumnya). Sesuai kriteria yang ditetapkan sebelum pengujian, keputusan dengan selisih satu sampai dua suara ditandai **tidak konklusif** dan kedua variannya dibawa ke prototipe: badge angka di tab Profil (3-5), tombol Top Up mengambang (5-3), contoh angka di kartu (5-3), bar progres (4-4), dan preferensi kandidat istilah (selisih dua suara antara dua teratas).

**Parameter 5**: Refleksi & Kualitatif (soal 12, 46, dan 52-54): apakah perubahan terbaca sebagai perbaikan, dan apa alasan di balik skor?

| Partisipan | Task | Skor/Nilai | Catatan |
| --- | --- | --- | --- |
| P001 | Soal 52-54 (kutipan & daftar perubahan) | - | Skor visual paling rendah (dua pasangan bernilai 2) meski memilih tampilan bertingkat; meminta foto kelas nyata dan karakter maskot, serta "kasih sentuhan pink tp jangan terlalu dominan sampe monoton" |
| P002 | Soal 52-54 (kutipan & daftar perubahan) | - | Menilai C2 paling membantu ("Lebih clear aja.") dan meminta penyederhanaan ("Kanan lebih baik, lebih berwarna, tapi mungkin bisa lebih buat simple"); menolak deep link, tombol Top Up mengambang, dan dua butir konfirmasi |
| P003 | Soal 52-54 (kutipan & daftar perubahan) | - | Kritik paling substansial: "Titik2 pink mengganggu keterbacaan text" dan "1 pertemuan terpakai actually belum berjalan kan kelasnya?"; satu-satunya yang meminta prototipe nyata; tiga jawaban micro-check tidak terkode |
| P004 | Soal 52-54 (kutipan & daftar perubahan) | - | Alasan A/B paling rinci sekaligus mempertanyakan model kuota ("Kenapa pertemuan yoga ada kuota limited?"); dua kali menyinggung instrumen ("jangan masukin pertanyaan yang bodoh"), tanda kelelahan butir |
| P005 | Soal 52-54 (kutipan & daftar perubahan) | - | Skor visual paling tinggi (7 pada semua pasangan) tetapi tiga kali menolak pola titik ("ga perlu pakai background polkadot") |
| P006 | Soal 52-54 (kutipan & daftar perubahan) | - | Alasan tertulis terlengkap; menilai C3 "kyk standar aplikasi pada umumnya aja" dan masih mengkhawatirkan pertukaran istilah ("takut ketuker sm kuota booking sama tiket") |
| P007 | Soal 52-54 (kutipan & daftar perubahan) | - | Satu-satunya pendukung susunan empat tab rancangan, dengan alasan alur pengguna; konsisten memilih minimum (menolak ilustrasi dan hierarki tambahan) |
| P008 | Soal 52-54 (kutipan & daftar perubahan) | - | Menilai "C3 menarik, C2 kurang, C1 membingungkan" meski seluruh skor konsepnya tinggi; memberi nilai "berbeda" terendah pada C1 (1) dan menolak tombol Top Up mengambang |

#### Relevansi Temuan dengan Fokus/Predisposition/Be-Goals/Do-Goals

| Temuan | Predisposition/Insight Terkait | Penjelasan Relevansi |
| --- | --- | --- |
| Tingkat pemahaman tiap kandidat istilah: "Sisa Pertemuan" dan "Tiket Kelas" 87,5% benar, "Kuota Booking Kelas" 50%; pemenang preferensi "Kuota Booking Kelas" (5 dari 8) tidak sejalan dengan pemahaman, sehingga istilah final belum dapat ditentukan dari data ini | PD2-I1-I3, O2 | Menguji apakah perbaikan bahasa C2 menutup temuan terkuat pengujian sebelumnya (87,5% salah arti) sekaligus menentukan istilah final |
| Kesesuaian jalur C1: kartu Beranda 8 dari 8 dan state 0 selaras 6 dari 8, tetapi riwayat di pintasan Jadwal Saya kalah (1 dari 8) dari lima tab dengan Riwayat sendiri (6 dari 8) | PD2-I4-I5, O1 | Menguji apakah bottom navigation benar-benar menjawab mental model pengguna (didukung kutipan P7) dan menentukan bentuk navigasi untuk prototipe |
| Arah reaksi visual C3: 8 dari 8 memilih tiga tone, rerata 5,0-6,4 di sisi kanan, inovatif tetap terendah (5,0); pola titik ditolak 2 dari 8 (empat keluhan) | PD3-I1-I5, O3 | Indikasi apakah variasi tone & hierarki menjawab keluhan "polos/membosankan/simpel" (P1, P2, P8): pengukuran setara Inovatif Design pada prototype testing |
| Skor concept screening: "menjawab masalah" 4,4-4,5, kredibel 4,1-4,8, top-box 7-8 dari 8; "berbeda dari aplikasi lain" 2,9-3,6 terendah pada ketiga konsep | Tiga opportunity + be-goal "ingin kembali" | Menentukan konsep mana yang layak dilanjutkan, direvisi variasinya, atau diganti |
| Refleksi "sebelum dan sesudah": 8 dari 8 menyebut perubahan sebagai perbaikan (lebih menarik, modern, tertata), dengan catatan penyederhanaan dari 2 responden dan permintaan prototipe dari 1 responden | PD2, PD3 (lintas) | Memeriksa apakah perubahan terbaca sebagai perbaikan oleh pengguna sendiri, bukan klaim tim |

#### Catatan Inklusivitas Awal

**Hal yang dicatat dan keterbatasannya** (aksesibilitas sensorik, kognitif, dan motorik; akan diperdalam pada evaluasi inklusivitas tersendiri). Karena pengisian dilakukan mandiri, hambatan tidak dapat diamati langsung; yang bisa dilaporkan hanya apa yang disebut partisipan sendiri pada jawaban terbuka atau voice note. Untuk partisipan yang memilih mode pendampingan, catatan tambahan dari pendamping dapat melengkapi:

* **Sensorik:** keterbacaan gambar stimulus (ukuran teks pada sketsa kecil, keluhan serupa pernah muncul dari P1 "hapenya kekecilan" dan partisipan 44 tahun pada pengujian awal soal ukuran elemen); kontras label pada kartu istilah. Pasangan A/B disajikan dalam satu bingkai agar tetap terbaca di layar ponsel.
* **Kognitif:** kebingungan atas istilah atau angka (contoh angka "6 pertemuan = 6 kelas", catat bila justru menambah beban); beban 54 butir pada pengisian mandiri (catat bila ada jawaban yang menyebut lelah atau berhenti di tengah); pemahaman instruksi A/B vs "perlu/tidak".
* **Motorik:** partisipan hanya memilih dan menulis, tidak berinteraksi dengan prototipe, sehingga tuntutan motorik halus rendah. Pada mode pendampingan, jawaban diketikkan pendamping sesuai permintaan partisipan.

Angka putus di tengah tidak dapat diketahui pasti karena Google Form tidak menyimpan jawaban parsial; yang bisa dilaporkan hanya selisih antara kode yang dibagikan dan respons yang masuk.

**Temuan awal terkait inklusivitas (jika ada):** (1) Sensorik: pola titik pada C3 dikeluhkan mengurangi keterbacaan teks (P003: "Titik2 pink mengganggu keterbacaan text"; P005: "background polkadot bikin jdi terlalu ramai"), disebut empat kali oleh dua responden berbeda; tidak ada keluhan ukuran teks stimulus pada sampel ini. (2) Kognitif: risiko pertukaran istilah masih dirasakan (P006: "takut ketuker sm kuota booking sama tiket"), tiga jawaban micro-check P003 tidak terkode, dan dua responden menyinggung beban instrumen (P004: "jangan masukin pertanyaan yang bodoh"); jumlah butir perlu dipertimbangkan ulang untuk pengujian berikutnya. (3) Motorik: tidak ada hambatan yang dilaporkan; seluruh butir berupa pilihan dan isian singkat. Keterbatasan: tanpa observasi dan tanpa catatan mode pengisian, hambatan halus tidak tertangkap dan tidak ada catatan tambahan dari pendamping yang bisa dilampirkan.

## Rekomendasi

| Konsep yang Diuji | Rekomendasi (Lanjutkan / Revisi / Ganti) | Alasan |
| --- | --- | --- |
| C1 Empat Tab, Satu Jalur | **Revisi variasi** (konsep dilanjutkan, panel susunan tab diganti) | **Kriteria keputusan:** *Lanjutkan* bila mayoritas (minimal 75% responden) memilih varian yang dirancang pada pasangan A/B dan ekspektasi state 0 selaras dengan rancangan. *Revisi variasi* bila konsepnya diterima tetapi detailnya kalah (mis. kartu hero kalah dari chip): ganti panelnya, jangan konsepnya. Keputusan yang selisihnya tinggal satu atau dua suara ditandai tidak konklusif dan kedua variannya dibawa ke prototipe. *Ganti* bila rata-rata "menjawab masalah saya" < 3 atau pengguna tidak pernah menebak jalur yang dirancang. **Hasil 18 November 2026:** pasangan susunan tab dimenangi lima tab dengan Riwayat sebagai tab sendiri (6 dari 8), sementara varian empat tab sesuai rancangan hanya 2 dari 8 gabungan (1 suara untuk Jadwal ketiga, 1 untuk Jadwal kedua), jadi sesuai kriteria revisi variasi panelnya diganti: bawa varian lima tab ke prototipe atau uji ulang trade-off label menyempit, sebab asumsi 2 (maksimal empat tab) tidak didukung data ini. Sisanya selaras rancangan: kartu hero 8-0, pil pink 8-0, dan state 0 selaras 6 dari 8 dengan ajakan top-up. Tiga keputusan tidak konklusif dan kedua variannya dibawa ke prototipe: badge angka di tab Profil (3-5), tombol Top Up mengambang (5-3), bar progres (4-4). |
| C2 Sisa Pertemuan, Dijelaskan di Tempat | **Lanjutkan**, dengan catatan pemilihan istilah final | **Kriteria keputusan:** *Lanjutkan* bila minimal satu kandidat istilah mencapai 75% jawaban benar tanpa penjelasan dan penjelasan kontekstual (v3/v5) menang. *Revisi variasi* bila istilah menang tapi bentuk penjelasannya kalah, atau sebaliknya. *Ganti* bila seluruh kandidat tetap dipahami sebagai "batas peserta" (artinya masalahnya bukan di istilah), dan hasilnya dibawa ke rapat tim untuk penentuan istilah final. **Hasil 18 November 2026:** kriteria lanjutkan terpenuhi: dua kandidat mencapai ambang 75% tanpa penjelasan ("Sisa Pertemuan" dan "Tiket Kelas", masing-masing 87,5%) dan penjelasan kontekstual kalimat permanen menang (5 dari 8; ikon tanya 2; keduanya 1). "Kuota Booking Kelas" gugur sebagai kandidat meski paling disukai (5 dari 8) karena pemahamannya hanya 50% dan satu-satunya yang memicu makna "batas peserta". Karena dua kandidat sejajar pemahamannya dan preferensi tidak sejalan (tidak ada satu pun yang memilih "Sisa Pertemuan"), istilah final tetap dibawa ke rapat tim (keputusan D9) dengan data ini sebagai bahan. |
| C3 Pink Bertingkat | **Revisi variasi** (konsep dilanjutkan, pola titik diganti) | **Kriteria keputusan:** *Lanjutkan* bila C3 konsisten di sisi kanan skala (lebih menarik/berwarna/modern/inovatif/rapi) dan top-box "pasti akan dipakai" tidak lebih rendah dari C1/C2. *Revisi variasi* bila arahnya positif tetapi unsur tertentu ditolak (mis. ilustrasi dinilai hiasan). *Ganti* bila tidak ada perbedaan bermakna dengan gaya lama, berarti konsep visualnya belum cukup kuat dan perlu eksplorasi ulang. **Hasil 18 November 2026:** arahnya positif dan top-box 8 dari 8 (tidak lebih rendah dari C1/C2), tetapi ada unsur yang ditolak, sehingga jatuh pada kriteria revisi variasi: pola titik latar dikeluhkan 2 dari 8 (empat kali disebut, "mengganggu keterbacaan" dan "terlalu ramai") dan harus dihapus atau diganti. Unsur lain lolos: tiga tone 8-0, CTA menempel 8-0, kartu hero 8-0, empty state/badge/konfirmasi 7-1, ilustrasi/hierarki/accordion/loading 6-2. |

Catatan: rekomendasi membedakan **konsep** (ide di baliknya) dan **eksekusi variasi** (detail panel). Konsep yang diterima dengan variasi yang kalah tetap dilanjutkan dengan variasi pemenang, sesuai catatan bahwa tidak selamanya konsep yang jelek, terkadang eksekusi variasinya yang kurang baik.

### Lampiran

**Tautan/lampiran task & skenario lengkap:**

* Instrumen pengujian (Google Form, 54 butir) beserta stimulus dan teks pengantar tiap bagian; aturan "tidak ada penjelasan sebelum soal 11 selesai" dijaga oleh urutan bagian (Lampiran 1).
* Struktur delapan bagian form beserta perkiraan waktu pengisian (Lampiran 2).
* Google Form (tautan menyusul). Ekspor respons dari Google Sheets tersimpan sebagai arsip data di `temuan/Concept Test - Danta Yoga Studio (Jawaban) - Form Responses 1.csv` (8 respons, diambil pada 18 November 2026).
* Skrip pembuat form (Apps Script) disimpan agar instrumen dapat dibangun ulang dengan isi yang sama.

**Kutipan Partisipan (Quotes):**

| Partisipan | Kutipan (Quote) | Terkait Key Finding Mana |
| --- | --- | --- |
| P004 | "Kenapa pertemuan yoga ada kuota limited? [...] Kata saya mah tiket kelas lebih jelas dikarenakan pas mengikuti sesi lebih masuk akal kalau perlu menunjukkan tiket anda untuk kelas tersebut" | Key Question 2 dan 5 (alasan memilih "Tiket Kelas", sekaligus keraguan pada model kuota) |
| P006 | "C2, karena istilahnya kadang masih membingungkan walaupun buka ke 2 kali atau 3 atau lebih masih bisa bingungin kalo gaada penejlasannya" | Key Question 1-2 (C2 paling membantu; penjelasan di tempat dibutuhkan) |
| P006 | "Istilah itu bikin bingung aja kadang, takut ketuker sm kuota booking sama tiket" | Key Question 2 (risiko pertukaran antar kandidat istilah) |
| P003 | "Titik2 pink mengganggu keterbacaan text, C1 : 1 pertemuan terpakai actually belum berjalan kan kelasnya?" | Key Question 4 (kritik pola titik) dan isi microcopy konfirmasi |
| P005 | "C3 background polkadot bikin jdi terlalu ramai" | Key Question 4 (penolakan pola titik) |
| P004 | "Informasi jumlah kuota tersisa di bagian kiri terlalu kecil dan tombol daftar hitamnya tidak menarik perhatian." | Key Question 3 (kartu hero menang 8-0) |
| P001 | "biar ga nyari lagi" | Key Question 3 (alasan lima tab: riwayat sulit ditemukan) |
| P007 | "riwayat ngga terlalu perlu easy access, urutan yg ketiga kerasa lebih berurutan karena berhubung ini apps untuk booking kelas jadi alur general user ketika buka apps yg pertama di tuju adalah informasi kelas" | Key Question 3 (satu-satunya pendukung empat tab rancangan) |
| P007 | ""sisa pertemuan sudah habis, top up untuk dapatkan akses booking"" | Key Question 3 (ekspektasi state 0: ajakan top-up) |
| P003 | "Tampilan sesudahnya sebaiknya diprototypekan dahulu, sekarang saya hanya bisa membayangkan saja bagaimana jadinya." | Key Question 4-5 (batas sketsa lo-fi, permintaan prototipe) |
| P006 | "C3 biasa aja, kyk standar aplikasi pada umumnya aja" | Key Question 5 (skor "berbeda dari aplikasi lain" rendah) |
| P001 | "kasih sentuhan pink tp jangan terlalu dominan sampe monoton" | Key Question 4 (batas variasi tone pink) |
| P002 | "Kanan lebih baik, lebih berwarna, tapi mungkin bisa lebih buat simple" | Temuan refleksi "sebelum dan sesudah" (perbaikan dengan catatan) |
| P004 | "Yang bikin form ini lain kali jangan masukin pertanyaan yang bodoh ya" | Keterbatasan instrumen (keluhan terhadap form, bukan temuan produk) |

Catatan: kutipan P7 dari pengujian sebelumnya ("menu nya jdi di bawah, bukan di atas") dipakai sebagai **dasar pemilihan C1** di Latar Belakang, bukan sebagai temuan pengujian ini. Nama asli partisipan tidak dicatat; cukup kode P001 sampai P008.

**Tautan/lampiran bukti visual (partisipan, lingkungan, alat yang digunakan):**

* Tangkapan layar form dan foto pendampingan tidak direkam selama pelaksanaan; bukti pelaksanaan yang tersedia adalah ekspor respons beserta stempel waktu (18 November 2026) di `temuan/`. Butir mode sesi tidak tercatat, sehingga sesi yang didampingi tidak dapat diidentifikasi dari data.
* Stimulus pembanding versi lama (tangkapan layar Figma desain lama):

![Halaman Profil versi lama](gambar/versi-lama/profil.png)

![Homepage versi lama](gambar/versi-lama/homepage.png)

**Tautan/lampiran konsep (gambar/prototipe) yang diuji:**

* **C1 Empat Tab, Satu Jalur**

![Sketsa konsep C1](gambar/project6_concept_01.png)

![Lembar variasi C1](gambar/project6_variasi_1.png)

* **C2 Sisa Pertemuan, Dijelaskan di Tempat**

![Sketsa konsep C2](gambar/project6_concept_04.png)

![Lembar variasi C2](gambar/project6_variasi_2.png)

* **C3 Pink Bertingkat**

![Sketsa konsep C3](gambar/project6_concept_08.png)

![Lembar variasi C3](gambar/project6_variasi_3.png)

* Berkas sumber sketsa (dapat digambar ulang)
* Salinan Google Drive: [tautan menyusul]

### Aktivitas/Kontribusi Masing-masing Anggota

| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| --- | --- | --- | --- |
| 103022400003 | Rifky Muhammad Prayudhi | Topik Pengujian (Latar Belakang), Partisipan (kriteria & rekrutmen), Catatan inklusivitas awal | 25 |
| 103022400073 | Muhamad Naufal Nabillansyah | Rantai PRInCiPleS & Target Peningkatan, Alat Ukur & Metrics, Metode Pengujian, Task/Skenario/Pertanyaan, Hipotesis, Dimensi/Parameter yang Diukur, Relevansi Temuan, konsolidasi Lampiran | 25 |
| 103022430015 | Aruna Jannu Rezasyah | Asumsi eksplorasi konsep, Artifak Konsep yang Diuji, Tools Interaksi | 25 |
| 103022400114 | Joanne Agnesia Nempung | Apa yang ingin ditemukan/divalidasi, Rundown sesi (Alur Pengisian Form), Rekomendasi | 25 |

Catatan: pembagian subbagian mengikuti kesepakatan tim. Lampiran dikerjakan seluruh anggota dan dikonsolidasikan oleh Naufal.


---

## Bagian 9. Project 08 (isi `project8.md`, apa adanya)

---

**Project 08 — Concept Refinement**

## Ringkasan Pemilihan Concept Final

*Sebelum melakukan perbaikan detail, tegaskan satu Concept/Concept System mana yang dipilih sebagai fondasi untuk diperbaiki (dari 2–3 konsep yang diuji di Project 07).*

Concept/Concept System yang dipilih sebagai dasar refinement:

Kelompok kami memilih gabungan tiga konsep yang diuji di Project 07 sebagai satu kesatuan sistem konsep untuk direfinement. Ketiganya bukan pilihan yang saling menggantikan, karena masing-masing menyelesaikan satu *opportunity* berbeda dari Project 05:

* **C1 (Empat Tab, Satu Jalur)** menangani jalur navigasi supaya pengguna tidak perlu menebak letak jatah kelas dan riwayat transaksi.
* **C2 (Sisa Pertemuan, Dijelaskan di Tempat)** menjadi dasar utama untuk membereskan kebingungan istilah agar pengguna paham sendiri tanpa bertanya ke admin.
* **C3 (Pink Bertingkat)** membenahi tampilan visual agar terasa lebih hidup dan meyakinkan tanpa meninggalkan warna pink khas Danta Yoga.

**Alasan pemilihan (berdasarkan hasil Project 07: parameter terbaik, hipotesis paling terbukti, dst.):**

1. Parameter Terbaik

Dari pengujian terhadap 8 partisipan (P001 sampai P008, terdiri dari 6 mahasiswa dan 2 ibu rumah tangga) di Project 07, ketiga konsep yang membentuk sistem ini sama-sama mencatat angka penerimaan yang kuat:

* **C2 (Sisa Pertemuan, Dijelaskan di Tempat) m**eraih skor kredibilitas tertinggi di *concept screening* (masuk akal dan bisa dipercaya 4,8/5; menjawab masalah 4,5/5; menarik 4,5/5), dengan *top-box* "pasti akan dipakai" 8 dari 8 memilih "Ya".
* **C3 (Pink Bertingkat) m**eraih skor sempurna 5,0/5 pada aspek menarik (menjawab masalah 4,5/5; kredibel 4,1/5; *top-box* 8 dari 8 "Ya"). Seluruh responden memilih tampilan tiga *tone* (8-0), dan kelima pasangan *semantic differential* berada di sisi positif dengan rata-rata 5,0 sampai 6,4 dari 7.
* **C1 (Empat Tab, Satu Jalur) m**eraih skor menarik 4,5/5, menjawab masalah 4,4/5, kredibel 4,6/5, dan *top-box* 7 "Ya" serta 1 "Ragu". Dua elemen utamanya juga menang mutlak, yaitu kartu hero Beranda (8-0) dan penanda tab pil pink (8-0).

1. Hipotesis Palinng Terbukti

* **Key Question 1 terbukti.** Dua kandidat istilah pada C2 ("Sisa Pertemuan" dan "Tiket Kelas") sama-sama dipahami benar oleh 7 dari 8 responden (87,5%) tanpa bantuan penjelasan, melewati ambang minimal 75%. Pemisahan kapasitas kelas lewat label "Sisa tempat" juga dipahami benar oleh semua responden (8 dari 8).
* **Key Question 4 terbukti sebagai indikasi arah.** Seluruh responden (8 dari 8) memilih tampilan warna bertingkat dibanding tampilan datar, dengan arah penilaian *semantic differential* seluruhnya positif (5,0 sampai 6,4 dari 7).
* **Key Question 2, 3, dan 5 terbukti sebagian.** Ketiganya menunjukkan fondasi konsep sudah menjawab masalah dan layak dilanjutkan, tetapi masih menyisakan detail yang perlu dibenahi di tahap refinement.

1. Kesesuaian dengan Goals (Be-Goal, Do-Goal, dan Motor-Goal)

Dibanding tujuh konsep lain dari metode 10+10 di Project 06, gabungan C1, C2, dan C3 paling pas mewujudkan tujuan pengguna dari Project 05:

* **Pada Opportunity 1 (Navigasi),** C1 lebih praktis dibanding Konsep 2 (Papan Tugas) yang memaksa pengguna selalu balik ke Beranda, dan Konsep 3 (Pil Melayang) yang memisahkan informasi dari navigasi. Pola *bottom navigation* sudah akrab dipakai sehari-hari sehingga *motor-goal* mengetuk menu dan *do-goal* mengecek riwayat lebih mudah dicapai.
* **Pada Opportunity 2 (Terminologi),** C2 lebih membantu daripada Konsep 5 (Tur Satu Langkah yang hilang kalau dilewati), Konsep 6 (Glosarium Ketuk yang menyembunyikan arti sampai diketuk), dan Konsep 7 (Mode Bahasa Sederhana yang ditaruh di Profil). Penjelasan yang langsung berada di dekat istilahnya membantu pengguna baru paham sendiri dan merasa percaya diri (*be-goal*).
* **Pada Opportunity 3 (Visual),** C3 cakupannya lebih menyeluruh dibanding Konsep 9 (Kartu Kelas Bercerita) dan Konsep 10 (Momen Berkesan), karena membenahi warna, tipografi, dan hierarki di semua halaman supaya aplikasi terasa nyaman dan membuat pengguna mau memakainya lagi.

1. Alasan Tetap Perlu Refinement

Walaupun skor keseluruhan sudah baik, ada beberapa bagian yang belum pas di Project 07 sehingga sistem konsep ini perlu direfinement dulu sebelum dibuat menjadi prototipe interaktif:

* **Pada C1, d**ugaan awal empat tab tidak sesuai harapan pengguna. Pintasan Riwayat di Jadwal Saya cuma ditebak 1 dari 8 orang, sedangkan 6 dari 8 memilih lima tab supaya Riwayat punya tab sendiri.
* **Pada C2, i**stilah final belum bisa diambil mentah dari suara terbanyak, karena kandidat yang paling disukai ("Kuota Booking Kelas", 5 dari 8) pemahamannya justru paling rendah (50%, dan kedua ibu rumah tangga salah mengartikan). Selain itu, P003 mengkritik kalimat "1 pertemuan terpakai" yang terasa aneh saat kelas belum mulai, dan P004 mempertanyakan sistem paket terbatas.
* **Pada C3, l**atar bertekstur pola titik (polkadot) dikeluhkan empat kali oleh P003 dan P005 karena mengganggu bacaan. Skor "berbeda dari aplikasi lain" (C1 2,9; C2 3,4; C3 3,6) dan "biasa saja-inovatif" (5,0/7) juga masih menjadi yang paling rendah.

## Poin-Poin Rekomendasi dari Pengujian Konsep

*Salin poin-poin rekomendasi dari Project 07 (bagian D. Rekomendasi) yang menjadi dasar perbaikan pada tugas ini.*

|  |  |  |  |
| --- | --- | --- | --- |
| No. | Poin Rekomendasi | Jenis Rekomendasi (Lanjutkan/Revisi/Ganti) | Prioritas (Tinggi/Sedang/Rendah) |
| PR01 | Mengubah navigasi bawah C1 dari 4 tab menjadi 5 tab dengan menjadikan Riwayat sebagai tab sendiri (Beranda, Kelas, Jadwal, Riwayat, Profil), menambahkan pintasan pesan ulang dengan instruktur yang sama di Riwayat, menghapus badge angka di tab Profil (v4) dan tombol Top Up mengambang (v10), serta menjaga ukuran target sentuh minimal 48 dp / 44 pt. | Revisi (Revisi variasi) | Tinggi |
| PR02 | Memilih istilah final (D9) pada C2 menjadi "Tiket Kelas" agar kata "kuota" tidak dipakai lagi dan terpisah jelas dari "Sisa tempat", memakai penjelasan berlapis (kalimat pendek langsung di kartu + contoh angka + info singkat sistem paket + ikon ?), menghapus bar progres (v7) dan tampilan dua kolom (v6), serta mengubah tulisan setelah daftar menjadi "1 tiket dipesan" lengkap dengan info batal maksimal H-2 pukul 11.00. | Lanjutkan (dengan revisi detail) | Sedang |
| PR03 | Menghapus latar bertekstur pola titik (polkadot) di C3 yang membuat teks susah dibaca dan menggantinya dengan latar *blush* polos (kontras teks minimal 4,5:1), lalu memperkuat tampilan lewat kartu hero *deep rose* dan gabungan foto studio nyata dengan ilustrasi garis di tempat yang pas. | Revisi (Revisi variasi) | Tinggi |
| PR04 | Menyatukan dan merapikan semua komponen lintas konsep yang sudah lolos pengujian Project 07 (kartu hero, pil pink, *state* 0 ajakan top-up, *deep link* notifikasi, *coach mark*, Pusat Bantuan 3 poin, hierarki 3 tingkat, ketentuan akordeon, *empty state* berilustrasi, tombol *loading*, *badge* kontras tinggi, layar konfirmasi, dan tombol Daftar menempel di bawah) ke dalam satu prototipe yang konsisten. | Lanjutan | Rendah |

## State Before–After per Poin Rekomendasi

*Untuk setiap poin rekomendasi di atas, tunjukkan kondisi konsep* ***sebelum*** *(versi yang diuji di Project 07) dan* ***sesudah*** *(hasil perbaikan), beserta penjelasan/justifikasi perubahan yang dilakukan.*

##### Poin Rekomendasi 1

**State Before (deskripsi/lampiran gambar versi yang diuji Project 07):**

Pada versi C1 yang diuji di Project 07, navigasi bawah masih memakai empat tab (Beranda, Kelas, Jadwal Saya, Profil) di elemen C1 nomor 3. Halaman Riwayat belum punya tab sendiri, melainkan ditaruh sebagai kartu pintasan "Riwayat top-up" di dalam halaman Jadwal Saya (elemen C1 nomor 6). Di samping itu, pada pengujian variasi Project 07 ada dua opsi yang sempat ikut diuji, yaitu badge angka di tab Profil (v4) dan tombol Top Up mengambang di atas navigasi bawah (v10).

![](data:image/png;base64...)

**State After (deskripsi/lampiran gambar hasil perbaikan):**

1. Pada elemen C1 nomor 3 dan nomor 6, susunan navigasi bawah diubah dari empat tab menjadi lima tab (Beranda, Kelas, Jadwal, Riwayat, Profil) dengan memindahkan Riwayat keluar dari Jadwal Saya menjadi tab keempat. Label tiap tab dibuat singkat satu kata dengan area sentuh minimal 48 dp (44 pt) supaya tidak sempit saat diketuk di layar ponsel.
2. Pada elemen C1 nomor 4, penanda tab aktif pil pink dengan label teks tetap dipertahankan (opsi ikon tanpa tulisan v7 dihapus), dan badge angka di tab Profil (v4) dihapus karena tidak diperlukan.
3. Pada elemen C1 nomor 5, tombol Top Up mengambang di atas navigasi (v10) dihapus. Jalur Top Up tetap satu pintu di dalam kartu hero Beranda (elemen C1 nomor 1).
4. Pada elemen C1 nomor 6 (halaman Tab Riwayat), ditambahkan dua pilihan filter ("Kelas Diikuti" dan "Top Up"), lengkap dengan tombol "Pesan Lagi dgn Coach Ini" di daftar kelas yang pernah diikuti serta tautan bukti pembayaran QRIS.

**Justifikasi Perubahan (kaitkan ke temuan pengujian & Insight/Value-Be-Goals):**

1. Temuan Pengujian (Project 07)

* Pada soal 17, susunan lima tab dengan Riwayat sebagai tab sendiri menang 6-1-1 (dipilih P001, P002, P003, P004, P006, dan P008), sedangkan empat tab sesuai rancangan awal hanya mendapat 1 suara (P007).
* Responden memilih lima tab agar tidak repot mencari ("biar ga nyari lagi" dari P001 "lebih informatif" dari P008), dan P006 memakai Riwayat untuk mencari ulang kelas bersama coach yang sama.
* Sebaliknya, badge angka di tab Profil ditolak 5 dari 8 orang (3-5), ikon tanpa teks ditolak 6 dari 8 orang (2-6), dan tombol Top Up mengambang terbagi 5-3 serta ditolak P002 (ibu rumah tangga) dan P008.

1. Kaitan ke Insight, Opportunity, dan Inklusivitas

* Menjawab Insight PD2-I4 (pencarian coba-coba dengan misclick 35,7% dan durasi 42,2 detik) serta PD2-I5 (kebiasaan pengguna memakai bottom navigation dan keluhan tombol ganda) di Opportunity 1.
* Inklusivitas motorik, dimana menghapus tombol mengambang di atas navigasi dan memakai ukuran sentuh minimal 48 dp membantu mencegah salah ketuk bagi pengguna dengan jari besar atau tremor (permanent), tangan cedera (temporary), dan pemakaian satu tangan sambil membawa barang (situational). Prinsip solve for one, extend to many membuat lima tab tetap nyaman untuk semua orang.
* Inklusivitas psikososial/emosional, dimana pintasan pesan ulang di tab Riwayat membantu pengguna menjaga kecocokan dengan instruktur favoritnya.

1. Dampak ke Motor-Goal, Do-Goal, dan Be-Goal

* **Motor-goal**

Mengetuk menu navigasi jadi lebih singkat (satu ketukan ke Riwayat dari halaman mana pun) dan konsisten sesuai heuristik Nielsen (Consistency and Standards serta Error Prevention).

* **Do-goal dan Be-goal**

Pengguna bisa mengecek riwayat transaksi dan memesan ulang kelas tanpa bolak-balik membuka banyak halaman, sehingga merasa memegang kendali (Autonomy) dan lancar memakai aplikasi (Competence).

##### Poin Rekomendasi 2

**State Before (deskripsi/lampiran gambar versi yang diuji Project 07):**

Pada versi C2 yang diuji di Project 07, judul kartu di Beranda masih memakai istilah sementara "SISA PERTEMUAN" (elemen C2 nomor 1), sementara dua kandidat istilah lain ("Tiket Kelas" dan "Kuota Booking Kelas") masih ikut diuji terpisah tanpa keputusan akhir. Bentuk penjelasan juga masih diadu antara kalimat permanen (v3) dan ikon ? (v4), lalu panel contoh angka (v5), dua kolom (v6), dan bar progres (v7) belum ditentukan mana yang dipakai. Selain itu, pesan setelah mendaftar (v10) masih tertulis "1 pertemuan terpakai, sisa 7" tanpa penjelasan soal aturan pembatalan.

![](data:image/png;base64...)

**State After (deskripsi/lampiran gambar hasil perbaikan):**

1. Pada elemen C2 nomor 1, istilah final (keputusan D9) ditetapkan menjadi "Tiket Kelas" ("TIKET KELAS KAMU: 6 tiket aktif") di seluruh halaman, menggantikan kata "kuota" seluruhnya. Di sebelah judul kartu dipasang ikon ? kecil yang bisa diketuk untuk melihat rincian.
2. Pada elemen C2 nomor 2, kartu memakai penjelasan berlapism, dimana kamu memasukan satu kalimat singkat permanen yang langsung menyertakan contoh angka ("1 kelas = 1 tiket, bisa ikut 6 kelas") dan satu baris keterangan model paket ("Sistem paket tanpa langganan bulanan"). Bar progres (v7) dan tampilan dua kolom (v6) dihapus agar isi kartu tidak kepenuhan angka.
3. Pada elemen C2 nomor 3, kapasitas kursi di kartu kelas tetap dipisahkan tegas dengan label "Sisa tempat: 16 kursi" beserta catatan kecil pembedanya.
4. Pada elemen C2 nomor 4 (banner Jadwal Saya dan layar Konfirmasi), teks setelah mendaftar diubah dari "1 pertemuan terpakai, sisa 7" menjadi "1 tiket dipesan, sisa 5 tiket" ditambah subteks "Tiket terpakai saat kelas dimulai. Batal maks. H-2 pukul 11.00: tiket kembali."
5. Pada elemen C2 nomor 5 dan 6, teks pada bottom sheet ikon ?, coach mark sekali muncul (v8), Notifikasi, dan Pusat Bantuan tiga poin (v9) disamakan semua menggunakan istilah "Tiket Kelas" dan "Sisa tempat".

**Justifikasi Perubahan (kaitkan ke temuan pengujian & Insight/Value-Be-Goals):**

1. Temuan Pengujian (Project 07)

* Kandidat "Kuota Booking Kelas" gugur meski dipilih 5 dari 8 orang di soal preferensi, karena pemahamannya cuma 50% (4 dari 8), kedua ibu rumah tangga salah mengartikan, dan P006 membacanya sebagai kapasitas kelas ("1 kelas cuman bisa nerima 6 (slot) booking lagi").
* "Sisa Pertemuan" dan "Tiket Kelas" sama-sama tembus ambang 75% (87,5% benar, 0% salah arti kapasitas), tetapi "Tiket Kelas" dipilih karena dipahami benar oleh P002 (ibu rumah tangga) dan mendapat 3 suara preferensi (vs 0 untuk "Sisa Pertemuan") dengan alasan lebih to the point (P008) dan lebih masuk akal saat datang ke kelas (P004).
* Kalimat permanen menang 5-2-1, coach mark disetujui 6-2, Pusat Bantuan 3 poin disetujui 7-1, dua kolom ditolak 1-7, dan bar progres seri 4-4. Selain itu, P003 mengkritik teks "1 pertemuan terpakai" saat kelas belum dimulai, dan P004 mempertanyakan sistem paket terbatas dibanding membership.

1. Kaitan ke Insight, Opportunity, dan Inklusivitas

* Menjawab Insight PD2-I1, I2, dan I3 di Opportunity 2 serta prinsip DP1.1 (Satu istilah, satu makna), DP2.1, dan DP2.2.
* Inklusivitas kognitif dan psikososial, dimana penetapan istilah berbasis pemahaman semua segmen (bukan suara terbanyak mahasiswa saja) menjaga pengguna baru atau ibu rumah tangga agar tidak bingung dan tetap percaya diri saat memakai aplikasi.
* Pola penjelasan berlapis (kalimat pendek permanen + ikon ?) melayani pengguna yang butuh petunjuk langsung (P006) sekaligus pengguna yang suka layar bersih (P002). Penjelasan singkat sistem paket dan aturan batal H-2 pukul 11.00 mengurangi rasa cemas (Security) serta memenuhi heuristik Match Between System and Real World dan Visibility of System Status.

1. Dampak ke Motor-Goal, Do-Goal, dan Be-Goal

* Motor-goal

Membaca status tiket dan menekan tombol Daftar atau Batalkan jadi jelas tanpa keraguan.

* Do-goal dan Be-goal

Pengguna bisa mengecek sisa tiket dan mengatur jadwal sendiri tanpa bertanya ke admin, sehingga kebutuhan Competence dan Autonomy terpenuhi.

*Duplikasi format Poin Rekomendasi di atas jika kelompok Anda memiliki lebih dari 2 poin.*

##### Poin Rekomendasi 3

**State Before (deskripsi/lampiran gambar versi yang diuji Project 07):**

Pada versi C3 yang diuji di Project 07, seluruh latar belakang halaman Beranda dan Detail Kelas memakai pola titik-titik pink tipis atau polkadot (elemen C3 nomor 4). Kartu hero memakai latar pink muda tipis (elemen C3 nomor 1), dan visual pada kartu kelas maupun Detail Kelas baru memakai simbol ilustrasi garis tanpa foto suasana studio yang asli (elemen C3 nomor 7).

![](data:image/png;base64...)

**State After (deskripsi/lampiran gambar hasil perbaikan):**

1. Pada elemen C3 nomor 1 (sebelumnya elemen nomor 4 di Project 07), latar bertekstur pola titik (polkadot) dihapus seluruhnya dan diganti permukaan blush polos (#FBF0F4) supaya teks gelap tetap tajam dan mudah dibaca dengan kontras di atas 4,5:1.
2. Pada elemen C3 nomor 2, kartu hero Tiket Kelas di Beranda diubah memakai warna solid deep rose (#9E2A55) dengan tulisan putih agar langsung mencuri perhatian saat aplikasi dibuka dan tampilan tidak terasa datar.
3. Pada elemen C3 nomor 3, kartu kelas dan bagian atas Detail Kelas dipasangi foto suasana studio atau kelas Danta Yoga asli, sedangkan ilustrasi garis dipakai seperlunya saja di halaman kosong (empty state) dan layar konfirmasi.
4. Pada elemen C3 nomor 4, 5, dan 6, hierarki tulisan tiga tingkat (v3), ketentuan kelas yang bisa dilipat/akordeon (v4), badge sisa tempat kontras tinggi (v9), dan tombol Daftar menempel di bawah (v10) tetap dipertahankan dengan jarak antar elemen yang lega.

**Justifikasi Perubahan (kaitkan ke temuan pengujian & Insight/Value-Be-Goals):**

1. Temuan Pengujian (Project 07)

* Sisi warna C3 diterima sangat baik (tiga tone menang 8-0, skor menarik 5,0/5, dan seluruh responden menilai lebih baik dari desain lama).
* Namun latar pola titik (polkadot) dikeluhkan empat kali oleh dua orang: P003 menyebut "Titik2 pink mengganggu keterbacaan text" dan P005 tiga kali menolak karena terlalu ramai.
* Nilai "berbeda dari aplikasi lain" pada C3 baru 3,6/5 dan dimensi "biasa saja-inovatif" masih terendah (5,0/7). P006 menilai tampilannya masih seperti aplikasi standar, sedangkan P001 menyarankan tambah foto kelas nyata agar tidak cuma simbol dan tidak monoton.

1. Kaitan ke Insight, Opportunity, dan Inklusivitas

* Menjawab Insight PD3-I1, I3, I4, dan I5 di Opportunity 3 serta prinsip DP3.1 (Pink yang hidup) dan DP3.2 (Sekali pandang, terpercaya).
* Inklusivitas sensorik, dimana menghapus polkadot menjaga kontras teks minimal 4,5:1 agar tetap terbaca oleh pengguna dengan penglihatan menurun (permanent), mata lelah (temporary), atau saat membuka ponsel di bawah cahaya matahari (situational).
* Inklusivitas kognitif, dimana permukaan bersih dan ketentuan format akordeon menjaga layar tidak terasa penuh bagi pengguna yang menginginkan tampilan simpel (P002 dan P007).

1. Dampak ke Motor-Goal, Do-Goal, dan Be-Goal

* Motor-goal

Memindai info kelas jadi lebih cepat lewat hierarki tiga tingkat, dan tombol Daftar yang menempel di bawah tidak lagi tertutup teks ketentuan panjang.

* Do-goal dan Be-goal

Aktivitas memilih kelas dan bertransaksi terasa lebih nyaman dan meyakinkan (Physical Thriving dan Security), sekaligus memberi dorongan untuk kembali membuka aplikasi (Stimulation).

*Duplikasi format Poin Rekomendasi di atas jika kelompok Anda memiliki lebih dari 2 poin.*

##### Poin Rekomendasi 4

**State Before (deskripsi/lampiran gambar versi yang diuji Project 07):**

Di Project 07, komponen-komponen pendukung tersebut masih diuji dalam bentuk panel sketsa yang terpisah antara C1 dan C3. Istilah di dalamnya juga masih memakai tulisan lama ("Sisa Pertemuan" dan "1 pertemuan terpakai") dan belum disatukan ke gaya visual Pink Bertingkat yang bersih.

**State After (deskripsi/lampiran gambar hasil perbaikan):**

1. Pada elemen PR 04 nomor 1 (State 0 Tiket dari C1 v8), kartu hero Beranda menampilkan "0 tiket aktif" dengan warna peringatan yang jelas, teks "Tiket habis. Top up untuk mulai booking kelas lagi.", dan tombol langsung "Top Up Sekarang".
2. Pada elemen PR 04 nomor 2 (Empty State Jadwal Saya dari C3 v5), halaman kosong menampilkan ilustrasi garis yoga ringan, kalimat "Belum ada jadwal kelas", dan tombol "Cari Kelas".
3. Pada elemen PR 04 nomor 3 (Tombol Loading Pembayaran dari C3 v6), tombol berubah nonaktif menjadi "Memproses pembayaran..." disertai catatan bahwa bukti transaksi otomatis tersimpan di tab Riwayat.
4. Pada elemen PR 04 nomor 4 (Layar Konfirmasi dari C3 v8), ditampilkan ikon centang hijau kontras tinggi, detail kelas, kotak status "1 tiket dipesan, sisa 5 tiket" lengkap dengan aturan batal H-2 pukul 11.00, dan tombol "Lihat Jadwal Saya".

**Justifikasi Perubahan (kaitkan ke temuan pengujian & Insight/Value-Be-Goals):**

1. Temuan Pengujian (Project 07)

* Seluruh komponen pendukung lolos kuat di skrining panel: kartu hero (8-0), pil pink (8-0), tombol Daftar menempel (8-0), deep link notifikasi (7-1), empty state berilustrasi (7-1), badge kontras tinggi (7-1), konfirmasi pascadaftar (7-1), tombol loading (6-2), dan ketentuan akordeon (6-2).
* Ekspektasi state 0 berupa ajakan top-up selaras pada 6 dari 8 responden (misalnya P007: "sisa pertemuan sudah habis, top up untuk dapatkan akses booking").

1. Kaitan ke Insight, Opportunity, dan Inklusivitas

* Menjaga guardrail PD1 agar istilah dan tampilan seragam di seluruh alur serta tidak ada lagi tombol buntu (dead-end) seperti kegagalan task daftar kelas di Project 03.
* Inklusivitas sensorik, dimana semua status memakai gabungan warna, ikon/bentuk, dan teks (tidak mengandalkan warna saja), sehingga tetap terbaca jelas oleh pengguna dengan defisiensi warna maupun low vision.
* Menerapkan heuristik Visibility of System Status (tombol loading dan layar konfirmasi) serta Error Prevention (mencegah klik ganda saat transaksi).

1. Dampak ke Motor-Goal, Do-Goal, dan Be-Goal

* Motor-goal

Tombol loading mencegah kesalahan klik dua kali saat membayar lewat QRIS.

* Do-goal dan Be-goal

State 0 langsung mengarahkan pengguna ke proses isi ulang tiket tanpa bingung, dan layar konfirmasi yang transparan memberi rasa tenang serta percaya diri (Security dan Competence).

*Duplikasi format Poin Rekomendasi di atas jika kelompok Anda memiliki lebih dari 2 poin.*

## Penyesuaian akibat Keterbatasan Sumber Daya

*Jelaskan apakah ada penyesuaian yang dilakukan karena keterbatasan waktu, tools, atau akses pengguna — dan bagaimana penyesuaian itu tetap mempertahankan esensi konsep.*

**Penyesuaian akibat keterbatasan sumber daya (jika ada):**

1. Hambatan saat Pengujian dan Refinement

* Akses partisipan remaja

Kami belum berhasil menjaring responden remaja usia 16 sampai 18 tahun (0% dari 8 partisipan; yang terkumpul 6 mahasiswa dan 2 ibu rumah tangga) karena waktu pengumpulan data yang singkat serta perlunya izin orang tua terlebih dahulu.

* Keterbatasan alat dan waktu

Pengujian Project 07 dilakukan lewat Google Form mandiri memakai sketsa statis low-fidelity, bukan prototipe interaktif Maze atau sesi tatap muka. Akibatnya, data klik (misclick, durasi, SUS) dan reaksi spontan tidak bisa diamati langsung, serta teks pada gambar sketsa terasa kecil saat dibuka di ponsel (catatan P003).

* Kendala teknis instrumen

Kolom "Mode sesi" (diisi sendiri atau didampingi) tidak ikut terekspor ke Google Sheets sehingga hasil micro-check tidak bisa dipisahkan per mode. Jumlah soal yang cukup panjang (54 butir) juga sempat membuat sebagian responden lelah, terlihat dari komentar P004 dan tiga jawaban singkat P003 yang tidak bisa dikodekan.

1. Penyesuaian yang Dilakukan

* Membatasi klaim validasi secara jujur

Kami menyatakan secara terbuka bahwa hasil refinement ini belum tervalidasi untuk segmen remaja 16 sampai 18 tahun. Rekrutmen minimal 2 partisipan remaja menjadi prioritas pada uji prototipe hi-fi berikutnya.

* Memutuskan panel tidak konklusif berbasis prinsip UX

Untuk variasi yang suaranya tipis atau seri (badge Profil 3-5, tombol Top Up mengambang 5-3, dan bar progres 4-4), keputusan diambil berdasarkan beban kognitif dan batas area sentuh minimal 48 dp tanpa mengulang pengujian sketsa lo-fi.

* Mengutamakan pemahaman lintas segmen untuk istilah final (D9)

Keputusan istilah tidak diambil mentah dari suara terbanyak mahasiswa di soal preferensi, melainkan dari ketepatan pemahaman semua segmen termasuk ibu rumah tangga, sehingga ditetapkan "Tiket Kelas".

* Memindahkan pengukuran perilaku ke tahap hi-fi

Pengujian misclick, durasi, SUS, semantic differential pembanding, serta kenyamanan sentuh 5 tab dijadwalkan pada prototipe interaktif hi-fi dengan kuesioner yang jauh lebih ringkas.

1. Alasan Penyesuaian Tetap Mempertahankan Esensi Konsep

* Masalah inti sudah tervalidasi di segmen utama

Akar persoalan dari Insight Project 04 (istilah jatah kelas yang ambigu, jalur pencarian riwayat dan jatah yang harus menebak, status batal yang tidak jelas, serta tampilan yang terlalu polos) sudah teruji langsung pada Ibu Rumah Tangga sebagai persona utama dan Mahasiswa sebagai pengguna aktif.

* Tiga pilar perbaikan tetap utuh

Navigasi 5 tab (O1), istilah "Tiket Kelas" dengan penjelasan berlapis dan microcopy transparan (O2), serta tampilan Pink Bertingkat tanpa polkadot (O3) tetap terjaga tanpa mengubah alur transaksi inti (PD1). Dengan begitu, be-goal, do-goal, dan motor-goal pada Design Challenge tetap tercapai.

## Validasi Traceability & Target

*Pastikan konsep hasil refinement tetap dapat ditelusuri ke rantai Predisposition ? Insight ? Opportunity, dan tetap menyasar target peningkatan terukur dari Project 05. Jika target berubah, jelaskan alasannya.*

**Rantai Predisposition ? Insight ? Opportunity ? Concept (updated jika ada perubahan):**

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| **Predisposition (Project 01)** | **Insight (Project 04 & Pembaruan Project 07)** | **Opportunity (Project 05)** | **Bagian Desain Lama yang Disasar** | **Concept Final (Updated Project 08)** |
| PD1 (Guardrail): Fungsi inti Danta Yoga (daftar kelas, top-up, batal) sudah mudah dipakai. Redesain fokus menaikkan kualitas pengalaman tanpa mengubah alur utama. | I1-I5 (PD1): Top-up dan cek jadwal 100% berhasil (skor 5,0/5). SUS baseline 77,5 sampai 77,8 tetapi belum merata antar segmen. Kegagalan daftar kelas (83,3%) murni karena dead-end di prototipe. | Guardrail lintas Opportunity: alur transaksi inti tidak diubah, semua tombol wajib berfungsi penuh, dan skor SUS tidak boleh turun di bawah baseline. | Alur pendaftaran kelas (tombol Daftar dead-end), alur pembayaran top-up, dan konsistensi komponen antarmuka. | Konsolidasi PR 04: alur inti tetap sama. Top Up satu pintu di kartu Beranda, tombol loading (v6) mencegah klik ganda, State 0, empty state, dan konfirmasi menyatu tanpa dead-end. |
| PD2: Istilah "kuota" ambigu dan menu atas terlalu banyak membuat pengguna sulit menemukan info dan bernavigasi. | I4-I5 (PD2): Cek kuota mencatat misclick 35,7% dan durasi 42,2 detik. Pengguna terbiasa bottom navigation dan mengeluhkan tombol Top Up ganda. Berdasarkan revisi P07, statement maksimal 4 tab tidak terbukti (6 dari 8 pilih 5 tab) dan ditemukan kebutuhan mencari ulang coach lewat Riwayat (P006). | O1 (Satu jalur navigasi yang bisa ditebak): Jatah kelas dan riwayat transaksi bisa ditemukan cepat tanpa menjelajah seluruh aplikasi (Autonomy, Competence). | Tidak adanya navigation bar, menu atas yang penuh, akses Riwayat dan sisa jatah yang tersembunyi di Profil, serta tombol Top Up di dua tempat. | C1 Refined (PR 01, Lima Tab Satu Jalur). Bottom navigation 5 tab (Beranda, Kelas, Jadwal, Riwayat, Profil) berpil pink dengan target sentuh minimal 48 dp; kartu hero di Beranda. Tab Riwayat sendiri dengan tombol pesan ulang coach, hapus badge Profil (v4) dan floating Top Up (v10). |
| PD2: Istilah "kuota" ambigu dan tidak bisa dipahami sendiri oleh pengguna baru maupun pengguna lama. | I1-I3 (PD2): 83,3% sampai 87,5% salah mengartikan "kuota" sebagai batas peserta kelas; pemahaman baru muncul setelah dijelaskan fasilitator. Pembaruan P03 & P07: konsekuensi batal tidak jelas, frasa "1 pertemuan terpakai" dikritik P003 karena kelas belum jalan, dan P004 mempertanyakan sistem paket vs membership. | O2 (Istilah jatah kelas yang langsung jelas): Pengguna memahami jatah kelas dan dampak tiap aksi secara mandiri tanpa bertanya ke admin (Competence, Autonomy, Security). | Kartu "Kuota: 0 Pertemuan" di Profil, kartu kelas yang mencampur "1 Kuota" dan "Sisa untuk 16 orang", kata kuota/pertemuan/sesi yang berubah-ubah di paket top-up, serta dialog batal tanpa info pengembalian. | C2 Refined (PR 02, "Tiket Kelas" Dijelaskan Berlapis). Kunci istilah final "Tiket Kelas" (terpisah jelas dari "Sisa tempat"), kalimat permanen + contoh angka + info sistem paket + ikon ?, hapus bar progres (v7) dan dua kolom (v6), ubah teks pascadaftar jadi "1 tiket dipesan, sisa 5 tiket" + aturan batal H-2 pukul 11.00, seragam di coach mark dan Pusat Bantuan 3 poin. |
| PD3: Tampilan visual yang lebih menarik, konsisten, dan responsif membuat pengguna senang dan mau memakai aplikasi lagi. | I1, I3-I5 (PD3): Skor Inovatif Design paling rendah (3,8 sampai 4,0/7), gap pragmatik (6,0) dan hedonik (3,8 sampai 5,5) lebar, dinilai polos dan terlalu banyak teks, estetika memengaruhi kepercayaan dan warna pink dinilai "adem". Pembaruan P07: latar pola titik mengganggu bacaan (4 keluhan P003 & P005). Skor "berbeda dari aplikasi lain" masih rendah (3,6/5). | O3 (Pengalaman visual berkesan tanpa meninggalkan pink): Tampilan terasa hidup, rapi, enak dipindai, dan bisa dipercaya saat bertransaksi (Stimulation, Physical Thriving, Security). | Banner promo merah-hitam yang tidak cocok dengan palet pink, teks Lorem ipsum, tampilan polos tanpa variasi tone, teks ketentuan panjang menumpuk, dan tombol Daftar menutupi ketentuan di Detail Kelas. | C3 Refined (PR 03 & PR 04, Pink Bertingkat Bersih). Hapus latar polkadot lalu ganti permukaan blush polos (kontras minimal 4,5:1), kartu hero deep rose, padukan foto studio nyata dengan ilustrasi garis selektif (empty state dan konfirmasi), hierarki 3 tingkat, ketentuan akordeon, badge kontras tinggi, dan CTA menempel di bawah. |

**Apakah target peningkatan Project 05 masih relevan? Jika berubah, jelaskan alasannya:**

Sebagian besar target peningkatan di Project 05 masih relevan, tetapi ada beberapa penyesuaian dan tambahan indikator pengecekan dari hasil Project 07:

1. Target O1 (Navigasi, PR 01)

Target memudahkan navigasi dan menurunkan pencarian coba-coba (*baseline misclick* 35,7% dan durasi 42,2 detik di *task* cek jatah kelas) tetap relevan. Karena tab berubah dari 4 menjadi 5, ditambahkan pengecekan baru saat uji *hi-fi*: *misclick* antar-tab pada layar ponsel kecil harus tetap rendah dengan target sentuh minimal 48 dp, dan pengguna bisa menemukan riwayat transaksi atau pesan ulang *coach* maksimal dalam 2 ketukan.

1. Target O2 (Terminologi & Onboarding, PR 02)

Target menaikkan *Competence* agar pemahaman istilah mandiri melewati 75% masih relevan dan indikasinya sudah tercapai (87,5% untuk "Tiket Kelas"). Tambahannya, pada uji *hi-fi* kami ikut mengecek pemahaman *microcopy* baru ("1 tiket dipesan" + aturan batal H-2 pukul 11.00) untuk memastikan masalah ketidaktahuan konsekuensi batal (50% responden di Project 03) benar-benar selesai.

1. Target O3 (Visual & Hedonic, PR 03 & PR 04)

Target menaikkan skor *Inovatif Design* (baseline 3,8 sampai 4,0/7) dan memperkecil jarak pragmatik-hedonik tetap relevan dan jadi fokus penting, karena di Project 07 nilai "berbeda dari aplikasi lain" (3,6/5) dan "biasa saja-inovatif" (5,0/7) masih paling rendah. Mengingat Project 07 baru mengukur sketsa statis, pembuktian setaranya baru dilakukan pada prototipe *hi-fi* yang sudah bebas polkadot dan memakai foto studio nyata

Rencana Pengukuran Ulang pada Prototype Testing Hi-Fi: Seluruh perbaikan di atas akan diuji ulang menggunakan metrik yang sama dengan baseline Project 01/03 pada prototipe interaktif Figma dengan melibatkan segmen Ibu Rumah Tangga, Mahasiswa, dan minimal 2 Remaja. Alat ukurnya meliputi:

1. Maze / usability walkthrough untuk mengecek task success rate 100% tanpa dead-end, misclick rate cek tiket turun di bawah 15% (dari 35,7%), durasi di bawah 15 detik (dari 42,2 detik), dan rendahnya salah ketuk pada 5 tab
2. Comprehension check istilah "Tiket Kelas", "Sisa tempat", dan aturan batal H-2 pukul 11.00 (target minimal 85% benar tanpa bantuan)
3. SUS 10 item dengan batas bawah minimal 77,8 dan tidak ada responden di bawah 68
4. Semantic differential / UEQ untuk melihat kenaikan skor Inovatif Design di atas 4,0/7 dan menyempitnya gap pragmatik-hedonik

**Tautan/lampiran konsep versi final (setelah refinement):**

### Aktivitas/Kontribusi Masing-masing Anggota

|  |  |  |  |
| --- | --- | --- | --- |
| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| 103022400003 | Rifky Muhammad Prayudhi |  |  |
| 103022400073 | Muhamad Naufal Nabillansyah |  |  |
| 103022430015 | Aruna Jannu Rezasyah |  |  |
| 103022400114 | Joanne Agnesia Nempung |  |  |
