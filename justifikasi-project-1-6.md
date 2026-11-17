# Justifikasi Project 01 sampai 06

**Danta Yoga Studio, SE-48-01, S1 Rekayasa Perangkat Lunak, Universitas Telkom**

Dokumen ini disiapkan untuk monev. Isinya alasan di balik keputusan tiap project, bukan ringkasan ulang isi laporan. Setiap bagian menjawab empat hal: project ini menjawab pertanyaan apa, keputusan apa yang diambil, mengapa pilihan itu dipakai dan pilihan lain tidak, serta bukti apa yang bisa ditunjuk.

**Cara memakai:** bagian "Kalimat siap pakai" untuk bicara di depan penguji. Bagian "Jika penguji bertanya" untuk pertanyaan susulan. Bagian "Bukti" untuk menunjukkan lokasi angka di dokumen.

**Bank pertanyaan penguji** yang lebih lengkap, termasuk pertanyaan dari kelompok lain dan pola di baliknya, ada di `jawaban-pertanyaan-monev.md`.

**Catatan angka.** Dokumen lama masih mencampur beberapa angka. Dokumen ini memakai angka yang sudah diputuskan tim: T1 melihat kuota 4,7 (bukan 4,6), T3 riwayat 4,8, T6 pembatalan 4,9. Angka 4,7 adalah yang mereproduksi rata-rata 4,84. Setiap penyimpangan di dokumen sumber dicatat di bagian "Batas klaim" di akhir.

---

## Benang merah satu menit

| Project | Pertanyaan yang dijawab | Keputusan inti | Serahan ke project berikutnya |
|---|---|---|---|
| 01 | Kondisi awal aplikasi seperti apa, dan arah perbaikan apa yang masuk akal? | Arah Elevate, tiga predisposition, PD1 sebagai batasan | Baseline 4,84 dan tiga hipotesis masalah |
| 02 | Masalah mana yang digarap, dan bagaimana membuktikannya? | Empat problem framing, triangulasi, delapan partisipan direncanakan | Fokus riset, task T1-T6, metode dan kriteria perbandingan |
| 03 | Apa buktinya di pengguna nyata? | Enam partisipan, SUS 77,5, 83,3% salah arti "kuota", Inovatif 3,8/7 | Temuan kuantitatif dan kualitatif yang terverifikasi |
| 04 | Apa makna temuan itu bagi pengalaman pengguna? | 15 insight, 5 problem space, 5 JTBD | Masalah yang sudah diterjemahkan ke kebutuhan psikologis |
| 05 | Peluang mana yang dipilih, dan prinsip desainnya apa? | Tiga opportunity, enam design principle, guardrail PD1 | Arah desain yang bisa dieksekusi |
| 06 | Solusi seperti apa yang diusulkan, dan bagaimana mengujinya? | Sepuluh konsep, tiga konsep terpilih, 30 panel variasi, concept test plan | Konsep dan rencana validasi |

Kalimat penghubungnya: Project 01 menemukan di mana masalahnya, Project 02 menentukan cara membuktikannya, Project 03 mengumpulkan buktinya, Project 04 menjelaskan artinya, Project 05 memilih peluang yang layak dikerjakan, dan Project 06 mengubah peluang itu menjadi konsep yang bisa diuji.

---

## Project 01: Baseline dan Predispositions

### Pertanyaan yang dijawab

Seberapa baik desain lama bekerja, dan perbaikan seperti apa yang sepadan dilakukan? Project ini tidak mencari solusi. Tugasnya menetapkan titik awal yang bisa diukur dan merumuskan dugaan awal yang nanti diuji.

### Keputusan dan alasan

| Keputusan | Alasan | Bukti | Konsekuensi |
|---|---|---|---|
| Memakai hasil Maze sebagai baseline kuantitatif | Perlu angka pembanding agar perubahan di project berikutnya bisa dinilai, bukan diklaim | Rata-rata opinion scale 4,84/5, success rate 100%, 47 jawaban task | Semua perbandingan di Project 03 memakai skor task, misclick, dan durasi yang sama |
| Memilih arah Elevate | Fungsi inti sudah berjalan, masalahnya ada pada kemudahan menemukan informasi, kejelasan istilah, dan kualitas pengalaman | T1 melihat kuota 4,7/5 dengan misclick 47,1% dan durasi 98,7 detik; T5 jadwal 4,7/5 | Redesain tidak menambah fitur baru dan tidak mengubah alur inti |
| Merumuskan tiga predisposition | Temuan perlu dikelompokkan menjadi dugaan yang bisa diuji, bukan dibiarkan sebagai daftar keluhan | PD1 fungsi inti baik, PD2 istilah dan navigasi, PD3 visual dan hedonic | Project 03 menguji ketiganya; Project 04 menurunkannya menjadi insight |
| Memperlakukan PD1 sebagai batasan | Mengubah alur yang sudah bernilai 4,9 sampai 5,0 berisiko menurunkan pengalaman | Top-up 5,0, daftar kelas 5,0, pembatalan 4,9 | Muncul guardrail "SUS tidak boleh turun di bawah 77,5" di Project 05 dan 06 |
| Mempertahankan warna pink, tetapi menambah variasi tone | Keluhan pengguna bukan pada warna dasarnya, melainkan pada tampilan yang monoton | P1 menyebut "kurang berwarna", P5 menyebut "warnanya adem" | Fokus visual diarahkan ke tone, kontras, tipografi, ilustrasi, dan micro-interaction |

### Mengapa bukan pilihan lain

**Bukan Extend, Scale, atau Pivot.** Ketiga arah itu masuk akal kalau ada kebutuhan fitur baru atau pasar baru yang belum terlayani. Baseline tidak menunjukkan itu. Semua task berhasil, dan skor task inti berada di 4,9 sampai 5,0. Yang rendah adalah kemudahan menemukan, kejelasan istilah, dan daya tarik visual. Karena itu Elevate lebih tepat: memperbaiki kualitas pengalaman di dalam fungsi yang sudah ada.

**Bukan redesain menyeluruh.** Redesain menyeluruh berarti mengubah alur yang sudah terbukti berhasil. Risikonya lebih besar daripada manfaatnya. PD1 sengaja dipakai sebagai pagar agar tim tidak merombak hal yang sudah baik.

**Bukan memperbaiki semua temuan sekaligus.** Ada lima kategori temuan: terminologi, navigasi, visual, responsivitas, dan konsistensi. Project 02 memilih empat fokus karena kelima kategori itu tidak sama kuatnya bukti dan dampaknya. Konsistensi antarmuka masuk ke fokus navigasi dan visual, bukan menjadi fokus tersendiri.

### Kalimat siap pakai

"Project 01 menunjukkan aplikasi lama sudah berfungsi: rata-rata 4,84 dari 5 dan semua task berhasil. Karena itu kami tidak memilih arah Extend atau Scale. Kami memilih Elevate, karena masalahnya bukan fungsi yang belum ada, melainkan pengalaman yang belum matang. Tugas melihat kuota butuh 98,7 detik dengan misclick 47,1%, padahal pengguna akhirnya berhasil. Kegagalan di sini adalah biaya usaha, bukan kegagalan fungsi."

### Jika penguji bertanya

| Pertanyaan | Jawaban |
|---|---|
| Kenapa baseline tidak memakai SUS? | Project 01 memakai Maze opinion scale, bukan SUS. Ini keterbatasan yang kami akui. Project 03 kemudian menjadikan SUS 77,5 sebagai baseline formal pertama, dengan patokan 68. |
| Kenapa angka kuota disebut 4,7, sedangkan dokumen lama menulis 4,6? | Keputusan tim memakai 4,7 karena hanya angka itu yang mereproduksi rata-rata 4,84. Angka 4,6 masih ada di dokumen lama dan sudah masuk daftar perbaikan. Untuk monev, gunakan 4,7 dan sebut sumbernya di `pengujianAwal.md` Tabel 3.2. |
| Kalau success rate 100%, kenapa masih disebut bermasalah? | Berhasil tidak sama dengan mudah. Pengguna bisa menyelesaikan task sambil menebak dan mengulang klik. Misclick 47,1% dan durasi 98,7 detik menunjukkan biaya usaha yang tinggi. |
| Kenapa jumlah responden per task berbeda-beda? | Itu jumlah jawaban Maze per task, bukan jumlah partisipan baru. Rentangnya 7 sampai 10 jawaban per task. Kami membacanya sebagai indikasi arah, bukan angka statistik. |
| Kenapa hanya tiga predisposition? | Tiga itu memisahkan tiga kelompok masalah yang berbeda: fungsi inti, istilah dan navigasi, serta visual. Ketiganya kemudian diuji, bukan langsung dianggap benar. |

### Bukti yang bisa ditunjuk

`project1.md`: rekap skor UAT, alasan Elevate, tiga predisposition, experience model, peta klasifikasi masalah.
`pengujianAwal.md`: Tabel 3.2 untuk skor, misclick, dan durasi baseline.

---

## Project 02: Problem Framing dan Design Research Plan

### Pertanyaan yang dijawab

Masalah mana yang layak digarap lebih dulu, dan bagaimana membuktikan bahwa masalah itu nyata? Project ini mengubah tiga predisposition menjadi empat rumusan masalah yang lebih tajam, lalu menyusun rencana riset untuk mengujinya pada desain lama.

### Keputusan dan alasan

| Keputusan | Alasan | Bukti | Konsekuensi |
|---|---|---|---|
| Menetapkan empat problem framing | Tiga predisposition masih terlalu luas. Empat framing memisahkan terminologi, navigasi awal, akses fitur berulang, dan kualitas visual | Project 01 menunjukkan empat kelompok keluhan yang berbeda | Project 03 punya empat fokus riset yang bisa dilacak |
| Memakai template masalah, dampak, ruang lingkup, dan hal di luar ruang lingkup | Template memaksa tim menyebut batas. Tanpa batas, redesain mudah melebar ke fitur baru | Setiap framing menyebut alur yang tidak diubah, misalnya top-up 5,0 dan pembatalan 4,9 | Ruang lingkup terkunci sebelum riset dimulai |
| Memakai triangulasi: wawancara, walkthrough think-aloud, kuesioner | Maze memberi tahu di mana pengguna tersendat, tetapi tidak menjelaskan mengapa. Wawancara menjawab sebab, think-aloud melihat perilaku, kuesioner mengukur pengalaman | Metode di bagian Activities and Method | Temuan tidak bergantung pada satu cara pengumpulan data |
| Menyamakan task T1-T6 dengan skenario Maze, lalu menambah T0 untuk pengguna baru | Perbandingan hanya sah kalau task-nya sama. T0 menjawab komentar tentang posisi login dan sign up | Tabel evaluasi desain lama di Project 02 | Hasil Project 03 bisa dibandingkan langsung dengan baseline |
| Merencanakan delapan partisipan: tiga IRT, tiga mahasiswa, dua remaja | Dua kali jumlah anggota tim, dengan komposisi yang mewakili persona utama dan calon pengguna | Bagian Participants and Context | Target delapan menjadi acuan; pelaksanaannya menjadi enam dan dicatat sebagai keterbatasan |
| Menetapkan kriteria prioritas: skor di bawah 4,5 atau selisih lebih dari 0,5 | Kriteria ditetapkan sebelum data keluar, supaya prioritas tidak dipilih setelah melihat hasil | Bagian cara membandingkan dengan baseline | Keputusan prioritas bisa dipertanggungjawabkan, bukan berdasarkan selera |

### Mengapa bukan pilihan lain

**Bukan survei saja.** Survei bisa mengukur kepuasan, tetapi tidak menjelaskan alasan di balik salah arti istilah "kuota". Wawancara dan think-aloud memberi sebab, bukan hanya angka.

**Bukan FGD.** FGD menghemat waktu, tetapi pendapat peserta bisa saling memengaruhi. Untuk usability walkthrough, satu peserta satu sesi lebih jujur karena tidak ada tekanan sosial.

**Bukan diary study.** Diary study cocok untuk kebiasaan jangka panjang. Masalah di sini bisa diamati dalam satu sesi, dan waktu penelitian terbatas.

**Bukan usability test saja.** Usability test menunjukkan task berhasil atau gagal, tetapi tidak menangkap makna istilah dan kesan visual. Dua hal itu justru inti PD2 dan PD3.

### Kalimat siap pakai

"Project 02 bukan daftar masalah baru. Isinya penerjemahan tiga predisposition menjadi empat fokus yang punya batas jelas. Kami memilih triangulasi karena Maze hanya memberi tahu di mana pengguna tersendat, bukan mengapa. Tugasnya juga kami samakan dengan baseline, supaya hasil Project 03 bisa dibandingkan apple to apple. Delapan partisipan adalah target; yang terwujud enam, dan itu kami tulis apa adanya."

### Jika penguji bertanya

| Pertanyaan | Jawaban |
|---|---|
| Kenapa merencanakan delapan partisipan kalau akhirnya hanya enam? | Delapan adalah target berdasarkan dua kali jumlah anggota tim dan komposisi segmen. Pelaksanaannya, P7 dan P8 belum diwawancarai. Semua persentase di Project 03 memakai pembagi enam, dan tabel partisipan menandai P7-P8 sebagai belum diwawancarai. |
| Kenapa T0 tidak pernah dijalankan? | T0 memang direncanakan untuk pengguna baru, tetapi tidak terlaksana. Klaim tentang navigasi awal karena itu bersandar pada komentar baseline, bukan pada data T0. Ini keterbatasan yang kami sebut, bukan bukti yang kami klaim. |
| Kenapa empat problem framing, bukan tiga atau lima? | Empat itu memisahkan masalah yang memang berbeda penyebabnya. Kalau digabung menjadi tiga, terminologi dan navigasi akan bercampur. Kalau dipecah menjadi lima, fokusnya terlalu sempit dan tumpang tindih. |
| Kenapa wawancara dilakukan sebelum mencoba prototipe? | Supaya jawaban tentang arti "kuota" belum terpengaruh tampilan. Kalau prototipe dilihat lebih dulu, peserta bisa menebak dari konteks dan hasilnya tidak murni. |
| Kenapa kuesioner di akhir, bukan di awal? | Kuesioner mengukur pengalaman setelah seluruh sesi. Kalau di awal, skornya hanya menangkap kesan pertama. |

### Bukti yang bisa ditunjuk

`project2.md`: empat problem framing, tujuan riset, metode, tabel T1-T6, kriteria partisipan, jadwal, discussion guide, expected output.

---

## Project 03: Design Research Report

### Pertanyaan yang dijawab

Apakah masalah yang diduga di Project 01 dan 02 benar-benar terjadi pada pengguna? Project ini menguji tiga predisposition dengan enam partisipan, memakai wawancara, walkthrough think-aloud, kuesioner SUS, dan semantic differential.

### Keputusan dan alasan

| Keputusan | Alasan | Bukti | Konsekuensi |
|---|---|---|---|
| Memakai pendekatan deskriptif-kualitatif dengan data kuantitatif sederhana | Tujuannya menggambarkan pengalaman pengguna dan menjelaskan sebab kebingungan, bukan menguji hipotesis statistik | Metodologi di Project 03 | Angka dipakai untuk membandingkan, kutipan dipakai untuk menjelaskan |
| Melaporkan enam partisipan, bukan delapan | Data yang benar-benar terkumpul enam. P2 dan P4 hanya mengisi kuesioner, empat transkrip berasal dari P1, P3, P5, dan P6 | Tabel partisipan dan `temuan/` | Semua persentase memakai pembagi enam; P7 dan P8 ditandai belum diwawancarai |
| Mengurutkan sesi: wawancara, walkthrough, kuesioner | Wawancara lebih dulu agar arti "kuota" belum terpengaruh tampilan; kuesioner di akhir agar skor mencerminkan seluruh pengalaman | Rundown sesi | Data kualitatif dan kuantitatif saling melengkapi |
| Mengukur opinion scale, success rate, misclick, durasi, SUS, dan semantic differential | Satu metrik tidak cukup. Success rate bisa 100% tetapi misclick tinggi; SUS bisa tinggi tetapi hedonic rendah | Tabel task dan kuesioner | Klaim bisa dipisahkan per metrik, tidak digeneralisasi |
| Menjadikan SUS 77,5 sebagai baseline formal | Project 01 belum memakai SUS. Tanpa baseline SUS, perbaikan pengalaman tidak punya pembanding | Kuesioner SUS | Project 06 memakai 77,5 sebagai guardrail |
| Melaporkan hasil yang memburuk | Misclick top-up naik dan skor pembatalan turun. Menyembunyikannya akan merusak kredibilitas laporan | CSV Maze dan tabel perbandingan | Top-up dan pembatalan menjadi catatan prioritas, bukan diklaim membaik |

### Temuan inti dan artinya

| Area | Angka | Arti |
|---|---|---|
| Fungsi inti | SUS 77,5, di atas 68; pragmatik 6,0 sampai 6,2 | Aplikasi dipercaya secara fungsional. PD1 terkonfirmasi |
| Istilah "kuota" | 5 dari 6 partisipan (83,3%) mengartikan sebagai batas peserta kelas | Istilah tidak menjelaskan dirinya sendiri, termasuk bagi pengguna lama dan mahasiswa |
| Menemukan kuota | Misclick 35,7%, durasi 42,2 detik, success 100% | Pengguna menemukan lewat coba-coba, bukan jalur yang mudah diprediksi |
| Visual | Inovatif Design 3,8/7, terendah; P4 memberi 1/7 untuk Ketertarikan | Aplikasi berfungsi, tetapi belum memberi alasan emosional untuk dipakai lagi |
| Booking | Success 83,3%, skor 4,2 | Satu-satunya kegagalan berasal dari dead-end prototipe, bukan dari salah pengguna |
| Top-up | Misclick 38,5%, naik dari 32,4% | Perlu diperbaiki, tetapi alur transaksi tidak diubah karena skor opini tetap 5,0 |
| Pembatalan | Skor 4,5, turun dari 4,9; misclick 27,1%, naik dari 15,9% | Sinyal memburuk yang dilaporkan sebagai temuan, bukan disembunyikan |

### Mengapa bukan pilihan lain

**Bukan hanya kuantitatif.** Angka SUS dan misclick menunjukkan ada masalah, tetapi tidak menjelaskan mengapa pengguna salah arti. Kutipan P1, P3, P5, dan P6 memberi penjelasan itu.

**Bukan hanya kualitatif.** Tanpa angka, klaim "istilah membingungkan" hanya kesan. Dengan 83,3% dan data task, klaim punya dasar yang bisa dibandingkan.

**Bukan membuang task booking.** Task booking tetap dilaporkan meskipun gagal karena dead-end. Kalau dibuang, pembaca akan mengira semua task berhasil. Yang dilakukan adalah menjelaskan sebab kegagalannya, bukan menghapus angkanya.

**Bukan mengklaim delapan partisipan.** Data yang ada enam. Mengklaim delapan akan membuat semua persentase salah dan merusak kepercayaan pada laporan.

### Kalimat siap pakai

"Project 03 menguji tiga predisposition, dan ketiganya terkonfirmasi. SUS 77,5 di atas patokan 68, tetapi dua partisipan di bawah 68. Temuan terkuat ada di istilah: lima dari enam partisipan mengartikan kuota sebagai batas peserta kelas. Task melihat kuota membaik dari 47,1% ke 35,7% misclick dan dari 98,7 ke 42,2 detik, tetapi tetap salah satu yang paling merepotkan. Kami juga melaporkan yang memburuk: misclick top-up naik ke 38,5%, dan pembatalan turun dari 4,9 ke 4,5. Data ini enam partisipan, jadi kami membacanya sebagai arah, bukan statistik."

### Jika penguji bertanya

| Pertanyaan | Jawaban |
|---|---|
| Kenapa SUS 77,5 masih dianggap perlu redesain? | 77,5 di atas 68, tetapi dua partisipan (P2 dan P6) di bawah 68. Pengalaman belum merata. Dimensi pragmatik tinggi, sedangkan hedonic rendah, terutama Inovatif 3,8/7. Yang diperbaiki bukan fungsi, melainkan kejelasan istilah, jalur menemukan informasi, dan daya tarik. |
| Kenapa booking 4,2 tidak dijadikan prioritas? | Karena penyebabnya dead-end prototipe, bukan kesalahan pengguna. P3 menekan tombol Daftar, lalu halaman berikutnya tidak punya elemen interaktif. Angka 4,2 tetap dilaporkan, tetapi tidak dipakai untuk menyimpulkan bahwa alur pendaftaran buruk. |
| Kenapa 83,3% bisa disebut salah arti, sedangkan P3 menjawab benar di kuesioner? | Angka 83,3% berasal dari kuesioner: 5 dari 6. Di wawancara, P3 juga sempat menjawab "pembatasan jumlah aplikan". Artinya pemahaman P3 tidak stabil, bukan bukti bahwa istilahnya jelas. Ini justru memperkuat temuan. |
| Apakah 77,5 itu 23 poin di bawah Excellent? | Tidak. Kalimat itu ada di dokumen lama dan perlu diperbaiki. 77,5 masuk kategori Good. Jaraknya sekitar 7,8 poin di bawah ambang 85,3, bukan 23 poin di bawah 100. |
| Kenapa top-up dan pembatalan tidak diperbaiki kalau angkanya memburuk? | Keduanya dilaporkan sebagai temuan prioritas. Untuk top-up, skor opini tetap 5,0, jadi yang perlu diperbaiki adalah misclick, bukan alurnya. Untuk pembatalan, penurunan skor dan misclick menunjukkan dialog konfirmasi perlu menjelaskan konsekuensi. Itu masuk sebagai kritik desain lama di Project 05, bukan sebagai opportunity baru. |
| Kenapa P2 dan P4 tidak diwawancarai? | Data P2 dan P4 hanya berasal dari kuesioner terbuka. Karena itu kutipan mereka tidak boleh disebut sebagai hasil wawancara. Keterbatasan ini memengaruhi kedalaman temuan, dan sudah dicatat. |

### Bukti yang bisa ditunjuk

`project3.md`: observation statement, key findings, perbandingan baseline, kutipan partisipan, tabel referensi.
`temuan/Hasil Maze Usability Testing - Sheet1.csv`: angka task.
`temuan/Hasil Kuisioner.csv`: SUS dan semantic differential.
`temuan/`: transkrip P1, P3, P5, P6.

---

## Project 04: Insight dan Design Opportunities

### Pertanyaan yang dijawab

Apa arti temuan Project 03 bagi pengalaman pengguna? Project ini tidak mengulang observasi. Tugasnya menafsirkan sebab, menghubungkannya dengan kebutuhan psikologis, lalu merumuskan problem space dan Jobs-to-be-Done.

### Keputusan dan alasan

| Keputusan | Alasan | Bukti | Konsekuensi |
|---|---|---|---|
| Menyusun 15 insight, lima per predisposition | Setiap predisposition punya beberapa temuan yang perlu ditafsirkan sendiri, bukan digabung menjadi satu kesimpulan umum | Tabel insight PD1, PD2, PD3 | Setiap insight bisa dilacak ke observasi dan sumber data |
| Memakai pola "karena observasi, kemungkinan sebab, terkait goal dan need" | Pola ini memaksa tim menulis tafsir, bukan mengulang angka. Bagian "kemungkinan" juga menjaga agar klaim tidak berlebihan | Format insight statement | Insight menjadi jembatan dari data ke desain, bukan ringkasan data |
| Menghubungkan insight dengan kebutuhan psikologis | Kebutuhan menjelaskan mengapa masalah itu penting bagi pengguna, bukan hanya apa yang terjadi | Competence, Autonomy, Security, Stimulation, Physical Thriving, Meaning, Popularity | Project 05 bisa memilih opportunity berdasarkan nilai yang disasar |
| Menetapkan lima problem space | Insight perlu dikelompokkan menurut bagian desain yang bermasalah agar bisa ditindaklanjuti | Tabel problem space dan bagian desain lama yang terkait | Setiap problem space menunjuk layar atau elemen yang konkret |
| Menetapkan lima JTBD | Problem space masih berorientasi masalah. JTBD mengubahnya menjadi tujuan pengguna | Tabel JTBD | Project 05 memilih tiga JTBD yang paling layak dikerjakan |
| Tidak menjadikan temuan pembatalan sebagai PD4, problem space, atau JTBD baru | Temuan pembatalan muncul di Project 03, tetapi belum cukup kuat untuk menambah lapisan masalah baru. Keputusan tim: jangan perluas scope di luar data | D7 dan catatan emergent di Project 03 | Temuan pembatalan tetap muncul sebagai kritik desain lama di Project 05, bukan sebagai opportunity baru |

### Peta insight ke problem space

| Problem space | Insight penyusun | Bagian desain lama |
|---|---|---|
| Kejelasan terminologi dan informasi kuota | PD2-I1, I3, I4 | Penamaan menu kuota, halaman informasi kuota, tampilan sisa sesi |
| Kemudahan menemukan fitur dan konsistensi navigasi | PD2-I4, I5 | Navigasi atas, menu Profil, navigasi bawah, akses kuota dan riwayat |
| Kualitas visual dan hierarki informasi | PD3-I1, I3, I4 | Palet, kontras, tipografi, tata letak, elemen visual |
| Persepsi kredibilitas dan rasa aman | PD3-I5 | Halaman top-up, informasi transaksi, konsistensi visual |
| Konsistensi pengalaman pada fungsi yang sudah baik | PD1-I2, I3, I4 | Alur pendaftaran, akses fitur berulang, tombol Profil, komponen antarmuka |

Catatan perbaikan: PD2-I2 belum masuk ke problem space mana pun. Secara isi, I2 paling dekat dengan problem space pertama karena membahas pemahaman istilah yang hanya tercapai setelah dijelaskan. Perbaikan ini sudah masuk daftar kerja, tetapi belum diterapkan di dokumen.

### Mengapa bukan pilihan lain

**Bukan langsung membuat solusi.** Project 04 berhenti di problem space dan JTBD. Kalau solusi dibuat di sini, tim akan kehilangan kesempatan membandingkan beberapa arah di Project 05 dan 06.

**Bukan satu insight per predisposition.** Satu insight per predisposition akan terlalu umum dan menghilangkan perbedaan antara salah arti istilah, jalur pencarian, dan gap hedonic. Lima insight per predisposition menjaga kekhususan.

**Bukan menambah problem space untuk pembatalan.** Pembatalan memang temuan nyata, tetapi menambah problem space keenam akan memperluas scope tanpa data yang cukup. Keputusan tim adalah memakai temuan itu sebagai kritik desain lama, bukan sebagai peluang baru.

**Bukan JTBD yang menyebut fitur.** JTBD ditulis sebagai tujuan pengguna, bukan sebagai instruksi desain. Contohnya "menemukan riwayat lewat navigasi yang jelas", bukan "menambahkan bottom navigation". Solusi spesifik baru muncul di Project 05 dan 06.

### Kalimat siap pakai

"Project 04 menerjemahkan temuan menjadi insight dengan pola sebab dan akibat. Kami tidak berhenti pada angka 83,3%, tetapi menjelaskan mengapa angka itu terjadi: antarmuka tidak memberi konteks yang meluruskan makna kuota. Dari 15 insight kami menyusun lima problem space dan lima JTBD. PD1 tetap menjadi batasan, bukan masalah. Temuan pembatalan kami pertahankan sebagai kritik desain lama, tetapi tidak kami jadikan problem space atau JTBD baru karena datanya belum cukup untuk memperluas scope."

### Jika penguji bertanya

| Pertanyaan | Jawaban |
|---|---|
| Kenapa ada lima problem space kalau opportunity hanya tiga? | Problem space memetakan seluruh masalah yang ditemukan. Tidak semuanya menjadi opportunity. Problem space keempat (kredibilitas) masuk ke opportunity visual karena estetika dipakai sebagai isyarat kredibilitas. Problem space kelima (konsistensi fungsi inti) menjadi guardrail, bukan opportunity. |
| Kenapa JTBD nomor 3 tidak dipakai? | JTBD nomor 3 membahas transparansi feedback pendaftaran. Temuan itu muncul sebagai emergent, tetapi keputusan tim (D7) adalah tidak menjadikannya problem space atau JTBD baru. JTBD nomor 3 tetap ada di dokumen sebagai catatan, tetapi tidak dipakai memilih opportunity di Project 05. |
| Kenapa PD2-I2 tidak masuk problem space? | Itu kekurangan dokumen yang sudah diketahui. I2 seharusnya masuk problem space pertama karena membahas pemahaman istilah yang baru tercapai setelah dijelaskan. Substansinya sudah dipakai di Project 05, tetapi tabelnya belum diperbaiki. |
| Kenapa memakai kebutuhan psikologis, bukan hanya pain point? | Pain point menjelaskan apa yang mengganggu. Kebutuhan psikologis menjelaskan mengapa hal itu penting. Contohnya, salah arti "kuota" bukan sekadar informasi kurang, tetapi mengancam rasa kompeten pengguna. |
| Apakah insight ini bisa disebut temuan? | Insight adalah tafsir atas temuan, bukan temuan mentah. Karena itu setiap insight menyebut observasi dan sumber datanya. Kalau tafsirnya salah, pembaca bisa melacak balik ke data. |

### Bukti yang bisa ditunjuk

`project4.md`: insight per predisposition, rangkuman insight, problem space, JTBD.
`project4-insight-tiap-predisposition.md`: draf insight dan bagian emergent.

---

## Project 05: Design Opportunities, Value/Be-Goals, dan Design Principles

### Pertanyaan yang dijawab

Peluang mana yang dipilih dari lima JTBD, nilai apa yang ingin dicapai, dan prinsip desain apa yang harus dipegang? Project ini mengubah masalah yang sudah dipahami menjadi arah desain yang bisa dieksekusi.

### Keputusan dan alasan

| Keputusan | Alasan | Bukti | Konsekuensi |
|---|---|---|---|
| Merumuskan Value/Be-Goals menyeluruh | Arah desain perlu satu nilai besar sebelum dipecah per masalah | Pengguna merasa percaya diri, tenang, dan memegang kendali; merasa senang dan ingin kembali | Setiap opportunity diuji apakah menyumbang ke nilai itu |
| Menurunkan value menjadi be-goal, do-goal, dan motor-goal | Rantai ini memastikan prinsip desain menyentuh tindakan nyata, bukan hanya pernyataan abstrak | Bagian Value/Be-Goals | Design principle bisa diuji lewat task dan interaksi |
| Memilih tiga opportunity: navigasi, terminologi dan onboarding, visual dan hedonic | Tiga kelompok bukti terkuat di Project 03 dan 04. Masing-masing punya kebutuhan psikologis yang berbeda | O1 dari JTBD 2, O2 dari JTBD 4, O3 dari JTBD 5 | Project 06 mengembangkan satu konsep per opportunity |
| Memberi dua prinsip per opportunity | Satu prinsip untuk mekanisme inti, satu untuk konsistensi dan konteks | Enam design principle | Prinsip bisa dipakai menilai desain lama dan desain baru |
| Menjadikan PD1 sebagai guardrail, bukan opportunity | Alur inti sudah bernilai 4,9 sampai 5,0. Mengubahnya berisiko menurunkan SUS 77,5 | Catatan PRInCiPleS | Project 06 menguji apakah konsep menjaga alur inti |
| Menulis design critique desain lama | Prinsip harus bisa membuktikan bahwa desain lama memang melanggar. Tanpa critique, prinsip hanya slogan | Tabel critique di Project 05 | Setiap prinsip punya contoh pelanggaran yang konkret |

### Tiga opportunity dan alasannya

| Opportunity | JTBD | Bukti utama | Prinsip | Nilai yang disasar |
|---|---|---|---|---|
| O1 Navigasi | JTBD 2 | Task melihat kuota misclick 35,7%, durasi 42,2 detik; P2 menyebut navigasi atas repot; P3 menyebut top-up ganda | DP1.1 dan DP1.2 | Autonomy dan Competence |
| O2 Terminologi dan onboarding | JTBD 4 | 83,3% salah arti "kuota"; P1 baru paham setelah dijelaskan; pengguna lama ikut salah | DP2.1 dan DP2.2 | Competence |
| O3 Visual dan hedonic | JTBD 5 | Inovatif Design 3,8/7; gap pragmatik 6,0 dan hedonic 3,8 sampai 5,5 | DP3.1 dan DP3.2 | Stimulation, Physical Thriving, Security |

**Mengapa bukan dua opportunity.** Dua adalah batas minimum tugas, tetapi akan memaksa satu kelompok bukti besar keluar dari lingkup. Kalau visual dihapus, temuan dengan skor terendah (Inovatif 3,8/7) tidak punya tempat. Kalau terminologi dihapus, temuan dengan bukti terkuat (83,3%) juga hilang. Tiga opportunity adalah jumlah paling kecil yang menampung ketiga kelompok bukti tanpa tumpang tindih.

**Mengapa bukan lima opportunity.** Lima akan memperluas scope sampai ke problem space kredibilitas dan konsistensi fungsi inti. Keduanya sudah tercakup: kredibilitas masuk ke O3, konsistensi fungsi inti menjadi guardrail. Menambah dua opportunity lagi akan membuat Project 06 kelebihan konsep dan kehilangan fokus.

**Mengapa JTBD 1 dan 3 tidak dipilih.** JTBD 1 membahas konsistensi interaksi pada top-up dan jadwal, yang justru sudah berjalan baik. Itu menjadi guardrail. JTBD 3 membahas transparansi feedback pendaftaran, yang menurut D7 tidak dinaikkan menjadi opportunity. Keduanya tetap muncul sebagai batasan dan kritik, bukan sebagai arah baru.

### Prinsip dan kritik desain lama

| Prinsip | Isi singkat | Pelanggaran di desain lama |
|---|---|---|
| DP1.1 Satu istilah, satu makna | Istilah jatah kelas harus langsung dipahami dan konsisten | "Kuota", "pertemuan", dan "sesi" dipakai untuk hal yang sama; "kuota" juga dipakai untuk kapasitas kelas |
| DP1.2 Satu tempat yang bisa ditebak | Sisa pertemuan punya satu lokasi yang bisa diprediksi | Sisa pertemuan hanya di Profil, top-up ada di dua tempat, task kuota tetap butuh coba-coba |
| DP2.1 Belajar sambil jalan | Pengenalan istilah diberikan satu per satu saat relevan | Tidak ada onboarding; pengguna baru harus menebak atau bertanya |
| DP2.2 Penjelasan selalu satu ketukan dari istilahnya | Penjelasan ada di samping istilah, dengan kalimat yang sama di Pusat Bantuan dan Notifikasi | Penjelasan hanya di Pusat Bantuan, jauh dari titik keputusan |
| DP3.1 Pink yang hidup | Pink brand dipertahankan dengan variasi tone, kontras, ilustrasi, dan gerak ringan | Banner merah-hitam, teks lorem ipsum, tampilan monoton |
| DP3.2 Sekali pandang, terpercaya | Hierarki tipografi dan tata letak membuat halaman mudah dipindai | Sepuluh butir ketentuan ditampilkan sebagai teks penuh; tombol Daftar menutupi ketentuan |

Catatan penomoran: di `project5.md`, dua prinsip O3 masih tertulis DP2.1 dan DP2.2. Nomor yang benar adalah DP3.1 dan DP3.2 sesuai keputusan D13. Substansinya tidak berubah. Prinsip DP1.1 juga masih berisi soal terminologi, padahal O1 adalah navigasi. Ini diketahui dan sedang dirapikan; untuk monev, jelaskan bahwa O1 dijaga oleh DP1.2 sebagai prinsip navigasi, sedangkan DP1.1 adalah prinsip lintas-opportunity tentang konsistensi istilah.

### Kalimat siap pakai

"Project 05 memilih tiga opportunity, satu untuk tiap kelompok bukti: navigasi, terminologi, dan visual. Kami tidak memilih dua karena akan ada temuan besar yang tidak punya tempat. Kami juga tidak memilih lima karena dua problem space lainnya sudah tercakup, yaitu kredibilitas di O3 dan konsistensi fungsi inti sebagai guardrail. Setiap opportunity punya dua prinsip, dan prinsip itu kami uji balik ke desain lama lewat design critique. Jadi prinsip bukan slogan, tetapi alat untuk menunjukkan pelanggaran yang konkret."

### Jika penguji bertanya

| Pertanyaan | Jawaban |
|---|---|
| Kenapa tiga opportunity, bukan dua sesuai batas minimum? | Tiga kelompok bukti di Project 03 tidak bisa saling menggantikan. Navigasi soal jalur, terminologi soal makna, visual soal dorongan emosional. Dua opportunity akan memaksa satu kelompok keluar dari lingkup. |
| Kenapa O1 memakai prinsip tentang istilah? | Itu kekurangan penomoran di dokumen. Secara substansi, O1 dijaga oleh DP1.2 tentang satu tempat yang bisa ditebak. DP1.1 tentang konsistensi istilah seharusnya lebih dekat ke O2. Perbaikannya sudah dicatat, bukan disembunyikan. |
| Kenapa O3 masih DP2.1 dan DP2.2? | Itu salah ketik yang sudah diketahui. Nomor yang benar DP3.1 dan DP3.2. Isi prinsipnya tetap sama: pink yang hidup dan sekali pandang terpercaya. |
| Kenapa memakai istilah "Sisa Pertemuan" kalau belum final? | Istilah itu dipakai sementara supaya dokumen dan prototipe tidak kosong. Statusnya masih perlu rapat (D9). Kalau berubah, penggantian dilakukan di tiga tempat: kartu di Project 05, label diagram, dan microcopy prototipe. Project 06 juga menguji dua istilah pembanding, "Tiket Kelas" dan "Kuota Booking Kelas". |
| Kenapa desain lama dikritik soal pembatalan, padahal D7 melarangnya jadi opportunity? | D7 melarang pembatalan menjadi PD4, problem space, atau JTBD baru. Design critique bukan opportunity. Justru karena DP1.2 mencakup momen pembatalan, dialog konfirmasi yang tidak menjelaskan konsekuensi sah dikritik di sana. |
| Kenapa SUS 77,5 dijadikan guardrail? | Karena alur inti sudah bernilai 4,9 sampai 5,0. Kalau redesain menaikkan aspek visual tetapi menurunkan SUS, hasilnya bukan perbaikan. Guardrail menjaga agar perubahan tidak merusak yang sudah baik. |

### Bukti yang bisa ditunjuk

`project5.md`: Value/Be-Goals, tiga opportunity, PRInCiPleS, enam design principle, design critique.
`gambar/principles-diagram.png`: diagram tiga kolom.
`gambar/principles-diagram-concept.png`: diagram empat kolom sampai concept.

---

## Project 06: Concept Exploration dan Concept Test Plan

### Pertanyaan yang dijawab

Solusi seperti apa yang layak diusulkan untuk tiga opportunity, dan bagaimana mengujinya? Project ini mengeksplorasi sepuluh konsep, memilih tiga, mengelaborasi masing-masing menjadi sepuluh variasi, lalu menyusun rencana pengujian.

### Keputusan dan alasan

| Keputusan | Alasan | Bukti | Konsekuensi |
|---|---|---|---|
| Memakai metode 10+10 | Sepuluh konsep memaksa tim membandingkan pendekatan yang berbeda sebelum memilih. Sepuluh variasi per konsep memaksa keputusan desain yang spesifik, bukan satu sketsa besar | Step 2 dan Step 5 | Total 10 konsep dan 30 panel variasi |
| Membagi konsep: 1-3 navigasi, 4-7 terminologi, 8-10 visual dan feedback | Pembagian ini memastikan setiap opportunity mendapat beberapa alternatif, bukan hanya satu ide yang langsung dieksekusi | Tabel sepuluh konsep | Perbandingan terjadi di dalam kelompok masalah yang sama |
| Memilih C1 Empat Tab, Satu Jalur | Menjawab I4 dan I5; pengguna sudah kenal navigasi bawah; tidak mengubah isi halaman | Step 3 dan 4 | Satu jalur yang bisa ditebak, dengan risiko tinggi layar dan satu tujuan navigasi tambahan |
| Memilih C2 Sisa Pertemuan, Dijelaskan di Tempat | Menjawab I1, I2, I3; perbaikan hanya menyentuh label dan penjelasan, sehingga tidak berisiko ke alur top-up 5,0 | Step 3 dan 4 | Pemahaman tanpa fasilitator, dengan risiko kartu lebih tinggi dan istilah belum final |
| Memilih C3 Pink Bertingkat | Menjawab I1, I3, I4, I5 pada PD3; perubahan sistem visual bisa diterapkan bertahap | Step 3 dan 4 | Pengalaman lebih hidup, dengan risiko pekerjaan visual melebar dan sulit diukur dengan satu angka |
| Menulis sembilan asumsi eksplisit | Asumsi yang tidak ditulis akan menjadi keputusan diam-diam. Contohnya alur inti tidak diubah, maksimal empat tab, pink tetap, prototipe harus berfungsi | Step 1 | Batas eksplorasi jelas dan bisa dipertanggungjawabkan |
| Menyusun concept test plan dengan lima alat ukur | Setiap klaim konsep harus punya cara uji yang cocok. C1 diuji lewat misclick dan durasi, C2 lewat comprehension check, C3 lewat semantic differential | Concept Test Plan | Target pengujian bisa dibandingkan dengan baseline 6 partisipan dan SUS 77,5 |

### Mengapa tiga konsep ini, bukan yang lain

**C1, bukan Konsep 2 Papan Tugas atau Konsep 3 Pil Melayang.** Papan Tugas menghapus navigation bar dan memusatkan semua jalur di Beranda. Pengguna harus kembali ke Beranda setiap kali berpindah tugas. Pil Melayang menyembunyikan navigasi di balik satu elemen dan tetap membutuhkan tombol kembali. C1 mempertahankan pola navigasi bawah yang sudah dikenal, sehingga beban belajar paling kecil. Trade-off-nya, nav bawah memakan tinggi layar dan menambah satu tujuan navigasi. Karena itu Riwayat tidak dijadikan tab kelima, melainkan pintasan di Jadwal Saya.

**C2, bukan Tur Satu Langkah, Glosarium Ketuk, atau Mode Bahasa Sederhana.** Tur Satu Langkah menunda penjelasan sampai momen tertentu, tetapi pengguna bisa melewatkannya dan tetap tidak paham. Glosarium Ketuk menyembunyikan penjelasan di balik ikon, sehingga pengguna harus tahu bahwa ada yang bisa diketuk. Mode Bahasa Sederhana memindahkan beban ke preferensi, padahal pengguna baru belum tahu bahwa opsi itu ada. C2 menaruh penjelasan tepat di samping istilah, dengan contoh angka, dan kalimat yang sama di Pusat Bantuan serta Notifikasi. Ini paling langsung menjawab I2: pemahaman tidak boleh bergantung pada penjelasan lisan.

**C3, bukan Kartu Kelas Bercerita atau Momen Berkesan.** Kartu Kelas Bercerita hanya menyentuh kartu dan halaman detail. Momen Berkesan hanya menyentuh umpan balik setelah tindakan. C3 bekerja pada sistem visual: tone, hierarki, ilustrasi, latar, dan gerak ringan. Dampaknya terasa di semua layar tanpa mengubah alur, sehingga paling sesuai dengan temuan gap pragmatik dan hedonic.

**Mengapa tiga konsep, bukan satu.** Satu konsep hanya menguji satu opportunity. Tiga konsep memungkinkan setiap hipotesis diuji terpisah, dan hasilnya bisa dibaca per masalah: apakah navigasi membaik, apakah istilah dipahami, apakah penilaian visual naik.

### Variasi dan hal yang diuji

| Konsep | Contoh variasi | Keputusan yang diuji |
|---|---|---|
| C1 Empat Tab, Satu Jalur | Chip atau kartu hero untuk sisa pertemuan; pil atau garis bawah untuk tab aktif; empat atau lima tab | Letak informasi, penanda tab aktif, jumlah tab, keadaan saat pertemuan habis |
| C2 Sisa Pertemuan, Dijelaskan di Tempat | Istilah "Tiket Kelas" atau "Kuota Booking Kelas"; penjelasan permanen atau ikon tanya; contoh angka | Istilah mana yang paling dipahami, berapa banyak penjelasan yang perlu terlihat, kapan penjelasan muncul |
| C3 Pink Bertingkat | Tiga tone dengan kartu putih; kartu berilustrasi; ketentuan menjadi accordion | Kekuatan tone, bentuk kartu, cara meringkas ketentuan, umpan balik saat transaksi |

Semua panel adalah sketsa low fidelity dan low effort. Tujuannya membandingkan ide, bukan menilai kerapian gambar. Angka di sketsa, seperti 6 pertemuan atau 16 orang, hanya contoh tampilan.

### Kalimat siap pakai

"Project 06 memakai metode 10+10. Kami membuat sepuluh konsep yang berbeda pada masalah dan cara menyelesaikannya, bukan variasi warna. Dari situ kami memilih satu konsep per opportunity: C1 untuk navigasi, C2 untuk terminologi, C3 untuk visual. Setiap konsep punya trade-off yang kami tulis. C1 menambah tujuan navigasi, C2 membuat kartu lebih tinggi, C3 sulit diukur dengan satu angka. Karena itu rencana pengujiannya mengukur klaim secara langsung: misclick dan durasi untuk C1, pemahaman tanpa fasilitator untuk C2, semantic differential untuk C3, dan SUS 77,5 sebagai guardrail untuk semuanya."

### Jika penguji bertanya

| Pertanyaan | Jawaban |
|---|---|
| Kenapa sketsanya kasar dan dihasilkan AI? | Karena tujuannya membandingkan ide, bukan menilai kualitas visual. Sketsa diberi label low fidelity dan low effort, bukan desain final. Yang dinilai adalah keputusan desain di setiap panel. |
| Kenapa C1 memakai empat tab, bukan lima? | I5 menunjukkan pengguna membawa mental model navigasi bawah. Lebih dari empat tab membuat label menyempit di layar ponsel. Riwayat tidak dijadikan tab kelima, melainkan pintasan di Jadwal Saya. |
| Kenapa C2 menguji dua istilah pembanding? | Karena "Sisa Pertemuan" belum final. C2 menguji "Tiket Kelas" dan "Kuota Booking Kelas" sebagai kandidat, bukan sebagai istilah final. Tujuannya melihat mana yang paling dipahami tanpa penjelasan. |
| Apakah concept test plan ini sudah menghasilkan data? | Belum. Isinya rencana, bukan hasil. Target angkanya juga rencana. Baseline yang dipakai berasal dari 6 partisipan, ditambah 32,4% dari pengujian awal sebagai pembanding tambahan. |
| Kenapa P7 dan P8 masuk kriteria partisipan kalau belum diwawancarai? | Mereka adalah target segmen untuk pengujian berikutnya, bukan data yang sudah ada. Konsep tidak diklaim tervalidasi untuk remaja 16 sampai 18 tahun. |
| Kenapa comprehension check dilakukan sebelum fasilitator menjelaskan? | Karena temuan PD2-I2 menunjukkan pemahaman baru tercapai setelah dijelaskan verbal. Kalau fasilitator menjelaskan lebih dulu, pengujian tidak lagi mengukur apakah konsep bisa dipahami sendiri. |

### Bukti yang bisa ditunjuk

`project6.md`: design challenge, sepuluh konsep, pemilihan tiga konsep, 30 panel variasi, pemetaan konsep ke insight, concept test plan.
`project6-sketsa.html`: sumber sketsa.
`gambar/project6_concept_01-10.png` dan `gambar/project6_variasi_1-3.png`: gambar asli.

---

## Batas klaim

Bagian ini untuk menjaga agar jawaban di monev tidak melebihi data. Kalau penguji menemukan salah satu poin di bawah, jawab dengan batas ini, bukan dengan klaim yang lebih besar.

| Hal | Batas yang benar | Cara menjawab |
|---|---|---|
| Jumlah partisipan | Data aktual 6, target 8. P7 dan P8 belum diwawancarai | "Data kami enam. P7 dan P8 masih rencana, jadi semua persentase memakai pembagi enam." |
| Sumber data P2 dan P4 | Hanya kuesioner terbuka, bukan wawancara | "Kutipan P2 dan P4 berasal dari kuesioner, bukan transkrip wawancara." |
| Profil P1 | Mahasiswa 18-23, bukan ibu rumah tangga | "Di tabel Project 03, P1 masih tertulis IRT. Itu perlu diperbaiki; data aktualnya mahasiswa." |
| SUS 77,5 | Kategori Good, bukan Excellent. Dua partisipan di bawah 68 | "77,5 di atas 68, tetapi belum merata. P2 dan P6 di bawah 68." |
| Booking 4,2 | Disebabkan dead-end prototipe, bukan kesalahan pengguna | "Angkanya tetap kami laporkan, tetapi tidak kami pakai menyimpulkan alur pendaftaran buruk." |
| Top-up dan pembatalan | Memburuk, dan dilaporkan | "Misclick top-up naik ke 38,5%; pembatalan turun ke 4,5 dengan misclick 27,1%. Keduanya jadi catatan prioritas." |
| Istilah "Sisa Pertemuan" | Rekomendasi sementara, belum final | "Statusnya masih perlu rapat. Kalau berubah, kami ganti di tiga tempat." |
| Gambar di dokumen | Sebagian masih placeholder base64 di markdown | "Gambar asli ada di folder `gambar/`; yang di markdown masih placeholder dan perlu diganti." |
| Penomoran prinsip O3 | Seharusnya DP3.1 dan DP3.2 | "Di dokumen masih DP2.1 dan DP2.2; itu salah ketik, nomor yang benar DP3.1 dan DP3.2." |
| Prinsip DP1.1 | Isinya terminologi, padahal O1 navigasi | "O1 dijaga DP1.2. DP1.1 adalah prinsip lintas-opportunity tentang konsistensi istilah dan sedang dirapikan." |
| Angka 4,6 pada T1 | Angka acuan tim 4,7 | "4,7 yang mereproduksi rata-rata 4,84. Dokumen lama masih 4,6 dan sudah masuk daftar perbaikan." |
| Angka 23 poin di bawah Excellent | Salah. 77,5 kategori Good, sekitar 7,8 poin di bawah ambang 85,3 | "Jangan pakai 23 poin. Jarak yang benar sekitar 7,8 poin dari ambang Good ke Excellent." |

---

## Peta bukti

| Kalau ditanya tentang | Tunjukkan |
|---|---|
| Baseline dan arah Elevate | `project1.md`, `pengujianAwal.md` Tabel 3.2 |
| Fokus masalah dan metode riset | `project2.md` bagian problem framing, activities and method, participants |
| Angka task, SUS, semantic differential | `project3.md` tabel temuan, `temuan/Hasil Maze Usability Testing - Sheet1.csv`, `temuan/Hasil Kuisioner.csv` |
| Kutipan pengguna | `project3.md` tabel kutipan, `temuan/` transkrip P1, P3, P5, P6 |
| Insight, problem space, JTBD | `project4.md` |
| Tiga opportunity dan enam prinsip | `project5.md`, `gambar/principles-diagram.png` |
| Kritik desain lama | `project5.md` tabel design critique |
| Sepuluh konsep dan tiga konsep terpilih | `project6.md` Step 2 dan Step 3-4, `gambar/project6_concept_01-10.png` |
| Variasi konsep | `project6.md` Step 5, `gambar/project6_variasi_1-3.png` |
| Rencana pengujian konsep | `project6.md` Concept Test Plan |

---

## Penutup untuk monev

Tiga kalimat yang merangkum seluruh justifikasi:

1. Kami memilih Elevate karena fungsi inti sudah berjalan, sedangkan masalahnya ada pada kejelasan istilah, jalur menemukan informasi, dan daya tarik visual.
2. Setiap keputusan di Project 02 sampai 06 bisa dilacak ke angka atau kutipan di Project 03, dan setiap angka yang memburuk tetap kami laporkan.
3. Kami membatasi klaim pada enam partisipan, tidak mengklaim delapan, dan menandai istilah "Sisa Pertemuan" sebagai rekomendasi sementara yang masih perlu diputuskan.
