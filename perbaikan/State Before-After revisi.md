# State Before-After per Poin Rekomendasi (teks revisi)

*Bagian di bawah ini adalah teks pengganti seluruh bagian State Before-After. Isinya sudah memuat pemecahan butir konsolidasi ke Poin Rekomendasi 1 dan 3 sesuai asal konsepnya, perbaikan angka ke data delapan partisipan, perbaikan alasan pemilihan istilah, serta perbaikan hitungan keluhan pola titik. Posisi gambar ditandai dengan keterangan dalam kurung, tinggal menempelkan gambar yang bersangkutan.*

## State Before-After per Poin Rekomendasi

*Untuk setiap poin rekomendasi di atas, ditunjukkan kondisi konsep sebelum (versi yang diuji pada pengujian konsep) dan sesudah (hasil perbaikan), beserta justifikasi perubahan yang dilakukan. Butir yang semula berdiri sendiri sebagai poin konsolidasi kini melekat pada Poin Rekomendasi 1 dan Poin Rekomendasi 3 sesuai asal konsepnya dan diberi penanda "dari butir konsolidasi".*

##### Poin Rekomendasi 1

**State Before (deskripsi/lampiran gambar versi yang diuji pengujian konsep):**

Pada versi C1 yang diuji pengujian konsep, navigasi bawah masih memakai empat tab (Beranda, Kelas, Jadwal Saya, Profil) di elemen C1 nomor 3. Halaman Riwayat belum punya tab sendiri, melainkan ditaruh sebagai kartu pintasan "Riwayat top-up" di dalam halaman Jadwal Saya (elemen C1 nomor 6). Pada pengujian variasi terdapat pula dua opsi yang sempat ikut diuji, yaitu badge angka di tab Profil (v4) dan tombol Top Up mengambang di atas navigasi bawah (v10), sedangkan keadaan sisa tiket nol (v8) dan perilaku masuk dari notifikasi (v9) baru berupa panel terpisah yang belum menyatu dengan rancangan navigasi. (lampiran gambar: sketsa konsep C1, Empat Tab, Satu Jalur)

**State After (deskripsi/lampiran gambar hasil perbaikan):**

1. Pada elemen C1 nomor 3 dan nomor 6, susunan navigasi bawah diubah dari empat tab menjadi lima tab (Beranda, Kelas, Jadwal, Riwayat, Profil) dengan memindahkan Riwayat keluar dari Jadwal Saya menjadi tab keempat. Label tiap tab dibuat singkat satu kata dengan area sentuh minimal 48 dp pada Android dan 44 pt pada iOS supaya tidak sempit saat diketuk di layar ponsel.
2. Pada elemen C1 nomor 4, penanda tab aktif pil pink dengan label teks tetap dipertahankan (opsi ikon tanpa tulisan v7 dihapus), dan badge angka di tab Profil (v4) dihapus karena tidak diperlukan.
3. Pada elemen C1 nomor 5, tombol Top Up mengambang di atas navigasi (v10) dihapus. Jalur Top Up tetap satu pintu di dalam kartu hero Beranda (elemen C1 nomor 1).
4. Pada elemen C1 nomor 6 (halaman Tab Riwayat), ditambahkan dua pilihan filter ("Kelas Diikuti" dan "Top Up"), lengkap dengan tombol "Pesan Lagi dgn Coach Ini" (usulan baru yang belum diuji pada pengujian konsep) di daftar kelas yang pernah diikuti serta tautan bukti pembayaran QRIS.
5. Pada perilaku masuk dari notifikasi (v9), saat aplikasi dibuka lewat notifikasi, halaman yang dituju langsung ditandai aktif pada navigasi bawah, sehingga pengguna tahu posisinya setelah masuk dari luar aplikasi.
6. Dari butir konsolidasi, keadaan sisa tiket nol (C1 v8) dijadikan bagian kartu hero Beranda: kartu hero menampilkan "0 tiket aktif" dengan warna peringatan yang jelas, teks "Tiket habis. Top up untuk mulai booking kelas lagi.", dan tombol langsung "Top Up Sekarang".

**Justifikasi Perubahan (kaitkan ke temuan pengujian & Insight/Value-Be-Goals):**

1. Temuan Pengujian (pengujian konsep)

* Pada soal susunan tab, lima tab dengan Riwayat sebagai tab sendiri menang 6-1-1 (dipilih P001, P002, P003, P004, P006, dan P008), sedangkan empat tab sesuai rancangan awal (Jadwal di posisi ketiga) hanya mendapat 1 suara (P007) dan varian empat tab dengan Jadwal di posisi kedua juga 1 suara (P005).
* Responden memilih lima tab agar tidak repot mencari ("biar ga nyari lagi" dari P001 dan "lebih informatif" dari P008), dan P006 memakai Riwayat untuk mencari ulang kelas bersama coach yang sama.
* Sebaliknya, badge angka di tab Profil ditolak 5 dari 8 orang (3-5), ikon tanpa teks ditolak 6 dari 8 orang (2-6), dan tombol Top Up mengambang terbagi 5-3 serta ditolak P002 (ibu rumah tangga), P006, dan P008. Badge angka di tab Profil (3-5) dan tombol Top Up mengambang (5-3) berstatus tidak konklusif pada pengujian konsep, dengan rencana awal membawa kedua varian. Keputusan akhir menghapus keduanya diambil berdasarkan prinsip UX sebagaimana dijelaskan pada bagian Penyesuaian akibat Keterbatasan Sumber Daya.
* Perilaku masuk dari notifikasi disetujui 7 dari 8 responden (7-1), sehingga dibawa ke rancangan akhir.
* Ekspektasi keadaan sisa tiket nol berupa ajakan top-up selaras pada 6 dari 8 responden (misalnya P007: "sisa pertemuan sudah habis, top up untuk dapatkan akses booking").

2. Kaitan ke Insight, Opportunity, dan Inklusivitas

* Menjawab Insight PD2-I4 (pencarian coba-coba dengan misclick 32,8% dan durasi 43,8 detik) serta PD2-I5 (kebiasaan pengguna memakai bottom navigation dan keluhan tombol ganda) di Opportunity 1. Sebagai catatan, angka serupa pada kutipan insight di Project 04 dan Project 05 tetap dibiarkan apa adanya karena sifatnya kutipan verbatim.
* Inklusivitas motorik, dimana menghapus tombol mengambang di atas navigasi dan memakai ukuran sentuh minimal 48 dp membantu mencegah salah ketuk bagi pengguna dengan jari besar atau tremor (permanent), tangan cedera (temporary), dan pemakaian satu tangan sambil membawa barang (situational). Prinsip solve for one, extend to many membuat lima tab tetap nyaman untuk semua orang.
* Inklusivitas psikososial/emosional, dimana pintasan pesan ulang di tab Riwayat membantu pengguna menjaga kecocokan dengan instruktur favoritnya.

3. Dampak ke Motor-Goal, Do-Goal, dan Be-Goal

* Motor-goal: mengetuk menu navigasi jadi lebih singkat (satu ketukan ke Riwayat dari halaman mana pun) dan konsisten sesuai heuristik Nielsen (Consistency and Standards serta Error Prevention).
* Do-goal dan Be-goal: pengguna bisa mengecek riwayat transaksi dan memesan ulang kelas tanpa bolak-balik membuka banyak halaman, sementara keadaan sisa tiket nol langsung mengarahkan ke proses isi ulang tanpa bingung, sehingga merasa memegang kendali (Autonomy) dan lancar memakai aplikasi (Competence).

##### Poin Rekomendasi 2

**State Before (deskripsi/lampiran gambar versi yang diuji pengujian konsep):**

Pada versi C2 yang diuji pengujian konsep, judul kartu di Beranda masih memakai istilah sementara "SISA PERTEMUAN" (elemen C2 nomor 1), sementara dua kandidat istilah lain ("Tiket Kelas" dan "Kuota Booking Kelas") masih ikut diuji terpisah tanpa keputusan akhir. Bentuk penjelasan juga masih diadu antara kalimat permanen (v3) dan ikon ? (v4), lalu panel contoh angka (v5), dua kolom (v6), dan bar progres (v7) belum ditentukan mana yang dipakai. Selain itu, pesan setelah mendaftar (v10) masih tertulis "1 pertemuan terpakai, sisa 7" tanpa penjelasan soal aturan pembatalan. (lampiran gambar: sketsa konsep C2, Sisa Pertemuan, Dijelaskan di Tempat)

**State After (deskripsi/lampiran gambar hasil perbaikan):**

1. Pada elemen C2 nomor 1, istilah final (keputusan D9) ditetapkan menjadi "Tiket Kelas" ("TIKET KELAS KAMU: 6 tiket aktif") di seluruh halaman, menggantikan kata "kuota" seluruhnya. Di sebelah judul kartu dipasang ikon ? kecil yang bisa diketuk untuk melihat rincian.
2. Pada elemen C2 nomor 2, kartu memakai penjelasan berlapis, yaitu satu kalimat singkat permanen yang langsung menyertakan contoh angka ("1 kelas = 1 tiket, bisa ikut 6 kelas") dan satu baris keterangan model paket ("Sistem paket tanpa langganan bulanan"). Bar progres (v7) dan tampilan dua kolom (v6) dihapus agar isi kartu tidak kepenuhan angka.
3. Pada elemen C2 nomor 3, kapasitas kursi di kartu kelas tetap dipisahkan tegas dengan label "Sisa tempat: 16 orang" beserta catatan kecil pembedanya.
4. Pada elemen C2 nomor 4 (banner Jadwal Saya dan layar Konfirmasi), teks setelah mendaftar diubah dari "1 pertemuan terpakai, sisa 7" menjadi "1 tiket dipesan. 5 tiket lagi masih bebas." ditambah subteks "Tiket baru dihitung terpakai saat kelas dimulai. Batal maks. H-2 pukul 11.00: tiket kembali." Pembagian katanya disepakati satu makna: "sisa" berarti tiket yang masih bebas, "dipesan" berarti sudah dipesan untuk satu kelas, dan "terpakai" dipakai untuk status akhir di Riwayat.
5. Pada elemen C2 nomor 5 dan 6, teks pada bottom sheet ikon ?, coach mark sekali muncul (v8), Notifikasi, dan Pusat Bantuan tiga poin (v9) disamakan semua menggunakan istilah "Tiket Kelas" dan "Sisa tempat".

**Justifikasi Perubahan (kaitkan ke temuan pengujian & Insight/Value-Be-Goals):**

1. Temuan Pengujian (pengujian konsep)

* Kandidat "Kuota Booking Kelas" gugur meski dipilih 5 dari 8 orang di soal preferensi, karena pemahamannya cuma 50% (4 dari 8), kedua ibu rumah tangga salah mengartikan, dan P006 membacanya sebagai kapasitas kelas ("1 kelas cuman bisa nerima 6 (slot) booking lagi").
* "Sisa Pertemuan" dan "Tiket Kelas" sama-sama tembus ambang 75% (87,5% benar, 0% salah arti kapasitas) dengan tingkat pemahaman yang setara, yaitu masing-masing dipahami benar oleh 7 dari 8 responden, dan satu-satunya responden yang meleset pada kedua kandidat adalah P003. Karena pemahaman keduanya setara, keputusan diambil melalui suara preferensi pada soal pemilihan istilah sebagai pemecah seri: "Tiket Kelas" memperoleh 3 suara (P002, P004, P008) berbanding 0 suara untuk "Sisa Pertemuan", dengan alasan lebih to the point (P008) dan lebih masuk akal saat datang ke kelas (P004). Instrumen pengujian memang dirancang berdasarkan pemahaman, bukan selera, sehingga suara preferensi dipakai sebagai pemecah seri setelah tingkat pemahaman kedua kandidat terbukti setara.
* Kalimat permanen menang 5-2-1, coach mark disetujui 6-2, Pusat Bantuan 3 poin disetujui 7-1, dua kolom ditolak 1-7, dan bar progres seri 4-4. Bar progres (4-4) berstatus tidak konklusif dengan rencana awal membawa kedua varian, dan keputusan akhir menghapusnya diambil berdasarkan prinsip UX sebagaimana dijelaskan pada bagian Penyesuaian akibat Keterbatasan Sumber Daya. Contoh angka langsung di kartu dengan suara 5-3 juga tidak konklusif, tetapi akhirnya dipakai, sehingga statusnya disebutkan eksplisit di sini. Selain itu, P003 mengkritik teks "1 pertemuan terpakai" saat kelas belum dimulai, dan P004 mempertanyakan sistem paket terbatas dibanding membership.

2. Kaitan ke Insight, Opportunity, dan Inklusivitas

* Menjawab Insight PD2-I1, I2, dan I3 di Opportunity 2 serta prinsip DP1.1 (Satu istilah, satu makna), DP2.1, dan DP2.2.
* Inklusivitas kognitif dan psikososial, dimana penetapan istilah berbasis pemahaman semua segmen (bukan suara terbanyak mahasiswa saja) menjaga pengguna baru atau ibu rumah tangga agar tidak bingung dan tetap percaya diri saat memakai aplikasi.
* Pola penjelasan berlapis (kalimat pendek permanen + ikon ?) melayani pengguna yang butuh petunjuk langsung (P006) sekaligus pengguna yang suka layar bersih (P002). Penjelasan singkat sistem paket dan aturan batal H-2 pukul 11.00 mengurangi rasa cemas (Security) serta memenuhi heuristik Match Between System and Real World dan Visibility of System Status.

3. Dampak ke Motor-Goal, Do-Goal, dan Be-Goal

* Motor-goal: membaca status tiket dan menekan tombol Daftar atau Batalkan jadi jelas tanpa keraguan.
* Do-goal dan Be-goal: pengguna bisa mengecek sisa tiket dan mengatur jadwal sendiri tanpa bertanya ke admin, sehingga kebutuhan Competence dan Autonomy terpenuhi.

##### Poin Rekomendasi 3

**State Before (deskripsi/lampiran gambar versi yang diuji pengujian konsep):**

Pada versi C3 yang diuji pengujian konsep, seluruh latar belakang halaman Beranda dan Detail Kelas memakai pola titik-titik pink tipis atau polkadot (elemen C3 nomor 4). Kartu hero memakai latar pink muda tipis (elemen C3 nomor 1), dan visual pada kartu kelas maupun Detail Kelas baru memakai simbol ilustrasi garis tanpa foto suasana studio yang asli (elemen C3 nomor 7). Komponen pendukung lain, yaitu halaman kosong (v5), tombol saat pembayaran (v6), dan layar konfirmasi pascadaftar (v8), masih berupa panel sketsa terpisah dengan tulisan lama ("Sisa Pertemuan" dan "1 pertemuan terpakai") dan belum menyatu ke gaya visual Pink Bertingkat yang bersih. (lampiran gambar: sketsa konsep C3, Pink Bertingkat)

**State After (deskripsi/lampiran gambar hasil perbaikan):**

1. Pada elemen C3 nomor 1 (sebelumnya elemen nomor 4 di pengujian konsep), latar bertekstur pola titik (polkadot) dihapus seluruhnya dan diganti permukaan blush polos (#FBF0F4) supaya teks gelap tetap tajam dan mudah dibaca dengan kontras di atas 4,5:1.
2. Pada elemen C3 nomor 2, kartu hero Tiket Kelas di Beranda diubah memakai warna solid deep rose (#9E2A55) dengan tulisan putih agar langsung mencuri perhatian saat aplikasi dibuka dan tampilan tidak terasa datar.
3. Pada elemen C3 nomor 3, kartu kelas dan bagian atas Detail Kelas dipasangi foto suasana studio atau kelas Danta Yoga asli, sedangkan ilustrasi garis dipakai seperlunya saja di halaman kosong (empty state) dan layar konfirmasi.
4. Pada elemen C3 nomor 4, 5, dan 6, hierarki tulisan tiga tingkat (v3), ketentuan kelas yang bisa dilipat/akordeon (v4), badge sisa tempat kontras tinggi (v9), dan tombol Daftar menempel di bawah (v10) tetap dipertahankan dengan jarak antarelemen yang lega.
5. Dari butir konsolidasi, halaman kosong (C3 v5) dijadikan Empty State Jadwal Saya: ilustrasi garis yoga ringan, kalimat "Belum ada jadwal kelas", dan tombol "Cari Kelas".
6. Dari butir konsolidasi, tombol saat pembayaran (C3 v6) dijadikan keadaan loading: tombol berubah nonaktif menjadi "Memproses pembayaran..." disertai catatan bahwa bukti transaksi otomatis tersimpan di tab Riwayat.
7. Dari butir konsolidasi, layar konfirmasi pascadaftar (C3 v8) memuat ikon centang hijau kontras tinggi, detail kelas, kotak status dengan teks mengikuti Poin Rekomendasi 2 butir 4 ("1 tiket dipesan. 5 tiket lagi masih bebas." dan aturan batal H-2 pukul 11.00), dan tombol "Lihat Jadwal Saya".

**Justifikasi Perubahan (kaitkan ke temuan pengujian & Insight/Value-Be-Goals):**

1. Temuan Pengujian (pengujian konsep)

* Sisi warna C3 diterima sangat baik (tiga tone menang 8-0, skor menarik 5,0/5, dan seluruh responden menilai lebih baik dari desain lama).
* Namun latar pola titik (polkadot) disebut dalam enam jawaban terbuka oleh dua orang, masing-masing tiga kali: P003 ("Titik2 pink mengganggu keterbacaan text", "C3 titik2 mengaburkan tingkat keterbacaan", dan "C3. Keramean pattern bg nya (titik2)") serta P005 (menolak "background polkadot" dua kali dan menilai "C3 background polkadot bikin jdi terlalu ramai").
* Nilai "berbeda dari aplikasi lain" pada C3 baru 3,6/5 dan dimensi "biasa saja-inovatif" masih terendah (5,0/7). P006 menilai tampilannya masih seperti aplikasi standar, sedangkan P001 menyarankan tambah foto kelas nyata agar tidak cuma simbol dan tidak monoton.
* Komponen pendukung yang menyusul menyatu lolos kuat di skrining panel: halaman kosong berilustrasi (7-1), konfirmasi pascadaftar (7-1), dan tombol pembayaran berstatus memproses (6-2).

2. Kaitan ke Insight, Opportunity, dan Inklusivitas

* Menjawab Insight PD3-I1, I3, I4, dan I5 di Opportunity 3 serta prinsip DP3.1 (Pink yang hidup) dan DP3.2 (Sekali pandang, terpercaya).
* Inklusivitas sensorik, dimana menghapus polkadot menjaga kontras teks minimal 4,5:1 agar tetap terbaca oleh pengguna dengan penglihatan menurun (permanent), mata lelah (temporary), atau saat membuka ponsel di bawah cahaya matahari (situational). Pada layar konfirmasi dan badge, status memakai gabungan warna, ikon atau bentuk, dan teks, sehingga tetap terbaca oleh pengguna dengan defisiensi warna maupun low vision.
* Inklusivitas kognitif, dimana permukaan bersih dan ketentuan format akordeon menjaga layar tidak terasa penuh bagi pengguna yang menginginkan tampilan simpel (P002 dan P007).

3. Dampak ke Motor-Goal, Do-Goal, dan Be-Goal

* Motor-goal: memindai info kelas jadi lebih cepat lewat hierarki tiga tingkat, tombol Daftar yang menempel di bawah tidak lagi tertutup teks ketentuan panjang, dan tombol pembayaran berstatus memproses mencegah kesalahan klik dua kali saat membayar lewat QRIS.
* Do-goal dan Be-goal: aktivitas memilih kelas dan bertransaksi terasa lebih nyaman dan meyakinkan (Physical Thriving dan Security), layar konfirmasi yang transparan memberi rasa tenang serta percaya diri (Security dan Competence), sekaligus memberi dorongan untuk kembali membuka aplikasi (Stimulation).

**Catatan penutup setelah Poin Rekomendasi 3:**

Seluruh perbaikan pada Poin Rekomendasi 1 sampai 3 harus hadir dalam satu prototipe yang konsisten, sesuai guardrail PD1: alur inti (daftar kelas, top-up, dan batal) tidak diubah, istilah dan tampilan seragam di seluruh alur, semua tombol berfungsi penuh, dan tidak ada jalur buntu (dead-end) seperti pada kegagalan task daftar kelas pada pengujian sebelumnya. Butir-butir yang berasal dari bagian konsolidasi (keadaan sisa tiket nol, halaman kosong, tombol pembayaran memproses, dan layar konfirmasi) sengaja diselesaikan setelah ketiga poin utama, tetapi wajib ikut hadir pada prototipe yang sama.
