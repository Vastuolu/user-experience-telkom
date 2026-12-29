**Project 01 — Baseline & Predispositions**

### Rekap Skor UAT Lama

|  |  |  |  |
| --- | --- | --- | --- |
| Rata-rata Skor UAT | Kategori | Item Terlemah (jika ada) | Temuan Pendukung |
| 4,84/5 (Skala Opini) | Mendekati “Sangat Mudah” | Scenario 1 - menemukan halaman kuota kelas: 4,7/5 | Task melihat kuota memiliki **misclick rate 47,1%** dan **completion time 98,7 detik,** menunjukkan adanya hambatan pada discoverability/navigasi |

### Analisis Arah Predisposition

* [ ] Arah Perbaikan Usability · [x] Arah Elevate · [ ] Arah Extend · [ ] Arah Scale/Pivot Strategis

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
| Pengguna membutuhkan 98,7 detik untuk menemukan jumlah kuota. | Ketidakjelasan lokasi fitur membuat penyelesaian *task* terasa berat dan membosankan. |
| Tidak memiliki navigation bar antar halaman fitur utama. | Ekspolarsi aplikasi terasa membingungkan karena tidak ada navigation bar antar halaman fitur utama. |
| Tidak ada konfirmasi setelah pembatalan kuota. | Pengguna merasa tidak aman dan cemas terkait keberhasilan aksi. |

### Peta Klasifikasi Masalah/Peluang Redesain

|  |  |
| --- | --- |
| Kategori Masalah/Peluang | Contoh Temuan Terkait |
| Terminologi & Kejelasan Istilah (Masalah) | Responden menyebut istilah “kuota” ambigu. Responden mengira istilah “kuota” merujuk pada jumlah maksimal peserta kelas, padahal maksudnya jatah pertemuan milik user. Tugas menemukan halaman kuota kelas juga menjadi item dengan skor terendah (4,7/5; sebagian kecil responden memberi skor 3 sesuai Tabel 3.2 `pengujianAwal.md`). |
| Navigasi & Struktur Menu (Masalah) | Pengguna baru dinilai agak sulit bernavigasi, dan responden menyarankan login/sign up diletakkan di posisi yang lazim. Ada juga komentar bahwa menu di bagian atas terlalu banyak dan bisa disesuaikan lagi. Menemukan halaman kelas yang sudah dibooking mendapat skor rata-rata 4.7/5, dengan 2 dari 7 responden memberi skor 4. |
| Daya Tarik Visual & Emosional (Peluang) | Warna pink adalah identitas brand Danta Yoga dan dipertahankan. Responden menilai warnanya nyaman dan tidak menabrak, tetapi ada satu komentar bahwa pemilihan warnanya masih kurang menarik. Peluangnya ada pada pengolahan visual di dalam palet brand seperti variasi tone, kontras, ilustrasi, tipografi, dan mikro-interaksi, bukan mengganti warna. |
| Responsivitas & Umpan Balik Sistem (Masalah) | Seorang responden menyebut tombol profile terasa lag terus saat diklik. |
| Konsistensi Antarmuka (Masalah) | Dari inspeksi desain Figma, istilah “Kuota”, “Top up”, dan “Topup” bercampur, nominal notifikasi “kuota +4” tidak sinkron dengan riwayat “Kuota +6”, dan label BNI di pilihan Virtual Account tertulis “Bank Rakyat Indonesia”. |

### Aktivitas/Kontribusi Masing-masing Anggota

|  |  |  |  |
| --- | --- | --- | --- |
| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| 103022400003 | Rifky Muhammad Prayudhi | Analisis Predisposition Statement & Klarifikasi Masalah/Peluang Redesign | 25% |
| 103022400073 | Muhamad Naufal Nabillansyah | Analisis Predisposition | 25% |
| 103022400114 | Joanne Agnesia Nempung | Experience Model Produk | 25% |
| 103022430015 | Aruna Jannu Rezasyah | Rekapitulasi Skor UAT berdasarkan hasil Maze | 25% |
