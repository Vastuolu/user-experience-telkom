# Draf Pengganti Bagian "Concept Test Plan" di `project6.md`

> Draf untuk direview. Kalau sudah disetujui, isi di bawah (mulai "## Concept Test Plan" sampai sebelum "### Aktivitas/Kontribusi") menggantikan bagian Concept Test Plan lama di `project6.md`.

## Concept Test Plan

**Focus dan Scope Pengujian Konsep:**

**Sumber Data:** temuan Project 03 dan 04, kebutuhan psikologis (Competence, Autonomy, Stimulation, Physical Thriving), tiga goals pada Project 05, dan arahan pengujian konsep (12 November 2026): yang diuji adalah konsep dan variasinya, bukan prototipe.

**Perubahan cakupan pengujian.** Yang diuji pada tahap ini adalah **konsep low fidelity (sketsa)**, bukan prototipe interaktif. Karena itu pengukuran Maze (misclick, durasi, success rate) dan skor SUS prototipe tidak dipakai di sini; keduanya masuk ke **prototype testing** (usability testing v2) setelah prototipe hi-fi jadi, dan di sanalah hasilnya dibandingkan dengan baseline Maze 4,84/5 dan SUS 77,5. Metrik pengujian konsep tidak harus sama dengan metrik pengujian sebelumnya karena objeknya berbeda: sekarang konsep, dulu prototipe yang sudah bisa diklik. Hasil pengujian sebelumnya dipakai sebagai **konteks pembanding**, bukan sebagai target peningkatan. Satu-satunya jembatan yang masuk akal adalah pemahaman istilah: temuan lama bahwa 5 dari 6 partisipan (83,3%) salah mengartikan "kuota" menjadi pembanding kualitatif atas jawaban partisipan di sesi ini.

**Focus pengujian:**

1. Apakah C1 membuat jalur yang pengguna tebak sesuai rancangan: sisa pertemuan ada di kartu Beranda, dan riwayat top-up menjadi pintasan di Jadwal Saya.
2. Apakah C2 membuat pengguna mengartikan istilah jatah kelas dengan benar tanpa penjelasan fasilitator, dan istilah mana di antara "Sisa Pertemuan", "Tiket Kelas", dan "Kuota Booking Kelas" yang paling langsung dipahami.
3. Apakah C3 terlihat lebih menarik dan lebih hidup daripada tampilan lama di mata pengguna, sebagai indikasi arah sebelum diukur pada prototipe.
4. Apakah ketiga konsep dinilai menarik, menjawab masalah pengguna, kredibel, dan berbeda dari aplikasi lain.

**Scope pengujian:** pengujian berjalan pada tiga tingkat. Tingkat panel menjawab "keputusan mana yang dipakai", tingkat konsep menjawab "konsep mana yang layak dilanjutkan", tingkat gaya menjawab "apakah arah visualnya terasa lebih baik". Target di bawah adalah rencana, bukan hasil.

| Tingkat | Objek yang diuji | Metode | Hasil |
| --- | --- | --- | --- |
| Panel (30 panel, dikelompokkan menjadi kluster keputusan per konsep) | C1: letak informasi sisa pertemuan, penanda tab aktif, susunan tab, state dan skenario. C2: pilihan istilah, bentuk penjelasan, microcopy. C3: tone dan kartu, hierarki dan ringkasan, momen umpan balik. | A/B dan ranking pasangan di dalam kluster alternatif, satu pertanyaan "pakai/buang" untuk panel tambahan, dan pertanyaan singkat untuk panel state. | Pemenang tiap keputusan dan panel yang dibawa ke prototipe. |
| Konsep | C1, C2, dan C3 sebagai concept board (sketsa plus 1 sampai 2 kalimat manfaat). | Concept screening: skor 1 sampai 5 untuk menarik, relevan, kredibel, dan unik, ditambah top-box "pasti akan dipakai". | Peringkat tiga konsep beserta alasannya. |
| Gaya visual | Sketsa C3 dibandingkan sketsa bergaya lama sebagai pembanding. | Semantic differential 1 sampai 7: membosankan-menarik, polos-berwarna, kuno-modern, biasa-inovatif, berantakan-rapi. | Indikasi arah perbaikan visual. |

**Rencana Pengambilan Data:**

| Metode | Deskripsi Pelaksanaan | Data yang Ingin Diperoleh |
| --- | --- | --- |
| Skrining per panel | Tiga puluh panel diperlihatkan satu per satu dalam klusternya. Panel alternatif: partisipan memilih mana yang lebih jelas dan menyebut alasannya. Panel tambahan: ditanya "perlu atau tidak di aplikasi". Panel state: ditanya skenario singkat, misalnya "kalau sisa pertemuanmu tinggal 0, apa yang kamu harapkan terlihat?". | Keputusan pakai atau buang tiap panel dan alasan di baliknya. |
| A/B dan ranking pasangan dengan micro-check istilah | Pasangan panel dalam satu kluster ditampilkan berdampingan. Sebelum memilih, partisipan diminta menjelaskan arti istilah pada kartu dengan kata sendiri. Fasilitator mencatat jawabannya apa adanya tanpa mengoreksi, baru setelah itu partisipan memilih mana yang lebih mudah dipahami. | Pemenang tiap keputusan, jawaban benar atau salah atas istilah, dan istilah yang dipakai partisipan sendiri. |
| Concept screening | Tiga concept board diperlihatkan bergantian dalam urutan yang diacak. Partisipan memberi skor 1 sampai 5 untuk empat hal: menarik, menjawab masalah saya, masuk akal dan bisa dipercaya, berbeda dari aplikasi lain. Lalu menjawab "kalau ada, pasti akan dipakai?" dan tiga pertanyaan terbuka: yang paling menarik, yang membingungkan, yang kurang. | Skor tiap konsep, top-box "pasti akan dipakai", dan kutipan alasan. |
| Semantic differential atas sketsa | Sketsa C3 dan sketsa bergaya lama dinilai pada lima pasangan lawan makna skala 1 sampai 7. | Skor per dimensi sebagai indikasi arah, bukan angka pembanding. |
| Wawancara singkat | Sepuluh menit di akhir sesi: bagian yang paling membantu, bagian yang paling membingungkan, dan kesediaan memakai aplikasi semacam ini. | Alasan di balik skor dan kalimat yang bisa dikutip di laporan. |

Rundown sesi 60 menit: pembukaan 5 menit, skrining per panel 15 menit, A/B dan micro-check istilah 10 menit, concept screening 8 menit, semantic differential 7 menit, wawancara 10 menit, penutup 5 menit.

Hal yang perlu dijaga saat pengambilan data:

* Fasilitator yang sama memandu semua sesi, dengan naskah pembuka yang dibacakan, bukan diimprovisasi.
* Jawaban micro-check istilah dicatat sebelum fasilitator menjelaskan apa pun, supaya bantuan tidak mengubah hasil.
* Urutan kluster dan urutan pasangan diacak untuk tiap partisipan, supaya urutan tampil tidak memengaruhi pilihan.
* Sketsa tidak diberi tanda "pilihan tim" dan fasilitator tidak menyebut konsep mana yang difavoritkan, supaya partisipan tidak merasa harus setuju.
* Fasilitator tidak menjelaskan konsep lebih dulu. Konsep yang masih butuh penjelasan lisan untuk dipahami dianggap belum lulus, sesuai Asumsi 6.
* Catatan dan rekaman disimpan dengan kode partisipan, bukan nama asli.

**Kriteria Partisipan:**

| Kriteria Partisipan | Be-Goal Terkait | Do-Goal Terkait |
| --- | --- | --- |
| Ibu rumah tangga 30 sampai 50 tahun, literasi digital menengah, 1 sampai 2 orang pengguna baru | Menjadi pengguna yang percaya diri mengatur kuota dan pembayaran | Mengecek sisa pertemuan, melakukan top-up, membatalkan kelas |
| Mahasiswa 18 sampai 23 tahun, terbiasa aplikasi modern, 1 sampai 2 orang pengguna lama | Menjadi pengguna yang mahir dan mandiri | Mendaftar kelas, melihat riwayat transaksi, mengelola pertemuan |
| Remaja 16 sampai 18 tahun, peka visual, 2 orang | Menjadi pengguna yang nyaman dan yakin dengan produk | Mencari kelas, mendaftar dengan izin orang tua, melihat jadwal |

**Alat Ukur dan Metrics:**

| Alat Ukur | Metric/Dimensi yang Diukur | Alasan Pemilihan (kaitkan ke target Project 05) |
| --- | --- | --- |
| A/B dan ranking pasangan dengan micro-check istilah | Pemenang per keputusan, jawaban benar atau salah atas istilah, alasan pilihan | Menentukan detail dari 30 panel sekaligus menguji klaim C2 bahwa istilah bisa dipahami tanpa penjelasan. Jawaban istilah dibandingkan secara kualitatif dengan temuan lama 83,3% salah arti. |
| Concept screening | Skor 1 sampai 5 untuk menarik, relevan, kredibel, dan unik, serta top-box "pasti akan dipakai" | Membandingkan C1, C2, dan C3 secara setara pada ukuran yang sama, sehingga pemilihan konsep bukan berdasarkan selera tim. |
| Semantic differential atas sketsa | Lima pasangan lawan makna skala 1 sampai 7 | Mengukur klaim C3 pada tahap konsep. Hasilnya menjadi indikasi arah; angka pembanding Inovatif Design 3,8/7 baru dihitung ulang saat prototipe. |
| Wawancara singkat | Kutipan, alasan, usulan | Menjelaskan apa yang ada di balik skor dan menangkap masalah yang tidak terlihat sebagai angka. |

**Catatan perbandingan dengan pengujian sebelumnya.** Metrik pengujian konsep tidak harus sama dengan metrik pengujian sebelumnya karena objeknya berbeda. Misclick, durasi, dan success rate hanya mungkin diukur pada prototipe yang berfungsi, sehingga seluruhnya menjadi bagian prototype testing dan di sanalah perbandingan dengan baseline dilakukan. Low fidelity sebenarnya bisa juga diukur dengan SUS atau UEQ, tetapi karena fokus tahap ini adalah konsep dan keputusan desain, bukan aplikasi jadi, kami memilih alat di atas. Hasil semantic differential atas sketsa juga tidak disamakan dengan semantic differential pada aplikasi; keduanya berdiri sendiri.

**FGD sebagai alternatif.** Metode diskusi kelompok kecil di atas sketsa juga layak dipakai untuk tahap ini, misalnya untuk memilih istilah bersama beberapa pengguna sekaligus. Kami memilih sesi individual karena pendapat partisipan tidak saling memengaruhi dan jawaban micro-check istilah tetap murni, tetapi FGD bisa dipakai kalau waktu rekrutmen terbatas.
