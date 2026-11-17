# Project 07 - Concept Test Report

_Catatan: pengujian konsep belum dilaksanakan; bagian Temuan, Rekomendasi, dan Kutipan Partisipan diisi setelah pelaksanaan._

## Latar Belakang

**Topik Pengujian Konsep:**

Pengujian konsep tiga solusi low fidelity pada aplikasi pemesanan kelas yoga Danta Yoga: (1) konsep navigasi **"Empat Tab, Satu Jalur"**: bottom navigation empat tab dengan kartu sisa pertemuan di Beranda; (2) konsep terminologi **"Sisa Pertemuan, Dijelaskan di Tempat"**: penamaan jatah kelas beserta satu kalimat penjelas, contoh angka, dan pemisahan dari "sisa tempat"; serta (3) konsep visual **"Pink Bertingkat"**: sistem tiga tone pink, hierarki tipografi, ilustrasi garis, dan umpan balik pada momen transaksi. Yang diuji adalah **konsep dan 26 keputusan variasinya dalam bentuk sketsa**, bukan prototipe interaktif.

Danta Yoga berfungsi untuk melihat dan mendaftar kelas yoga, mengelola jatah pertemuan kelas (yang pada desain lama disebut "kuota"), melakukan top-up, melihat jadwal dan riwayat transaksi, serta membatalkan kelas. Pengujian sebelumnya (Maze dan kuesioner, 8 partisipan, 14 dan 21 Oktober 2026) menunjukkan fungsi inti sudah baik (opinion scale 4,67/5, SUS 77,8), tetapi tiga kelemahan tetap ada: 7 dari 8 partisipan (87,5%) mengartikan "kuota" sebagai batas peserta kelas, task melihat kuota memperoleh skor 4,4/5 dengan *misclick* 32,8% dan durasi 43,8 detik, serta dimensi *Inovatif Design* hanya 4,0/7 (terendah) dengan gap pragmatik (5,9-6,3) dan hedonik (4,0-5,5) yang lebar. Tiga konsep di atas adalah jawaban terpilih (Project 06, Step 3 & 4) atas ketiga kelemahan itu, dan pengujian ini memastikan konsepnya benar-benar diterima pengguna **sebelum** tim menyusun prototipe.

**Sumber Data:**

* Project 06 (Step 3 & 4): C1-C3 dan 26 keputusan dari 30 panel variasi.
* Project 06 (Step 1: design challenge statement & bagian desain lama yang menjadi konteks).
* Project 03-05: temuan pengujian Maze dan kuesioner terhadap 8 partisipan.

**Apa yang ingin ditemukan/divalidasi dari pengujian ini:**

Pengujian ini memvalidasi empat hal, satu untuk tiap key question di bagian Temuan. **Pertama**, apakah konsep C2 membuat pengguna memahami istilah jatah kelas secara mandiri, diuji lewat micro-check istilah tanpa penjelasan fasilitator, dan diuji pula kandidat mana di antara "Sisa Pertemuan", "Tiket Kelas", dan "Kuota Booking Kelas" yang paling langsung dipahami sebagai bahan penentuan istilah final. **Kedua**, apakah pengguna dapat menebak jalur yang dirancang C1, sisa pertemuan di kartu Beranda dan riwayat top-up di pintasan Jadwal Saya, diukur dari pilihan A/B panel dan ekspektasi mereka terhadap state "sisa pertemuan 0", bukan dari misclick karena stimulusnya sketsa statis. **Ketiga**, apakah C3 terasa lebih hidup dan menarik daripada tampilan lama, diukur dengan skala 1-7 atas sketsa sebagai **indikasi arah**; angka pembanding *Inovatif Design* 4,0/7 yang setara baru dihitung pada prototype testing karena objek dan instrumennya berbeda. **Keempat**, keputusan variasi mana dari 26 keputusan panel yang layak dibawa ke prototipe. Selain itu, soal pembuka menampilkan layar versi lama ("Kuota : 0 Pertemuan") dan menanyakan artinya, ini mereplikasi temuan 87,5% pada sampel segar sekaligus menjawab pertanyaan "apakah dibandingkan dengan pengujian sebelumnya": metriknya memang tidak harus sama karena yang diuji konsep, dan pembandingnya adalah replikasi temuan lama beserta refleksi perubahan dari tampilan lama ke konsep, bukan perbandingan skor setara.

**Asumsi yang digunakan dalam eksplorasi konsep:**

| **No** | **Asumsi** | **Alasan** |
| --- | --- | --- |
| 1 | Alur daftar kelas, top-up, dan pembatalan tidak diubah | PD1 dan skor task 4,9 sampai 5,0 pada pengujian awal. Perubahan pada alur ini berisiko menurunkan SUS 77,8. |
| 2 | Navigasi bawah memakai maksimal empat tab | I5 menunjukkan pengguna membawa mental model navigasi bawah. Lebih dari empat tab membuat label menyempit di layar ponsel. |
| 3 | "Sisa Pertemuan" dipakai sebagai istilah kerja, belum final | Masih menunggu keputusan tim. Konsep harus bisa mengganti label di satu tempat tanpa membongkar tata letak, dan pengujian ini justru menguji kandidat istilahnya. |
| 4 | Pink tetap warna utama, tanpa warna brand baru | PD3-I5 dan komentar P5 ("adem"). Yang ditambah adalah variasi tone, bukan identitas baru. |
| 5 | Tidak menambah fitur di luar O1 sampai O3 | Ruang lingkup Project 05. Konsep yang menambah fitur tidak diuji pada siklus ini. |
| 6 | Semua konsep harus bisa dipahami tanpa fasilitator | PD2-I2: pemahaman baru tercapai setelah dijelaskan verbal. Konsep yang masih butuh penjelasan dianggap gagal, aturan ini dipakai langsung pada micro-check istilah. |
| 7 | Prototipe pada tahap berikutnya harus punya tombol yang benar-benar berfungsi | Kegagalan pada task daftar kelas (success 87,5%, 1 dari 8 drop-off) berasal dari dead-end prototipe, bukan dari salah pengguna. |
| 8 | Angka di sketsa adalah contoh tampilan | Nilai seperti 6 pertemuan atau 16 orang hanya ilustrasi, bukan data pengguna sungguhan. |
| 9 | Data pengujian sebelumnya 8 partisipan (P1-P8), tetapi tanpa segmen remaja | Komposisi aktual 6 mahasiswa dan 2 ibu rumah tangga. Konsep tidak diklaim tervalidasi untuk segmen remaja 16-18 tahun dari data pengujian sebelumnya. |

**Ruang lingkup & environment concept test:** sesi individual termoderasi 60 menit (tatap muka di ruang tenang kampus atau Microsoft Teams), instrumen berupa Google Form 35 butir (Lampiran 1), stimulus sketsa statis low fidelity beserta tangkapan layar versi lama sebagai pembanding, direkam dan ditranskrip per kode partisipan. Di luar ruang lingkup: pengukuran perilaku klik (misclick, durasi, success rate), skor SUS/UEQ atas prototipe, dan pengujian segmen remaja yang belum terpenuhi.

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
| **O1 Navigasi** | Dari permasalahan tersebut, kami berharap bisa memperbaiki kebutuhan Stimulation sehingga merasa nyaman ketika menggunakan aplikasi serta meningkatkan kemudahan bernavigasi untuk melihat beranda, jadwal kelas, melakukan pemesanan kelas, riwayat transaksi, dan profile. | Porsi partisipan yang menebak jalur sesuai rancangan C1 pada butir 11 sampai 16, termasuk kesesuaian ekspektasi pada butir 15 (state sisa pertemuan habis). |
| **O2 Terminologi & onboarding** | Perbaikan diharapkan bisa meningkatkan nilai kebutuhan Competence, yaitu rasa tenang dan percaya diri dalam penyelesaian aktivitas, serta membuat pengguna dapat memahami "kuota" sebagai jatah pertemuan pengguna secara mandiri. | Jumlah jawaban benar pada micro-check istilah (butir 5 sampai 9) dan pemenang kandidat istilah (butir 10); pembandingnya satu dari delapan jawaban benar pada pengujian sebelumnya (87,5% salah arti). |
| **O3 Visual & hedonic** | Perbaikan diharapkan bisa meningkatkan skor "Inovatif Design" dan memperkecil gap dimensi pragmatic & hedonic merasa senang & ingin kembali serta merasa yakin dengan produk. | Arah skor lima pasangan lawan makna pada butir 31 dan keputusan panel C3 pada butir 20 sampai 23; pembandingnya Inovatif Design 4,0/7 serta gap pragmatik 5,9-6,3 dengan hedonik 4,0-5,5. |

Ambang baca hasil per indikator, misalnya minimal 6 dari 8 jawaban benar untuk kandidat istilah terpilih, ditetapkan pada tabel Ambang Baca Hasil di Concept Test Plan Project 06. Rincian alat ukurnya ada pada bagian Methodology, dan hasil pelaksanaannya dicatat pada tabel Dimensi/Parameter yang Diukur di bagian Temuan.

## Prosedur Pengujian Konsep

#### Methodology

**Alat Ukur & Metrics yang digunakan:**

| Alat Ukur | Metric/Dimensi yang Diukur | Cara Pengolahan | Kaitan ke Target Project 05 / Key Question |
| --- | --- | --- | --- |
| Micro-check istilah (soal 5-10) | Jawaban benar/salah atas makna tiap kartu istilah ("kuota" lama, "Sisa Pertemuan", "Tiket Kelas", "Kuota Booking Kelas", "sisa tempat"), istilah yang dipakai partisipan sendiri, dan pilihan istilah paling jelas | Dikunci benar = "jatah/sisa kelas yang masih bisa diikuti"; meleset = "batas peserta/batas booking". Dihitung % benar per kandidat dari 8 partisipan, dibandingkan 12,5% benar (87,5% salah arti) pada pengujian sebelumnya | O2 (Competence), penentuan istilah final, dan Key Question 1-2 |
| Skrining panel (soal 11-23) | Pemenang pasangan A/B, keputusan perlu/tidak perlu untuk panel tambahan, dan kesesuaian ekspektasi state "sisa pertemuan 0" dengan rancangan | Suara terbanyak per keputusan (dari 8) + alasan dominan dari jawaban lisan | O1 (Autonomy/Competence), O2 (DP2.1-DP2.2), O3 (DP3.1-DP3.2) + Key Question 3 |
| Concept screening (soal 24-29) | Skor 1-5 untuk menarik, menjawab masalah saya, masuk akal & kredibel, berbeda dari aplikasi lain; plus top-box "pasti akan dipakai" (ya/ragu/tidak) per konsep | Rata-rata per dimensi per konsep (C1/C2/C3) + jumlah top-box; ditriangulasi dengan soal 30 | Membandingkan tiga konsep secara setara, lihat Key Question 5 |
| Semantic differential atas sketsa (soal 31) | 5 pasangan lawan makna skala 1-7: membosankan-menarik, polos-berwarna, kuno-modern, biasa-inovatif, berantakan-rapi | Rata-rata per pasangan untuk C3, dibandingkan kesan terhadap gaya lama sebagai stimulus sebelum | O3 (Stimulation, Physical Thriving), lihat Key Question 4, **sebagai indikasi arah** |
| Wawancara singkat & catatan fasilitator (soal 32-35) | Alasan pilihan, daftar perubahan yang terbaca dari "sebelum dan sesudah", kejanggalan, kesediaan memakai | Analisis kualitatif atas transkrip; kutipan dipetakan ke key finding | Menjelaskan angka sekaligus memeriksa apakah perubahan terbaca sebagai perbaikan |

**Yang sengaja tidak dipakai beserta alasannya:** metrik perilaku Maze (misclick, durasi, success rate) tidak diukur karena stimulus berupa sketsa statis dan yang diuji adalah konsep, bukan prototipe interaktif. Metrik pengujian konsep tidak harus sama dengan metrik pengujian sebelumnya. SUS dan UEQ juga tidak dipakai: skor di atas sketsa lo-fi akan menyesatkan bila dibandingkan dengan SUS 77,8 atau *Inovatif Design* 4,0/7 yang diukur pada aplikasi. Low fidelity memang *boleh* diukur UEQ/SUS tanpa prototipe interaktif, tetapi karena fokus tahap ini konsep dan keputusan desain, kami memilih ukuran yang langsung menguji klaim tiap konsep. Pembanding dengan pengujian sebelumnya ditempuh lewat replikasi soal "kuota" (soal 5) dan refleksi perubahan (soal 32), bukan lewat perbandingan skor setara. Seluruh metrik perilaku dan skor SUS/UEQ menjadi milik **prototype testing** setelah prototipe hi-fi jadi.

**Metode Pengujian Konsep:**

Pengujian konsep dilakukan sebagai **survei termoderasi (modered concept survey) di atas sketsa low fidelity**, satu sesi individual 60 menit per partisipan. Fasilitator membuka Google Form berisi 35 butir (Lampiran 1) di perangkatnya sendiri, menampilkan stimulus (sketsa konsep, kartu istilah, dan tangkapan layar versi lama), membacakan setiap pertanyaan, lalu **mengetikkan jawaban lisan partisipan apa adanya** (dikte). Partisipan dengan segmen literasi digital menengah tidak perlu mengetik sendiri, sehingga sesi tetap lancar dan jawaban tetap verbatim. Seluruh sesi direkam (suara, dan layar untuk sesi daring) lalu ditranskrip per kode partisipan.

**Justifikasi dan trade-off metode:**

* **Survei termoderasi, bukan survei daring murni.** Jawaban tetap terstruktur dan siap rekap (skor, pilihan, suara) tetapi fasilitator bisa melontarkan probe netral ("apa yang ada di pikiran Anda?") untuk memperoleh alasan. Trade-off-nya setiap sesi butuh fasilitator dan berisiko bias fasilitator; dikendalikan dengan naskah dibacakan bukan diimprovisasi, jawaban ditulis verbatim tanpa dirapikan, probe netral, dan urutan soal dijaga (jawaban istilah dicatat sebelum kandidat ditampilkan).
* **Sesi individual, bukan FGD.** Micro-check istilah (bahan penentuan istilah final) harus murni tanpa pengaruh antar peserta; pada FGD peserta bisa terkontaminasi jawaban peserta lain. Trade-off-nya waktu rekrutmen dan pelaksanaan lebih panjang; FGD tetap tercatat sebagai alternatif kalau waktu mendesak, dengan syarat bagian micro-check dikerjakan tertulis per orang.
* **Tanpa prototipe interaktif/Maze.** Yang diuji adalah konsep dan variasinya; pada stimulus statis, misclick dan durasi tidak bermakna. Trade-off-nya tidak ada angka perilaku, digantikan oleh guessability jalur (ekspektasi state dan pilihan A/B) yang lebih sesuai untuk level konsep. Pengukuran perilaku klik tetap dilakukan pada prototype testing, dan di sanalah hasilnya dibandingkan dengan baseline Maze 4,84/5 dan SUS 77,8.
* **Tanpa UEQ/SUS.** Alasannya seperti dijelaskan di atas: objeknya konsep, dan angka di atas sketsa tidak sebanding dengan angka di atas aplikasi. Trade-off-nya laporan ini tidak punya skor SUS untuk dibandingkan, itu memang bukan pertanyaan tahap ini.
* **Menampilkan stimulus versi lama ("sebelum")** pada soal 5 dan 31-32, supaya partisipan bisa melihat perubahan di mana dan tim memperoleh pembanding langsung dengan temuan lama dalam satu sesi yang sama.

**Metodenya atau alatnya:** Google Form (instrumen 35 butir + otomatis menjadi spreadsheet rekap), tatap muka di ruang tenang kampus Telkom University atau Microsoft Teams berbagi layar untuk sesi daring, perekam suara/layar, dan transkrip per kode partisipan. Seluruh butir beserta catatan fasilitator per soal terdokumentasi dalam instrumen pengujian pada Lampiran 1.

#### Task / Skenario / Pertanyaan untuk Partisipan

| No. | Task/Skenario/Pertanyaan (nomor butir instrumen pengujian) | Tujuan Task |
| --- | --- | --- |
| 1 | Persetujuan & data partisipan (soal 1-4): izin direkam, kode partisipan, segmen, pengalaman memakai Danta Yoga | Administrasi anonim (kode, bukan nama) dan konteks profil. Relevansi: menjaga temuan bisa dipetakan ke segmen tanpa membuka identitas |
| 2 | Pembanding istilah lama: layar Profil versi lama ("Kuota : 0 Pertemuan"), lalu ditanya "menurut Anda, 'kuota' pada tulisan itu isinya apa?" (soal 5) | Mereplikasi temuan 87,5% salah arti pada sampel segar sebagai pembanding langsung pengujian sebelumnya. Relevansi: PD2-I1; sekaligus jawaban atas pertanyaan "apakah dibandingkan dengan hasil pengujian sebelumnya" |
| 3 | Micro-check tiga kandidat istilah: "Sisa Pertemuan: 6", "Tiket Kelas: 6", "Kuota Booking Kelas: 6", lalu ditanya "isinya apa menurut Anda?" (soal 6-8) | Mengukur pemahaman mandiri tiap kandidat tanpa penjelasan fasilitator (asumsi 6). Relevansi: PD2-I2-I3, O2, dan penentuan istilah final |
| 4 | Kartu pembanding "Sisa tempat: 16 orang", lalu ditanya isinya apa dan apa bedanya (soal 9) | Menguji pemisahan dua makna yang pada desain lama bertemu dalam satu kartu (DP1.1). Relevansi: PD2-I1 |
| 5 | Memilih istilah paling jelas dari tiga kandidat + alasan (soal 10) | Menentukan istilah final berbasis pemahaman, bukan selera; sengaja ditempatkan setelah jawaban murni tercatat |
| 6 | Skrining panel C1 (soal 11-16): A/B letak informasi (chip vs kartu hero), penanda tab aktif (pil vs garis), susunan tab (lima vs empat), perlu/tidak badge angka & ikon tanpa label, ekspektasi state "sisa pertemuan 0", perlu/tidak deep link & tombol Top Up mengambang | Memilih keputusan navigasi sekaligus menguji guessability jalur sesuai rancangan. Relevansi: PD2-I4-I5, O1 |
| 7 | Skrining panel C2 (soal 17-19): A/B bentuk penjelasan (kalimat permanen vs ikon tanya), perlu/tidak contoh angka, dua kolom, bar progres, coach mark, Pusat Bantuan tiga poin, microcopy setelah daftar/batal | Memilih bentuk dan isi penjelasan kontekstual. Relevansi: O2, DP2.1 Belajar sambil jalan, DP2.2 Penjelasan satu ketukan |
| 8 | Skrining panel C3 (soal 20-23): A/B tiga tone vs datar, perlu/tidak ilustrasi, hierarki tiga tingkat, ketentuan accordion, empty state berilustrasi, tombol loading, kartu hero, konfirmasi setelah daftar, badge kontras, CTA menempel | Memilih keputusan visual dan umpan balik momen transaksi. Relevansi: PD3-I1-I5, O3, DP3.1-DP3.2 |
| 9 | Concept screening C1, C2, C3 (soal 24-29): skor 1-5 untuk menarik / menjawab masalah saya / masuk akal & kredibel / berbeda dari aplikasi lain + top-box "pasti akan dipakai" | Membandingkan tiga konsep secara setara pada ukuran yang sama, bukan selera tim. Relevansi: ketiga opportunity, be-goal "ingin kembali" |
| 10 | Perbandingan antarkonsep (soal 30): yang paling menarik, paling membingungkan, dan yang kurang | Menangkap tensi antar konsep dan alasan kualitatif di balik skor |
| 11 | Semantic differential sketsa (soal 31): 5 pasangan lawan makna 1-7, tampilan sesudah (C3) vs tampilan sebelum | Indikasi arah reaksi visual, khususnya dimensi inovatif & menarik. Relevansi: PD3, O3 |
| 12 | Refleksi perubahan (soal 32): "dari sebelum ke sesudah, apa yang berubah dan mana yang lebih baik?" | Memverifikasi perubahan terbaca sebagai perbaikan dari sudut pandang pengguna sendiri, bukan klaim tim |
| 13 | Wawancara penutup (soal 33-35): konsep paling membantu, yang membingungkan/janggal, kesediaan memakai | Alasan di balik skor, kejanggalan yang tidak tertangkap angka, dan motivasi pemakaian ulang |

**Artifak Konsep yang Diuji (fidelity) & tautan/lampiran gambar:**

Seluruh artefak berupa **wireframe lo-fi digital (low fidelity, low effort)**, bukan wireframe manual dan bukan desain final. Kesederhanaan ini disengaja: yang dinilai adalah keputusan konsep, bukan kerapian visual. Angka pada sketsa (6 pertemuan, 16 orang) hanya contoh tampilan (asumsi 8).

| Konsep | Penjelasan singkat | Sketsa konsep | Lembar 10 panel variasi |
| --- | --- | --- | --- |
| **C1 Empat Tab, Satu Jalur** | Bottom navigation empat tab (Beranda, Kelas, Jadwal Saya, Profil) menjadi satu jalur; kartu sisa pertemuan selalu terlihat di Beranda; Top Up satu pintu di dalam kartu; riwayat top-up menjadi pintasan di Jadwal Saya | ![Sketsa C1](gambar/project6_concept_01.png) | ![Variasi C1](gambar/project6_variasi_1.png) |
| **C2 Sisa Pertemuan, Dijelaskan di Tempat** | Istilah jatah kelas tampil bersama satu kalimat penjelas dan contoh angka ("6 pertemuan = bisa ikut 6 kelas"), dipisahkan tegas dari "Sisa tempat: 16 orang", dengan kalimat yang sama di Pusat Bantuan dan Notifikasi | ![Sketsa C2](gambar/project6_concept_04.png) | ![Variasi C2](gambar/project6_variasi_2.png) |
| **C3 Pink Bertingkat** | Tiga tone pink (blush, rose, deep), hierarki tipografi tiga tingkat, ilustrasi garis, latar bertekstur halus, dan gerak ringan setelah mendaftar/top-up, dengan kontras minimal 4,5:1 | ![Sketsa C3](gambar/project6_concept_08.png) | ![Variasi C3](gambar/project6_variasi_3.png) |
| **Stimulus "sebelum"** | Tangkapan layar desain lama untuk perbandingan: halaman Profil ("Kuota : 0 Pertemuan") dan Homepage (banner merah-hitam, teks lorem ipsum) | ![Profil lama](gambar/versi-lama/profil.png) | ![Homepage lama](gambar/versi-lama/homepage.png) |

Susunan 35 butir lengkap dengan stimulus dan catatan fasilitator per soal terlampir pada Lampiran 1 (instrumen pengujian) dan Lampiran 2 (naskah sesi beserta contoh dialog).

#### Partisipan

| No. | Kode/Inisial Partisipan | Profil Singkat | Relevansi dengan Fokus/Predisposition |
| --- | --- | --- | --- |
| 1 | P001-P002 | Ibu rumah tangga 30-50 tahun, literasi digital menengah, belum pernah memakai Danta Yoga | Persona utama yang paling terdampak istilah dan navigasi (PD2, PD3) |
| 2 | P003-P006 | Mahasiswa 18-23 tahun, terbiasa aplikasi modern, belum pernah memakai Danta Yoga | Pembanding ekspektasi visual dan kecepatan proses (PD2, PD3) |
| 3 | P007-P008 | Remaja 16-18 tahun, peka visual, dengan izin orang tua | Target segmen yang **belum pernah terwakili** di pengujian sebelumnya (PD3). Kalau tidak terpenuhi, dilaporkan apa adanya dan segmen 16-18 tahun tidak diklaim terwakili |

**Keputusan rekrutmen:** seluruh partisipan concept test adalah **orang yang belum pernah ikut pengujian sebelumnya**. Alasannya metodologis: pada sesi Project 03, arti "kuota" sudah dijelaskan fasilitator di akhir sesi (PD2-I2), sehingga P1-P8 kini sudah tahu jawabannya, mengundang mereka kembali akan merusak kesucian micro-check istilah (soal 5-8). Dengan sampel segar, soal 5 menjadi replikasi langsung temuan 87,5% yang bisa dibandingkan apple-to-apple. Trade-off-nya tidak ada perspektif pengguna berulang pada tahap ini; itu bukan hal yang diuji concept test (kemampuan belajar pengguna lama diuji pada prototype testing dengan P1-P8). Alternatif kalau rekrutmen 8 orang baru sulit: undang kembali P1-P8 dengan catatan wajib bahwa jawaban soal 5 mereka terkontaminasi penjelasan sesi sebelumnya dan tidak boleh dihitung ke dalam replikasi.

Jumlah partisipan 8 orang (2 × jumlah anggota tim, konsisten dengan ketentuan Project 02) dengan **minimal 6** bila waktu rekrutmen tidak mencukupi, hasil tetap dibaca sebagai indikasi arah, bukan angka statistik. Kriteria di atas disusun berdasarkan Kriteria Partisipan pada Concept Test Plan Project 06 dengan penyesuaian: partisipan pengguna lama tidak diikutsertakan karena alasan kontaminasi di atas, dan segmen remaja merupakan target yang belum pernah terpenuhi pada pengujian sebelumnya.

#### Pelaksanaan Pengujian

**Tools interaksi (mis. Zoom, tatap muka, link prototipe):**

* Tatap muka di ruang tenang area kampus Telkom University (target 6 sesi) + Microsoft Teams dengan berbagi layar untuk partisipan yang sulit hadir (target 2 sesi).
* **Google Form** (instrumen 35 butir, Lampiran 1): dibuka di perangkat fasilitator, narasumber menjawab lisan, dan fasilitator mengetikkan jawabannya secara verbatim.
* Perekam suara (sesi tatap muka) atau rekaman Teams (sesi daring), dengan transkrip per kode partisipan P001 sampai P008.
* Stimulus: cetak/tampilkan sketsa konsep dan lembar variasi dari `gambar/project6_*.png` serta tangkapan layar `gambar/versi-lama/*.png`.

**Rundown Sesi:**

| Waktu/Durasi | Tahapan Sesi | Catatan |
| --- | --- | --- |
| 0.00-0.05 (5 menit) | Pembukaan, perkenalan, persetujuan & data partisipan (soal 1-4) | Narasumber menjawab: kesediaan direkam, kode partisipan, segmen, pengalaman memakai. Fasilitator membacakan naskah: yang diuji konsepnya, bukan aplikasi jadi, dan bukan pengujian terhadap dirinya |
| 0.05-0.20 (15 menit) | Micro-check istilah (soal 5-10) | Narasumber menjawab "isinya apa" dengan kata sendiri untuk kartu "kuota" lama, tiga kandidat istilah, dan "sisa tempat", lalu memilih yang paling jelas. Seluruh jawaban dicatat **sebelum** fasilitator menjelaskan apa pun |
| 0.20-0.35 (15 menit) | Skrining panel C1-C3 (soal 11-23) | Narasumber memilih mana yang lebih jelas pada pasangan A/B, memutuskan perlu/tidak perlu, dan menceritakan ekspektasinya untuk state "sisa pertemuan 0". Alasan lisan dicatat |
| 0.35-0.45 (10 menit) | Concept screening & perbandingan antarkonsep (soal 24-30) | Narasumber memberi skor 1-5 tiap konsep, menjawab "pasti akan dipakai?", lalu menyebut yang paling menarik, membingungkan, dan kurang |
| 0.45-0.50 (5 menit) | Semantic differential & refleksi perubahan (soal 31-32) | Narasumber menandai skala 1-7, lalu menceritakan apa yang berubah dari tampilan sebelum ke sesudah |
| 0.50-0.58 (8 menit) | Wawancara penutup (soal 33-35) | Narasumber menceritakan konsep yang paling membantu, yang membingungkan, dan kesediaan memakai aplikasi semacam ini |
| 0.58-1.00 (2 menit) | Penutup | Terima kasih; fasilitator baru boleh menjelaskan konsep dan istilah **setelah** seluruh jawaban tercatat, lalu sesi diakhiri |

## Temuan Pengujian Konsep

_Bagian ini diisi setelah pelaksanaan. Tabel berikut memuat kerangka dan cara analisis yang ditetapkan sebelum pengujian dimulai._

#### Hipotesis (Key Questions)

| Hipotesis / Key Question | Alat Ukur Terkait | Be-/Do-/Motor-Goal Terkait | Hasil Uji (Terbukti/Terbukti Sebagian/Tidak Terbukti) |
| --- | --- | --- | --- |
| 1. C2 membuat pengguna mengartikan istilah jatah kelas dengan benar **tanpa penjelasan fasilitator** (asumsi 6) | Micro-check soal 6-9 (dikunci benar/meleset) | Do-goal: mengecek sisa pertemuan. Be-goal: percaya diri mengatur kuota dan pembayaran. (Competence) |, (menunggu pelaksanaan) |
| 2. Terdapat satu kandidat istilah ("Sisa Pertemuan" / "Tiket Kelas" / "Kuota Booking Kelas") yang paling langsung dipahami dan paling sedikit memicu makna "batas peserta" | Micro-check soal 6-8 + pemilihan soal 10 | Motor-goal: memahami instruksi dan istilah. Be-goal: merasa tenang dan percaya diri. (Competence, Autonomy) |, (menunggu pelaksanaan) |
| 3. Pengguna menebak jalur yang dirancang C1: sisa pertemuan di kartu Beranda dan riwayat di pintasan Jadwal Saya, tanpa dibebani layar kecil | Skrining panel soal 11-16 (pilihan A/B + ekspektasi state 0) | Do-goal: menemukan riwayat transaksi dan sisa pertemuan. Motor-goal: mengetuk menu navigasi. (Autonomy, Competence) |, (menunggu pelaksanaan) |
| 4. C3 terasa lebih hidup dan menarik daripada gaya lama, sebagai indikasi arah sebelum diukur pada prototipe | Semantic differential soal 31 (5 pasangan 1-7) | Be-goal: merasa senang dan ingin kembali memakai. (Stimulation, Physical Thriving) |, (menunggu pelaksanaan) |
| 5. Ketiga konsep dinilai menarik, menjawab masalah pengguna, kredibel, dan berbeda, sehingga layak dilanjutkan ke prototipe | Concept screening soal 24-30 (skor 1-5 + top-box) | Seluruh tiga goals (be/do/motor) pada level konsep |, (menunggu pelaksanaan) |

Asumsi yang langsung teruji: **asumsi 6** (konsep bisa dipahami tanpa fasilitator) lewat Key Question 1-2, dan **asumsi 8** (angka sketsa hanya contoh) dicek lewat catatan fasilitator apakah partisipan menganggapnya data sungguhan. Asumsi 1-5, 7, dan 9 bersifat guardrail desain dan ruang lingkup, bukan yang diuji; pelanggarannya dicatat sebagai temuan bila muncul.

#### Dimensi/Parameter yang Diukur

**Parameter 1**: Pemahaman Istilah (Comprehension): bisakah makna istilah dipahami mandiri, dan istilah mana yang paling langsung dipahami? (Key Question 1-2)

| Partisipan | Task | Skor/Nilai | Catatan |
| --- | --- | --- | --- |
| P001 | Micro-check soal 5-10 | - |  |
| P002 | Micro-check soal 5-10 | - |  |
| P003 | Micro-check soal 5-10 | - |  |
| P004 | Micro-check soal 5-10 | - |  |
| P005 | Micro-check soal 5-10 | - |  |
| P006 | Micro-check soal 5-10 | - |  |
| P007 | Micro-check soal 5-10 | - |  |
| P008 | Micro-check soal 5-10 | - |  |

Skor/Nilai diisi: benar/meleset per kartu istilah + istilah pilihan. Rekap akhirnya: % benar per kandidat dari 8 partisipan (pembanding: 1 dari 8 benar pada pengujian sebelumnya).

**Parameter 2**: Penilaian Konsep (Concept Screening): apakah konsep menarik, relevan, kredibel, dan unik bagi pengguna? (Key Question 5)

| Partisipan | Task | Skor/Nilai | Catatan |
| --- | --- | --- | --- |
| P001 | Skor 1-5 C1/C2/C3 (soal 24-29) | - |  |
| P002 | Skor 1-5 C1/C2/C3 (soal 24-29) | - |  |
| P003 | Skor 1-5 C1/C2/C3 (soal 24-29) | - |  |
| P004 | Skor 1-5 C1/C2/C3 (soal 24-29) | - |  |
| P005 | Skor 1-5 C1/C2/C3 (soal 24-29) | - |  |
| P006 | Skor 1-5 C1/C2/C3 (soal 24-29) | - |  |
| P007 | Skor 1-5 C1/C2/C3 (soal 24-29) | - |  |
| P008 | Skor 1-5 C1/C2/C3 (soal 24-29) | - |  |

Skor/Nilai diisi: 4 dimensi (menarik, menjawab masalah, kredibel, unik) × 3 konsep + top-box "pasti akan dipakai". Relevansi dengan metrics: skor 1-5 dari concept screening, dirata-ratakan per konsep.

**Parameter 3**: Reaksi Visual (Skala 1-7): apakah C3 terasa lebih menarik, berwarna, modern, inovatif, dan rapi daripada gaya lama? (Key Question 4)

| Partisipan | Task | Skor/Nilai | Catatan |
| --- | --- | --- | --- |
| P001 | 5 pasangan lawan makna (soal 31) | - |  |
| P002 | 5 pasangan lawan makna (soal 31) | - |  |
| P003 | 5 pasangan lawan makna (soal 31) | - |  |
| P004 | 5 pasangan lawan makna (soal 31) | - |  |
| P005 | 5 pasangan lawan makna (soal 31) | - |  |
| P006 | 5 pasangan lawan makna (soal 31) | - |  |
| P007 | 5 pasangan lawan makna (soal 31) | - |  |
| P008 | 5 pasangan lawan makna (soal 31) | - |  |

**Peringatan pembacaan:** skor ini menilai sketsa lo-fi dan **tidak disamakan** dengan *Inovatif Design* 4,0/7 maupun dimensi semantic differential pada pengujian sebelumnya (objek dan instrumen berbeda). Hasilnya dibaca sebagai indikasi arah; pembanding setara dihitung pada prototype testing.

**Parameter 4**: Keputusan Variasi Panel, keputusan desain mana dari 26 keputusan panel yang dibawa ke prototipe? (Key Question 3 + pendukung 1-2, 4)

| Panel (keputusan) | Keputusan terpilih | Suara (dari 8) | Alasan dominan |
| --- | --- | --- | --- |
| C1 · letak informasi sisa pertemuan (v1 chip vs v2 kartu hero) | - |, |  |
| C1 · penanda tab aktif (v3 pil vs garis bawah) | - |, |  |
| C1 · susunan tab (v5 lima tab vs v6 empat tab & urutan) | - |, |  |
| C1 · v4 badge angka di tab Profil | - |, |  |
| C1 · v7 ikon tanpa label | - |, |  |
| C1 · v8 ekspektasi state "sisa pertemuan 0" | - |, |  |
| C1 · v9 deep link dari notifikasi | - |, |  |
| C1 · v10 tombol Top Up mengambang | - |, |  |
| C2 · kandidat istilah (v1 "Tiket Kelas" vs v2 "Kuota Booking Kelas" vs "Sisa Pertemuan") | - |, |  |
| C2 · bentuk penjelasan (v3 kalimat permanen vs v4 ikon tanya) | - |, |  |
| C2 · v5 contoh angka di kartu | - |, |  |
| C2 · v6 dua kolom milikmu vs kelas | - |, |  |
| C2 · v7 bar progres | - |, |  |
| C2 · v8 coach mark sekali kunjungan | - |, |  |
| C2 · v9 Pusat Bantuan tiga poin | - |, |  |
| C2 · v10 microcopy setelah daftar/batal | - |, |  |
| C3 · kekuatan warna (v1 tiga tone vs tampilan datar) | - |, |  |
| C3 · v2 ilustrasi di kartu kelas | - |, |  |
| C3 · v3 hierarki tiga tingkat | - |, |  |
| C3 · v4 ketentuan accordion | - |, |  |
| C3 · v5 empty state berilustrasi | - |, |  |
| C3 · v6 tombol state loading | - |, |  |
| C3 · v7 kartu sisa pertemuan hero | - |, |  |
| C3 · v8 konfirmasi setelah daftar | - |, |  |
| C3 · v9 badge sisa tempat kontras tinggi | - |, |  |
| C3 · v10 CTA menempel di bawah | - |, |  |

**Parameter 5**: Refleksi & Kualitatif (soal 32-35): apakah perubahan terbaca sebagai perbaikan, dan apa alasan di balik skor?

| Partisipan | Task | Skor/Nilai | Catatan |
| --- | --- | --- | --- |
| P001-P008 | Soal 32-35 (kutipan & daftar perubahan) | - | Isi kolom ini dengan ringkasan perilaku, hambatan, dan reaksi partisipan; kutipan utama dipindahkan ke bagian Lampiran |

#### Relevansi Temuan dengan Fokus/Predisposition/Be-Goals/Do-Goals

| Temuan | Predisposition/Insight Terkait | Penjelasan Relevansi |
| --- | --- | --- |
| (menunggu) Tingkat pemahaman tiap kandidat istilah & pemenang istilah | PD2-I1-I3, O2 | Menguji apakah perbaikan bahasa C2 menutup temuan terkuat pengujian sebelumnya (87,5% salah arti) sekaligus menentukan istilah final |
| (menunggu) Kesesuaian ekspektasi jalur & pemenang keputusan C1 | PD2-I4-I5, O1 | Menguji apakah bottom navigation benar-benar menjawab mental model pengguna (didukung kutipan P7) dan menentukan bentuk navigasi untuk prototipe |
| (menunggu) Arah reaksi visual C3 vs gaya lama | PD3-I1-I5, O3 | Indikasi apakah variasi tone & hierarki menjawab keluhan "polos/membosankan/simpel" (P1, P2, P8): pengukuran setara Inovatif Design pada prototype testing |
| (menunggu) Skor concept screening C1-C3 & top-box | Tiga opportunity + be-goal "ingin kembali" | Menentukan konsep mana yang layak dilanjutkan, direvisi variasinya, atau diganti |
| (menunggu) Refleksi "sebelum dan sesudah" | PD2, PD3 (lintas) | Memeriksa apakah perubahan terbaca sebagai perbaikan oleh pengguna sendiri, bukan klaim tim |

#### Catatan Inklusivitas Awal

**Hal yang dicatat selama pengujian** (aksesibilitas sensorik, kognitif, dan motorik; akan diperdalam pada evaluasi inklusivitas tersendiri):

* **Sensorik:** keterbacaan sketsa (ukuran teks stimulus kecil, keluhan serupa pernah muncul dari P1 "hapenya kekecilan" dan partisipan 44 tahun pada pengujian awal soal ukuran elemen); kontras label pada kartu istilah; pendengaran (narasumber menjawab lisan, catat bila sulit mengikuti pertanyaan yang dibacakan).
* **Kognitif:** kebingungan atas istilah atau angka (contoh angka "6 pertemuan = 6 kelas", catat bila justru menambah beban); beban 30+ butir per sesi (catat tanda kelelahan menjelang akhir); pemahaman instruksi A/B vs "perlu/tidak".
* **Motorik:** partisipan tidak diminta berinteraksi dengan prototipe (dikte ke fasilitator): justru untuk menghilangkan tuntutan motorik halus; catat bila ada partisipan yang meminta memegang perangkat/menunjuk langsung sebagai preferensi.

**Temuan awal terkait inklusivitas (jika ada):**, (menunggu pelaksanaan)

## Rekomendasi

| Konsep yang Diuji | Rekomendasi (Lanjutkan / Revisi / Ganti) | Alasan |
| --- | --- | --- |
| C1 Empat Tab, Satu Jalur |, (menunggu hasil) | **Kriteria keputusan:** *Lanjutkan* bila mayoritas (≥5 dari 8) memilih varian yang dirancang pada pasangan A/B dan ekspektasi state 0 selaras dengan rancangan. *Revisi variasi* bila konsepnya diterima tetapi detailnya kalah (mis. kartu hero kalah dari chip): ganti panelnya, jangan konsepnya. *Ganti* bila rata-rata "menjawab masalah saya" < 3 atau pengguna tidak pernah menebak jalur yang dirancang |
| C2 Sisa Pertemuan, Dijelaskan di Tempat | (menunggu hasil) | **Kriteria keputusan:** *Lanjutkan* bila minimal satu kandidat istilah mencapai ≥6 dari 8 jawaban benar tanpa penjelasan dan penjelasan kontekstual (v3/v5) menang. *Revisi variasi* bila istilah menang tapi bentuk penjelasannya kalah, atau sebaliknya. *Ganti* bila seluruh kandidat tetap dipahami sebagai "batas peserta" (artinya masalahnya bukan di istilah), dan hasilnya dibawa ke rapat tim untuk penentuan istilah final |
| C3 Pink Bertingkat |, (menunggu hasil) | **Kriteria keputusan:** *Lanjutkan* bila C3 konsisten di sisi kanan skala (lebih menarik/berwarna/modern/inovatif/rapi) dan top-box "pasti akan dipakai" tidak lebih rendah dari C1/C2. *Revisi variasi* bila arahnya positif tetapi unsur tertentu ditolak (mis. ilustrasi dinilai hiasan). *Ganti* bila tidak ada perbedaan bermakna dengan gaya lama, berarti konsep visualnya belum cukup kuat dan perlu eksplorasi ulang |

Catatan: rekomendasi membedakan **konsep** (ide di baliknya) dan **eksekusi variasi** (detail panel). Konsep yang diterima dengan variasi yang kalah tetap dilanjutkan dengan variasi pemenang, sesuai catatan bahwa tidak selamanya konsep yang jelek, terkadang eksekusi variasinya yang kurang baik.

### Lampiran

**Tautan/lampiran task & skenario lengkap:**

* Instrumen pengujian (Google Form, 35 butir) lengkap dengan stimulus dan catatan fasilitator per soal, termasuk aturan "jawaban dicatat sebelum penjelasan" (Lampiran 1).
* Naskah sesi 60 menit per fase beserta contoh dialog fasilitator dan partisipan (Lampiran 2).
* Google Form (tautan menyusul). Ekspor respons disimpan sebagai arsip data setelah sesi.

**Kutipan Partisipan (Quotes):**

| Partisipan | Kutipan (Quote) | Terkait Key Finding Mana |
| --- | --- | --- |
|, (menunggu pelaksanaan) |  |  |

Catatan: kutipan P7 dari pengujian sebelumnya ("menu nya jdi di bawah, bukan di atas") dipakai sebagai **dasar pemilihan C1** di Latar Belakang, bukan sebagai temuan pengujian ini. Nama asli partisipan tidak dicatat; cukup kode P001 sampai P008.

**Tautan/lampiran bukti visual (partisipan, lingkungan, alat yang digunakan):**

* Dokumentasi foto sesi (tatap muka) / tangkapan layar sesi Teams: (menunggu pelaksanaan; simpan dengan kode partisipan, bukan nama).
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
| 103022400003 | Rifky Muhammad Prayudhi | Latar Belakang, rantai PRInCiPleS & target peningkatan, penyusunan artefak konsep yang diuji | 25 |
| 103022400073 | Muhamad Naufal Nabillansyah | Alat ukur & metrics, metodologi survei termoderasi, kerangka analisis keputusan panel | 25 |
| 103022430015 | Aruna Jannu Rezasyah | Task/skenario/pertanyaan, fasilitator sesi, kerangka analisis pemahaman istilah | 25 |
| 103022400114 | Joanne Agnesia Nempung | Kriteria & rekrutmen partisipan, rundown & pelaksanaan, catatan inklusivitas | 25 |


