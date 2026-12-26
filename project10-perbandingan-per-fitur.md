# Project 10 - Perbandingan Fitur Ideal vs Realistis (versi per fitur)

_File ini adalah alternatif layout untuk subbab "Perbandingan Fitur Ideal vs Realistis". Versi yang dipakai di `project10.md` masih yang berbentuk kelompok (5 baris Ideal + 7 baris Realistis). Versi di bawah ini membedah tiap fitur satu per satu: untuk setiap fitur ditampilkan versi idealnya (jika tanpa batasan waktu/sumber daya) berdampingan dengan versi realistis-diprioritaskannya (di dalam batasan Project 09)._

## Cara membaca

* **Versi Ideal** = bentuk fitur kalau tidak ada batasan waktu, tenaga, maupun batasan bisnis/teknis/desain.
* **Versi Realistis-Diprioritaskan** = bentuk fitur yang benar-benar akan dibuat pada tugas besar ini, mengikuti 14 fitur di tabel Design Specification.
* **Alasan/Kompromi** = mengaitkan selisih ideal-realistis ke estimasi effort dan batasan Project 09 (B1-B3, T1-T3, D1-D3).
* Baris **ID** adalah fitur yang hanya ada di sisi ideal dan **tidak dilanjutkan** ke prototipe karena menabrak batasan.

## Tabel per fitur

| Kode | Fitur | Versi Ideal (tanpa batasan) | Versi Realistis-Diprioritaskan (dalam batasan Project 09) | Alasan/Kompromi (effort & batasan) |
| --- | --- | --- | --- | --- |
| F01 | Beranda & Kartu Hero Tiket Kelas | Beranda personal: tiket aktif real-time dari server, rekomendasi kelas berdasarkan riwayat, dan pengingat kelas mendatang langsung di kartu hero. | Kartu hero statis berisi angka tiket contoh ("6 tiket aktif"), penjelasan berlapis, dan tombol Top Up; seksi "Kelas untuk kamu" berupa daftar contoh. | Angka hanya data contoh karena prototipe tanpa backend (T1, T3). Effort M (design & dev). Alur transaksi inti tidak diubah (PD1). |
| F02 | Bottom Navigation Bar (5 Tab) | Navigasi adaptif yang menyorot atau mengurutkan tab sesuai konteks dan notifikasi. | Lima tab statis (Beranda, Kelas, Jadwal, Riwayat, Profil) dengan pil pink penanda aktif dan label satu kata. | Cukup menjawab O1 (satu jalur yang bisa ditebak). Effort design S, dev M. Ukuran target sentuh dikunci (D2). |
| F03 | Pencarian & Daftar Kelas Yoga | Pencarian live dengan saran otomatis, pengurutan cerdas, dan ketersediaan kursi real-time. | Filter Tanggal + Kategori Kelas dan tombol "Cari Jadwal", menampilkan daftar kartu kelas. | Tata letak lama dipertahankan (effort design XS, dev M). Ketersediaan kursi bersumber input manual admin (T3). |
| F04 | Detail Kelas & Akordeon Ketentuan | Detail kelas dengan peta lokasi interaktif, ulasan peserta, dan profil instruktur lengkap. | Foto studio, badge "Sisa tempat: X orang", rincian jadwal/lokasi, ketentuan kelas dalam akordeon, dan tombol Daftar menempel di bawah. | Fokus pada masalah nyata, yaitu ketentuan panjang yang menutupi tombol Daftar. Effort M. Peta dan ulasan di luar lingkup (T1). |
| F05 | Konfirmasi Pendaftaran Kelas Berhasil | Konfirmasi beranimasi dengan tiket digital yang bisa diunduh/dibagikan dan opsional ditambahkan ke kalender. | Layar konfirmasi statis: ikon centang hijau, ringkasan kelas, kotak status tiket, dan tombol "Lihat Jadwal Saya". | Menjawab ketidakpastian setelah mendaftar (langkah baru). Effort S (design & dev). Unduh kalender di luar lingkup. |
| F06 | Jadwal Saya - Empty State | Empty state yang langsung menyodorkan rekomendasi kelas untuk dipesan. | Ilustrasi garis + "Belum ada jadwal kelas" + tombol "Cari Kelas". | Effort S (design & dev). Cukup mengarahkan pengguna ke daftar kelas. |
| F07 | Jadwal Saya - Daftar Kelas Aktif & Selesai | Pengingat otomatis H-2, integrasi kalender pribadi, dan pengurutan pintar kelas terdekat. | Daftar kartu pada bagian Jadwal dan Selesai, memakai tata letak lama. | Pengingat otomatis butuh backend dan penjadwalan dinamis (B3, T3). Effort design XS, dev M. |
| F08 | Riwayat Kelas Diikuti & Pesan Lagi | Riwayat dengan statistik partisipasi dan pemesanan ulang satu ketuk yang langsung membuat booking baru ke coach yang sama. | Tab "Kelas Diikuti" berisi kartu kelas dan tombol "Pesan Lagi dgn Coach Ini" sebagai pintasan filter ke tab Kelas (bukan booking langsung). | Peran tombol diubah karena jadwal dan instruktur diatur manual (B3). Effort M (design & dev). |
| F09 | Riwayat Transaksi Top Up & Bukti QRIS | Invoice PDF, pencarian transaksi, dan konfirmasi pembayaran otomatis dari payment gateway. | Daftar transaksi (nama paket dan harga) beserta tombol unduh bukti transaksi QRIS. | Konfirmasi otomatis tidak bisa dijanjikan karena status pembayaran tidak seketika (T2). Effort design S, dev M. |
| F10 | Pemilihan Paket Top Up | Paket dinamis dengan rekomendasi berbasis pemakaian dan promo musiman. | Daftar paket tetap (Starter, Basic, Pro, Superior, Master). | Alur top-up dipertahankan karena skor UAT 5,0/5. Effort design XS, dev M (D1: skema paket tetap). |
| F11 | Pemilihan Metode Pembayaran | Banyak metode: e-wallet, kartu kredit/debit, paylater, hingga split payment. | Hanya Virtual Account dan QRIS. | Dibatasi B2 (kanal yang sudah terintegrasi). Effort design XS, dev M. |
| F12 | Pembayaran Virtual Account & QRIS | Verifikasi pembayaran instan otomatis, countdown dinamis, dan konfirmasi real-time. | Tampilan Virtual Account (pilih bank) dan QRIS dengan status menunggu, percabangan "Pengguna Sudah Bayar?", lalu berhasil/gagal. | Status pembayaran tidak seketika (T2) dan kanal terbatas (B2). Effort design XS, dev L karena percabangan dan countdown. |
| F13 | Bottom Sheet Konfirmasi Pembayaran & Unduh QR | Bottom sheet dengan berbagi/unduh multi-format dan pengingat pembayaran. | Bottom sheet konfirmasi pembayaran dan unduh kode QR. | Mengubah card pop-up statis lama menjadi bottom sheet. Effort S (design & dev). |
| F14 | Elemen Beranda & Navigasi Lama yang Disederhanakan | Beranda dibangun ulang sepenuhnya dari nol dengan struktur informasi baru. | Menghapus tiga komponen lama (navigation drawer, banner Black Friday/lorem ipsum, pop-up lama) dan menggantikannya. | Effort XS (design & dev). Sekadar pembersihan untuk konsistensi visual dan istilah (D3, D28). |
| ID1 | Data tiket/sisa tempat/jadwal real-time dari API studio | Sinkron penuh dengan server studio. | **Tidak dikerjakan.** | Butuh backend dan API yang belum ada; prototipe hanya Figma statis (T1, T3). |
| ID2 | Panel admin pengelolaan jadwal & instruktur | Admin mengelola jadwal dan penugasan lewat panel. | **Tidak dikerjakan.** | Di luar lingkup redesain; jadwal dan instruktur masih manual (B3, T3). |
| ID3 | Reschedule mandiri & chat langsung ke instruktur | Pengguna memindahkan jadwal dan menghubungi instruktur sendiri. | **Tidak dikerjakan.** | Dilarang B3 dan T3 karena menambah beban operasional studio. |
| ID4 | Split payment, paylater, atau auto-debit | Pembayaran dipecah atau ditunda sesuai preferensi. | **Tidak dikerjakan.** | Dibatasi B2; hanya QRIS dan Virtual Account. Berisiko pada alur yang sudah bernilai 5,0. |
| ID5 | Notifikasi push native ke perangkat | Notifikasi langsung ke perangkat pengguna. | **Tidak dikerjakan.** | Perlu backend dan layanan notifikasi; pada prototipe hanya disimulasikan lewat perilaku masuk dari notifikasi. |

## Versi ringkas untuk tabel docx (3 kolom)

Kalau perlu dimasukkan ke tabel docx yang hanya punya tiga kolom (Fitur - Kategori - Alasan), padanannya seperti ini:

| Fitur | Kategori (Ideal/Realistis-Diprioritaskan) | Alasan |
| --- | --- | --- |
| F01 Beranda & Kartu Hero · F02 Bottom Nav · F03 Daftar Kelas · F04 Detail Kelas · F05 Konfirmasi · F06 Empty State · F07 Daftar Jadwal · F08 Riwayat Kelas · F09 Riwayat Top Up · F10 Paket Top Up · F11 Metode Bayar · F12 Pembayaran VA/QRIS · F13 Bottom Sheet · F14 Pembersihan Elemen Lama | Realistis-Diprioritaskan | Seluruh 14 fitur lanjut ke prototipe; versi idealnya dibatasi Project 09 (tanpa backend, kanal bayar QRIS/VA, jadwal manual, prototipe statis) dan effort berkisar XS-L. |
| ID1 Data real-time dari API · ID2 Panel admin · ID3 Reschedule & chat instruktur · ID4 Split payment/paylater · ID5 Push notification | Ideal | Tidak dilanjutkan karena menabrak batasan B2, B3, T1, dan T3, serta menambah effort di luar lingkup tugas besar. |
