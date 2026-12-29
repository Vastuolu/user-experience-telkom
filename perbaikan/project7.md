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
| 3 | "Sisa Pertemuan" dipakai sebagai istilah kerja sementara; D23 kemudian menetapkan "Tiket Kelas" | Masih menunggu keputusan tim pada saat pengujian. Konsep harus bisa mengganti label di satu tempat tanpa membongkar tata letak, dan pengujian ini justru menguji kandidat istilahnya. |
| 4 | Pink tetap warna utama, tanpa warna brand baru | PD3-I5 dan komentar P5 ("adem"). Yang ditambah adalah variasi tone, bukan identitas baru. |
| 5 | Tidak menambah fitur di luar O1 sampai O3 | Ruang lingkup Project 05. Konsep yang menambah fitur tidak diuji pada siklus ini. |
| 6 | Semua konsep harus bisa dipahami tanpa penjelasan tambahan | PD2-I2: pemahaman baru tercapai setelah dijelaskan verbal. Konsep yang masih butuh penjelasan dianggap gagal; aturan ini dipakai langsung pada micro-check istilah, sementara penjelasan konsep di Bagian 4 adalah bagian dari stimulus dan tidak pernah menyentuh arti istilah. |
| 7 | Prototipe pada tahap berikutnya harus punya tombol yang benar-benar berfungsi | Kegagalan pada task daftar kelas (success 87,5%, 1 dari 8 drop-off) berasal dari dead-end prototipe, bukan dari salah pengguna. |
| 8 | Angka di sketsa adalah contoh tampilan | Nilai seperti 6 pertemuan atau 16 orang hanya ilustrasi, bukan data pengguna sungguhan. |
| 9 | Data pengujian sebelumnya 8 partisipan (P1-P8), tetapi tanpa segmen remaja | Komposisi aktual 6 mahasiswa dan 2 ibu rumah tangga. Konsep tidak diklaim tervalidasi untuk segmen remaja 16-18 tahun dari data pengujian sebelumnya. |

**Ruang lingkup & environment concept test:** survei mandiri daring (unmoderated, self-administered) lewat Google Form 54 butir isian (55 item auto-number termasuk butir persetujuan; Lampiran 1) yang diisi partisipan pada perangkatnya sendiri, dengan estimasi 20-25 menit. Nomor butir dalam dokumen ini memakai penomoran otomatis Google Form (1-55); penomoran skrip generator (Code.gs) berbeda karena sub-pertanyaan dan baris grid dihitung sebagai item terpisah (pemetaan lengkap di `Gform/PEMETAAN-NOMOR-BUTIR.md`). Butir 55 (kesediaan memakai) tidak muncul pada ekspor, sehingga analisis refleksi memakai butir 52-54 dan kesediaan memakai dibaca dari top-box konsep (butir 35, 40, dan 45). Untuk partisipan yang membutuhkan pendampingan, form yang sama diisi bersama fasilitator yang membacakan pertanyaan dan mengetikkan jawaban apa adanya; mode dicatat per partisipan. Stimulus berupa sketsa statis low fidelity beserta tangkapan layar versi lama sebagai pembanding. Tanpa rekaman dan tanpa transkrip; jawaban terbuka pada form dan voice note opsional menjadi bahan kutipan. Di luar ruang lingkup: pengukuran perilaku klik (misclick, durasi, success rate), skor SUS/UEQ atas prototipe, dan pengujian segmen remaja yang belum terpenuhi.

**Rantai PRInCiPleS yang melandasi konsep yang diuji (Predisposition - Insight - Opportunity - Concept):**

Tabel di bawah memuat rantai Predisposition, Insight, Opportunity, dan Concept untuk konsep yang diuji. Insight dikutip dari Project 04 dengan angka disesuaikan dengan data 8 partisipan, dan kolom Concept menunjukkan konsep yang menjadi objek pengujian ini.

| Predisposition | Insight (verbatim) | Opportunity | Concept yang diuji |
| --- | --- | --- | --- |
| PD2. Istilah “kuota” yang ambigu dan menu yang terlalu banyak di bagian atas membuat pengguna sulit menemukan informasi kuota dan bernavigasi, sehingga redesain perlu memperjelas terminologi dan menyederhanakan struktur navigasi. | **I1.** Karena 87,5% partisipan mengartikan "kuota" sebagai batas peserta kelas, kemungkinan pengguna otomatis memetakan kata "kuota" ke makna yang paling familiar dari konteks lain (kapasitas peserta) lantaran antarmuka tidak menyediakan konteks penjelas yang meluruskan maknanya, sebab hal ini terkait dengan do-goal “mengecek sisa kuota” dan be-goal “percaya diri mengatur kuota”, serta kebutuhan Competence (memahami informasi dengan benar tanpa salah tafsir). | O2. Istilah jatah kelas yang jelas, sehingga pengguna memahami sisa pertemuannya tanpa perlu dijelaskan orang lain. | C2 Sisa Pertemuan, Dijelaskan di Tempat |
|  | **I2.** Karena P1 baru memahami arti “kuota” setelah diberi penjelasan verbal oleh fasilitator, kemungkinan antarmuka mengandalkan recall atas istilah internal dan bukan recognition lewat penamaan yang akrab, sehingga pemahaman tidak dapat dicapai secara mandiri, sebab hal ini terkait dengan be-goal “merasa tenang dan percaya diri” dan kebutuhan Competence (tidak merasa bodoh saat memakai aplikasi). |  |  |
|  | **I3.** Karena pengguna lama maupun pengguna melek digital (P3, P4, P5, P6, P7, P8) ikut salah mengartikan, kemungkinan istilah itu sendiri tidak self-explanatory, terlepas dari seberapa berpengalaman penggunanya, sebab hal ini terkait dengan do-goal “mengecek sisa kuota” dan kebutuhan Competence (istilah seharusnya dapat dipahami siapa pun, termasuk pengguna baru). |  |  |
|  | **I4.** Karena task melihat kuota mencatat misclick 32,8% dan durasi 43,8 detik meski akhirnya berhasil, kemungkinan pengguna menemukan informasi kuota lewat coba-coba di beberapa tempat dan bukan melalui jalur yang mudah diprediksi, sebab hal ini terkait dengan do-goal “mengecek sisa kuota”, motor-goal “mengetuk menu navigasi”, serta kebutuhan Autonomy (kendali atas jalur pencarian) dan Competence (efisiensi). | O1. Satu jalur navigasi yang bisa ditebak, sehingga sisa pertemuan dan riwayat transaksi ditemukan tanpa menjelajah seluruh aplikasi. | C1 Empat Tab, Satu Jalur |
|  | **I5.** Karena P2 mengeluhkan navigasi atas yang repot sementara P3 menyoroti fitur top-up yang muncul di dua lokasi (Profil dan tombol bawah), kemungkinan pengguna membawa mental model navigasi dari aplikasi lain (bottom navigation) dan mengharapkan satu jalur tunggal yang konsisten, sebab hal ini terkait dengan motor-goal “mengetuk menu navigasi” dan be-goal “percaya diri mengatur kuota dan pembayaran”, serta kebutuhan Autonomy (pilihan jalur yang jelas) dan Competence (navigasi tanpa usaha berlebih). |  |  |
| PD3. Tampilan visual yang lebih menarik, konsisten, dan responsif akan membuat pengalaman memesan kelas lebih menyenangkan dan mendorong pengguna kembali menggunakan Danta Yoga. | **I1.** Karena skor "Inovatif Design" paling rendah (4,0/7) di antara semua dimensi, kemungkinan tampilan dinilai tidak menawarkan kebaruan visual sehingga gagal membangun keterikatan emosional dengan pengguna, sebab hal ini terkait dengan be-goal “merasa senang dan ingin kembali memakai aplikasi” dan kebutuhan Stimulation (rangsangan/kebaruan) yang belum terpenuhi. | O3. Pengalaman visual yang berkesan tanpa meninggalkan pink, sehingga aplikasi terasa hidup, nyaman, dan terpercaya. | C3 Pink Bertingkat |
|  | **I3.** Karena P1 menyebut “terlalu polos” dan “kurang berwarna” sementara P2 menyebut “terlalu banyak teks”, kemungkinan pengguna merasakan kekurangan isyarat visual (ilustrasi, hierarki tipografi, kontras) sehingga halaman terasa berat dan monoton untuk dipindai, sebab hal ini terkait dengan be-goal “merasa nyaman saat memakai” dan kebutuhan Physical Thriving (kenyamanan visual) serta Stimulation. |  |  |
|  | **I4.** Karena gap antara dimensi pragmatik (5,9-6,3) dan hedonic (4,0 sampai 5,5) cukup lebar, kemungkinan usability yang baik belum otomatis menghasilkan pengalaman yang menyenangkan, sehingga pengguna memandang aplikasi sekadar sebagai alat fungsional dan tidak menemukan makna atau kenikmatan dalam menggunakannya, sebab hal ini terkait dengan be-goal “merasa senang dan ingin kembali memakai aplikasi” dan kebutuhan Self-actualization/Meaning serta Stimulation. |  |  |
|  | **I5.** Karena P3 mengaitkan tampilan yang tampak “bodoh” dengan hilangnya kepercayaan, sementara P5 justru mengapresiasi warna pink sebagai “adem”, kemungkinan pengguna memakai estetika sebagai isyarat kredibilitas (halo effect), terutama dalam konteks transaksi, dan warna pink brand sudah menjadi fondasi yang tepat sehingga yang dibutuhkan adalah variasi tone, sebab hal ini terkait dengan be-goal “merasa tenang, aman, dan percaya diri saat transaksi” dan kebutuhan Security serta Physical Thriving. |  |  |

Catatan: PD1 (fungsi inti sudah baik) tidak menjadi opportunity, melainkan batasan atau guardrail: alur inti tidak diubah dan SUS tidak boleh turun di bawah 77,8. Nomor insight mengikuti Project 04. ![Diagram PRInCiPleS dengan kolom Concept](../gambar/principles-diagram-concept.png)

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
| Pertanyaan terbuka penutup (soal 12, 46, dan 52-54; butir 55 tidak muncul di ekspor sehingga kesediaan memakai dibaca dari top-box) | Alasan pilihan, daftar perubahan yang terbaca dari "sebelum dan sesudah", kejanggalan, kesediaan memakai | Analisis tematik atas jawaban tertulis dan voice note; kutipan dipetakan ke key finding | Menjelaskan angka sekaligus memeriksa apakah perubahan terbaca sebagai perbaikan |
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
| **C1 Empat Tab, Satu Jalur** | Bottom navigation empat tab (Beranda, Kelas, Jadwal Saya, Profil) menjadi satu jalur; kartu sisa pertemuan selalu terlihat di Beranda; Top Up satu pintu di dalam kartu; riwayat top-up menjadi pintasan di Jadwal Saya | ![Sketsa C1](../gambar/project6_concept_01.png) | ![Variasi C1](../gambar/project6_variasi_1.png) |
| **C2 Sisa Pertemuan, Dijelaskan di Tempat** | Istilah jatah kelas tampil bersama satu kalimat penjelas dan contoh angka ("6 pertemuan = bisa ikut 6 kelas"), dipisahkan tegas dari "Sisa tempat: 16 orang", dengan kalimat yang sama di Pusat Bantuan dan Notifikasi | ![Sketsa C2](../gambar/project6_concept_04.png) | ![Variasi C2](../gambar/project6_variasi_2.png) |
| **C3 Pink Bertingkat** | Tiga tone pink (blush, rose, deep), hierarki tipografi tiga tingkat, ilustrasi garis, latar bertekstur halus, dan gerak ringan setelah mendaftar/top-up, dengan kontras minimal 4,5:1 | ![Sketsa C3](../gambar/project6_concept_08.png) | ![Variasi C3](../gambar/project6_variasi_3.png) |
| **Stimulus "sebelum"** | Tangkapan layar desain lama untuk perbandingan: halaman Profil ("Kuota : 0 Pertemuan") dan Homepage (banner merah-hitam, teks lorem ipsum) | ![Profil lama](../gambar/versi-lama/profil.png) | ![Homepage lama](../gambar/versi-lama/homepage.png) |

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

**Parameter 5**: Refleksi & Kualitatif (soal 12, 46, dan 52-54; butir 55 tidak muncul di ekspor sehingga kesediaan memakai dibaca dari top-box): apakah perubahan terbaca sebagai perbaikan, dan apa alasan di balik skor?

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
| Tingkat pemahaman tiap kandidat istilah: "Sisa Pertemuan" dan "Tiket Kelas" 87,5% benar, "Kuota Booking Kelas" 50%; pemenang preferensi "Kuota Booking Kelas" (5 dari 8) tidak sejalan dengan pemahaman, sehingga istilah final belum dapat ditentukan dari data ini (kemudian ditetapkan lewat D23: "Tiket Kelas") | PD2-I1-I3, O2 | Menguji apakah perbaikan bahasa C2 menutup temuan terkuat pengujian sebelumnya (87,5% salah arti) sekaligus menentukan istilah final |
| Kesesuaian jalur C1: kartu Beranda 8 dari 8 dan state 0 selaras 6 dari 8, tetapi riwayat di pintasan Jadwal Saya kalah (1 dari 8) dari lima tab dengan Riwayat sendiri (6 dari 8) | PD2-I4-I5, O1 | Menguji apakah bottom navigation benar-benar menjawab mental model pengguna (didukung kutipan P7) dan menentukan bentuk navigasi untuk prototipe |
| Arah reaksi visual C3: 8 dari 8 memilih tiga tone, rerata 5,0-6,4 di sisi kanan, inovatif tetap terendah (5,0); pola titik ditolak 2 dari 8 (enam keluhan: P003 tiga kali, P005 tiga kali) | PD3-I1-I5, O3 | Indikasi apakah variasi tone & hierarki menjawab keluhan "polos/membosankan/simpel" (P1, P2, P8): pengukuran setara Inovatif Design pada prototype testing |
| Skor concept screening: "menjawab masalah" 4,4-4,5, kredibel 4,1-4,8, top-box 7-8 dari 8; "berbeda dari aplikasi lain" 2,9-3,6 terendah pada ketiga konsep | Tiga opportunity + be-goal "ingin kembali" | Menentukan konsep mana yang layak dilanjutkan, direvisi variasinya, atau diganti |
| Refleksi "sebelum dan sesudah": 8 dari 8 menyebut perubahan sebagai perbaikan (lebih menarik, modern, tertata), dengan catatan penyederhanaan dari 2 responden dan permintaan prototipe dari 1 responden | PD2, PD3 (lintas) | Memeriksa apakah perubahan terbaca sebagai perbaikan oleh pengguna sendiri, bukan klaim tim |

#### Catatan Inklusivitas Awal

**Hal yang dicatat dan keterbatasannya** (aksesibilitas sensorik, kognitif, dan motorik; akan diperdalam pada evaluasi inklusivitas tersendiri). Karena pengisian dilakukan mandiri, hambatan tidak dapat diamati langsung; yang bisa dilaporkan hanya apa yang disebut partisipan sendiri pada jawaban terbuka atau voice note. Untuk partisipan yang memilih mode pendampingan, catatan tambahan dari pendamping dapat melengkapi:

* **Sensorik:** keterbacaan gambar stimulus (ukuran teks pada sketsa kecil, keluhan serupa pernah muncul dari P1 "hapenya kekecilan" dan partisipan 44 tahun pada pengujian awal soal ukuran elemen); kontras label pada kartu istilah. Pasangan A/B disajikan dalam satu bingkai agar tetap terbaca di layar ponsel.
* **Kognitif:** kebingungan atas istilah atau angka (contoh angka "6 pertemuan = 6 kelas", catat bila justru menambah beban); beban 54 butir pada pengisian mandiri (catat bila ada jawaban yang menyebut lelah atau berhenti di tengah); pemahaman instruksi A/B vs "perlu/tidak".
* **Motorik:** partisipan hanya memilih dan menulis, tidak berinteraksi dengan prototipe, sehingga tuntutan motorik halus rendah. Pada mode pendampingan, jawaban diketikkan pendamping sesuai permintaan partisipan.

Angka putus di tengah tidak dapat diketahui pasti karena Google Form tidak menyimpan jawaban parsial; yang bisa dilaporkan hanya selisih antara kode yang dibagikan dan respons yang masuk.

**Temuan awal terkait inklusivitas (jika ada):** (1) Sensorik: pola titik pada C3 dikeluhkan mengurangi keterbacaan teks (P003: "Titik2 pink mengganggu keterbacaan text"; P005: "background polkadot bikin jdi terlalu ramai"), disebut enam kali oleh dua responden berbeda (P003 tiga kali, P005 tiga kali); tidak ada keluhan ukuran teks stimulus pada sampel ini. (2) Kognitif: risiko pertukaran istilah masih dirasakan (P006: "takut ketuker sm kuota booking sama tiket"), tiga jawaban micro-check P003 tidak terkode, dan dua responden menyinggung beban instrumen (P004: "jangan masukin pertanyaan yang bodoh"); jumlah butir perlu dipertimbangkan ulang untuk pengujian berikutnya. (3) Motorik: tidak ada hambatan yang dilaporkan; seluruh butir berupa pilihan dan isian singkat. Keterbatasan: tanpa observasi dan tanpa catatan mode pengisian, hambatan halus tidak tertangkap dan tidak ada catatan tambahan dari pendamping yang bisa dilampirkan.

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

Catatan: kutipan P7 (baseline) dari pengujian sebelumnya ("menu nya jdi di bawah, bukan di atas") dipakai sebagai **dasar pemilihan C1** di Latar Belakang, bukan sebagai temuan pengujian ini. Nama asli partisipan tidak dicatat; cukup kode P001 sampai P008.

**Tautan/lampiran bukti visual (partisipan, lingkungan, alat yang digunakan):**

* Tangkapan layar form dan foto pendampingan tidak direkam selama pelaksanaan; bukti pelaksanaan yang tersedia adalah ekspor respons beserta stempel waktu (18 November 2026) di `temuan/`. Butir mode sesi tidak tercatat, sehingga sesi yang didampingi tidak dapat diidentifikasi dari data.
* Stimulus pembanding versi lama (tangkapan layar Figma desain lama):

![Halaman Profil versi lama](../gambar/versi-lama/profil.png)

![Homepage versi lama](../gambar/versi-lama/homepage.png)

**Tautan/lampiran konsep (gambar/prototipe) yang diuji:**

* **C1 Empat Tab, Satu Jalur**

![Sketsa konsep C1](../gambar/project6_concept_01.png)

![Lembar variasi C1](../gambar/project6_variasi_1.png)

* **C2 Sisa Pertemuan, Dijelaskan di Tempat**

![Sketsa konsep C2](../gambar/project6_concept_04.png)

![Lembar variasi C2](../gambar/project6_variasi_2.png)

* **C3 Pink Bertingkat**

![Sketsa konsep C3](../gambar/project6_concept_08.png)

![Lembar variasi C3](../gambar/project6_variasi_3.png)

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


