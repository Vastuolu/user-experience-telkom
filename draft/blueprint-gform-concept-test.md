# Blueprint Google Form - Concept Test Danta Yoga Studio

> Pendamping `simulasi-gform.html` (gambaran tampilan) dan `project7.md` (laporan). Blueprint ini resep pembuatan form sungguhan: pengaturan form, teks tiap butir, tipe soal Google Form, aset stimulus, dan kunci penilaian. Status: form belum dibuat; seluruh butir di bawah siap ditiru apa adanya.
>
> Konvensi penomoran mengikuti `project7.md`: 35 butir. Sebuah butir bisa memuat dua kontrol (pilihan diikuti kolom alasan), jadi jumlah pertanyaan di Google Form bisa lebih dari 35. Enam butir punya kolom alasan tambahan: 10, 11, 12, 13, 17, dan 20.

## 1. Pengaturan form

| Pengaturan | Nilai | Alasan |
| --- | --- | --- |
| Judul | Concept Test - Danta Yoga Studio | Konsisten dengan judul laporan Project 07 |
| Deskripsi | Teks siap tempel di bagian 2 | Menjelaskan objek uji dan cara pengisian sejak awal |
| Kumpulkan alamat email | Matikan | Data anonim; identitas cukup kode P001 sampai P008 pada butir 2 |
| Batasi 1 tanggapan | Matikan | Form dipakai ulang tiap sesi di perangkat fasilitator dan responden tidak diminta login |
| Acak urutan pertanyaan | Matikan | Urutan butir 5 sampai 10 wajib tetap supaya jawaban istilah belum terbantu pilihan |
| Mode kuis | Matikan | Penilaian benar atau meleset dilakukan manual memakai rubrik di bagian 5, supaya tidak ada bocoran skor di layar |
| Bar progres | Nyala (opsional) | Membantu perkiraan sisa waktu tanpa memengaruhi jawaban |
| Tautan jawaban ke Spreadsheet | Nyala | Rekap skor dan pilihan langsung rapi, keluarannya jadi bahan tabel di `project7.md` |

**Judul dan deskripsi siap tempel:**

> **Concept Test - Danta Yoga Studio**
>
> Pengujian konsep low fidelity (sketsa), bukan aplikasi jadi. Kami menguji idenya, bukan kerapihan gambarnya, dan bukan Anda yang kami uji. Tidak ada jawaban benar atau salah; yang paling berharga adalah pendapat jujur Anda.
>
> Isi bersama fasilitator. Jawab secara lisan; fasilitator yang mengetikkan apa adanya. Sesi kira-kira 60 menit, suara direkam untuk keperluan tugas kuliah, dan Anda boleh berhenti kapan saja.

## 2. Struktur bagian

| Bagian | Butir | Judul bagian di form | Isi ringkas |
| --- | --- | --- | --- |
| 1 | 1-4 | Persetujuan dan data partisipan | Izin merekam, kode partisipan, segmen, pengalaman memakai |
| 2 | 5-10 | Pemahaman istilah | Micro-check empat kartu istilah dan satu kartu pembanding, lalu pemilihan istilah paling jelas |
| 3 | 11-16 | Skrining panel - C1 Navigasi (10 panel) | A/B letak informasi, penanda tab, susunan tab; perlu atau tidak; ekspektasi state |
| 4 | 17-19 | Skrining panel - C2 Istilah dan penjelasan (8 panel) | A/B bentuk penjelasan; perlu atau tidak untuk isi dan cara penjelasan muncul |
| 5 | 20-23 | Skrining panel - C3 Visual dan umpan balik (10 panel) | A/B kekuatan warna; perlu atau tidak untuk unsur visual dan momen transaksi |
| 6 | 24-30 | Penilaian tiga konsep | Skor 1 sampai 5 dan top-box per konsep, lalu perbandingan antarkonsep |
| 7 | 31-32 | Kesan tampilan | Skala 1 sampai 7 (gaya lama vs C3) dan refleksi perubahan |
| 8 | 33-35 | Penutup | Tiga pertanyaan wawancara, diisi sebagai catatan fasilitator |

Teks pengantar tiap bagian mengikuti deskripsi bagian di `simulasi-gform.html`. Dua bagian yang perlu dijaga khusus:

* Bagian 2 diberi kalimat: "Dikerjakan sebelum melihat konsep lain, karena beberapa konsep di bagian berikutnya memuat penjelasan yang bisa membocorkan jawaban di bagian ini. Jawaban dicatat tanpa dikoreksi."
* Bagian 8 diberi kalimat: "Dilontarkan secara lisan seperti wawancara biasa. Kolom di bawah untuk mencatat jawabannya."

## 3. Daftar 35 butir

Kolom "Tipe" memakai istilah bawaan Google Form: Pilihan ganda (MC), Kisi pilihan ganda (Grid), Jawaban singkat, dan Paragraf. Kolom "Wajib" berarti tombol Wajib diaktifkan.

### Bagian 1. Persetujuan dan data partisipan

| No | Teks pertanyaan | Tipe | Pilihan / baris-kolom | Stimulus | Wajib | Catatan fasilitator |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Saya sudah membaca penjelasan di atas, saya bersedia menjadi partisipan, dan saya setuju sesi ini direkam untuk keperluan tugas kuliah. | MC | "Ya, saya bersedia"; "Saya tidak bersedia (sesi dihentikan)" | - | Ya | Untuk remaja, izin orang tua wajib ada sebelum sesi. Pilih tidak bersedia berarti sesi berhenti dan tidak direkam |
| 2 | Kode partisipan | MC | P001, P002, P003, P004, P005, P006, P007, P008 | - | Ya | Jangan mencatat nama asli di mana pun dalam form, rekaman, maupun transkrip |
| 3 | Anda termasuk kelompok mana? | MC | "Ibu rumah tangga, 30-50 tahun"; "Mahasiswa, 18-23 tahun"; "Remaja, 16-18 tahun" | - | Ya | Hasilnya dipakai memeriksa target komposisi: 2 IRT, 4 mahasiswa, 2 remaja |
| 4 | Apakah Anda pernah memakai aplikasi Danta Yoga? | MC | "Pernah"; "Belum pernah" | - | Ya | Kriteria rekrutmen semua "Belum pernah". Jawaban "Pernah" dicatat sebagai penyimpangan kriteria |

### Bagian 2. Pemahaman istilah

| No | Teks pertanyaan | Tipe | Pilihan / baris-kolom | Stimulus | Wajib | Catatan fasilitator |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | Menurut Anda, "kuota" pada tulisan itu isinya apa? | Paragraf | - | ST-1 (halaman Profil versi lama) | Ya | Pembanding langsung dengan temuan pengujian sebelumnya (7 dari 8 meleset). Dinilai dengan rubrik butir 5 di bagian 5 |
| 6 | Kalau Anda melihat tulisan ini di aplikasi, kira-kira isinya apa menurut Anda? Jawab dengan kata-kata Anda sendiri. | Paragraf | - | ST-3 (kartu "Sisa Pertemuan: 6") | Ya | Jangan menjelaskan, mengoreksi, atau memberi contoh sampai butir 10 selesai. Kalau partisipan bertanya balik, jawab "Menurut Anda bagaimana?" |
| 7 | Kalau yang ini, kira-kira isinya apa menurut Anda? | Paragraf | - | ST-4 (kartu "Tiket Kelas: 6") | Ya | Idem; salin jawaban verbatim, jangan dirapikan |
| 8 | Kalau yang ini, kira-kira isinya apa menurut Anda? | Paragraf | - | ST-5 (kartu "Kuota Booking Kelas: 6") | Ya | Idem; tandai benar atau meleset setelah sesi memakai rubrik |
| 9 | Kalau yang ini, isinya apa? Apa bedanya dengan tiga tulisan tadi? | Paragraf | - | ST-6 (kartu "Sisa tempat: 16 orang") | Ya | Menguji pemisahan dua makna. Catat bila partisipan mencampurnya dengan jatah pribadi |
| 10 | Dari tiga istilah tadi (Sisa Pertemuan, Tiket Kelas, Kuota Booking Kelas), mana yang paling jelas menurut Anda? | MC | "Sisa Pertemuan"; "Tiket Kelas"; "Kuota Booking Kelas" | - | Ya | Pilihan istilah baru boleh terlihat di butir ini. Soal 5 sampai 9 wajib selesai dulu |
| 10a | Alasan (lisan, ditulis fasilitator) | Paragraf | - | - | Tidak | Isi dengan alasan apa adanya |

### Bagian 3. Skrining panel - C1 Navigasi (10 panel)

| No | Teks pertanyaan | Tipe | Pilihan / baris-kolom | Stimulus | Wajib | Catatan fasilitator |
| --- | --- | --- | --- | --- | --- | --- |
| 11 | Anda baru buka aplikasi dan ingin tahu sisa pertemuan Anda. Dari dua tampilan ini, mana yang lebih cepat membuat Anda menemukannya? | MC | "v1 - informasi kecil di atas (chip)"; "v2 - informasi besar di dalam kartu" | ST-11a, ST-11b | Ya | Keputusan letak informasi |
| 11a | Kenapa? (lisan) | Paragraf | - | - | Tidak | Catat alasan, terutama kalau menyebut kebiasaan dari aplikasi lain |
| 12 | Penanda yang mana yang lebih cepat Anda sadari sebagai "halaman yang sedang saya buka"? | MC | "v3 - pil pink"; "Garis bawah" | ST-12a, ST-12b | Ya | Keputusan penanda tab aktif |
| 12a | Kenapa? (lisan) | Paragraf | - | - | Tidak | - |
| 13 | Menurut Anda mana yang lebih enak dipakai sehari-hari? | MC | "v5 - lima tab, Riwayat sendiri"; "v6 - empat tab, Jadwal di posisi kedua"; "Empat tab tapi urutan: Beranda, Kelas, Jadwal, Profil" | ST-13a, ST-13b | Ya | Keputusan susunan tab. Yang dicatat bukan hanya jumlah tab, tetapi urutannya |
| 13a | Kenapa? (lisan) | Paragraf | - | - | Tidak | - |
| 14 | Dua usulan kecil. Untuk masing-masing, pilih perlu atau tidak perlu. | Grid | Baris: "v4 - angka sisa pertemuan di tab Profil"; "v7 - tab berisi ikon saja tanpa tulisan". Kolom: "Perlu"; "Tidak perlu" | ST-14a, ST-14b | Ya | Panel tambahan C1 |
| 15 | Bayangkan sisa pertemuan Anda tinggal 0. Menurut Anda, apa yang seharusnya terlihat di layar ini? | Paragraf | - | ST-15 | Ya | Soal ekspektasi, bukan pilihan. Jangan menunjukkan jawaban. Catat harapannya: peringatan, tombol top-up, atau penjelasan aturan |
| 16 | Dua usulan lagi, perlu atau tidak perlu. | Grid | Baris: "v9 - dibuka dari notifikasi, halaman yang dituju langsung ditandai aktif"; "v10 - tombol Top Up mengambang di atas navigasi". Kolom: "Perlu"; "Tidak perlu" | ST-16a, ST-16b | Ya | - |

### Bagian 4. Skrining panel - C2 Istilah dan penjelasan (8 panel)

| No | Teks pertanyaan | Tipe | Pilihan / baris-kolom | Stimulus | Wajib | Catatan fasilitator |
| --- | --- | --- | --- | --- | --- | --- |
| 17 | Penjelasan yang mana yang lebih membantu? | MC | "v3 - satu kalimat langsung di kartu"; "v4 - ikon tanya, dibuka kalau perlu"; "Keduanya (kalimat pendek plus ikon tanya untuk rincian)" | ST-17a, ST-17b | Ya | Bentuk penjelasan |
| 17a | Kenapa? (lisan) | Paragraf | - | - | Tidak | - |
| 18 | Untuk masing-masing, perlu atau tidak perlu. | Grid | Baris: "v5 - contoh angka langsung di kartu"; "v6 - milik Anda dan punya kelas dibuat dua kolom berdampingan"; "v7 - bar progres pemakaian pertemuan". Kolom: "Perlu"; "Tidak perlu" | ST-18a, ST-18b, ST-18c | Ya | Isi informasi pada kartu |
| 19 | Perlu atau tidak perlu. | Grid | Baris: "v8 - petunjuk sekali muncul di kunjungan pertama, lalu hilang"; "v9 - aturan ditulis tiga poin pendek di Pusat Bantuan"; "v10 - setelah daftar atau batal muncul '1 pertemuan terpakai, sisa 7'". Kolom: "Perlu"; "Tidak perlu" | ST-19a, ST-19b, ST-19c | Ya | Cara penjelasan muncul |

### Bagian 5. Skrining panel - C3 Visual dan umpan balik (10 panel)

| No | Teks pertanyaan | Tipe | Pilihan / baris-kolom | Stimulus | Wajib | Catatan fasilitator |
| --- | --- | --- | --- | --- | --- | --- |
| 20 | Tampilan mana yang lebih enak dilihat? | MC | "Kiri - datar, satu warna"; "Kanan - bertingkat (v1), ada variasi pink" | ST-20a, ST-20b | Ya | Kekuatan warna |
| 20a | Kenapa? (lisan) | Paragraf | - | - | Tidak | - |
| 21 | Perlu atau tidak perlu. | Grid | Baris: "v2 - ilustrasi di kartu kelas"; "v3 - hierarki tulisan tiga tingkat (judul besar, keterangan kecil)"; "v5 - gambar di halaman kosong, misalnya jadwal masih kosong"; "v9 - badge 'sisa tempat' dengan warna menonjol". Kolom: "Perlu"; "Tidak perlu" | ST-21a sampai ST-21d | Ya | Unsur tambahan |
| 22 | Perlu atau tidak perlu. | Grid | Baris: "v4 - ketentuan panjang diringkas, sisanya bisa dibuka"; "v10 - tombol Daftar selalu terlihat di bawah layar". Kolom: "Perlu"; "Tidak perlu" | ST-22a, ST-22b | Ya | Penyajian ketentuan dan tombol |
| 23 | Perlu atau tidak perlu. | Grid | Baris: "v6 - tombol berubah jadi 'memproses...' saat pembayaran"; "v7 - kartu sisa pertemuan dibuat paling besar di halaman"; "v8 - pesan berhasil disertai dampak ke sisa pertemuan". Kolom: "Perlu"; "Tidak perlu" | ST-23a, ST-23b, ST-23c | Ya | Momen transaksi |

### Bagian 6. Penilaian tiga konsep

| No | Teks pertanyaan | Tipe | Pilihan / baris-kolom | Stimulus | Wajib | Catatan fasilitator |
| --- | --- | --- | --- | --- | --- | --- |
| 24 | Beri nilai 1 sampai 5 untuk C1 (1 = sangat tidak setuju, 5 = sangat setuju). | Grid | Baris: "Menarik bagi saya"; "Menjawab masalah saya"; "Masuk akal, bisa dipercaya"; "Berbeda dari aplikasi lain". Kolom: 1, 2, 3, 4, 5 | ST-7 (concept board C1 plus kalimat manfaat) | Ya | Urutan tiga board diacak per partisipan (bagian 7 soal pengacakan) |
| 25 | Kalau fitur ini jadi, pasti akan Anda pakai? | MC | "Ya"; "Ragu"; "Tidak" | - | Ya | Top-box konsep C1 |
| 26 | Beri nilai 1 sampai 5 untuk C2 (1 = sangat tidak setuju, 5 = sangat setuju). | Grid | Baris sama seperti butir 24 | ST-8 (concept board C2) | Ya | - |
| 27 | Kalau fitur ini jadi, pasti akan Anda pakai? | MC | "Ya"; "Ragu"; "Tidak" | - | Ya | Top-box konsep C2 |
| 28 | Beri nilai 1 sampai 5 untuk C3 (1 = sangat tidak setuju, 5 = sangat setuju). | Grid | Baris sama seperti butir 24 | ST-9 (concept board C3) | Ya | - |
| 29 | Kalau fitur ini jadi, pasti akan Anda pakai? | MC | "Ya"; "Ragu"; "Tidak" | - | Ya | Top-box konsep C3 |
| 30 | Dari tiga konsep tadi, mana yang paling menarik, mana yang paling membingungkan, dan apa yang kurang? Sebutkan konsepnya (C1, C2, atau C3). | Paragraf | - | - | Ya | Menangkap tensi antarkonsep |

### Bagian 7. Kesan tampilan

| No | Teks pertanyaan | Tipe | Pilihan / baris-kolom | Stimulus | Wajib | Catatan fasilitator |
| --- | --- | --- | --- | --- | --- | --- |
| 31 | Bandingkan dua tampilan di atas. Untuk tiap pasangan kata, pilih titik yang paling sesuai kesan Anda pada tampilan kanan (C3). | Grid | Baris: "membosankan - menarik"; "polos - berwarna"; "kuno - modern"; "biasa saja - inovatif"; "berantakan - rapi". Kolom: 1, 2, 3, 4, 5, 6, 7 | ST-2 (gaya lama) dan ST-10 (C3) | Ya | Tulis keterangan skala: 1 = kata kiri, 7 = kata kanan. Hasil dibaca sebagai indikasi arah, bukan angka pembanding |
| 32 | Dari tampilan sebelum ke sesudah tadi, apa saja yang berubah menurut Anda, dan mana yang lebih baik? | Paragraf | - | - | Ya | Jangan menyebut daftar perubahan lebih dulu. Catat sebutan yang dipakai partisipan, misalnya "kotak kuotanya" |

### Bagian 8. Penutup

| No | Teks pertanyaan | Tipe | Pilihan / baris-kolom | Stimulus | Wajib | Catatan fasilitator |
| --- | --- | --- | --- | --- | --- | --- |
| 33 | Dari tiga ide tadi, mana yang paling membantu Anda? Kenapa? | Paragraf | - | - | Tidak | Kolom catatan fasilitator untuk jawaban lisan |
| 34 | Ada yang bikin bingung, janggal, atau terlalu ramai? | Paragraf | - | - | Tidak | - |
| 35 | Kalau aplikasinya nanti jadi seperti ini, mau Anda pakai lagi tidak? Apa yang bikin mau atau tidak mau? | Paragraf | - | - | Tidak | Setelah seluruh jawaban tercatat, baru fasilitator boleh menjelaskan konsep dan istilah. Tutup dengan terima kasih |

## 4. Aset stimulus

Belum ada berkas stimulus yang dirakit per butir. Dua sumber sudah tersedia (ST-1 dan ST-2); sisanya dirakit dengan langkah di kolom sumber. Penamaan yang disarankan: `stimulus/soal-05.png`, `stimulus/soal-11a.png`, dan seterusnya.

| Kode | Isi | Status dan sumber pembuatan | Dipakai di butir |
| --- | --- | --- | --- |
| ST-1 | Halaman Profil versi lama, kotak "Kuota : 0 Pertemuan" | Sudah ada: `gambar/versi-lama/profil.png` | 5, 32 |
| ST-2 | Homepage versi lama (banner merah-hitam, teks lorem ipsum) | Sudah ada: `gambar/versi-lama/homepage.png` | 31, 32 |
| ST-3 sampai ST-6 | Empat kartu istilah: "Sisa Pertemuan: 6", "Tiket Kelas: 6", "Kuota Booking Kelas: 6", "Sisa tempat: 16 orang" | Dirakit: screenshot tiap blok stimulus di `simulasi-gform.html` Bagian 2, potong per kartu | 6, 7, 8, 9 |
| ST-7 sampai ST-9 | Concept board C1, C2, C3 beserta kalimat manfaat | Dirakit: screenshot `simulasi-gform.html` Bagian 6, atau pakai `gambar/project6_concept_01.png`, `gambar/project6_concept_04.png`, `gambar/project6_concept_08.png` plus teks manfaat dari `project6.md` Step 3 dan 4 | 24, 26, 28 |
| ST-10 | Sketsa gaya sesudah (C3 pink bertingkat) | Sudah ada: `gambar/variasi/c3/v1.png` (atau screenshot `simulasi-gform.html` Bagian 7 sisi kanan) | 31 |
| ST-11a sampai ST-23c | 26 panel keputusan per pasangan | Sudah ada: 30 file panel terpisah di `gambar/variasi/c1/v1-10.png`, `gambar/variasi/c2/v1-10.png`, `gambar/variasi/c3/v1-10.png` (masing-masing mencakup label v dan caption, siap unggah per file). Pemetaan file ke butir mengikuti tabel butir di atas | 11 sampai 23 |

Aturan stimulus saat sesi: kartu istilah pada butir 5 sampai 9 ditampilkan apa adanya tanpa penjelasan tambahan (di kartu hanya label dan angka, tanpa baris "6 pertemuan = bisa ikut 6 kelas", supaya jawaban tidak bocor). Baris penjelasan itu baru boleh tampil pada stimulus butir 17 ke atas.

## 5. Kunci penilaian micro-check (butir 5 sampai 9)

Dipakai setelah sesi untuk menandai benar atau meleset. Jangan memperlihatkan kunci ini kepada partisipan.

| Butir | Kartu | Jawaban benar | Jawaban meleset |
| --- | --- | --- | --- |
| 5 | "Kuota : 0 Pertemuan" (versi lama) | jatah atau sisa kelas yang masih bisa diikuti | batas jumlah peserta kelas, batas booking, atau tidak tahu |
| 6 | "Sisa Pertemuan: 6" | sama seperti butir 5 | sama |
| 7 | "Tiket Kelas: 6" | tiket atau jatah kelas milik sendiri yang bisa dipakai untuk ikut kelas | batas peserta, batas booking |
| 8 | "Kuota Booking Kelas: 6" | jatah atau sisa kelas milik pengguna | batas boleh booking, batas peserta |
| 9 | "Sisa tempat: 16 orang" | sisa kursi atau orang di kelas tersebut | dicampur dengan jatah pertemuan pribadi |

Pembanding untuk butir 5: pengujian sebelumnya mencatat 7 dari 8 partisipan (87,5%) menjawab "batas jumlah peserta dalam satu kelas" (sumber: `temuan/Hasil Kuisioner.csv`, kolom arti "kuota"). Ambang yang disarankan untuk kandidat terpilih: minimal 6 dari 8 benar tanpa penjelasan fasilitator (lihat tabel ambang di `project6.md` bagian Concept Test Plan).

## 6. Pengacakan urutan

Urutan butir dalam form sengaja tetap (pengaturan acak dimatikan). Untuk menekan efek urutan pada butir panel dan tiga konsep, pakai tiga salinan form dengan urutan Bagian 3 sampai 6 diputar:

| Salinan | Urutan bagian | Pola pemakaian |
| --- | --- | --- |
| A | C1, C2, C3, penilaian konsep | P001, P004, P007 |
| B | C2, C3, C1, penilaian konsep | P002, P005, P008 |
| C | C3, C1, C2, penilaian konsep | P003, P006 |

Dua hal yang tetap tidak diacak: Bagian 2 (pemahaman istilah) selalu mendahului semua panel karena beberapa panel memuat baris penjelasan, dan urutan empat kartu istilah pada butir 5 sampai 9 selalu sama. Label v1 sampai v10 pada teks pertanyaan tidak ikut diputar, supaya rekap per panel tetap seragam.

## 7. Rekap hasil

Keluaran spreadsheet dipakai mengisi tabel di `project7.md` bagian Dimensi/Parameter yang Diukur. Peta kolomnya: butir 5 sampai 10 jadi Parameter 1 (Pemahaman Istilah), butir 24 sampai 29 jadi Parameter 2 (Penilaian Konsep), butir 31 jadi Parameter 3 (Reaksi Visual), butir 11 sampai 23 jadi Parameter 4 (Keputusan Variasi Panel), butir 32 sampai 35 jadi Parameter 5 (Refleksi dan Kualitatif). Contoh isian rekap per fase ada di `draft/simulasi-sesi-concept-test.md` dengan angka contoh, bukan data.

## 8. Sebelum sesi pertama

1. Rakit aset stimulus sesuai bagian 4, lalu unggah ke form.
2. Buat tiga salinan form (A, B, C) sesuai bagian 6.
3. Uji coba instrumen dengan satu orang di luar daftar partisipan: tanyakan apakah pertanyaannya jelas dan urutannya wajar, lalu perbaiki kalimatnya bila perlu. Jawaban uji coba tidak masuk data.
4. Siapkan naskah pembuka dari `draft/simulasi-sesi-concept-test.md` dan perekam suara.
5. Kunci aturan fasilitator: tidak menjelaskan apa pun sepanjang Bagian 2 sampai butir 10 selesai, dan mengetik jawaban verbatim.
