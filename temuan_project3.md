# TEMUAN PROJECT 03 — Design Research Report: Danta Yoga Studio

> File ini berisi seluruh temuan dari Design Research untuk mengisi bagian **Temuan (Findings)** dan **Lampiran** pada Project 03. Data bersumber dari usability testing via Maze (6 partisipan), wawancara semi-terstruktur, kuesioner SUS + semantic differential, dan transkrip think-aloud.

---

## KONTEKS PROYEK

### Predisposition Statements (dari Project 01)
- **PD1:** Fungsi inti Danta Yoga (daftar kelas, top-up, pembatalan) sudah mudah digunakan → redesain fokus meningkatkan kualitas pengalaman, bukan mengubah alur utama.
- **PD2:** Istilah "kuota" ambigu dan menu terlalu banyak → perlu perjelas terminologi dan sederhanakan navigasi.
- **PD3:** Tampilan visual lebih menarik, konsisten, dan responsif → tingkatkan hedonic quality dalam palet pink brand.

### Problem Framing (dari Project 02)
- **PF1:** Terminologi "kuota" membingungkan pengguna baru
- **PF2:** Navigasi awal sulit, login/sign up tidak di posisi lazim, menu atas terlalu banyak
- **PF3:** Akses ke Jadwal Saya, riwayat, dan kuota tersebar
- **PF4:** Tampilan visual kurang berkesan, belum membuat pengguna ingin kembali

---

## DATA KUANTITATIF

### Hasil Maze Usability Testing (6 Partisipan)

| Task | Task Name | Success Rate | Drop-off | Misclick Rate | Avg Duration | Opinion Avg Score |
|------|-----------|-------------|----------|---------------|-------------|-------------------|
| T1 | Mengecek Jadwal Kelas yang Sudah Dibooking/Didaftar | 100% | 0% | 22.7% | 12.4s | 5.0 (100% rated 5) |
| T2 | Mendaftar atau Booking Kelas Yoga | 83.3% | 16.7% | 20.0% | 21.7s | 4.2 (17% rated 1, 17% rated 4, 67% rated 5) |
| T3 | Mengecek Riwayat Transaksi Top-up | 100% | 0% | 22.2% | 34.5s | 4.8 (17% rated 4, 83% rated 5) |
| T4 | Melakukan Top-up atau Pembelian Kuota | 100% | 0% | 38.5% | 31.7s | 5.0 (100% rated 5) |
| T5 | Melihat Kuota Kelas yang Dimiliki | 100% | 0% | 35.7% | 42.2s | 4.7 (33% rated 4, 67% rated 5) |
| T6 | Melakukan Pembatalan Kelas | 100% | 0% | 27.1% | 48.3s | 4.5 (17% rated 3, 17% rated 4, 67% rated 5) |

**Rata-rata Opinion Scale (6 tasks):** (5.0 + 4.2 + 4.8 + 5.0 + 4.7 + 4.5) / 6 = **4.70 / 5**

### Perbandingan dengan Baseline Maze (Project 01)

| Task | Baseline (Project 01) | Riset Ini (Project 03) | Selisih | Catatan |
|------|----------------------|----------------------|---------|---------|
| Melihat Kuota Kelas | 4.6 (n=10), misclick 47.1%, 98.7s | 4.7 (n=6), misclick 35.7%, 42.2s | +0.1 | Membaik: misclick turun 11.4%, waktu turun 56.5s |
| Melakukan Top-up | 5.0 (n=8), misclick 32.4%, 52.7s | 5.0 (n=6), misclick 38.5%, 31.7s | 0 | Stabil: skor tetap sempurna, waktu turun tapi misclick naik sedikit |
| Mengecek Riwayat Transaksi | 4.9 (n=8), misclick 25.6%, 56.6s | 4.8 (n=6), misclick 22.2%, 34.5s | -0.1 | Stabil: perbaikan minor di misclick dan waktu |
| Mendaftar Kelas Yoga | 5.0 (n=7), misclick 21.4%, 47.6s | 4.2 (n=6), misclick 20.0%, 21.7s | **-0.8** | ⚠️ **Drop signifikan**: 1 partisipan memberi skor 1 (prototype error), success rate turun ke 83.3% |
| Mengecek Jadwal Kelas Dibooking | 4.7 (n=7), misclick 34.2%, 35.8s | 5.0 (n=6), misclick 22.7%, 12.4s | +0.3 | Membaik: skor naik ke sempurna, misclick dan waktu turun drastis |
| Melakukan Pembatalan | 4.9 (n=7), misclick 15.9%, 56.2s | 4.5 (n=6), misclick 27.1%, 48.3s | **-0.4** | Menurun: misclick naik, 1 partisipan beri skor 3 |

**Temuan Kritis:**
- Task **Mendaftar Kelas Yoga** adalah satu-satunya task dengan **success rate < 100%** (83.3%) dan **drop-off 16.7%** → P3 (Ibu Rumah Tangga) gagal menyelesaikan task ini dan memberi skor 1 karena tidak menemukan tombol eksekusi/daftar di prototype.
- Task **Pembatalan Kelas** mengalami penurunan 0.4 poin, dengan partisipan menyatakan tidak tahu apakah kuota dikembalikan atau hangus.

---

### Hasil Kuesioner SUS (6 Partisipan)

#### Data SUS Mentah (Skala 1-5: 1=Sangat Tidak Setuju, 5=Sangat Setuju)

| # | Pernyataan SUS | P1 | P2 | P3 | P4 | P5 | P6 |
|---|---------------|----|----|----|----|----|----|
| 1 | Saya rasa saya akan sering menggunakan aplikasi ini | 3 | 3 | 5 | 3 | 5 | 4 |
| 2 | Saya merasa aplikasi ini terlalu rumit tanpa perlu | 1 | 1 | 2 | 2 | 5 | 3 |
| 3 | Saya merasa aplikasi ini mudah digunakan | 5 | 4 | 5 | 4 | 5 | 4 |
| 4 | Saya rasa saya membutuhkan bantuan orang yang paham teknis | 1 | 2 | 1 | 1 | 5 | 4 |
| 5 | Saya merasa berbagai fitur terpadu dengan baik | 5 | 4 | 4 | 4 | 5 | 4 |
| 6 | Saya merasa ada terlalu banyak ketidakkonsistenan | 1 | 4 | 2 | 2 | 1 | 2 |
| 7 | Saya membayangkan kebanyakan orang akan cepat belajar | 5 | 3 | 5 | 2 | 5 | 3 |
| 8 | Saya merasa aplikasi ini sangat merepotkan | 1 | 2 | 1 | 3 | 1 | 2 |
| 9 | Saya merasa sangat percaya diri saat memakai | 5 | 4 | 5 | 5 | 4 | 5 |
| 10 | Saya perlu mempelajari banyak hal sebelum bisa mulai | 1 | 2 | 1 | 1 | 4 | 2 |

#### Perhitungan Skor SUS per Partisipan

Rumus SUS: Item ganjil = (skor - 1), Item genap = (5 - skor), Total × 2.5

**P1 (Mahasiswa):**
- Ganjil: (3-1)+(5-1)+(5-1)+(5-1)+(5-1) = 2+4+4+4+4 = 18
- Genap: (5-1)+(5-1)+(5-1)+(5-1)+(5-1) = 4+4+4+4+4 = 20
- SUS = (18+20) × 2.5 = **95.0**

**P2 (Ibu Rumah Tangga):**
- Ganjil: (3-1)+(4-1)+(4-1)+(3-1)+(4-1) = 2+3+3+2+3 = 13
- Genap: (5-1)+(5-2)+(5-4)+(5-2)+(5-2) = 4+3+1+3+3 = 14
- SUS = (13+14) × 2.5 = **67.5**

**P3 (Ibu Rumah Tangga):**
- Ganjil: (5-1)+(5-1)+(4-1)+(5-1)+(5-1) = 4+4+3+4+4 = 19
- Genap: (5-2)+(5-1)+(5-2)+(5-1)+(5-1) = 3+4+3+4+4 = 18
- SUS = (19+18) × 2.5 = **92.5**

**P4 (Mahasiswa):**
- Ganjil: (3-1)+(4-1)+(4-1)+(2-1)+(5-1) = 2+3+3+1+4 = 13
- Genap: (5-2)+(5-1)+(5-2)+(5-3)+(5-1) = 3+4+3+2+4 = 16
- SUS = (13+16) × 2.5 = **72.5**

**P5 (Mahasiswa):**
- Ganjil: (5-1)+(5-1)+(5-1)+(5-1)+(4-1) = 4+4+4+4+3 = 19
- Genap: (5-5)+(5-5)+(5-1)+(5-1)+(5-4) = 0+0+4+4+1 = 9
- SUS = (19+9) × 2.5 = **70.0**

**P6 (Mahasiswa):**
- Ganjil: (4-1)+(4-1)+(4-1)+(3-1)+(5-1) = 3+3+3+2+4 = 15
- Genap: (5-3)+(5-4)+(5-2)+(5-2)+(5-2) = 2+1+3+3+3 = 12
- SUS = (15+12) × 2.5 = **67.5**

#### Ringkasan Skor SUS

| Partisipan | Profil | SUS Score | Kategori |
|------------|--------|-----------|----------|
| P1 | Mahasiswa | 95.0 | Excellent (A+) |
| P2 | Ibu Rumah Tangga | 67.5 | OK (C) – di bawah patokan 68 |
| P3 | Ibu Rumah Tangga | 92.5 | Excellent (A) |
| P4 | Mahasiswa | 72.5 | Good (B-) |
| P5 | Mahasiswa | 70.0 | Good (C+) |
| P6 | Mahasiswa | 67.5 | OK (C) – di bawah patokan 68 |

**Rata-rata SUS: (95.0 + 67.5 + 92.5 + 72.5 + 70.0 + 67.5) / 6 = 77.5**

- Rata-rata SUS **77.5** berada **di atas** patokan 68 (kategori **Good/B-**).
- Namun, **2 dari 6 partisipan** (P2, P6) berada tepat di bawah 68, menunjukkan bahwa sebagian pengguna masih menemui hambatan.
- Rentang skor cukup lebar (67.5–95.0), mengindikasikan **pengalaman yang tidak merata** antar pengguna.

**Catatan Anomali P5:** P5 memberikan skor 5 untuk hampir semua item termasuk item negatif (item 2, 4, 10), yang menunjukkan kemungkinan acquiescence bias (kecenderungan menjawab setuju untuk semua pernyataan tanpa membaca dengan cermat). Skor SUS P5 menjadi 70.0 yang sebenarnya relatif rendah meskipun dia mengklaim semua mudah.

---

### Hasil Semantic Differential (Skala 1-7)

| Dimensi | P1 | P2 | P3 | P4 | P5 | P6 | Rata-rata |
|---------|----|----|----|----|----|----|-----------|
| Kerumitan (1=Rumit, 7=Sederhana) | 7 | 6 | 6 | 3 | 6 | 6 | **5.7** |
| Kejelasan (1=Tidak Jelas, 7=Jelas) | 7 | 6 | 6 | 5 | 7 | 5 | **6.0** |
| Kepraktisan (1=Tidak Praktis, 7=Praktis) | 7 | 6 | 6 | 5 | 6 | 6 | **6.0** |
| Prediktif (1=Tidak Prediktif, 7=Prediktif) | 7 | 5 | 6 | 7 | 6 | 6 | **6.2** |
| Ketertarikan (1=Membosankan, 7=Menarik) | 7 | 4 | 7 | 1 | 7 | 6 | **5.3** |
| Kesan (1=Biasa, 7=Berkesan) | 7 | 3 | 7 | 3 | 6 | 7 | **5.5** |
| Inovatif Design (1=Tidak Inovatif, 7=Inovatif) | 4 | 2 | 4 | 1 | 6 | 6 | **3.8** |
| Perasaan saat Memakai (1=Tidak Nyaman, 7=Nyaman) | 7 | 4 | 7 | 3 | 7 | 6 | **5.7** |
| Tampilan (1=Buruk, 7=Bagus) | 7 | 4 | 7 | 4 | 7 | 6 | **5.8** |
| Keseluruhan (1=Buruk, 7=Bagus) | 7 | 5 | 7 | 4 | 7 | 6 | **6.0** |

**Temuan Hedonic Quality:**
- **Inovatif Design** mendapat skor terendah: **3.8/7** — menunjukkan bahwa tampilan dianggap kurang inovatif/segar.
- **Ketertarikan** dan **Kesan** juga relatif rendah (5.3 dan 5.5) dibanding dimensi pragmatik.
- **P4 (Mahasiswa)** memberikan skor paling rendah secara konsisten untuk dimensi visual/hedonic (Ketertarikan=1, Inovatif=1, Kesan=3), mengkonfirmasi bahwa segmen melek digital menuntut standar visual yang lebih tinggi.
- **Dimensi Pragmatik** (Kejelasan, Kepraktisan, Prediktif) secara umum lebih tinggi (6.0+), mengonfirmasi bahwa fungsionalitas dasar sudah baik namun aspek hedonic perlu ditingkatkan → **mendukung arah Elevate**.

---

### Jawaban Pertanyaan Terbuka Kuesioner

| Partisipan | Arti "Kuota" menurut Mereka | Task Tersulit | Alasan Sulit | Kuota Setelah Batal? | Yakin Batal Berhasil? (1-5) | Tenang Saat Bayar? (1-5) | Nyaman Baca Teks? (1-5) |
|------------|---------------------------|---------------|--------------|---------------------|---------------------------|-------------------------|------------------------|
| P1 (Mahasiswa) | Batas jumlah peserta dalam satu kelas | Tidak ada | - | Kembali ke saya | 5 | 5 | 5 |
| P2 (IRT) | Batas jumlah peserta dalam satu kelas | Menemukan riwayat top-up | Bingung cari kemana | Kembali ke saya | 4 | 3 | 5 |
| P3 (IRT) | Jumlah pertemuan yang masih bisa saya ikuti | Mendaftar kelas | Tidak ada tombol eksekusi | Kembali ke saya | 3 | 5 | 5 |
| P4 (Mahasiswa) | Batas jumlah peserta dalam satu kelas | Tidak ada | - | Tidak tahu, aplikasi tidak menjelaskan | 3 | 2 | 3 |
| P5 (Mahasiswa) | Batas jumlah peserta dalam satu kelas | Tidak ada | - | Hangus | 5 | 4 | 5 |
| P6 (Mahasiswa) | Batas jumlah peserta dalam satu kelas | Menemukan jadwal kelas | Belum ada | Hangus | 4 | 5 | 4 |

**Temuan kritis tentang istilah "Kuota":**
- **5 dari 6 partisipan (83.3%)** mengartikan "kuota" sebagai **"batas jumlah peserta dalam satu kelas"** — BUKAN arti yang dimaksud (jatah pertemuan milik user).
- Hanya **1 partisipan (P3)** yang memahami arti sebenarnya: "jumlah pertemuan yang masih bisa saya ikuti."
- Ini **sangat kuat memvalidasi Predisposition 2** bahwa istilah "kuota" ambigu.

**Temuan tentang konsekuensi pembatalan:**
- 3 partisipan menjawab "kembali ke saya" (kuota dikembalikan)
- 2 partisipan menjawab "hangus"
- 1 partisipan menjawab "tidak tahu, aplikasi tidak menjelaskan"
- → Tidak ada konsensus tentang apa yang terjadi pada kuota setelah pembatalan → **feedback sistem tidak memadai**.

**Saran perbaikan (1 hal yang ingin diubah):**
| Partisipan | Saran | Kesan Warna & Tampilan |
|------------|-------|----------------------|
| P1 | HP-nya kekecilan (terkait ukuran prototype) | "Bagus tapi terlalu polos" |
| P2 | Cukup repot kalau harus tekan tombol di atas buat pindah-pindah | "Terlalu banyak teks" |
| P3 | Fitur top up yang ada di profil dengan yang ada di tombol bawahnya redundant | "Bagus, informatif" |
| P4 | Ku bakal nyari desainer untuk membikin penampakan aplikasi ini lebih menarik | "Terlalu membosankan — cari UI design yang cocok buat target audience tapi tetap bagus" |
| P5 | Tidak ada | "Warnanya adem" |
| P6 | Belum ada | "Bagus" |

---

## OBSERVATION STATEMENTS

### Predisposition 1: Fungsi inti sudah mudah digunakan, redesain fokus meningkatkan kualitas pengalaman

| No. | Observation Statement | Sumber Data |
|-----|----------------------|-------------|
| 1.1 | Ketika diminta melakukan top-up kuota kelas, seluruh 6 partisipan berhasil menyelesaikan task dengan success rate 100% dan skor opinion 5.0/5 (100% rated 5), yang mengindikasikan bahwa alur transaksi finansial sudah sangat intuitif dan tidak memerlukan perubahan mendasar. | Maze Data (Task 4) |
| 1.2 | Ketika diminta mengecek jadwal kelas yang sudah dibooking, seluruh partisipan menyelesaikan task dalam waktu rata-rata 12.4 detik dengan skor 5.0/5, yang mengindikasikan bahwa alur ini adalah yang paling efisien dan menjadi benchmark untuk fitur lain. | Maze Data (Task 1) |
| 1.3 | Ketika diminta mengecek riwayat transaksi, seluruh partisipan berhasil (100%) dengan skor 4.8/5, namun P2 menyatakan "saya bingung cari kemana" untuk menemukan riwayat top-up, yang mengindikasikan bahwa meskipun task berhasil, navigasinya masih bisa lebih intuitif. | Maze Data (Task 3), Kuesioner P2 |
| 1.4 | Ketika diminta mendaftar kelas yoga, P3 (Ibu Rumah Tangga) gagal menyelesaikan task dan menyatakan "Tidak ada tombol eksekusi" setelah klik tombol daftar, yang mengindikasikan adanya masalah prototype (block/dead-end) bukan masalah pemahaman alur — namun ini satu-satunya task dengan success rate < 100% (83.3%). | Maze Data (Task 2), Transkrip P3, Kuesioner P3 |
| 1.5 | Ketika P3 mencoba mendaftar kelas di Maze, ia meng-klik tombol "Daftar" tetapi halaman setelahnya tidak memiliki elemen interaktif ("Tapi di bawahnya abis. Enggak ada apa-apa. Enggak ada klik."), sehingga ia abandon task dan memberi skor 1 yang menurunkan rata-rata task ini ke 4.2, yang mengindikasikan bahwa masalah ini bersifat teknis pada prototype, bukan pada konsep alur pendaftaran. | Transkrip Think-aloud P3 (Maze) |
| 1.6 | Ketika mengisi kuesioner SUS, rata-rata skor SUS dari 6 partisipan adalah 77.5 (di atas patokan 68), namun dengan rentang lebar 67.5–95.0, yang mengindikasikan bahwa pengalaman penggunaan tidak merata — partisipan tertentu (P2, P6) masih menemui hambatan yang cukup untuk menjatuhkan skor mereka di bawah 68. | Kuesioner SUS |
| 1.7 | Ketika diminta menilai aplikasi secara keseluruhan pada semantic differential, dimensi pragmatik (Kejelasan=6.0, Kepraktisan=6.0, Prediktif=6.2) mendapat skor konsisten tinggi, yang mengindikasikan bahwa fungsionalitas dasar aplikasi sudah dipercaya dan dipahami oleh pengguna — mendukung keputusan bahwa redesain tidak perlu mengubah alur utama. | Kuesioner Semantic Differential |

### Predisposition 2: Istilah "kuota" ambigu dan menu terlalu banyak — perlu perjelas terminologi dan sederhanakan navigasi

| No. | Observation Statement | Sumber Data |
|-----|----------------------|-------------|
| 2.1 | Ketika ditanya "Kalau dengar kata 'kuota kelas', menurut Kakak artinya apa?", 5 dari 6 partisipan (83.3%) menjawab "batas jumlah peserta dalam satu kelas", bukan jatah pertemuan milik pengguna, yang mengindikasikan bahwa istilah "kuota" secara konsisten disalahartikan oleh mayoritas pengguna. | Kuesioner (semua partisipan) |
| 2.2 | Ketika diminta mencari kuota kelas di Maze, P1 awalnya menyatakan "Kuota di aplikasi ini, batas jumlah. Oh, atau ini nggak sih?" lalu baru kemudian menyadari bahwa "jumlah pertemuan yang masih bisa saya ikuti", yang mengindikasikan bahwa pemahaman istilah membutuhkan proses tebak-menebak yang seharusnya tidak perlu terjadi. | Transkrip P1 (Maze/Wawancara Akhiran) |
| 2.3 | Ketika diwawancarai setelah sesi, P1 menyatakan kesan awal "kuota" sebagai "batas peserta — misalnya kuota 32, berarti batasnya sampai 32 dong", namun setelah diberi penjelasan baru memahami bahwa "kuotanya tinggal berapa ya, berarti itu jumlah kelas yang masih bisa diikutin gitu", yang mengindikasikan bahwa istilah tersebut hanya dipahami setelah edukasi/penjelasan, bukan secara mandiri. | Transkrip Wawancara Akhiran P1 |
| 2.4 | Ketika P3 (Ibu Rumah Tangga) ditanya di wawancara pembuka tentang arti "kuota kelas", ia menjawab "Pembatasan jumlah aplikan yang ikut, yang boleh ikut", yang mengindikasikan bahwa bahkan partisipan yang familiar dengan aplikasi booking pun salah mengartikan istilah ini. | Transkrip Think-aloud P3 (Wawancara) |
| 2.5 | Ketika P5 (Mahasiswa) ditanya arti "kuota kelas", ia menjawab "batas member untuk kelas", yang mengindikasikan bahwa mahasiswa dengan literasi digital tinggi pun tidak terlepas dari salah interpretasi istilah ini. | Transkrip P5 |
| 2.6 | Ketika P6 (Mahasiswa) ditanya arti "kuota kelas", ia menjawab dengan bercanda "Kota yang berkelas? Berkelas", yang mengindikasikan bahwa istilah ini bahkan tidak langsung terpahami secara serius oleh pengguna muda — istilah tersebut tidak mengarahkan ke arti yang dimaksud. | Transkrip P6 |
| 2.7 | Ketika diminta menemukan kuota kelas (Task 5), task ini memiliki misclick rate 35.7% dan waktu rata-rata 42.2 detik — salah satu yang tertinggi dan terlama di antara semua task, yang mengindikasikan bahwa meskipun success rate 100%, pengguna harus mencari-cari di beberapa tempat sebelum menemukan informasi kuota. | Maze Data (Task 5) |
| 2.8 | Ketika P2 (Ibu Rumah Tangga) menyebutkan task tersulit adalah "menemukan riwayat top-up" karena "saya bingung cari kemana", dan juga menyarankan perbaikan bahwa "cukup repot kalau harus tekan tombol yang di atas buat pindah-pindah", yang mengindikasikan bahwa navigasi atas (navigation drawer) tidak sesuai mental model pengguna dari segmen utama (ibu rumah tangga). | Kuesioner P2 |
| 2.9 | Ketika P3 menyarankan bahwa "Fitur top up yang ada di profil dengan yang ada di tombol bawahnya redundant", yang mengindikasikan bahwa fitur yang sama tersedia di dua tempat berbeda dan membuat informasi architecture membingungkan — pengguna mengharapkan satu jalur yang konsisten. | Kuesioner P3 |

### Predisposition 3: Tampilan visual lebih menarik, konsisten, dan responsif — tingkatkan hedonic quality

| No. | Observation Statement | Sumber Data |
|-----|----------------------|-------------|
| 3.1 | Ketika diminta menilai dimensi "Inovatif Design" pada semantic differential, rata-rata skor hanya 3.8/7 (terendah dari seluruh dimensi), dengan P4 memberi 1/7 dan P2 memberi 2/7, yang mengindikasikan bahwa tampilan aplikasi dianggap tidak inovatif/tidak segar oleh pengguna. | Kuesioner Semantic Differential |
| 3.2 | Ketika diminta menilai "Ketertarikan" (membosankan–menarik), P4 memberi skor 1/7 dan berkomentar "Terlalu membosankan — cari UI design yang cocok buat target audience tapi tetap bagus", yang mengindikasikan bahwa setidaknya segmen mahasiswa melek digital merasa tampilan saat ini gagal menarik perhatian mereka. | Kuesioner P4, Semantic Differential |
| 3.3 | Ketika P1 mengomentari tampilan dalam wawancara akhir, ia menyatakan "Bagus, tapi terlalu polos menurut aku" dan menyarankan "harusnya ada tampilan yang kayak logo-logo apa gitu, warna-warna apa", yang mengindikasikan bahwa pengguna merasa layout terlalu minimalis dan membutuhkan elemen visual tambahan seperti ilustrasi atau variasi warna. | Transkrip Wawancara Akhiran P1 |
| 3.4 | Ketika P1 memberikan komentar penutup, ia menyatakan "Kurang berwarna aja", yang mengindikasikan bahwa palet pink monokrom terasa terlalu monoton dan membutuhkan variasi tone/aksen warna. | Transkrip Wawancara Akhiran P1 |
| 3.5 | Ketika P5 diminta mengomentari warna dan tampilan, ia menyatakan "Warnanya adem" dan memberi skor Ketertarikan 7/7, yang mengindikasikan bahwa warna pink sebagai identitas brand tidak perlu diubah tetapi diapresiasi sebagai "adem" — redesain bisa menambahkan variasi tone tanpa menghilangkan kesan ini. | Kuesioner P5, Transkrip P5 |
| 3.6 | Ketika P2 memberikan kesan tampilan, ia menyatakan "terlalu banyak teks", yang mengindikasikan bahwa hierarki tipografi kurang baik — konten yang terlalu banyak teks tanpa visual pendukung membuat halaman terasa berat. | Kuesioner P2 |
| 3.7 | Ketika P4 menyarankan satu hal yang ingin diubah, ia menyatakan "Ku bakal nyari desainer untuk membikin penampakan aplikasi ini lebih menarik", yang mengindikasikan bahwa ekspektasi visual mahasiswa melek digital belum terpenuhi dan ini berdampak pada kesan keseluruhan. | Kuesioner P4 |
| 3.8 | Ketika seluruh partisipan menilai dimensi pragmatik (rata-rata 6.0–6.2/7) namun dimensi hedonic lebih rendah (Ketertarikan=5.3, Kesan=5.5, Inovatif=3.8), gap ini mengindikasikan bahwa aplikasi dianggap "berfungsi dengan baik" tetapi belum "menyenangkan untuk dipakai" — persis sesuai hipotesis Elevate. | Kuesioner Semantic Differential |

### Emergent Findings (Tidak ter-map ke Predisposition manapun)

| No. | Observation Statement | Sumber Data |
|-----|----------------------|-------------|
| E.1 | Ketika diminta menilai apa yang terjadi pada kuota setelah pembatalan kelas, partisipan terbagi tiga: 3 menjawab "kembali ke saya", 2 menjawab "hangus", dan 1 menjawab "tidak tahu, aplikasi tidak menjelaskan", yang mengindikasikan bahwa sistem tidak memberikan feedback eksplisit tentang konsekuensi pembatalan. | Kuesioner (semua partisipan) |
| E.2 | Ketika P4 ditanya seberapa tenang dan yakin saat mengatur kuota dan pembayaran, ia memberi skor hanya 2/5 (terendah), yang mengindikasikan bahwa minimnya informasi konsekuensi membuat pengguna cemas dan tidak percaya diri — berdampak pada be-goal "merasa tenang dan aman saat bertransaksi." | Kuesioner P4 |
| E.3 | Ketika P3 melakukan walkthrough di Maze dan menemukan dead-end pada halaman pendaftaran kelas ("Tapi di bawahnya abis. Enggak ada apa-apa"), ia berulang kali mencoba me-reload dan kembali ke halaman sebelumnya sampai akhirnya abandon task, yang mengindikasikan bahwa prototype Figma memiliki hotspot yang tidak lengkap dan ini membuat 1 dari 6 partisipan memberikan skor 1 — data yang mungkin perlu dikecualikan atau diberi catatan dalam analisis. | Transkrip P3 (Maze) |
| E.4 | Ketika P6 (Mahasiswa) diminta melakukan pembatalan kelas, ia menyatakan "Oh ini batalkan. Aku nyari-nyari kok", yang mengindikasikan bahwa akses ke fitur pembatalan tidak cukup visible dan membutuhkan pencarian di beberapa menu — misclick rate task ini naik dari 15.9% (baseline) ke 27.1%. | Transkrip P6 |

---

## KEY FINDINGS

| Predisposition | Tema Umum / Key Finding |
|----------------|------------------------|
| **PD1: Fungsi inti sudah baik** | **Terkonfirmasi.** Rata-rata SUS 77.5 (di atas 68), semua task utama (top-up, cek jadwal, cek riwayat) mencapai success rate 100% dengan skor opinion 4.5+. Dimensi pragmatik pada semantic differential konsisten tinggi (6.0+). Satu-satunya kegagalan (Task Booking, 83.3%) bersifat teknis pada prototype, bukan pada konsep alur. Redesain memang sebaiknya fokus pada kualitas pengalaman, bukan mengubah alur utama. |
| **PD2: Istilah "kuota" ambigu & navigasi membingungkan** | **Terkonfirmasi kuat.** 83.3% (5/6) partisipan salah mengartikan "kuota" sebagai batas peserta kelas, bukan jatah pertemuan milik pengguna. Task "Melihat Kuota" tetap menjadi salah satu dengan misclick rate dan durasi tertinggi (35.7%, 42.2s). Pengguna IRT (P2) mengeluhkan navigasi atas yang repot dan lebih mengharapkan navigasi bawah yang familiar. Redundansi fitur top-up di dua lokasi (profil dan tombol bawah) membingungkan. |
| **PD3: Tampilan visual kurang menarik** | **Terkonfirmasi.** Skor "Inovatif Design" paling rendah (3.8/7). P4 memberi skor 1/7 untuk Ketertarikan dan menyebut tampilan "terlalu membosankan." P1 menyebut "terlalu polos" dan "kurang berwarna." Gap antara dimensi pragmatik (6.0+) dan hedonic (3.8–5.5) mengonfirmasi bahwa aplikasi fungsional tapi belum menyenangkan — sesuai arah Elevate. Namun, P5 menyebut "warnanya adem" → identitas pink tetap diapresiasi, redesain cukup menambah variasi tone, ilustrasi, dan hierarki tipografi. |
| **Emergent: Feedback sistem tidak transparan** | **Temuan baru.** Tidak ada konsensus tentang konsekuensi pembatalan kelas (hangus vs dikembalikan). P4 memberi skor terendah (2/5) untuk rasa tenang saat transaksi. P3 menyatakan "Tidak ada tombol eksekusi." Ini menunjukkan masalah feedback/konfirmasi yang belum teridentifikasi secara eksplisit di predisposition awal namun berdampak langsung pada be-goal "merasa tenang, aman, dan percaya diri." |

---

## KUTIPAN PARTISIPAN

| Partisipan | Kutipan (Quotes) | Key Finding |
|------------|------------------|-------------|
| P1 (Mahasiswa) | "Kuota di aplikasi ini, batas jumlah. Oh, atau ini nggak sih? ... Ya ini, jumlah pertemuan yang masih bisa saya ikuti." | Istilah "kuota" membingungkan — awalnya ditafsirkan sebagai batas peserta, baru kemudian dipahami setelah melihat konteks (PD2) |
| P1 (Mahasiswa) | "Tadi yang kuota itu apa sih kepikirannya? Batas peserta. Ya kan misalnya kuota 32, berarti batasnya sampai 32 dong." | Konfirmasi salah interpretasi "kuota" = kapasitas kelas (PD2) |
| P1 (Mahasiswa) | "Bagus, tapi terlalu polos menurut aku. Harusnya agak, ada tampilan yang kayak logo-logo apa gitu, warna-warna apa." | Tampilan terlalu minimalis, perlu elemen visual tambahan (PD3) |
| P1 (Mahasiswa) | "Kurang berwarna aja." | Palet monokrom terasa monoton (PD3) |
| P2 (IRT) | "Cukup repot kalau harus tekan tombol yang di atas buat pindah-pindah." | Navigasi atas (navigation drawer) tidak sesuai mental model pengguna IRT (PD2) |
| P2 (IRT) | "Terlalu banyak teks." | Hierarki tipografi kurang baik, konten terasa berat (PD3) |
| P3 (IRT) | "Pembatasan jumlah aplikan yang ikut, yang boleh ikut." *(tentang arti "kuota kelas")* | Bahkan pengguna familiar dengan booking salah arti (PD2) |
| P3 (IRT) | "Kalau aplikasinya aja udah kayak bodoh, ya kita nggak percaya lah. Look smart, look kayak bisa dipercaya gitu." | Tampilan mempengaruhi kepercayaan pengguna (PD3) |
| P3 (IRT) | "Tapi di bawahnya abis. Enggak ada apa-apa. Enggak ada klik. ... Ini apaan lah ini. Gak bisa malah nge-refresh terus." | Dead-end pada prototype pendaftaran kelas (Emergent) |
| P3 (IRT) | "Fitur top up yang ada di profil dengan yang ada di tombol bawahnya redundant." | Redundansi fitur membingungkan information architecture (PD2) |
| P4 (Mahasiswa) | "Terlalu membosankan — cari UI design yang cocok buat target audience tapi tetap bagus." | Visual tidak memenuhi ekspektasi segmen melek digital (PD3) |
| P4 (Mahasiswa) | "Tidak tahu, aplikasi tidak menjelaskan." *(tentang kuota setelah pembatalan)* | Feedback pembatalan tidak transparan (Emergent) |
| P5 (Mahasiswa) | "Batas member untuk kelas." *(tentang arti "kuota kelas")* | Mahasiswa literasi digital tinggi pun salah arti (PD2) |
| P5 (Mahasiswa) | "Warnanya adem." | Warna pink brand diapresiasi tapi bukan karena inovatif (PD3) |
| P6 (Mahasiswa) | "Kota yang berkelas? Berkelas." *(tentang arti "kuota kelas")* | Istilah tidak mengarahkan pemahaman sama sekali (PD2) |
| P6 (Mahasiswa) | "Oh ini batalkan. Aku nyari-nyari kok." | Fitur pembatalan kurang visible, perlu pencarian (Emergent) |

---

## PERBANDINGAN TEMUAN RISET DENGAN SKOR BASELINE

### Ringkasan Keterkaitan Temuan Riset dengan Skor Baseline (Project 01)

**1. Skor SUS sebagai baseline baru:**
Project 01 belum memakai SUS, jadi skor SUS rata-rata **77.5** dari riset ini menjadi baseline kuantitatif formal pertama. Dengan skor ini, aplikasi berada di kategori **Good (B-)** namun masih **23 poin di bawah rata-rata Excellent (100)**. Dua partisipan (P2 dan P6) berada di bawah patokan 68, menandakan bahwa pengalaman belum konsisten untuk semua segmen.

**2. Opinion scale task-level:**
Rata-rata opinion scale riset ini (**4.70/5**) sedikit lebih rendah dari baseline Project 01 (**4.84/5**), perbedaan -0.14 poin. Penurunan ini terutama disebabkan oleh Task Mendaftar Kelas (4.2 vs 5.0 baseline) yang dipengaruhi masalah prototype. Bila task tersebut dikecualikan, rata-rata menjadi 4.80/5 — hampir identik dengan baseline.

**3. Konfirmasi masalah yang sama:**
- **Istilah "kuota"** tetap menjadi masalah terbesar — bahkan lebih terkonfirmasi (83.3% salah arti vs temuan kualitatif di Project 01).
- **Melihat Kuota** tetap menjadi task dengan misclick rate dan durasi tinggi (35.7%, 42.2s), meskipun membaik dibanding baseline (47.1%, 98.7s).
- **Navigasi** tetap membingungkan untuk segmen IRT.

**4. Temuan baru yang melengkapi baseline:**
- **Feedback pembatalan** tidak pernah teridentifikasi eksplisit di Project 01, namun riset ini mengungkap bahwa 50% partisipan tidak tahu konsekuensi pembatalan.
- **Gap hedonic vs pragmatic** terkuantifikasi untuk pertama kali lewat semantic differential.
- **Redundansi fitur** (top-up di profil vs tombol bawah) teridentifikasi sebagai masalah information architecture baru.

**5. Tidak ada temuan yang membantah baseline:**
Seluruh temuan memperkuat dan memperdalam baseline, bukan membantahnya. Arah **Elevate** semakin terkonfirmasi karena fungsionalitas dasar sudah kuat (SUS 77.5, success rate 100% untuk 5/6 task) namun aspek hedonic (Inovatif 3.8/7), terminologi, dan feedback sistem masih perlu perbaikan signifikan.

---

## REFERENSI LITERATUR (Untuk Dilengkapi)

| No. | Referensi | Sumber | Relevansi |
|-----|-----------|--------|-----------|
| 1 | Nielsen, J. (1994). Usability Engineering | Academic Press | Framework heuristik usability — terutama H1 (Visibility of System Status) dan H2 (Match Between System and Real World) yang relevan dengan masalah terminologi "kuota" dan feedback pembatalan |
| 2 | Brooke, J. (1996). SUS: A Quick and Dirty Usability Scale | Usability Evaluation in Industry | Dasar perhitungan SUS; patokan skor 68 sebagai threshold "acceptable" |
| 3 | Kurosu, M. & Kashimura, K. (1995). Apparent Usability vs. Inherent Usability | CHI '95 Conference | Hubungan tampilan visual dengan persepsi usability — mendukung temuan P3 ("Look smart, look kayak bisa dipercaya") |
| 4 | Hassenzahl, M. (2004). The Interplay of Beauty, Goodness, and Usability in Interactive Products | Human–Computer Interaction | Konsep pragmatic vs hedonic quality — mendukung gap yang ditemukan di semantic differential |
| 5 | Budiu, R. (2014). Memory Recognition and Recall in User Interfaces | Nielsen Norman Group | Relevansi istilah yang familiar (recognition over recall) — mendukung rekomendasi penggantian "kuota" ke istilah yang lebih dikenal |

---

## CATATAN UNTUK AI SESSION BERIKUTNYA

### Data yang Tersedia
- **6 partisipan** telah diuji (bukan 8 seperti rencana Project 02 — perlu dicatat/dijelaskan alasannya)
- Kode partisipan: P1–P6 (bukan P1–P8)
- P1 dan P5 diuji oleh Naufal, P3 dan P4 oleh Aruna, P5 dan P6 oleh Joanne
- Identitas: P1 = Mahasiswa (bukan IRT seperti rencana), P2 = IRT, P3 = IRT, P4 = Mahasiswa, P5 = Mahasiswa, P6 = Mahasiswa

### Bagian yang Masih Perlu Diisi di Project 03
1. ✅ Observation Statements — sudah lengkap di file ini
2. ✅ Key Findings — sudah lengkap di file ini
3. ✅ Kutipan Partisipan — sudah lengkap di file ini
4. ✅ Perbandingan Baseline — sudah lengkap di file ini
5. ⬜ **Bukti Visual** — perlu foto/screenshot dari sesi (consent partisipan)
6. ⬜ **Literature Review lengkap** — referensi di atas perlu diperluas dengan paper/artikel aktual
7. ⬜ **Kontribusi Anggota** — perlu diisi sesuai pembagian aktual
8. ⬜ **Tools interaksi** — perlu disebutkan (Maze, Figma, Microsoft Teams, dll.)

### Anomali & Catatan Penting
- **P5 mungkin acquiescence bias** — memberi skor 5 untuk semua item SUS termasuk item negatif
- **P3 abandoned Task 2** karena prototype dead-end, bukan karena tidak memahami alur
- **Jumlah partisipan berbeda** dari rencana (6 vs 8) — perlu penjelasan
- **Profil P1 berubah** dari rencana (tertulis Mahasiswa di kuesioner, bukan IRT)
