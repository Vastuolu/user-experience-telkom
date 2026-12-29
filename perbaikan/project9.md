**Project 09 — Batasan Bisnis, Teknis, Desain & Perubahan Konsep**

## Penjabaran Batasan Bisnis, Teknis, dan Desain

*Jabarkan batasan dari sisi bisnis, teknis, dan desain. Identifikasi minimal 2 batasan untuk masing-masing kategori (total minimum 6 batasan). Jabarkan pula bagaimana kelompok Anda akan mengubah pendekatan (cara) perancangan dan pengembangan konsep untuk merespons tiap batasan.*

**Catatan (Redesain):** *Untuk kolom "Sumber Batasan", sebutkan jika batasan tersebut berasal dari kondisi produk/sistem lama (mis. "API pembayaran lama tidak mendukung split payment", "brand guideline lama mewajibkan palet warna tertentu"). Ini membedakan batasan redesain dari batasan produk baru yang dibuat dari nol.*

#### Batasan Bisnis

|  |  |  |  |
| --- | --- | --- | --- |
| No. | Deskripsi Batasan | Sumber Batasan (terkait sistem/desain lama, jika ada) | Perubahan Pendekatan Perancangan/Pengembangan |
| B1 | Model bisnis tetap memakai sistem paket pertemuan (bukan langganan bulanan/membership) dengan aturan pembatalan maksimal H-2 pukul 11.00. | SOP operasional dan pencatatan paket lama Danta Yoga Studio Bandung (paket 10 atau 20 pertemuan dan aturan pengembalian H-2 pukul 11.00 di Pusat Bantuan lama), serta guardrail PD1 dari Project 01 dan 03 bahwa alur bisnis inti tidak diubah. | Tidak mengubah skema paket menjadi membership (meski sempat ditanyakan P004 di Project 07), tetapi memindahkan penjelasan cara kerja paket dan aturan batal langsung ke titik keputusan di Beranda, Detail Kelas, dan layar konfirmasi. |
| B2 | Metode pembayaran top-up dibatasi pada kanal yang sudah terintegrasi (QRIS dan Virtual Account) tanpa menambah metode pembayaran baru | Kerja sama vendor payment gateway dan alur pembayaran aplikasi lama Danta Yoga (QRIS dan Virtual Account bank yang sudah dinilai 5,0/5 pada pengujian Project 01 dan 03). | Tidak menambah fitur baru seperti split payment, paylater, atau auto-debit. Fokus diarahkan pada perbaikan label bank yang sebelumnya salah tulis (BNI tertulis Bank Rakyat Indonesia), penambahan status memproses saat bayar, dan akses bukti QRIS di tab Riwayat |
| B3 | Jadwal kelas dan penugasan instruktur diatur manual oleh admin studio tanpa fitur reschedule mandiri atau chat langsung ke instruktur | Kapasitas operasional studio Danta Yoga yang belum memiliki sistem penjadwalan dinamis, sementara PR01 di Project 08 menambahkan tombol baru 'Pesan Lagi dgn Coach Ini' yang berisiko disalahpahami sebagai booking langsung ke instruktur | Mengubah peran tombol 'Pesan Lagi dgn Coach Ini' dari pemesanan langsung menjadi pintasan filter ke tab Kelas berdasarkan nama instruktur tersebut, ditambah tampilan cadangan (fallback) apabila instruktur belum punya jadwal minggu ini |

#### Batasan Teknis

|  |  |  |  |
| --- | --- | --- | --- |
| **No** | **Deskripsi Batasan** | **Sumber Batasan (terkait sistem/desain lama, jika ada)** | **Perubahan Pendekatan Perancangan/Pengembangan** |
| T1 | Prototipe hanya tersedia sebagai file Figma statis atau klikabel tanpa backend, sehingga jumlah tiket, sisa kursi, jadwal, dan status pembayaran yang tampil adalah data contoh. | Artefak desain Project 08 (mockup Figma State After PR01 sampai PR03) dan pengujian Project 07 yang memakai sketsa statis, tanpa API studio maupun basis data yang terdokumentasi. | Menguji alur dan kejelasan informasi, bukan integrasi data. Data contoh diberi penanda pada naskah uji, dan keadaan yang sudah dirancang (tiket nol, halaman kosong, pembayaran memproses, konfirmasi) dijadikan acuan wajib; keadaan gagal pembayaran ditambahkan sebagai kelengkapan sebelum uji hi-fi. |
| T2 | Top-up bergantung pada payment gateway pihak ketiga (QRIS dan Virtual Account) dengan status pembayaran yang tidak seketika. | Batasan B2 soal kanal pembayaran, skor task top-up 5,0/5 pada Project 01 dan 03, serta kebutuhan menampilkan "Memproses pembayaran..." dan bukti transaksi QRIS di tab Riwayat pada Project 08. | Tidak menjanjikan konfirmasi instan. Tombol pembayaran dikunci saat status memproses untuk mencegah klik ganda, status menunggu dipisahkan dari status berhasil, dan bukti transaksi ditempatkan di tab Riwayat. Skenario uji hi-fi memakai dua status itu dengan data contoh. |
| T3 | Jadwal kelas dan ketersediaan kursi berasal dari input manual admin, tanpa API jadwal real-time dan tanpa panel admin di dalam lingkup redesain. | Batasan B3 soal penjadwalan manual, guardrail PD1 bahwa alur inti tidak diubah, dan temuan P006 yang memakai Riwayat untuk mencari ulang kelas. | Aplikasi hanya menampilkan data yang sudah dimasukkan studio. Fitur reschedule mandiri dan chat instruktur tidak ditambahkan. Tombol "Pesan Lagi dgn Coach Ini" diubah menjadi filter tab Kelas dengan keadaan cadangan bila instruktur belum punya jadwal. Uji hi-fi menilai kejelasan label "Sisa tempat: N orang", bukan kesegaran data. |

#### Batasan Desain

|  |  |  |  |
| --- | --- | --- | --- |
| No. | Deskripsi Batasan | Sumber Batasan (terkait sistem/desain lama, jika ada) | Perubahan Pendekatan Perancangan/Pengembangan |
| D1 | Logo teratai dan warna utama pink Danta Yoga wajib dipertahankan sebagai identitas visual produk. | Brand guideline lama Danta Yoga Studio Bandung yang mengunci warna pink sebagai ciri merek (diapresiasi P5 di Project 03 sebagai warna yang "adem" dan menjadi Asumsi 4 di Project 06 dan 07). | Tidak mengganti palet warna utama ataupun mengubah logo. Penguatan daya tarik visual dan keterbacaan (kontras teks minimal 4,5:1) tetap dikerjakan di dalam tiga tingkatan warna pink (blush polos #FBF0F4, kartu putih, deep rose #9E2A55) tanpa pola polkadot. |
| D2 | Lebar layar ponsel terbatas (360 sampai 390 px) sementara navigasi bawah bertambah dari 4 tab menjadi 5 tab pada PR01 Project 08. | Konteks pemakaian aplikasi Danta Yoga yang mobile-first dan hasil revisi PR01 (Beranda, Kelas, Jadwal, Riwayat, Profil), yang sebelumnya dikhawatirkan di Asumsi 2 Project 06 dapat membuat label sempit dan rawan salah ketuk. | Menetapkan label tab maksimal satu kata pendek, menghapus elemen yang berpotensi menumpuk di atas navigasi (tombol Top Up mengambang dan badge angka Profil), serta mengunci ukuran target sentuh minimal 48 dp (Android) atau 44 pt (iOS). |
| D3 | Aset foto studio asli belum tersedia untuk semua jenis kelas, dan masih ditemukan sisa teks/istilah yang belum seragam pada mockup Figma Project 08. | Keterbatasan dokumentasi foto dari sistem lama (sebelumnya memakai banner merah-hitam dan Lorem ipsum) serta temuan audit mockup Project 08 yang masih mencampur label "KUOTA KELAS KAMU / ticket aktif" dengan "TIKET KELAS KAMU / tiket aktif" dan "Sisa slot" dengan "Sisa tempat". | Menyusun aturan aset visual (foto studio asli untuk kelas utama dengan fallback ilustrasi garis seragam jika foto belum ada) dan menerapkan daftar istilah tunggal (copywriting guideline) sebelum uji hi-fi agar seluruh layar konsisten memakai "Tiket Kelas" dan "Sisa tempat: X orang". |

## Perubahan Konsep Berdasarkan Batasan

*Berdasarkan batasan yang Anda tentukan pada bagian sebelumnya, perbaiki dan/atau berikan usulan perbaikan konsep kelompok Anda untuk menanggulangi batasan dari sisi bisnis, teknis, dan desain. Laporan berisi mapping antara batasan dan perbaikan konsep.*

|  |  |  |  |
| --- | --- | --- | --- |
| **No** | **Batasan Terkait (rujuk pada bagian atas)** | **Perbaikan/Usulan Perbaikan Konsep** | **Bagian Konsep yang Terdampak (ringkas before - after)** |
| 1 | B1 | Pertahankan model paket pertemuan, tetapi pindahkan cara kerja paket dan aturan batal ke titik keputusan. Istilah tetap "Tiket Kelas" (keputusan D23), dan kalimatnya disamakan di kartu, layar konfirmasi, dan Pusat Bantuan. | Dialog batal hanya menanyakan "yakin?" dan aturan H-2 hanya ada di Pusat Bantuan, sehingga dampak pembatalan tidak terlihat saat memutuskan. Sesudahnya, kotak status pada layar konfirmasi memuat "1 tiket dipesan. 5 tiket lagi masih bebas." beserta subteks "Tiket baru dihitung terpakai saat kelas dimulai. Batal maks. H-2 pukul 11.00: tiket kembali.", ditambah Pusat Bantuan tiga poin. |
| 2 | B2 | Tidak menambah metode pembayaran. Perbaiki tiga hal di dalam kanal yang sudah ada: label bank yang salah tulis, keadaan tombol saat memproses, dan tempat bukti transaksi. | Tombol bayar bisa diketuk berulang dan bukti transaksi tidak punya tempat tetap. Sesudahnya, tombol berubah nonaktif menjadi "Memproses pembayaran..." dengan catatan bahwa bukti tersimpan di tab Riwayat, dan tautan bukti pembayaran QRIS tersedia di tab Riwayat. |
| 3 | B3 | Ubah peran tombol "Pesan Lagi dgn Coach Ini" dari pemesanan langsung menjadi pintasan filter ke tab Kelas berdasarkan nama instruktur, ditambah keadaan cadangan bila instruktur belum punya jadwal minggu ini. | Tombol berisiko dibaca sebagai booking langsung ke instruktur. Sesudahnya, tombol membuka tab Kelas dengan filter nama instruktur; bila belum ada jadwal, tampil keadaan cadangan berisi keterangan bahwa jadwal instruktur tersebut belum tersedia dan saran melihat kelas lain. |
| 4 | T1 | Tetapkan data contoh sebagai bagian dari naskah uji, bukan seolah data nyata. Keadaan yang sudah dirancang dijadikan acuan wajib, dan keadaan gagal pembayaran dilengkapi. | Data contoh tampil tanpa penanda dan keadaan gagal belum ada. Sesudahnya, naskah uji menandai data contoh, daftar keadaan resmi berisi tiket nol, halaman kosong, pembayaran memproses, konfirmasi, serta gagal pembayaran. |
| 5 | T2 | Pisahkan status menunggu dari status berhasil, kunci tombol saat memproses, dan tempatkan bukti transaksi di Riwayat. | Satu status "berhasil" diasumsikan langsung tampil. Sesudahnya, ada dua status terpisah (menunggu pembayaran dan berhasil), tombol terkunci saat memproses, dan bukti transaksi diakses dari tab Riwayat. |
| 6 | T3 | Batasi lingkup pada data hasil input studio. Tombol pesan ulang dijadikan filter (mengikuti B3), dan label ketersediaan memakai istilah yang sudah teruji. | Ketersediaan kursi tampil sebagai angka tanpa penjelasan sumber. Sesudahnya, label "Sisa tempat: N orang" dengan catatan kecil pembeda, mengikuti hasil pengujian konsep yang dipahami 8 dari 8 responden. |
| 7 | D1 | Pertahankan logo dan warna pink, tetapi pakai tiga tingkat tone, hapus pola titik, dan jaga kontras teks minimal 4,5:1. | Latar polkadot dan kartu hero pink muda tipis. Sesudahnya, blush polos #FBF0F4, kartu putih, hero deep rose #9E2A55, tanpa polkadot, dengan kontras teks minimal 4,5:1. |
| 8 | D2 | Batasi label tab satu kata, hapus elemen yang menumpuk di atas navigasi, dan kunci ukuran target sentuh. | Empat tab dengan badge angka di Profil dan tombol Top Up mengambang. Sesudahnya, lima tab berlabel satu kata tanpa badge dan tanpa tombol mengambang, dengan target sentuh minimal 48 dp (Android) atau 44 pt (iOS). |
| 9 | D3 | Susun aturan aset (foto studio asli untuk kelas utama, ilustrasi garis sebagai cadangan) dan terapkan satu daftar istilah sebelum uji hi-fi. | Label masih campur "KUOTA KELAS KAMU / ticket aktif", "Sisa slot", dan "Sisa tempat", sementara foto studio belum lengkap. Sesudahnya, semua layar memakai "Tiket Kelas" dan "Sisa tempat: N orang", dengan foto asli untuk kelas utama dan ilustrasi garis sebagai cadangan. |

**Validasi: apakah perubahan ini masih selaras dengan Insight/Opportunity/Value-Be-Goals? Jelaskan:**

Semua penyesuaian tetap berada di dalam tiga opportunity Project 05. Batasan B1 dan B3 tidak menambah fitur baru. Keduanya memperkuat O2 karena istilah dan penjelasan diletakkan di titik keputusan, sekaligus menjaga guardrail PD1 karena alur inti daftar, top-up, dan batal tidak diubah. B2 dan T2 tetap melayani O3 pada momen transaksi, yaitu status yang jelas dan bukti transaksi, tanpa menambah metode pembayaran di luar kanal yang sudah ada. T1 dan T3 hanya membatasi sumber dan kesegaran data, bukan mengubah tujuan pengguna. D1 sampai D3 tetap melayani O3 (Stimulation, Physical Thriving, Security) dan tidak mengganti identitas pink.

Kebutuhan yang dituju juga tidak bergeser. Autonomy dan Competence tetap menjadi sasaran O1 dan O2, sedangkan Stimulation, Physical Thriving, dan Security menjadi sasaran O3. Temuan soal pembatalan tidak dinaikkan menjadi opportunity baru, tetap dipakai sebagai kritik terhadap desain lama sesuai keputusan D7.

**Tautan/lampiran konsep versi terbaru (pasca penyesuaian batasan):**

<https://www.figma.com/design/VXDnjYsFPhBwpTxoOLCNTH/PRPL---Nasi-Cumi-Pak-Kris?node-id=0-1&t=ff3yfOwTrRqpuNmj-1>

Buka frame "State After - Project 08 (PR01-PR04)" (nama frame di Figma masih memakai PR04; secara dokumen mengikuti D24: butir PR04 dilebur ke PR01 dan PR03). Frame ini memuat konsep versi terbaru setelah penyesuaian terhadap batasan bisnis, teknis, dan desain:

* PR01-A1, A2, A2b (B2, B3, D2): navigasi lima tab satu kata tanpa badge dan tanpa tombol Top Up mengambang, tab Riwayat dengan filter Kelas Diikuti dan Top Up, serta tautan bukti pembayaran QRIS.
* PR01-D1 (label frame: PR04-D1) (B1): keadaan 0 tiket aktif dengan ajakan Top Up.
* PR02-B1 sampai B5 (B1, T3, D3): istilah "Tiket Kelas" yang dijelaskan berlapis, Detail Kelas dengan label "Sisa tempat", bottom sheet "Apa itu Tiket Kelas?", coach mark, dan Pusat Bantuan tiga poin.
* PR03-C1, C2 (D1, D3): tampilan Pink Bertingkat tanpa polkadot (blush #FBF0F4, kartu putih, hero deep rose #9E2A55) dengan foto studio asli.
* PR03-D2 sampai D4 (label frame: PR04-D2 sampai D4) (B1, B2, T2): empty state Jadwal Saya, pembayaran berstatus "Memproses pembayaran...", dan layar konfirmasi dengan aturan batal H-2 pukul 11.00.

### Aktivitas/Kontribusi Masing-masing Anggota

|  |  |  |  |
| --- | --- | --- | --- |
| NIM | Nama | Kontribusi | Persentase Kontribusi (%) |
| 103022400003 | Rifky Muhammad Prayudhi | Batasan Bisnis | 29,16% |
| 103022400073 | Muhamad Naufal Nabillansyah | Batasan Teknis, Perubahan Konsep Berdasarkan Batasan | 29,16% |
| 103022400114 | Joanne Agnesia Nempung | Batasan Teknis | 12,5% |
| 103022430015 | Aruna Jannu Rezasyah | Validasi dan Tautan | 29,16% |

> **Catatan:** Total persentase 99,98% (pembulatan). NIM Naufal memakai `103022400073` sesuai data tim.
