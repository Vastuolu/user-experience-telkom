**Project 12 — Prototype Test Report & Pitch Deck Presentation**

## Prototype Test Report

#### Latar Belakang

**Apa yang ingin ditemukan/divalidasi dari pengujian ini:**

Pengujian ini bertujuan memvalidasi efektivitas, kemudahan penggunaan (*usability*), dan kejelasan alur pada prototipe interaktif baru aplikasi Danta Yoga yang telah dimodifikasi berdasarkan 14 fitur prioritas F01–F14 dari Project 10 dan Project 11. Validasi berfokus pada perbaikan masalah utama desain lama, seperti navigasi *hamburger* menu yang merepotkan, beranda yang tidak memuat info tiket/kuota, halaman detail kelas dengan ketentuan memanjang tanpa akordeon, konfirmasi pendaftaran yang minim informasi, ketiadaan *empty state* pada "Jadwal Saya", serta riwayat transaksi yang belum sinkron dan kurang informatif.

**Sebutkan Target peningkatan (dari Project 05) & arah Predisposition (dari Project 01):**

Arah perbaikan yang dipegang adalah **Elevate** (Project 01). Baseline menunjukkan fungsi inti sudah baik (opinion scale 4,84/5, success rate 100%), tetapi *discoverability*, navigasi, terminologi, dan daya tarik visual masih menjadi hambatan. Redesain karena itu tidak mengubah alur utama. Perbaikannya diarahkan pada bagian yang membingungkan agar kualitas pengalamannya naik. Ada tiga predisposition yang menjadi acuan.

1. Fungsi inti Danta Yoga (daftar kelas, top-up, pembatalan) sudah mudah digunakan. Redesain difokuskan pada peningkatan kualitas pengalaman, tanpa mengubah alur utama.
2. Istilah "kuota" ambigu, dan menu di bagian atas terlalu banyak. Pengguna jadi sulit menemukan informasi jatah kelas dan kesulitan bernavigasi. Redesain perlu memperjelas terminologi dan menyederhanakan struktur navigasi.
3. Tampilan yang lebih menarik, konsisten, dan responsif diharapkan membuat pengalaman memesan kelas lebih menyenangkan dan mendorong pengguna kembali.

Menurunkan tingkat *misclick* dan **durasi** penyelesaian task, menghilangkan *dead-end* pada alur daftar kelas (T2), serta meningkatkan skor SUS di atas *baseline*. Target peningkatan Project 05 (O1 Navigasi, O2 Terminologi & onboarding, O3 Visual & hedonik) diterjemahkan menjadi ambang terukur di Project 11. Ringkasannya ada di tabel berikut.

|  |  |
| --- | --- |
| Fokus | Target Terukur |
| O1 Navigasi (DP1.1-DP1.2, PR01) | Misclick T5 Lihat Tiket Kelas turun dari 32,8% ke <15%. Durasi turun dari 43,8 dtk ke <15 dtk. Riwayat dan tombol “Pesan Lagi” terjangkau maksimal 2 ketukan. |
| O2 Terminologi & onboarding (DP2.1-DP2.2, PR02) | Comprehension “Tiket Kelas”, “Sisa tempat: X orang”, aturan batal H-2 pukul 11.00, dan konsekuensi pembatalan minimal 85% benar. |
| O3 Visual & hedonik (DP3.1-DP3.2, PR03) | “Inovatif Design” >4,0/7, “Ketertarikan” naik dari 5,1, gap pragmatik-hedonik menyempit. |
| Guardrail PD1 | Success rate 100% tanpa *dead-end* (termasuk T2 Daftar Kelas dari 87,5%). Skor T4 Top-up, T3 Riwayat, T1 Cek Jadwal tetap 4,9-5,0. SUS rata-rata minimal 77,8 tanpa partisipan di bawah 68. |

## Prosedur Pengujian

#### Methodology

**Methodology** Mengulang metode, task, dan instrumen pengujian Project 03 (baseline n=8, P1–P8) dengan partisipan segar P01–P08 agar hasil dapat dibandingkan langsung (*apple-to-apple*) dengan *baseline*.

**Alat Ukur & Metrics yang digunakan:**

* **Maze**

Mengukur *success rate*, *misclick rate*, durasi penyelesaian, dan *opinion scale* per task. Misclick rate mengikuti definisi Maze, yaitu **total misclick ÷ total click × 100** (gabungan/tertimbang)

* **Google Form**

SUS 10 item skala 1-5 (skor akhir 0-100), semantic differential 10 dimensi skala 1-7, tiga pertanyaan pemahaman (*comprehension check*) terbuka. Ambang kategori SUS adalah ≥80,3 Excellent, 68,0-80,2 Good, dan <68,0 Poor. Baseline 77,8 termasuk Good, sedangkan skor baru 86,9 termasuk Excellent.

**Metode Pengujian Prototype:**

Pengujian dilakukan secara moderated menggunakan metode think aloud melalui sesi pertemuan dimana tim kami memantau secara langsung proses pengerjaan, wawancara singkat, T1-T6 dengan *think-aloud* di Maze yang menanamkan prototipe Figma, pengisian Google Form, Sesi Banding Desain, lalu penutupan. Fasilitator tidak mengoreksi istilah atau mengarahkan jawaban.

**Artifak/Prototype yang diuji (fidelity):**

|  |  |  |
| --- | --- | --- |
| No. | Task/Skenario yang Diujikan | Tujuan Task |
| T1 | Melihat tiket kelas yoga yang sudah dibooking atau didaftar. | Mengukur kemudahan menemukan jadwal lewat tab Jadwal pada bottom navigation 5 tab. Baseline success 100%, skor 5,0, misclick 18,5%, durasi 12,3 s (task terbaik). Target mempertahankan atau meningkatkan kinerja tanpa penurunan. |
| T2 | Mendaftar atau booking kelas yoga dari daftar kelas sampai layar konfirmasi. | Menguji alur daftar kelas, detail kelas (akordeon ketentuan dan label "Sisa tempat: X orang"), dan layar konfirmasi "Kelas Berhasil Didaftarkan" (F03-F05). Baseline success 87,5%, skor 4,3, misclick 31,3%, durasi 25,7 s. Satu-satunya kegagalan karena dead-end prototipe. Target success 100% tanpa dead-end dan skor naik dari 4,3. |
| T3 | Melihat riwayat transaksi top-up atau pembelian paket kelas. | Menguji akses tab Riwayat serta tampilan riwayat Top Up dengan bukti QRIS dan tab kelas diikuti (F08-F09). Baseline success 100%, skor 4,9, misclick 24,1%, durasi 30,1 s. Target mempertahankan atau meningkatkan. Riwayat transaksi dan tombol pesan ulang coach dapat ditemukan maksimal dalam 2 ketukan. |
| T4 | Melakukan top-up atau pembelian Tiket Kelas (memilih paket, metode QRIS atau Virtual Account, lalu menyelesaikan pembayaran). | Menjaga guardrail alur top-up yang dipertahankan (F10-F13), termasuk status menunggu dan percabangan QRIS/Virtual Account. Baseline success 100%, skor 5,0, misclick 35,5% (tertinggi), durasi 35,6 s. Target success 100%, skor tetap 5,0, dan misclick tidak naik. |
| T5 | Melihat jumlah Tiket Kelas yang dimiliki (pada baseline task ini bernama "Melihat Kuota Kelas yang Dimiliki"). | Fokus utama O1 dan O2 adalah menemukan Tiket Kelas lewat Beranda/tab dan membaca "Sisa tempat: X orang" tanpa salah arti. Baseline success 100%, skor 4,4 (terendah), misclick 32,8%, durasi 43,8 s (terlama). Target Project 08 meliputi misclick di bawah 15%, durasi di bawah 15 detik, skor naik dari 4,4, dan comprehension minimal 85% benar. |
| T6 | Membatalkan kelas yang pernah dibooking atau didaftar. | Menguji dialog konfirmasi pembatalan, aturan batal H-2 pukul 11.00, dan pemahaman bahwa Tiket Kelas dikembalikan. Baseline success 100%, skor 4,5, misclick 24,7%, durasi 42,0 s. Sebanyak 62,5% (5 dari 8) menjawab "hangus" atau tidak tahu nasib tiket setelah batal. Target success 100%, skor naik dari 4,5, dan comprehension minimal 85% benar tanpa bantuan. |

**Artifak/Prototype yang diuji (fidelity) & tautan/lampiran link Figma:**

* Prototipe interaktif *High-Fidelity* Figma (*Full App Flow*): <https://www.figma.com/design/VXDnjYsFPhBwpTxoOLCNTH/PRPL---Nasi-Cumi-Pak-Kris?node-id=1465-885&t=31u08guNNBdhKXML-0>

#### Partisipan

|  |  |  |  |
| --- | --- | --- | --- |
| No. | Kode/Inisial Partisipan | Profil Singkat | Relevansi dengan Topik & Konsep |
| 1 | P01 | Mahasiswa, pengguna aktif aplikasi pemesanan/layanan digital harian | Mewakili segmen mahasiswa yang terbiasa dengan pola navigasi modern untuk mengevaluasi kejelasan alur, efisiensi, dan kredibilitas visual redesain. |
| 2 | P02 | Ibu Rumah Tangga, memiliki rutinitas fleksibel dan membutuhkan kemudahan dalam mengatur jadwal aktivitas | Mewakili segmen ibu rumah tangga untuk menguji kenyamanan tampilan, keterbacaan informasi, serta kemudahan mengelola jadwal kelas dan pembayaran secara mandiri. |
| 3 | P03 | Mahasiswa semester 1 yang tertarik mengikuti yoga, belum familiar dengan istilah "kuota" / "tiket kelas" | Mewakili pengguna baru (*first-time user*) untuk menguji kejelasan istilah *"Tiket Kelas"* vs *"Sisa tempat"* dan efektivitas panduan kontekstual tanpa penjelasan lisan. |
| 4 | P04 | Ibu rumah tangga, mencari aktivitas olahraga yang mudah dipesan tanpa alur yang membingungkan | Mewakili pengguna dewasa non-teknis untuk memvalidasi apakah tata letak yang rapi, ringkas, dan alur pendaftaran/pembatalan mudah dipahami serta terasa aman saat bertransaksi. |
| 5 | P05 | Mahasiswa semester 5 yang tertarik mengikuti yoga dan mengatur jadwal di sela kesibukan kuliah | Mewakili calon pengguna aktif yang membutuhkan akses cepat untuk mengecek sisa tiket, mendaftar sesi, dan melihat jadwal kelas yang sudah dipesan. |
| 6 | P06 | Mahasiswa, terbiasa melakukan transaksi digital secara rutin | Relevan untuk mengevaluasi kemudahan alur *top-up*, pemeriksaan riwayat transaksi, dan kejelasan umpan balik konfirmasi pembayaran. |
| 7 | P07 | Mahasiswa, memiliki minat pada kebugaran dan mencari pengalaman aplikasi yang menarik secara visual | Relevan untuk mengukur dimensi hedonik (kebaruan visual, daya tarik palet pink, dan rasa senang saat memakai aplikasi) dibandingkan desain sebelumnya. |
| 8 | P08 | Mahasiswa, representasi target pengguna muda yang memprioritaskan efisiensi waktu | Relevan untuk menguji kemudahan penemuan fitur utama dalam beberapa ketukan (*discoverability*) serta meminimalkan *misclick* pada alur inti aplikasi. |

**Catatan profil dan perangkat:** Komposisi partisipan: 6 mahasiswa (P01, P03, P05, P06, P07, P08) dan 2 ibu rumah tangga (P02, P04), dengan 0 remaja. Sebanyak 4 partisipan pernah memakai aplikasi lama (P03, P05, P06, P07) dan 4 belum (P01, P02, P04, P08). Log perangkat Maze mencatat 3 Windows desktop (P01, P02, P07), 3 Android (P03, P06, P08), dan 2 iPad (P04, P05), di luar target ponsel 360–390 px. P03 menyebut kendala di iPad pada formulir, sedangkan Maze mencatat Android; perangkat P03 perlu diverifikasi ulang sebelum mengutip temuan responsif tablet.

**Tautan Figma Prototype Interaktif (pastikan akses publik/share aktif):**

<https://t.maze.co/624721854>

## Temuan Pengujian Prototype

#### Hasil Pengukuran SUS

Skor SUS dari Google Form dihitung dan dikelompokkan ke kategori Excellent, Good, atau Poor. Rincian skor, kategori, dan catatan kualitatif tiap partisipan tampak pada tabel berikut.

|  |  |  |  |
| --- | --- | --- | --- |
| Kode/Inisial Partisipan | Skor SUS Baru | Kategori | Catatan Kualitatif |
| P01 | 87,5 | Excellent | Menyebut alur "gampang... langsung set-set gitu". T3 13,35 dtk. Tidak ada hal yang ingin diubah. |
| P02 | 100,0 | Excellent | Tanpa transkrip. Jawaban terbuka "sudah cukup". Pada Sesi Banding Desain menilai layar Jadwal Saya "Sama saja". |
| P03 | 85,0 | Excellent | Menyebut warna "Bagus", tetapi memberi Kesan 1/7 dan mencatat "Aplikasi tidak bisa dilihat secara keseluruhan jika digunakan dengan ipad" pada task paling sulit (T3). |
| P04 | 100,0 | Excellent | Transkrip menyebut "sangat mudah" dan "Gampang", tetapi T3 memakan 166,36 dtk dengan 14 misclick. Skor tinggi tidak sejalan dengan efisiensi. |
| P05 | 87,5 | Excellent | Menyebut desain baru "lebih mature... sesuai sama temanya yoga kayak nyantai, relax". Menjawab "Puas" pada sesi banding. |
| P06 | 82,5 | Excellent | T6 paling sulit karena "kesulitan saat mencari fiturnya". Sebanyak 11 dari 12 misclick T6 berasal dari P06. Skor opini T6 = 3. |
| P07 | 87,5 | Excellent | Menilai alur baru "gampang ditebak" dan "lebih visual". Seluruh task berhasil, T3 tercepat (11,45 dtk). |
| P08 | 65,0 | Poor | Secara verbal "gak ada masalah" dan "masih mudah diikuti", tetapi skor item rendah merata. Jawaban "Sisa tempat" dan nasib tiket setelah batal masih ragu. |

**Rata-rata Skor SUS Baru & Kategori:**

Rata-rata skor SUS baru adalah 695 ÷ 8 = **86,875 ≈ 86,9**, kategori **Excellent** (≥80,3). Tujuh dari 8 partisipan (7/8) masuk Excellent (≥80,3). Satu partisipan (1/8), P08, masuk Poor (<68) dengan skor 65,0. Rentang skor 65,0-100,0.

#### Perbandingan SUS Lama vs Baru

Perbandingan ini menempatkan rata-rata SUS baseline Project 03 dan hasil Project 12 dalam satu tabel. Selisih dan perubahan kategorinya ditunjukkan di kolom terakhir.

|  |  |  |
| --- | --- | --- |
| Skor SUS Lama | Skor SUS Baru | Selisih / Perubahan Kategori |
| 77,8 (Good, 3 dari 8 di bawah 68, rentang 65,0-95,0) | 86,9 (Excellent, 1 dari 8 di bawah 68, rentang 65,0-100,0) | +9,1 poin. Kategori naik dari Good ke Excellent. Jumlah partisipan di bawah 68 turun dari 3 menjadi 1 (P08 65,0) |

Rata-rata SUS melampaui target minimal 77,8, tetapi syarat guardrail "tidak ada partisipan di bawah 68" belum terpenuhi karena P08 memperoleh 65,0. P08 juga memberi skor 2-3 pada tiga skala tambahan. Hasilnya konsisten dan perlu ditindaklanjuti, bukan dianggap anomali.

#### Hasil Pengukuran Tambahan (jika ada — UEQ/SEQ/dsb.)

1. **Metrik Maze per task (n=8).**

Tabel berikut merangkum metrik utama keenam task. Format sel membandingkan capaian baseline dengan hasil baru, sedangkan kolom catatan memuat temuan penting tiap task.

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| No. | Task | Success | Opinion scale | Misclick (gabungan, rata-rata per orang) | Durasi rata-rata | Catatan |
| T1 | Cek Jadwal yang Sudah Dibooking | 100% menjadi **100%** | 5,00 menjadi **5,00** | 18,5% menjadi **13,3%**  (2/15, per orang 5,0%) | 12,3 dtk menjadi **17,8 dtk** | Misclick turun 5,2 poin. Dua misclick itu berasal dari P06 di Halaman Profil. Durasi naik 5,5 dtk  P02 mencatat 36,37 dtk. Sebanyak 4/8 langsung dari Beranda ke Halaman Daftar Kelas Saya, 4/8 lewat Daftar Kelas/Riwayat/Profil. |
| T2 | Daftar Kelas | 87,5% menjadi **100%** | 4,3 menjadi **4,88** | 31,3% menjadi **46,7%**  (28/60, per orang 33,0%) | 25,7 dtk menjadi **32,7 dtk** | Dead-end hilang (100% berhasil), tetapi misclick naik 15,4 poin dan durasi naik 7,0 dtk. P04 mencatat 72,2% misclick. Rincian misclick: 6 pada "Button/Top Up" di Halaman Daftar Kelas, 4 pada "Vector", 4 pada "Cari Kelas". Sebanyak 2/8 (P04, P06) sempat masuk alur top-up. |
| T3 | Riwayat Transaksi | 100% menjadi **100%** | 4,9 menjadi **4,88** | 24,1% menjadi **50,6%**  (42/83, per orang 36,9%) | 30,1 dtk menjadi **56,8 dtk** | Memburuk. Rincian misclick: 14 pada "Lihat Detail", 7 pada "Tombol Primer", 5 pada tab "Kelas Diikuti". Misclick P05 80%, P03 76,9%, P04 53,8%  P04 juga mencatat 166,36 dtk. Sebanyak 2/8 (P04, P06) sempat masuk alur top-up lebih dulu. |
| T4 | Top-up/Beli Tiket Kelas | 100% menjadi **100%** | 5,00 menjadi **5,00** | 35,5% menjadi **23,4%**  (18/77, per orang 17,7%) | 35,6 dtk menjadi **41,2 dtk** | Misclick turun 12,1 poin, tetapi durasi naik 5,6 dtk. P06 (9 misclick), P04 (4), dan P05 (4) menyumbang 17 dari 18 misclick. Sebanyak 11 misclick terjadi di tombol "Pilih" Halaman Pemilihan Paket. |
| T5 | Lihat Tiket Kelas | 100% menjadi **100%** | 4,4 menjadi **4,88** | 32,8% menjadi **37,3%**  (25/67, per orang 26,5%) | 43,8 dtk menjadi **33,2 dtk** | Mencakup Launch Screen/Onboarding/Login. Semua 25 dari 25 misclick terjadi sebelum Beranda  di Beranda 0 misclick. Tidak sebanding langsung dengan baseline. |
| T6 | Batalkan Kelas | 100% menjadi **100%** | 4,5 menjadi **4,75** | 24,7% menjadi **28,6%**  (12/42, per orang 10,8%) | 42,0 dtk menjadi **19,4 dtk** | Durasi turun 22,6 dtk dan opini naik 0,25. Misclick naik 3,9 poin karena P06 menyumbang 11 dari 12 misclick (6 pada "Tombol Primer", 3 pada "Batalkan"). P06 juga mencatat 43,94 dtk dan memberi opini 3. |
| - | **Rata-rata 6 task** | **100%** | 4,67 menjadi **4,90** | - | - | Semua task berhasil (8/8), 0 drop-off, 0 give-up. |

Skor opini asli T5/T3/T2 adalah 4,875 dan T6 4,75, lalu ditampilkan dengan dua desimal. Pemetaan blok Maze Project 12 ke penomoran laporan:

* Maze Task 1 = T5,
* Maze Task 2 = T4,
* Maze Task 3 = T3,
* Maze Task 4 = T2,
* Maze Task 5 = T1,
* Maze Task 6 = T6.

2. **Pencapaian target pengujian**

Tabel berikut membandingkan target pengujian Project 11 dengan hasil Project 12 dan status pencapaiannya.

|  |  |  |
| --- | --- | --- |
| Target (Project 11) | Hasil Project 12 | Status |
| Success rate 100% tanpa dead-end,  T2 Daftar Kelas naik dari 87,5% | Semua 6 task 8/8 (100%), T2 100%, 0 drop-off, 0 give-up | **Tercapai** |
| SUS rata-rata minimal 77,8 | 86,9 | **Tercapai** |
| Tidak ada partisipan SUS di bawah 68 | 7/8 ≥80,3, P08 65,0 | **Belum tercapai** |
| Skor T4 Top-up, T3 Riwayat, T1 Cek Jadwal tetap 4,9-5,0 | T4 5,00. T3 4,88 (4,875). T1 5,00 | **Sebagian** (T3 turun tipis 0,025) |
| T5 Lihat Tiket Kelas dengan target misclick <15% dan durasi <15 dtk | 37,3% (per orang 26,5%) dan 33,2 dtk. Seluruh 25 misclick terjadi di Launch Screen/Onboarding/Login | **Tidak dapat dinilai adil**, angka mentah belum memenuhi |
| Comprehension ≥85% untuk "Tiket Kelas", "Sisa tempat: X orang", aturan batal, konsekuensi batal | Tiket Kelas 4/8 (50%) tepat, 0/8 salah arti kapasitas. Sisa tempat 6/8 (75%) tepat. Nasib tiket 4/8 (50%) tepat. Aturan H-2 tidak diukur sebagai butir terpisah | **Belum tercapai** |
| Inovatif Design >4,0/7 | 5,62 | **Tercapai** |
| Gap pragmatik-hedonik menyempit | Pragmatik 6,12-6,62, hedonik 5,62-6,50. Seluruh dimensi hedonik di atas rentang baseline 4,0-5,5 | **Tercapai** |
| Riwayat transaksi dan tombol "Pesan Lagi" maksimal 2 ketukan | 5/8 langsung dari Beranda ke Halaman Riwayat Kelas. 1/8 lewat Profil ke Riwayat Kelas. 2/8 (P04, P06) sempat masuk alur top-up lebih dulu. Jumlah ketukan aktual tidak direkam dan tombol "Pesan Lagi" tidak diuji sebagai task terpisah | **Tidak dapat diverifikasi penuh**, 2/8 melenceng ke alur top-up |

3. **Semantic differential (skala 1-7, semakin tinggi semakin positif).**

Semantic differential diukur pada 10 dimensi dengan skala 1-7. Rentang baseline dan hasil baru untuk tiap kelompok dimensi ditampilkan pada tabel di bawah.

|  |  |  |  |
| --- | --- | --- | --- |
| Dimensi/Kelompok | Baseline Project 03 | Baru (n=8) | Perubahan |
| Pragmatik  (Kerumitan, Kejelasan, Kepraktisan, Prediktif) | 5,9-6,3 | 6,12-6,62 (Kerumitan 6,12, Kejelasan 6,62, Kepraktisan 6,62, Prediktif 6,62) | Naik di seluruh dimensi |
| Hedonik  (Ketertarikan, Kesan, Inovatif Design, Perasaan, Tampilan, Keseluruhan) | 4,0-5,5 | 5,62-6,50 (Ketertarikan 6,50, Kesan 5,75, Inovatif Design 5,62, Perasaan 6,38, Tampilan 6,38, Keseluruhan 6,50) | Naik. Seluruh dimensi hedonik kini di atas rentang baseline |
| Inovatif Design | 4,0 | 5,62 | +1,62. Target >4,0 tercapai |
| Ketertarikan | 5,1 | 6,50 | +1,40 |
| Gap pragmatik-hedonik | Pragmatik 5,9-6,3 vs hedonik 4,0-5,5 | Pragmatik 6,12-6,62 vs hedonik 5,62-6,50 | Menyempit karena titik terendah hedonik naik 1,62 poin (dari 4,0 menjadi 5,62), sedangkan titik terendah pragmatik naik 0,22 (dari 5,9 menjadi 6,12). Catatan: Kesan 5,75 ditarik turun oleh P03 (1/7). Tanpa P03, rata-rata Kesan 6,43. |

4. **Skala tambahan 1-5 (Google Form).**

Google Form memuat tiga pertanyaan tambahan dengan skala 1-5. Rata-rata, sebaran jawaban, dan interpretasinya dirangkum pada tabel berikut.

|  |  |  |  |
| --- | --- | --- | --- |
| Pertanyaan | Rata-rata | Sebaran | Interpretasi |
| Seberapa yakin Anda bahwa pembatalan kelas tadi berhasil? | 4,50 | P01 4, P08 2, enam lainnya 5 | Tinggi secara umum, tetapi P08 ragu |
| Saat mengatur Tiket Kelas dan pembayaran, seberapa tenang dan yakin perasaan Anda? | 4,63 | P08 2, tujuh lainnya 5 | Mayoritas tenang dan yakin. P08 konsisten rendah |
| Seberapa nyaman Anda membaca teks dan tombol di aplikasi (ukuran dan kontras)? | 4,75 | P08 3, tujuh lainnya 5 | Teks dan tombol dinilai nyaman dibaca |

5. **Comprehension check**

Ringkasan klasifikasi: "Tiket Kelas" 4/8 tepat (50%), 4/8 belum tepat atau tautologis, dan 0/8 salah arti kapasitas. "Sisa tempat: X orang" 6/8 tepat (75%), sedangkan 2/8 membacanya sebagai kapasitas atau maksimal. Nasib Tiket Kelas setelah pembatalan 4/8 tepat (50%), sedangkan 4/8 salah, ragu, atau tidak menjawab. Jawaban verbatim per partisipan ada di tabel berikut.

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| Kode | Arti "Tiket Kelas" (verbatim) | Klasifikasi | Arti "Sisa tempat: X orang" (verbatim) | Klasifikasi | Nasib Tiket Kelas setelah batal (verbatim) | Klasifikasi |
| P01 | "Untuk membeli tiket kelas yoga7" | Belum tepat (tautologis) | "banyak slot tersisa yang bisa diikuti" | Tepat | "tiket nya akan kembali jadi tiket kelas lagi" | Tepat |
| P02 | "Buat bayar kelas yoga" | Belum tepat (fungsi bayar) | "Sisa orang bisa ikut kelas itu" | Tepat | "balik jadi tiket kelas lagi" | Tepat |
| P03 | "Jumlah tiket yang bisa digunakan untuk kelas yoga" | Tepat | "Kuota jumlah orang yang bisa mengikuti kelas tersebut" | Belum tepat (kapasitas) | "Hilang" | Salah |
| P04 | "Tiket kehadiran yg sudah dibeli" | Tepat | "Kursi kosong" | Tepat | "Ter save utk dipakai kemudian hari" | Tepat |
| P05 | "Tiket kelas yoga" | Belum tepat (tautologis) | "sisa kuota orang yg bisa mendaftar" | Tepat | "kelas dibatalkan" | Tidak menjawab nasib tiket |
| P06 | "membeli kuota untuk kelas olahraga" | Belum tepat (tautologis/ambigu) | "banyak sisa kuota dalam suatu kelas" | Tepat | "tiket kelas akan otomatis ter cancel" | Salah/ambigu |
| P07 | "jatah daftar kelas" | Tepat | "slot yang tersisa di kelas tersebut" | Tepat | "tiket di batalkan dan di refund ke pengguna" | Tepat (menyebut kembali/  dikembalikan) |
| P08 | "Menurut saya tiket kelas adalah mungkin bisa dibilang 'kuota' untuk mengikuti beberapa kali kelas yoga yang tersedia" | Tepat | "Kuota maksimal yang tersedia dalam 1 kelas" | Belum tepat (kapasitas) | "Bisa saja hangus atau refund dalam bentuk tiket lagi" | Ragu |

Dibanding baseline, 7/8 (87,5%) partisipan salah mengartikan "kuota" sebagai batas peserta kelas. Pada concept test Project 07, 7/8 benar untuk "Tiket Kelas" dan 8/8 benar untuk "Sisa tempat". Di pengujian prototipe ini, tidak ada lagi yang mengartikan "Tiket Kelas" sebagai kapasitas kelas (0/8), tetapi jawabannya belum konsisten dan target 85% belum tercapai. Konsekuensi pembatalan juga belum merata: 4/8 tepat, dan 4/8 masih menjawab hilang, ter-cancel, kelas dibatalkan, atau ragu. Pada baseline, 5/8 (62,5%) menjawab "hangus" atau tidak tahu.

6. **Sesi Banding Desain (komparatif eksploratif, setelah skor utama).**

Pada sesi ini partisipan memilih antara prototipe baru dan desain lama untuk lima layar. Jumlah pilihan tiap layar dirangkum pada tabel di bawah.

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Layar | Prototype baru | Desain lama | Sama saja | Catatan |
| Beranda | 8/8 | 0 | 0 | Semua memilih prototipe baru |
| Detail Kelas | 8/8 | 0 | 0 | Semua memilih prototipe baru |
| Riwayat Transaksi | 8/8 | 0 | 0 | Semua memilih prototipe baru |
| Jadwal Saya | 7/8 | 0 | 1 | P02 menjawab "Sama saja" |
| Top Up | 8/8 | 0 | 0 | Semua memilih prototipe baru |
| Total | **39/40 (97,5%)** | **0/40** | **1/40** | - |

Partisipan mengingat desain lama sebagai "banner 50%" (P01, P02), "Monoton terlalu datar" (P08), "masih terlalu polos" (P06), "Kurang clear informasi nya" (P04), "user interface" (P07), "lihat jadwal" (P05), dan "Lebih sesuai dengan selera general ibu-ibu" (P03).

Bagian yang paling terasa berbeda antara lain bukti pembayaran dan gambar detail kelas (P02). Detail kelas lama juga dinilai "terlalu banyak teks" dibanding versi baru yang lebih beragam bentuk dan warnanya (P01). Partisipan lain menyebut tampilan dan visibilitas informasi (P07), font, warna, dan desain (P08), splash screen/login/homepage (P05), serta riwayat transaksi (P03).

Kesan keseluruhan mencakup "lebih sederhana dan intuitive... alur nya lebih ketebak, informasi lengkap tapi tetap enak dilihat" (P02), "tidak tsunami teks" (P01), "lebih segar dari segi UI dan flow nya dapat mudah di mengerti" (P07), "Perkembangan yang sangat praktis" (P08), "puas" (P05), "Lebih bagus dan simple" (P03), "Yang baru syuka" (P04), dan "sangat bagus dan baik" (P06).

7. **Pertanyaan terbuka dan observasi kualitatif.**

Jawaban terbuka dari Google Form dan catatan wawancara dirangkum ke dalam beberapa tema berikut.

* **Task paling sulit.**

Sebanyak 6/8 menjawab "Tidak ada yang sulit". P03 menyebut T3 dengan alasan "Aplikasi tidak bisa dilihat secara keseluruhan jika digunakan dengan ipad", sedangkan P06 menyebut T6 dengan alasan "kesulitan saat mencari fiturnya". Data Maze sejalan karena P03 mencatat 10 misclick pada T3 dan P06 mencatat 11 misclick pada T6.

* **Satu hal yang ingin diubah.**

Seluruh 8 partisipan menjawab tidak ada, belum ada, atau sudah cukup ("sudah cukup", "belum ada", "tidak ada", "Tidak ada").

* **Kesan warna dan tampilan.**

Semua 8 partisipan memberi kesan positif, misalnya "cukup menarik karena kontras, desainnya juga simple mudah dimengerti, teksnya konsisten" (P01), "warna warm, nyaman di lihat" (P07), "warnanya adem dimataa" (P05), "Menarik" (P04), "Bagus" (P03), "sangat bagus dan baik" (P06), dan "Nyaman untuk dilihat, tidak terlalu aneh atau mencolok" (P08).

* **Kutipan wawancara.**

P01 mengatakan "alurnya gampang, nggak harus kayak masuk lagi masuk lagi, tapi dia langsung set-set gitu." P07 mengatakan "gampang ditebak... lebih visual aja sih informasinya." P05 mengatakan "lebih mature... sesuai sama temanya yoga kayak nyantai, relax." Tentang progres pembayaran, P01 mengatakan "mending yang ini karena... bisa lebih tahu kalau ini tuh terproses." Meski SUS 65, P08 mengatakan "Jujur sejauh ini gak ada masalah ya tadi... Gak ada sama sekali kok."

* **Temuan yang perlu diwaspadai.**

T3 Riwayat Transaksi justru memburuk, dengan misclick naik dari 24,1% menjadi 50,6%, durasi naik dari 30,1 menjadi 56,8 dtk, meski success 100%. T2 Daftar Kelas membaik pada success (naik dari 87,5% menjadi 100%), tetapi misclick naik (dari 31,3% menjadi 46,7%). Pola ini menunjukkan bottom navigation membantu penemuan awal (misclick T4 dan T1 turun), sementara arsitektur informasi di Riwayat dan Daftar Kelas masih memicu eksplorasi coba-coba.

#### Relevansi Temuan dengan Fokus/Predisposition/Be-Goals/Do-Goals

|  |  |  |
| --- | --- | --- |
| Temuan | Predisposition/Insight Terkait | Penjelasan Relevansi |
| SUS 86,9 (Excellent), success rate 100% di semua task tanpa dead-end, opinion rata-rata 4,90, dan T2 Daftar Kelas naik dari 87,5% menjadi 100%. | PD1 (fungsi inti sudah baik), guardrail PD1, Value/Be-Goals percaya diri dan tenang. | Alur inti tetap berfungsi, bahkan membaik setelah redesain. Target SUS rata-rata dan success rate tercapai. Sebagai catatan, P08 (65) masih di bawah 68, dan T3 turun tipis dari 4,9 ke 4,88 (nilai mentah 4,875). |
| Misclick riwayat transaksi naik dari 24,1% menjadi 50,6%, sementara durasi rata-rata naik dari 30,1 detik menjadi 56,8 detik. Semua peserta berhasil, tetapi P04 dan P06 sempat masuk ke alur Top-up sebelum menemukan riwayat. | PD2 (terminologi dan struktur navigasi perlu diperjelas), Insight I2 dan I5 (Pengguna dapat mengandalkan coba-coba dan membutuhkan jalur navigasi yang konsisten), Be-Goals merasa aman dan percaya diri mengatur tiket. | Walaupun success rate tetap 100%, kenaikan misclick sebesar 26,5 poin persentase dan durasi sebesar 26,7 detik menunjukkan bahwa riwayat lebih sulit ditemukan setelah redesain. Catatan Maze menunjukkan P04 dan P06 sempat masuk ke alur Top-up memperkuat PD2: akses Riwayat perlu dibedakan dengan jelas dari Top-up agar pengguna dapat mengecek transaksi secara mandiri dan percaya diri. |
| Tidak ada peserta yang lagi mengartikan “Tiket Kelas” sebagai kapasitas peserta. Namun, hanya 4 dari 8 peserta memahami dengan tepat apakah tiket dikembalikan atau hangus setelah pembatalan. | PD2 (Istilah dan informasi tiket perlu mudah dipahami), dan Insight kuota I1-I3 (Label perlu menjelaskan makna tanpa memerlukan penjelasan tambahan). | Hanya 4 dari 8 peserta memahami konsekuensi pembatalan dengan tepat, sehingga kejelasan istilah belum sepenuhnya menghasilkan kepastian dalam mengelola tiket. Temuan ini mendukung PD2 dan Insight I1-I3 dimana informasi tiket perlu dijelaskan langsung pada konteks pengguna mengambil keputusan. |

#### Rekomendasi

|  |  |  |
| --- | --- | --- |
| Aspek Prototype | Rekomendasi (Lanjutkan/Revisi Kecil/Revisi Besar) | Alasan |
| Alur inti dan pendaftaran kelas | Revisi Kecil | Pertahankan alur inti karena seluruh task berhasil dan dead-end pendaftaran sudah teratasi. Namun, misclick Daftar Kelas naik dari 31,3% menjadi 46,7% dan durasi bertambah dari 25,7 menjadi 32,7 detik. Perlu ditinjau ulang penempatan serta label tombol Daftar dan jalur menuju detail kelas agar pengguna tidak perlu mencoba beberapa pilihan. |
| Navigasi dan akses Riwayat Transaksi | Revisi Besar | Misclick Riwayat meningkat dari 24,1% menjadi 50,6%, sementara durasi naik dari 30,1 menjadi 56,8 detik. P04 dan P06 sempat masuk ke alur Top-up. Harus dibedakan dengan tegas menu Riwayat Transaksi, Kelas Diikuti, dan Top-up, lalu pastikan label serta tujuan tiap tab dan tombol mudah dipahami. |
| Informasi tiket dan pembatalan kelas | Revisi Kecil | Istilah “Tiket Kelas” sudah mencegah salah tafsir sebagai kapasitas kelas pada seluruh peserta, tetapi hanya 4 dari 8 peserta memahami konsekuensi pembatalan dengan tepat. Perlu diberikan informasi status tiket dikembalikan atau hangus pada saat pengguna mengonfirmasi pembatalan, kemudian konfirmasi status setelah tindakan selesai. |
| Tampilan visual dan konsistensi desain | Lanjutkan | Desain baru dipilih pada 39 dari 40 perbandingan layar, opinion scale meningkat dari 4,67 menjadi 4,90, dan peserta memberi komentar positif mengenai tampilan. Pertahankan arah visual, hierarki, dan konsistensi komponen yang sudah diterima pengguna. |

**Tautan/lampiran task & skenario lengkap:**

* Preview **Maze**: <https://app.maze.co/maze-preview/mazes/624721854>

**Tautan/lampiran bukti visual (partisipan, lingkungan, alat yang digunakan):**

![Bukti visual 1](mockup/project12/image1.png) ![Bukti visual 2](mockup/project12/image2.png)

![Bukti visual 3](mockup/project12/image3.png) ![Bukti visual 4](mockup/project12/image4.png)

**Tautan/lampiran rekap data mentah kuesioner SUS yang telah diisi partisipan:**

* Rekap data Hasil Gform **Usability Testing**: <https://docs.google.com/spreadsheets/d/1OH0OA7shCC9ob--epUeg0KsUcrmMnKOJWAKVk2TOfhE/edit?usp=sharing>
* Rekap data Hasil Gform **Sesi Banding**: <https://docs.google.com/spreadsheets/d/1N9RLJbep0vLPBYsmizBv74KZpiWNeNaMt_05K8IMjL8/edit?usp=sharing>

## Pitch & Deck Presentation

#### Draft Strategies

**Social Value (dampak bagi pengguna & masyarakat):**

Redesain aplikasi Danta Yoga ini kami rancang untuk menghadirkan pengalaman pemesanan kelas olahraga yang lebih inklusif, tenang, dan mudah dipakai oleh pengguna dari berbagai rentang usia serta tingkat literasi digital, terutama ibu rumah tangga usia 30 sampai 50 tahun sebagai persona utama bersama mahasiswa dan pengguna baru. Penggantian istilah kuota yang sebelumnya disalahartikan oleh 87,5 persen partisipan menjadi Tiket Kelas yang terpisah tegas dari Sisa tempat, lengkap dengan penjelasan berlapis dan transparansi aturan batal maksimal H-2 pukul 11.00, membantu pengguna memahami alur secara mandiri tanpa rasa cemas atau terus bergantung pada admin.

Kami juga mengunci standar aksesibilitas nyata agar aplikasi nyaman bagi semua kondisi, mulai dari penghapusan latar polkadot demi menjaga kontras teks minimal 4,5 banding 1, pemakaian gabungan warna, ikon, dan teks agar tetap terbaca oleh pengguna dengan gangguan penglihatan, hingga target sentuh minimal 48 dp pada Android atau 44 pt pada iOS supaya lima tab navigasi tidak memicu salah ketuk saat dipakai satu tangan. Secara lebih luas, kemudahan mencari jadwal serta fitur pesan ulang bersama instruktur favorit turut membantu masyarakat menjaga konsistensi kebiasaan hidup sehat dengan lebih menyenangkan.

**Technology (kelayakan implementasi teknis):**

Dari sisi teknis, rancangan ini sangat realistis untuk diimplementasikan karena ruang lingkupnya sudah kami saring menjadi 14 fitur prioritas yang modular dan dibagi ke dalam empat tahap pengerjaan, yaitu navigasi utama, alur daftar dan konfirmasi, riwayat, serta transaksi top-up dengan estimasi effort mulai dari XS hingga L. Kami sengaja tidak merombak alur inti maupun sistem pembayaran yang sudah berjalan baik, melainkan tetap menggunakan kanal QRIS dan Virtual Account yang sudah terintegrasi serta memisahkan status pembayaran menunggu dari status berhasil agar selaras dengan jeda verifikasi payment gateway pihak ketiga.

Penyesuaian terhadap kondisi operasional studio juga sudah diperhitungkan, misalnya dengan menjadikan tombol Pesan Lagi sebagai pintasan filter di tab Kelas lengkap dengan tampilan cadangan karena jadwal masih diinput manual oleh admin tanpa API real-time. Selain itu, pemakaian sistem komponen visual yang bersih dan seragam, seperti latar warna blush polos, akordeon ketentuan, bottom sheet interaktif, dan aturan cadangan ilustrasi garis saat foto studio belum tersedia, membuat pengembangan antarmuka jauh lebih efisien dan siap disambungkan ke backend di tahap lanjutan.

**Enterprise (keberlanjutan / nilai bisnis):**

Secara bisnis, redesain ini menjaga keberlanjutan operasional Danta Yoga Studio Bandung dengan mempertahankan model paket pertemuan dan aturan pembatalan H-2 pukul 11.00 tanpa memaksakan perubahan ke skema langganan bulanan. Peningkatan kualitas visual dan konsistensi antarmuka berperan langsung membangun kepercayaan pelanggan saat bertransaksi, sementara kehadiran kartu hero Tiket Kelas dengan ajakan isi ulang saat tiket habis serta pintasan pesan ulang bersama instruktur favorit membuka peluang lebih besar untuk mendorong pemesanan berulang dan menjaga retensi anggota.

Di sisi operasional, kejelasan informasi tiket, ketersediaan bukti pembayaran QRIS di tab Riwayat, dan Pusat Bantuan tiga poin yang seragam membuat pengguna mampu menyelesaikan kendala secara mandiri sehingga beban tanya jawab admin studio ikut berkurang. Pengelolaan investasi pengembangan pun menjadi jauh lebih hemat karena studio tidak perlu langsung mengeluarkan biaya besar untuk fitur berat yang belum mendesak seperti split payment, chat langsung ke instruktur, atau pembuatan panel admin, dan dapat memfokuskan sumber daya pada perbaikan pengalaman yang langsung berdampak pada loyalitas pelanggan.

#### Outline Slide Deck

|  |  |
| --- | --- |
| No. | Konten Slide |
| 1 | **Slide pembuka.**  Judul proyek redesain aplikasi Danta Yoga Studio Bandung dan subjudul yang menegaskan fokus perbaikan pengalaman pengguna. Slide juga memuat pertanyaan pemantik. Mengapa aplikasi yang sudah berjalan lancar masih membuat pengguna bingung saat memakainya? |
| 2 | **Arah Redesign.**  Menjelaskan arah Elevate dan alasannya. Data baseline Maze lama menunjukkan rata-rata skor 4,84 dari 5 dan keberhasilan 100 persen, tetapi pencarian kuota kelas masih menyisakan hambatan besar, dengan salah klik 47,1 persen dan durasi 98,7 detik. Slide juga menampilkan tiga predisposition awal, yaitu mempertahankan alur inti, memperjelas istilah kuota dan navigasi, serta meningkatkan daya tarik visual dalam palet warna pink merek. |
| 3 | **Ringkasan Design Research dan Insight Utama.**  Menjelaskan hasil evaluasi ulang desain lama terhadap 8 partisipan (6 mahasiswa dan 2 ibu rumah tangga). Skor SUS baseline 77,8, tetapi belum merata karena 3 partisipan masih di bawah batas 68. Temuan utama menunjukkan 87,5 persen partisipan salah mengartikan kuota sebagai batas peserta. Pencarian kuota memakan 43,8 detik dengan salah klik 32,8 persen. Skor Inovatif Design hanya 4,0 dari 7. Ada dead-end saat mendaftar kelas, dan 62,5 persen responden tidak tahu nasib tiketnya saat membatalkan jadwal. |
| 4 | **Value/Be-Goals dan Design Opportunities.**   Menjelaskan tujuan pengalaman pengguna, yaitu pengguna merasa percaya diri, tenang, memegang kendali, dan nyaman kembali memakai aplikasi secara mandiri tanpa bergantung pada admin. Tiga design opportunity prioritas ada pada jalur navigasi, kejelasan istilah dan petunjuk kontekstual, serta kualitas visual yang lebih hidup. |
| 5 | **Eksplorasi, Uji Konsep, dan Penyempurnaan Konsep.**  Menjelaskan perjalanan menyaring sepuluh ide dengan metode 10+10 menjadi tiga konsep terpilih, yaitu Empat Tab Satu Jalur, Sisa Pertemuan Dijelaskan di Tempat, dan Pink Bertingkat. Ketiganya kemudian disempurnakan lewat uji konsep ke 8 partisipan. Keputusan berbasis data yang ditampilkan adalah mengubah navigasi bawah menjadi 5 tab agar Riwayat berdiri sendiri. Keputusan lain adalah mengunci istilah final Tiket Kelas yang terpisah dari Sisa tempat setelah dipahami mandiri oleh 87,5 persen responden. Latar polkadot juga dihapus karena mengganggu keterbacaan. |
| 6 | **Batasan dan Ruang Lingkup Realistis.**  Menjelaskan batasan bisnis, teknis, dan desain agar hasil redesain realistis diterapkan di Danta Yoga Studio Bandung. Penyesuaian pentingnya adalah mempertahankan sistem paket pertemuan, aturan batal H-2 pukul 11.00, serta metode pembayaran QRIS dan Virtual Account. Tombol pesan ulang diubah menjadi filter kelas karena jadwal masih diatur manual. Standar aksesibilitas dikunci dengan target sentuh minimal 48 dp dan kontras minimal 4,5 banding 1. Fitur prioritas yang masuk ke prototipe juga dirangkum. |
| 7 | **Prototype Before-After Beranda, Navigasi, dan Daftar Kelas.**  Menampilkan perbandingan langsung layar lama dan prototipe baru pada alur utama pemesanan kelas. Beranda yang dulu berisi banner merah-hitam dan teks Lorem ipsum kini memakai kartu hero deep rose berisi info Tiket Kelas. Menu atas berubah menjadi bottom navigation 5 tab. Detail Kelas mendapat foto studio dan akordeon ketentuan tanpa tombol yang menutupi teks. Ada juga halaman penuh konfirmasi pendaftaran baru. |
| 8 | **Prototype Before-After Jadwal, Riwayat, dan Top Up.**  Menampilkan perbandingan layar lama dan prototipe baru pada fitur pengelolaan jadwal dan transaksi. Di dalamnya ada empty state berilustrasi pada Jadwal Saya, halaman Riwayatmu yang dibagi menjadi tab Kelas Diikuti dengan tombol Pesan Lagi dan tab Pembelian Tiket dengan bukti QRIS, serta penyempurnaan alur top-up lama lewat perbaikan label bank dan bottom sheet interaktif untuk unduh QR maupun status pembayaran. |
| 9 | **Hasil Pengujian Prototype pada SUS dan Metrik Maze.**  Menjelaskan hasil validasi prototipe hi-fi terhadap 8 partisipan baru dengan baseline Project 03 (n=8). Angka yang ditampilkan sebagai berikut. SUS naik dari 77,8 menjadi **86,9** (Good menjadi Excellent, 7/8 Excellent, 1/8 Poor). Success rate **100%** di semua task (0 drop-off/give-up), dan T2 Daftar Kelas naik dari 87,5% menjadi 100%. Rata-rata opinion scale naik dari 4,67 menjadi **4,90**. Durasi T6 Batal Kelas turun dari 42,0 menjadi **19,4 detik**. Misclick T4 Top-up turun dari 35,5% menjadi **23,4%**. Slide juga memuat catatan jujur. T3 Riwayat (naik dari 24,1% menjadi 50,6%, durasi naik dari 30,1 menjadi 56,8 dtk) dan T2 Daftar Kelas (naik dari 31,3% menjadi 46,7%, durasi naik dari 25,7 menjadi 32,7 dtk) belum membaik pada efisiensi. T1 durasi naik (dari 12,3 menjadi 17,8 dtk). T5 belum sebanding karena mencakup onboarding/login (33,2 dtk, 37,3% misclick, semuanya sebelum Beranda). |
| 10 | **Hasil Pengujian Tambahan dan Sesi Banding Desain.**  Menampilkan bukti dari instrumen pendukung. Comprehension check menunjukkan "Tiket Kelas" 4/8 tepat (0/8 salah arti kapasitas), "Sisa tempat: X orang" 6/8 tepat, dan nasib tiket setelah batal 4/8 tepat. Target 85% belum tercapai. Semantic differential menunjukkan pragmatik 6,12-6,62 (baseline 5,9-6,3), hedonik 5,62-6,50 (baseline 4,0-5,5), Inovatif Design naik dari 4,0 menjadi 5,62, dan Ketertarikan naik dari 5,1 menjadi 6,50. Sesi Banding Desain menunjukkan 39/40 pilihan layar memilih prototipe baru (Jadwal Saya 7/8, P02 "Sama saja"), dengan reaksi seperti "lebih mature... sesuai tema yoga" (P05) dan "gampang ditebak... lebih visual" (P07). |
| 11 | **Strategi Social Value, Technology, dan Enterprise.**  Menjelaskan dampak dan kelayakan solusi dari tiga sisi. Social Value mencakup pengalaman yang inklusif dan ramah lintas usia agar pengguna dapat bertransaksi mandiri (2 ibu rumah tangga memberi SUS 100 dan 7/8 partisipan Excellent). Technology mencakup prototipe hi-fi tanpa backend yang lolos 100% task tanpa dead-end dan siap dilanjutkan bertahap ke integrasi backend. Enterprise mencakup peningkatan penerimaan pengguna (SUS +9,1 poin, 39/40 pilihan layar baru), kemudahan pesan ulang instruktur, dan berkurangnya beban tanya jawab admin studio. |
| 12 | **Kesimpulan dan Rekomendasi Lanjutan.**  Merangkum bahwa redesain berhasil menjaga alur inti (success 100%, SUS 86,9) dan mencapai target visual-hedonik (Inovatif Design 5,62, Ketertarikan 6,50). Namun target misclick/durasi T5 belum terpenuhi karena onboarding, comprehension ≥85% belum tercapai (Tiket Kelas 50%, Sisa tempat 75%, nasib tiket 50%), dan syarat tanpa partisipan di bawah 68 belum terpenuhi (P08 65). Rekomendasi lanjutan mencakup melanjutkan alur inti dan visual, revisi kecil navigasi/Riwayat-Daftar Kelas, microcopy istilah dan dialog batal, responsif tablet, perbaikan instrumen T5 dengan memisahkan onboarding, validasi ke segmen remaja 16-18 tahun, serta penyiapan pengembangan jangka panjang seperti sinkronisasi kursi real-time dan panel admin. |
| 13 | **Perkenalan Tim.**  Menampilkan perkenalan kelompok Kulit Ayam Slebew, lengkap dengan profil singkat dan peran utama Rifky Muhammad Prayudhi, Muhamad Naufal Nabillansyah, Joanne Agnesia Nempung, dan Aruna Jannu Rezasyah selama pengerjaan proyek. |
| 14 | **Penutup.**  Menampilkan ucapan terima kasih, tautan prototipe Figma dan ringkasan data Project 12, lalu membuka sesi tanya jawab. |

**Tautan/lampiran Slide Deck final (format PDF):**

Link Slide Persentasi: <https://canva.link/i5hxa0bd05iwhcd>

**Tautan Video Pitch-Deck (YouTube unlisted/Google Drive/lainnya):**

Link Video: <https://drive.google.com/drive/folders/140B_M8RFJJ4c-vmeH9NL1TRo09sgpK0t?usp=sharing>

### Aktivitas/Kontribusi Masing-masing Anggota

|  |  |  |  |
| --- | --- | --- | --- |
| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| 103022400003 | Rifky Muhammad Prayudhi | Draft Pitch Deck | 25% |
| 103022400073 | Muhamad Naufal Nabillansyah | Hasil pengukuran, perbandingan, dan hasil ukuran tambahan | 25% |
| 103022430015 | Aruna Jannu Rezasyah | Prototype Test Report dan Prosedur Pengujian | 25% |
| 103022400114 | Joanne Agnesia Nempung | Relevansi Temuan dan rekomendasi | 25% |
