**Project 03 — Design Research Report**

## Latar Belakang

**Topik Design Research:** Memahami Pemaknaan Kuota, Navigasi, dan Kesan Visual Yogi di Aplikasi Danta Yoga.

**Apa yang ingin ditemukan/dipahami dari riset ini:**

Hasil Maze menunjukkan fungsi inti sudah berjalan baik (rata-rata 4,84/5, success rate 100%). Karena itu riset ini mencari penyebab di balik bagian yang masih lemah, dan membuktikan apakah tiga predisposition statement tim benar.

1. **Tujuan dan situasi pemakaian.** Apa yang ingin dilakukan tiap segmen saat membuka aplikasi (daftar kelas, cek kuota, top-up, lihat atau batalkan jadwal), dan dalam kondisi apa (di sela aktivitas, lewat ponsel). Ini menghasilkan be-goal, do-goal, dan motor-goal tiap persona.
2. **Pemaknaan istilah “kuota”.** Apakah pengguna benar mengira “kuota” berarti batas peserta kelas, bukan jatah pertemuan miliknya, dan bagaimana mereka menyebutnya dengan kata sendiri. Ini sekaligus menguji Predisposition 2 dan menjelaskan skor 4,7/5 pada T1.
3. **Navigasi dan hambatan.** Menu mana yang pertama diketuk, di mana pengguna ragu, apakah menu atas dirasa terlalu banyak, apakah posisi login/sign up menyulitkan pengguna baru (klaim ini bersandar pada baseline dan komentar responden karena T0 tidak dijalankan), mengapa T5 (Jadwal Saya) hanya 4,7/5, dan kapan tombol profil terasa nge-lag. Ini juga menjelaskan *misclick rate* 47,1% dan waktu penyelesaian yang lama pada task melihat kuota.
4. **Kesan terhadap tampilan.** Bagaimana pengguna merasakan warna, tata letak, tipografi, dan kenyamanan tampilan di dalam palet pink brand, dan apakah tampilan yang lebih menarik dan konsisten membuat mereka ingin kembali.
5. **Perbandingan dengan baseline.** Apakah skor *opinion scale, success rate*, waktu, dan jumlah kesalahan per task (T1-T6) sejalan dengan Maze, serta berapa skor SUS-nya terhadap patokan 68. T0 (membuka aplikasi dan masuk/mendaftar akun) tidak pernah dijalankan; klaim tentang posisi login/sign up mengacu pada baseline dan komentar responden.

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

Desain risetnya berupa evaluasi desain yang sudah ada sebelum redesain. Kami melibatkan 8 partisipan (P1 sampai P8). Datanya terkumpul lewat tiga cara yang saling melengkapi: sesi terekam berisi wawancara pembuka dan usability walkthrough think-aloud pada prototipe lama (tersedia sebagai transkrip untuk P1, P3, P4, P5, P6, P7, dan P8), Maze untuk metrik per task (seluruh 8 partisipan), serta kuesioner akhir berisi SUS dan semantic differential (seluruh 8 partisipan). Hanya P2 yang tidak memiliki transkrip, sehingga kutipannya semata-mata berasal dari kuesioner terbuka. Urutannya tetap wawancara lebih dulu supaya jawaban tentang arti "kuota kelas" belum terpengaruh oleh tampilan prototipe, dan kuesioner di akhir supaya skor mencerminkan seluruh pengalaman partisipan.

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

Topik riset ini didasarkan pada tiga predisposition dari Project 01. Predisposition pertama (PD1) adalah dugaan bahwa fungsi inti Danta Yoga (daftar kelas, top-up, dan pembatalan) sudah mudah digunakan, sehingga redesain difokuskan pada peningkatan kualitas pengalaman, bukan mengubah alur utama. Predisposition kedua (PD2) adalah dugaan bahwa istilah "kuota" ambigu dan menu di bagian atas terlalu banyak, sehingga pengguna, terutama pengguna baru, sulit menemukan informasi kuota dan bernavigasi. Predisposition ketiga (PD3) adalah dugaan bahwa tampilan visual yang lebih menarik, konsisten, dan responsif akan membuat pengalaman memesan kelas lebih menyenangkan dan mendorong pengguna kembali menggunakan Danta Yoga.

Ketiga predisposition tersebut selaras dengan empat problem framing pada Project 02, yaitu :

(1) memperjelas istilah dan tampilan informasi kuota agar tidak disalahartikan sebagai kapasitas peserta kelas;

(2) menyederhanakan navigasi awal dan memperjelas posisi login/sign up bagi pengguna baru;

(3) mempermudah akses ke Jadwal Saya, riwayat transaksi, dan kuota serta meningkatkan responsivitas tombol Profil;

(4) meningkatkan daya tarik visual melalui pengolahan warna, kontras, tipografi, ilustrasi, dan micro-interaction dengan tetap mempertahankan identitas warna pink Danta Yoga.

Sebagai konteks, evaluasi Maze pada Project 01 menunjukkan rata-rata opinion scale sebesar 4,84/5 dan success rate 100%. Namun, halaman kuota memperoleh skor 4,7/5 dan halaman Jadwal Saya memperoleh skor 4,7/5. Komentar pengguna juga menunjukkan bahwa istilah “kuota” membingungkan, menu bagian atas terlalu banyak, warna kurang menarik, dan tombol Profil terasa lambat. Skor SUS untuk desain lama belum tersedia karena evaluasi Project 01 menggunakan Maze opinion scale, bukan SUS. Oleh karena itu, riset pada Project 03 dilakukan untuk menguji kembali predisposition tersebut melalui wawancara, usability walkthrough dengan metode think-aloud, serta kuesioner setelah sesi. Hasilnya akan digunakan untuk menentukan prioritas perbaikan desain Elevate berdasarkan kebutuhan dan pengalaman pengguna.

#### Partisipan

|  |  |  |  |
| --- | --- | --- | --- |
| No. | Kode/Inisial Partisipan | Profil Singkat | Relevansi dengan Fokus/ Predisposition |
| 1 | P1 | Mahasiswa (18-23 tahun) | Melek digital, paling peka terhadap istilah "kuota" dan penataan menu (PD2, PF1, PF2) |
| 2 | P2 | Ibu rumah tangga (30-50 tahun) | Mengecek apakah kebingungan istilah dan navigasi juga muncul pada segmen utama lain (PD2, PF1, PF2) |
| 3 | P3 | Ibu rumah tangga (30-50 tahun) | Mewakili segmen ibu rumah tangga untuk mencari jadwal, riwayat, dan kuota (PD1, PF3) |
| 4 | P4 | Mahasiswa (18-23 tahun) | Melek digital dan terbiasa dompet digital, membandingkan dengan aplikasi lain (PD2, PD3, PF2, PF4) |
| 5 | P5 | Mahasiswa (18-23 tahun) | Relevan untuk akses jadwal dan kesan tampilan (PD3, PF3, PF4) |
| 6 | P6 | Mahasiswa (18-23 tahun) | Menuntut proses yang efisien dan responsif, relevan untuk tombol profil dan alur berulang (PD1, PD3, PF3) |
| 7 | P7 | Mahasiswa (18-23 tahun) | Mengusulkan menu dipindah ke bawah, relevan untuk struktur navigasi dan titik masuk (PD2, PF2, PF3) |
| 8 | P8 | Mahasiswa (18-23 tahun) | Menilai tampilan "terlalu simpel", relevan untuk kesan visual dan kejelasan alur (PD3, PF4) |

Semua partisipan adalah pengguna nyata atau calon pengguna Danta Yoga, bukan responden acak. Komposisi aktualnya 6 mahasiswa (P1, P4, P5, P6, P7, P8) dan 2 ibu rumah tangga (P2, P3). Ini berbeda dari rencana Project 02 yang memuat 3 ibu rumah tangga, 3 mahasiswa, dan 2 remaja 16-18 tahun: tidak ada satu pun partisipan remaja, sehingga klaim tentang segmen 16-18 tahun tidak dapat dibuat dari riset ini. Status pernah/belum pernah memakai aplikasi juga tidak ditanyakan secara langsung, sehingga pembagian itu tidak kami anggap sebagai temuan. Yang dapat kami pastikan, hambatan pada pemahaman istilah dan navigasi muncul pada kedua segmen yang terwakili, dua hal yang memang ditandai di baseline Maze. Persona utama, yaitu ibu rumah tangga, hanya diwakili 2 dari 8 orang, dan ini menjadi keterbatasan yang diakui.

**Catatan keterbatasan (D12):** Pola acquiescence ditemukan pada P5, yang cenderung memberi jawaban setuju pada item semantik diferensial; P7 dan P8 sudah dicek dan menjawab konsisten, sehingga P5 tetap satu-satunya kasus yang diungkap sebagai keterbatasan. Pada baseline, status pengguna baru versus lama juga tidak diukur.

**Pemetaan kode task laporan ke Task Maze (D6):**

| Kode laporan | Task (Project 03/11/12) | Task Maze (Project 03) | Kode di pengujianAwal.md |
| --- | --- | --- | --- |
| T1 | Cek Jadwal yang Sudah Dibooking | Task 1 | T5 Jadwal yang dibooking |
| T2 | Daftar Kelas | Task 2 | T4 Daftar kelas |
| T3 | Riwayat Transaksi | Task 3 | T3 Riwayat transaksi |
| T4 | Top-up / Beli Tiket Kelas | Task 4 | T2 Top-up |
| T5 | Lihat Tiket Kelas (dahulu "Lihat kuota") | Task 5 | T1 Melihat kuota kelas |
| T6 | Batalkan Kelas | Task 6 | T6 Batalkan kelas |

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
| 1.1 | Ketika diminta melakukan top-up kuota kelas, seluruh 8 partisipan berhasil menyelesaikan task dengan success rate 100% dan skor opinion 5,0/5 (100% rated 5), yang mengindikasikan bahwa alur transaksi finansial sudah sangat intuitif dan tidak memerlukan perubahan mendasar. Namun task ini mencatat misclick 35,5% dan durasi 35,6 detik, sehingga yang kuat adalah kepuasan pemakai, bukan kebebasan dari salah klik. | Maze Data (Task 4) |
| 1.2 | Ketika diminta mengecek jadwal kelas yang sudah dibooking, seluruh 8 partisipan menyelesaikan task dalam waktu rata-rata 12,3 detik dengan skor 5,0/5 dan misclick 18,5%, yang mengindikasikan bahwa alur ini adalah yang paling efisien dan menjadi benchmark untuk fitur lain. | Maze Data (Task 1) |
| 1.3 | Ketika diminta mengecek riwayat transaksi, seluruh 8 partisipan berhasil (100%) dengan skor 4,9/5, durasi 30,1 detik, dan misclick 24,1%, namun P2 menyatakan "saya bingung cari kemana" untuk menemukan riwayat top-up, yang mengindikasikan bahwa meskipun task berhasil, navigasinya masih bisa lebih intuitif. | Maze Data (Task 3), Kuesioner P2 |
| 1.4 | Ketika diminta mendaftar kelas yoga, P3 (Ibu Rumah Tangga) gagal menyelesaikan task dan menyatakan "Tidak ada tombol eksekusi" setelah klik tombol daftar, yang mengindikasikan adanya masalah prototype (block/dead-end) bukan masalah pemahaman alur namun ini satu-satunya task dengan success rate < 100% (87,5%, dengan drop-off 12,5% atau 1 dari 8 partisipan). | Maze Data (Task 2), Transkrip P3, Kuesioner P3 |
| 1.5 | Ketika P3 mencoba mendaftar kelas di Maze, ia meng-klik tombol "Daftar" tetapi halaman setelahnya tidak memiliki elemen interaktif ("Tapi di bawahnya abis. Enggak ada apa-apa. Enggak ada klik."), sehingga ia abandon task dan memberi skor 1 yang menurunkan rata-rata task ini ke 4,3 (distribusi: 13% skor 1, 25% skor 4, 63% skor 5), yang mengindikasikan bahwa masalah ini bersifat teknis pada prototype, bukan pada konsep alur pendaftaran. Angka 4,3 tetap memenuhi kriteria prioritas Project 02 (di bawah 4,5), tetapi dikecualikan dari interpretasi desain karena artefak prototipe. | Transkrip Think-aloud P3 (Maze) |
| 1.6 | Ketika mengisi kuesioner SUS, rata-rata skor SUS dari 8 partisipan adalah 77,8 (di atas patokan 68), namun dengan rentang lebar 65,0-95,0, yang mengindikasikan bahwa pengalaman penggunaan tidak merata partisipan tertentu (P2, P6, P7) masih menemui hambatan yang cukup untuk menjatuhkan skor mereka di bawah 68. | Kuesioner SUS |
| 1.7 | Ketika diminta menilai aplikasi secara keseluruhan pada semantic differential, dimensi pragmatik (Kejelasan=5,9, Kepraktisan=6,0, Prediktif=6,3) mendapat skor konsisten tinggi, yang mengindikasikan bahwa fungsionalitas dasar aplikasi sudah dipercaya dan dipahami oleh pengguna mendukung keputusan bahwa redesain tidak perlu mengubah alur utama. | Kuesioner Semantic Differential |

**Predisposition 2: Istilah "kuota" ambigu dan menu terlalu banyak perlu perjelas terminologi dan sederhanakan navigasi**

| **No.** | **Observation Statement** | **Sumber Data** |
| --- | --- | --- |
| 2.1 | Ketika ditanya "Kalau dengar kata 'kuota kelas', menurut Kakak artinya apa?", 7 dari 8 partisipan (87,5%) menjawab "batas jumlah peserta dalam satu kelas", bukan jatah pertemuan milik pengguna, yang mengindikasikan bahwa istilah "kuota" secara konsisten disalahartikan oleh mayoritas pengguna. Pada transkrip P4 bahkan terlihat pemahamannya bergeser dua kali: awalnya "jumlah maksimum orang-orang yang ikut kelasnya", lalu "kuota kayak mobile data yang bisa dipake dalam kelas". | Kuesioner & Transkrip (semua partisipan) |
| 2.2 | Ketika diminta mencari kuota kelas di Maze, P1 awalnya menyatakan "Kuota di aplikasi ini, batas jumlah. Oh, atau ini nggak sih?" lalu baru kemudian menyadari bahwa "jumlah pertemuan yang masih bisa saya ikuti", yang mengindikasikan bahwa pemahaman istilah membutuhkan proses tebak-menebak yang seharusnya tidak perlu terjadi. | Transkrip P1 (Maze/Wawancara Akhiran) |
| 2.3 | Ketika diwawancarai setelah sesi, P1 menyatakan kesan awal "kuota" sebagai "batas peserta misalnya kuota 32, berarti batasnya sampai 32 dong", namun setelah diberi penjelasan baru memahami bahwa "kuotanya tinggal berapa ya, berarti itu jumlah kelas yang masih bisa diikutin gitu", yang mengindikasikan bahwa istilah tersebut hanya dipahami setelah edukasi/penjelasan, bukan secara mandiri. | Transkrip Wawancara Akhiran P1 |
| 2.4 | Ketika P3 (Ibu Rumah Tangga) ditanya di wawancara pembuka tentang arti "kuota kelas", ia menjawab "Pembatasan jumlah aplikan yang ikut, yang boleh ikut", yang mengindikasikan bahwa bahkan partisipan yang familiar dengan aplikasi booking pun salah mengartikan istilah ini. | Transkrip Think-aloud P3 (Wawancara) |
| 2.5 | Ketika P5 (Mahasiswa) ditanya arti "kuota kelas", ia menjawab "batas member untuk kelas", yang mengindikasikan bahwa mahasiswa dengan literasi digital tinggi pun tidak terlepas dari salah interpretasi istilah ini. | Transkrip P5 |
| 2.6 | Ketika P6 (Mahasiswa) ditanya arti "kuota kelas", ia menjawab dengan bercanda "Kota yang berkelas? Berkelas", yang mengindikasikan bahwa istilah ini bahkan tidak langsung terpahami secara serius oleh pengguna muda istilah tersebut tidak mengarahkan ke arti yang dimaksud. | Transkrip P6 |
| 2.7 | Ketika diminta menemukan kuota kelas (Task 5), task ini memiliki misclick rate 32,8% dan waktu rata-rata 43,8 detik salah satu yang tertinggi dan terlama di antara semua task, yang mengindikasikan bahwa meskipun success rate 100%, pengguna harus mencari-cari di beberapa tempat sebelum menemukan informasi kuota. | Maze Data (Task 5) |
| 2.8 | Ketika P2 (Ibu Rumah Tangga) menyebutkan task tersulit adalah "menemukan riwayat top-up" karena "saya bingung cari kemana", dan juga menyarankan perbaikan bahwa "cukup repot kalau harus tekan tombol yang di atas buat pindah-pindah", yang mengindikasikan bahwa navigasi atas (navigation drawer) tidak sesuai mental model pengguna dari segmen utama (ibu rumah tangga). | Kuesioner P2 |
| 2.9 | Ketika P3 menyarankan bahwa "Fitur top up yang ada di profil dengan yang ada di tombol bawahnya redundant", yang mengindikasikan bahwa fitur yang sama tersedia di dua tempat berbeda dan membuat informasi architecture membingungkan pengguna mengharapkan satu jalur yang konsisten. | Kuesioner P3 |

**Predisposition 3: Tampilan visual lebih menarik, konsisten, dan responsif tingkatkan hedonic quality**

| **No.** | **Observation Statement** | **Sumber Data** |
| --- | --- | --- |
| 3.1 | Ketika diminta menilai dimensi "Inovatif Design" pada semantic differential, rata-rata skor hanya 4,0/7 (terendah dari seluruh dimensi), dengan P4 memberi 1/7 dan P2 memberi 2/7, yang mengindikasikan bahwa tampilan aplikasi dianggap tidak inovatif/tidak segar oleh pengguna. | Kuesioner Semantic Differential |
| 3.2 | Ketika diminta menilai "Ketertarikan" (membosankan–menarik), P4 memberi skor 1/7 dan berkomentar "Terlalu membosankan cari UI design yang cocok buat target audience tapi tetap bagus", yang mengindikasikan bahwa setidaknya segmen mahasiswa melek digital merasa tampilan saat ini gagal menarik perhatian mereka. | Kuesioner P4, Semantic Differential |
| 3.3 | Ketika P1 mengomentari tampilan dalam wawancara akhir, ia menyatakan "Bagus, tapi terlalu polos menurut aku" dan menyarankan "harusnya ada tampilan yang kayak logo-logo apa gitu, warna-warna apa", yang mengindikasikan bahwa pengguna merasa layout terlalu minimalis dan membutuhkan elemen visual tambahan seperti ilustrasi atau variasi warna. | Transkrip Wawancara Akhiran P1 |
| 3.4 | Ketika P1 memberikan komentar penutup, ia menyatakan "Kurang berwarna aja", yang mengindikasikan bahwa palet pink monokrom terasa terlalu monoton dan membutuhkan variasi tone/aksen warna. | Transkrip Wawancara Akhiran P1 |
| 3.5 | Ketika P5 diminta mengomentari warna dan tampilan, ia menyatakan "Warnanya adem" dan memberi skor Ketertarikan 7/7, yang mengindikasikan bahwa warna pink sebagai identitas brand tidak perlu diubah tetapi diapresiasi sebagai "adem" redesain bisa menambahkan variasi tone tanpa menghilangkan kesan ini. | Kuesioner P5, Transkrip P5 |
| 3.6 | Ketika P2 memberikan kesan tampilan, ia menyatakan "terlalu banyak teks", yang mengindikasikan bahwa hierarki tipografi kurang baik konten yang terlalu banyak teks tanpa visual pendukung membuat halaman terasa berat. | Kuesioner P2 |
| 3.7 | Ketika P4 menyarankan satu hal yang ingin diubah, ia menyatakan "Ku bakal nyari desainer untuk membikin penampakan aplikasi ini lebih menarik", yang mengindikasikan bahwa ekspektasi visual mahasiswa melek digital belum terpenuhi dan ini berdampak pada kesan keseluruhan. | Kuesioner P4 |
| 3.8 | Ketika seluruh partisipan menilai dimensi pragmatik (rata-rata 5,9-6,3/7) namun dimensi hedonic lebih rendah (Ketertarikan=5,1, Kesan=5,5, Inovatif=4,0), gap ini mengindikasikan bahwa aplikasi dianggap "berfungsi dengan baik" tetapi belum "menyenangkan untuk dipakai" persis sesuai hipotesis Elevate. | Kuesioner Semantic Differential |

#### Key Findings

| **Predisposition** | **Tema Umum / Key Finding** |
| --- | --- |
| **PD1: Fungsi inti sudah baik** | **Terkonfirmasi.** Rata-rata SUS 77,8 (di atas 68), semua task utama (top-up, cek jadwal, cek riwayat) mencapai success rate 100% dengan skor opinion 4,9+. Dimensi pragmatik pada semantic differential konsisten tinggi (5,9 sampai 6,3). Satu-satunya kegagalan (Task Booking, 87,5%) bersifat teknis pada prototype, bukan pada konsep alur. Redesain memang sebaiknya fokus pada kualitas pengalaman, bukan mengubah alur utama. |
| **PD2: Istilah "kuota" ambigu & navigasi membingungkan** | **Terkonfirmasi kuat.** 87,5% (7/8) partisipan salah mengartikan "kuota" sebagai batas peserta kelas, bukan jatah pertemuan milik pengguna. Task "Melihat Kuota" tetap menjadi salah satu dengan misclick rate dan durasi tertinggi (32,8%, 43,8 detik). Pengguna IRT (P2) mengeluhkan navigasi atas yang repot dan lebih mengharapkan navigasi bawah yang familiar. Redundansi fitur top-up di dua lokasi (profil dan tombol bawah) membingungkan. |
| **PD3: Tampilan visual kurang menarik** | **Terkonfirmasi.** Skor "Inovatif Design" paling rendah (4,0/7). P4 memberi skor 1/7 untuk Ketertarikan dan menyebut tampilan "terlalu membosankan", bahkan di transkrip menyebutnya "soo fucking boring" dan "the most mediocre app". P1 menyebut "terlalu polos" dan "kurang berwarna," sedangkan P8 menilainya "terlalu simpel." Gap antara dimensi pragmatik (5,9-6,3) dan hedonic (4,0-5,5) mengonfirmasi bahwa aplikasi fungsional tapi belum menyenangkan sesuai arah Elevate. Namun, P5 menyebut "warnanya adem" bisa berarti identitas pink tetap diapresiasi, redesain cukup menambah variasi tone, ilustrasi, dan hierarki tipografi. |
| **Emergent: Feedback sistem tidak transparan** | **Temuan baru.** Tidak ada konsensus tentang konsekuensi pembatalan kelas (hangus vs dikembalikan). 5 dari 8 partisipan (62,5%) menjawab "hangus" atau "tidak tahu, aplikasi tidak menjelaskan", padahal aturannya pertemuan dikembalikan. P4 memberi skor terendah (2/5) untuk rasa tenang saat transaksi. P3 menyatakan "Tidak ada tombol eksekusi." P4 di transkrip juga menyoroti ketidakcocokan desain dengan persona utama ("the majority of people visiting the website are going to be middle-aged moms... I don't imagine it'd be easy for the target demographic"). Ini menunjukkan masalah feedback/konfirmasi yang belum teridentifikasi secara eksplisit di predisposition awal namun berdampak langsung pada be-goal "merasa tenang, aman, dan percaya diri." |

## Lampiran

#### Bukti Primary dan Secondary Research

**Tautan/lampiran bukti primary research (transkrip, rekaman, catatan):**

Transkrip wawancara dan think-aloud tersedia untuk 7 dari 8 partisipan, yaitu P1 (dua berkas: Maze dan wawancara akhiran), P3, P4, P5, P6, P7, dan P8. Hanya P2 yang tidak memiliki transkrip, sehingga kutipan P2 berasal dari jawaban kuesioner terbuka, bukan transkrip.

<https://docs.google.com/document/d/1mr4N0BHhmDGxxfUcgyzwuTt0Ne9jNm7x/edit?usp=sharing&ouid=109856610513174630641&rtpof=true&sd=true>

<https://docs.google.com/document/d/1EAmjwqg2y-oj7Oe-Ltb1MZvfLoQEev6_/edit?usp=drive_link&ouid=109856610513174630641&rtpof=true&sd=true>

<https://drive.google.com/file/d/1htypXiEinaSqUi8_pY2S7yaGAL0q20ZT/view?usp=drive_link>

<https://drive.google.com/file/d/1kY1L2tl1VN1ehWj452jeEX-UzazG7f56/view?usp=sharing>

<https://drive.google.com/file/d/14K6zsg1ZlBN-KyI_sPYWAq81z9_LmzKE/view?usp=drive_link>

<https://drive.google.com/file/d/1-EL4ZduGkkjsbNnoxpVHGMqeliiP9h7A/view?usp=drive_link>

![Bukti visual 1](../gambar/project3_image1.png)

**Bukti secondary research (ringkasan literatur):**

Ringkasan literatur yang dipakai: Dykes (2026) menyoroti microcopy informasional yang jelas untuk membantu pengguna memahami informasi; Cardello (2014) membahas kesulitan menemukan fitur karena struktur informasi dan desain navigasi; Lavie dan Tractinsky (2004) mengkaji dimensi *classical aesthetics* dan *expressiv aesthetics* pada persepsi estetika visual. Referensi pendukung lain tercantum pada tabel Referensi Literatur di bawah.

#### Kutipan Partisipan

| **Partisipan** | **Kutipan (Quotes)** | **Key Finding** |
| --- | --- | --- |
| P1 (Mahasiswa) | "Kuota di aplikasi ini, batas jumlah. Oh, atau ini nggak sih? ... Ya ini, jumlah pertemuan yang masih bisa saya ikuti." | Istilah "kuota" membingungkan awalnya ditafsirkan sebagai batas peserta, baru kemudian dipahami setelah melihat konteks (PD2) |
| P1 (Mahasiswa) | "Tadi yang kuota itu apa sih kepikirannya? Batas peserta. Ya kan misalnya kuota 32, berarti batasnya sampai 32 dong." | Konfirmasi salah interpretasi "kuota" = kapasitas kelas (PD2) |
| P1 (Mahasiswa) | "Bagus, tapi terlalu polos menurut aku. Harusnya agak, ada tampilan yang kayak logo-logo apa gitu, warna-warna apa." | Tampilan terlalu minimalis, perlu elemen visual tambahan (PD3) |
| P1 (Mahasiswa) | "Kurang berwarna aja." | Palet monokrom terasa monoton (PD3) |
| P2 (IRT) | "Cukup repot kalau harus tekan tombol yang di atas buat pindah-pindah." | Navigasi atas (navigation drawer) tidak sesuai mental model pengguna IRT (PD2) |
| P2 (IRT) | "Terlalu banyak teks." | Hierarki tipografi kurang baik, konten terasa berat (PD3) |
| P3 (IRT) | "Pembatasan jumlah aplikan yang ikut, yang boleh ikut." *(tentang arti "kuota kelas")* | Bahkan pengguna familiar dengan booking salah arti (PD2) |
| P3 (IRT) | "Kalau aplikasinya aja udah kayak bodoh, ya kita nggak percaya lah. Look smart, look kayak bisa dipercaya gitu." | Tampilan mempengaruhi kepercayaan pengguna (PD3) |
| P3 (IRT) | "Tapi di bawahnya abis. Enggak ada apa-apa. Enggak ada klik. ... Ini apaan lah ini. Gak bisa malah nge-refresh terus." | Dead-end pada prototype pendaftaran kelas (Emergent) |
| P3 (IRT) | "Fitur top up yang ada di profil dengan yang ada di tombol bawahnya redundant." | Redundansi fitur membingungkan information architecture (PD2) |
| P4 (Mahasiswa) | "Terlalu membosankan cari UI design yang cocok buat target audience tapi tetap bagus." | Visual tidak memenuhi ekspektasi segmen melek digital (PD3) |
| P4 (Mahasiswa) | "The website design is soo fucking boring." *(kesan pertama saat sesi dimulai)* | Keluhan visual paling tajam dari seluruh partisipan, memperkuat temuan PD3 |
| P4 (Mahasiswa) | "At first kayak...jumlah maksimum orang-orang yang ikut kelasnya, tapi pas ngeliat top-up jadi bingung. So like, I thought 'kuota' kayak mobile data yang bisa dipake dalam kelas gitu...that's kinda stupid." *(tentang arti "kuota kelas")* | Pemahaman bergeser dua kali — pola sama dengan P3 yang tidak stabil, plus satu interpretasi baru ("mobile data dalam kelas") yang memperkuat PD2 |
| P4 (Mahasiswa) | "It's super conventional design." | Tampilan dinilai tidak menawarkan kebaruan, konsisten dengan skor Inovatif 4,0/7 (PD3) |
| P4 (Mahasiswa) | "The streets are calling it the most mediocre app you've used." | Kesan keseluruhan rendah, konsisten dengan skor Ketertarikan 1/7 (PD3) |
| P4 (Mahasiswa) | "I'm pretty sure the majority of people visiting the website are going to be middle-aged moms... I don't imagine it'd be easy for the target demographic to be using this thing." *(tentang target pengguna)* | Menyoroti ketidakcocokan desain dengan persona utama (IRT) — relevan dengan keterbatasan komposisi segmen (Emergent, lihat keputusan D17) |
| P4 (Mahasiswa) | "Tidak tahu, aplikasi tidak menjelaskan." *(tentang kuota setelah pembatalan)* | Feedback pembatalan tidak transparan (Emergent) |
| P5 (Mahasiswa) | "Batas member untuk kelas." *(tentang arti "kuota kelas")* | Mahasiswa literasi digital tinggi pun salah arti (PD2) |
| P5 (Mahasiswa) | "Warnanya adem." | Warna pink brand diapresiasi tapi bukan karena inovatif (PD3) |
| P6 (Mahasiswa) | "Kota yang berkelas? Berkelas." *(tentang arti "kuota kelas")* | Istilah tidak mengarahkan pemahaman sama sekali (PD2) |
| P6 (Mahasiswa) | "Oh ini batalkan. Aku nyari-nyari kok." | Fitur pembatalan kurang visible, perlu pencarian (Emergent) |
| P6 (Mahasiswa) | "batas jumlah peserta dalam satu kelas" *(tentang arti "kuota kelas")* | Salah arti yang sama dengan mayoritas (PD2) |
| P7 (Mahasiswa) | "menu nya jadi di bawah, bukan di atas" *(hal yang ingin diubah)* | Langsung mengusulkan struktur navigasi yang kini diwakili konsep C1 (PD2) |
| P7 (Mahasiswa) | "oke, lucu karna pink" *(tentang warna dan tampilan)* | Warna pink tetap diapresiasi, jadi yang ditambah variasi bukan warna baru (PD3) |
| P7 (Mahasiswa) | "batas jumlah peserta dalam satu kelas" *(tentang arti "kuota kelas")* | Salah arti, memperkuat temuan terminologi (PD2) |
| P7 (Mahasiswa) | "lebih ke instruksinya, kata 'profil' baru muncul di akhir kalimat" *(soal task tersulit)* | Skenario instruksi Maze ikut menentukan kesulitan, bukan hanya antarmuka (Emergent) |
| P8 (Mahasiswa) | "design nya lebih di unikkan, terlalu simpel" *(hal yang ingin diubah)* | Ekspektasi kebaruan visual belum terpenuhi (PD3) |
| P8 (Mahasiswa) | "batas jumlah peserta dalam satu kelas" *(tentang arti "kuota kelas")* | Salah arti, memperkuat temuan terminologi (PD2) |
| P8 (Mahasiswa) | "tidak tahu, aplikasi tidak menjelaskan" *(soal nasib kuota setelah batal)* | Feedback pembatalan tidak transparan (Emergent) |

#### Bukti Visual

![Bukti visual 2](../gambar/project3_image2.png)
![Bukti visual 3](../gambar/project3_image3.png)

![Bukti visual 4](../gambar/project3_image4.png)

#### Referensi Literatur

| **No.** | **Referensi** | **Sumber** | **Relevansi** |
| --- | --- | --- | --- |
| 1 | Nielsen, J. (1994). Usability Engineering | Academic Press | Framework heuristik usability terutama H1 (Visibility of System Status) dan H2 (Match Between System and Real World) yang relevan dengan masalah terminologi "kuota" dan feedback pembatalan |
| 2 | Brooke, J. (1996). SUS: A Quick and Dirty Usability Scale | Usability Evaluation in Industry | Dasar perhitungan SUS; patokan skor 68 sebagai threshold "acceptable" |
| 3 | Kurosu, M. & Kashimura, K. (1995). Apparent Usability vs. Inherent Usability | CHI '95 Conference | Hubungan tampilan visual dengan persepsi usability mendukung temuan P3 ("Look smart, look kayak bisa dipercaya") |
| 4 | Hassenzahl, M. (2004). The Interplay of Beauty, Goodness, and Usability in Interactive Products | Human-Computer Interaction | Konsep pragmatic vs hedonic quality mendukung gap yang ditemukan di semantic differential |
| 5 | Budiu, R. (2014). Memory Recognition and Recall in User Interfaces | Nielsen Norman Group | Relevansi istilah yang familiar (recognition over recall) mendukung rekomendasi penggantian "kuota" ke istilah yang lebih dikenal |
| 6 | Dykes, B. (2026). The 3 C's of Informational Microcopy | Nielsen Norman Group | Microcopy yang jelas dan relevan membantu pengguna memahami informasi serta menentukan tindakan yang tepat |
| 7 | Cardello, J. (2014). Low Findability and Discoverability: Four Testing Methods to Identify the Causes | Nielsen Norman Group | Kesulitan menemukan fitur berkaitan dengan struktur informasi maupun desain navigasi |
| 8 | Lavie, T. & Tractinsky, N. (2004). Assessing dimensions of perceived visual aesthetics of web sites | International Journal of Human-Computer Studies | Dua dimensi estetika visual (*classical* dan *expressiv aesthetics*) untuk menilai tampilan Danta Yoga |

#### Perbandingan dengan temuan riset dengan skor SUS sebelumnya

1. **Skor SUS sebagai baseline baru**

Project 01 belum memakai SUS, jadi skor SUS rata-rata 77,8 dari riset ini menjadi baseline kuantitatif formal pertama. Dengan skor ini, aplikasi berada di kategori Good, sekitar 7,5 poin di bawah ambang Excellent (85,3). Tiga partisipan (P2, P6, dan P7) berada di bawah patokan 68, menandakan bahwa pengalaman belum konsisten untuk semua segmen.

2. **Opinion scale task-level**

Rata-rata opinion scale riset ini (4,67/5) sedikit lebih rendah dari baseline Project 01 (4,84/5), perbedaan -0,17 poin. Penurunan ini terutama disebabkan oleh Task Mendaftar Kelas (4,3; nilai mentah 4,25, vs 5,0 baseline) yang dipengaruhi masalah prototype. Bila task tersebut dikecualikan, rata-rata menjadi 4,75/5, jauh lebih dekat ke baseline.

3. **Konfirmasi masalah yang sama**

* Istilah "kuota" tetap menjadi masalah terbesar bahkan lebih terkonfirmasi (87,5% salah arti vs temuan kualitatif di Project 01).
* Melihat Kuota tetap menjadi task dengan misclick rate dan durasi tinggi (32,8%, 43,8 detik), meskipun membaik dibanding baseline (47,1%, 98,7 detik).
* Navigasi tetap membingungkan untuk segmen IRT.

4. **Temuan baru yang melengkapi baseline**

* Feedback pembatalan tidak pernah teridentifikasi eksplisit di Project 01, namun riset ini mengungkap bahwa 62,5% partisipan (5 dari 8) tidak tahu atau salah tentang konsekuensi pembatalan.
* Gap hedonic vs pragmatic terkuantifikasi untuk pertama kali lewat semantic differential.
* Redundansi fitur (top-up di profil vs tombol bawah) teridentifikasi sebagai masalah information architecture baru.

5. **Tidak ada temuan yang membantah baseline**

Seluruh temuan memperkuat dan memperdalam baseline, bukan membantahnya. Arah Elevate semakin terkonfirmasi karena fungsionalitas dasar sudah kuat (SUS 77,8, success rate 100% untuk 5 dari 6 task) namun aspek hedonic (Inovatif 4,0/7), terminologi, dan feedback sistem masih perlu perbaikan signifikan.

### Aktivitas/Kontribusi Masing-masing Anggota

|  |  |  |  |
| --- | --- | --- | --- |
| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| 103022430015 | Aruna Jannu Rezasyah | Pertanyaan Interview/Survey, Sumber pencarian Literature Review | 25 |
| 103022400003 | Rifky Muhammad Prayudhi | Metodologi, Bukti Secondary | 25 |
| 103022400073 | Muhamad Naufal Nabillansyah | Temuan/Findings, Partisipan, Catatan(Redesign) | 25 |
| 103022400114 | Joanne Agnesia Nempung | Latar Belakang, Perbandingan Temuan Riset dengan skor SUS Seelumnya | 25 |
