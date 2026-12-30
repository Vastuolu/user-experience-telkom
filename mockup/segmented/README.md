# Mockup Tersegmentasi

Folder ini menyimpan potongan layar prototipe Danta Yoga Studio yang dipakai di deck presentasi (`presentasi/index.html` dan `presentasi/build_pptx.py`). Semua berkas berasal dari aset tim sendiri, tanpa gambar generatif.

## Asal dan cara potong

- `group-essential/`, `group-daftar-kelas-yoga/`, dan `group-beli-tiket-kelas/` berasal dari berkas desain baru di `mockup/Group/`: `Essential.png`, `Daftar Kelas Yoga.png`, dan `Beli Tiket Kelas.png`.

Setiap layar dipotong mengikuti komponen alpha yang terpisah pada lembar sumber. Koordinat `bbox` tercatat dalam piksel dengan format `[x0, y0, x1, y1]` dari pojok kiri atas sumber. Saluran alpha dipertahankan sehingga sudut membulat layar tetap transparan saat ditempel di atas latar blush.

## Daftar berkas

| Berkas | Sumber | bbox | Ukuran | Dipakai di |
| --- | --- | --- | --- | --- |
| `group-essential/beranda-enam-tiket-kelas.png` | `mockup/Group/Essential.png` | 566, 91, 968, 967 | 402x876 | Slide 1, 10, 13 |
| `group-essential/beranda-coachmark-sisa-tiket.png` | `mockup/Group/Essential.png` | 124, 91, 526, 965 | 402x874 | Slide 9 |
| `group-essential/bottom-sheet-apa-itu-tiket-kelas.png` | `mockup/Group/Essential.png` | 549, 2058, 951, 2382 | 402x324 | Slide 9 |
| `group-essential/pusat-bantuan-aturan-tiket.png` | `mockup/Group/Essential.png` | 3604, 119, 4006, 1170 | 402x1051 | Slide 9 |
| `group-essential/jadwal-saya-kosong.png` | `mockup/Group/Essential.png` | 4486, 2099, 4888, 2973 | 402x874 | Slide 9 |
| `group-essential/jadwal-saya-terisi.png` | `mockup/Group/Essential.png` | 4486, 124, 4888, 998 | 402x874 | Slide 13 |
| `group-essential/riwayat-pembelian-tiket.png` | `mockup/Group/Essential.png` | 1679, 124, 2081, 998 | 402x874 | Slide 10, 13 |
| `group-daftar-kelas-yoga/detail-kelas-hatha-yoga.png` | `mockup/Group/Daftar Kelas Yoga.png` | 560, 124, 962, 998 | 402x874 | Slide 10, 13 |
| `group-daftar-kelas-yoga/kelas-berhasil-didaftarkan.png` | `mockup/Group/Daftar Kelas Yoga.png` | 996, 124, 1398, 1028 | 402x904 | Slide 9 |
| `group-beli-tiket-kelas/beli-tiket-kelas-paket.png` | `mockup/Group/Beli Tiket Kelas.png` | 124, 124, 526, 998 | 402x874 | Slide 13 |
| `group-beli-tiket-kelas/memproses-pembayaran.png` | `mockup/Group/Beli Tiket Kelas.png` | 1570, 124, 1972, 998 | 402x874 | Slide 9 |

Metadata lengkap, termasuk SHA-256 dan judul tiap potongan, ada di `manifest.json`.

## Catatan pemakaian

Slides 9, 10, dan 13 memakai layar desain baru dari `mockup/Group/`. Desain lama di slide 10 kiri tetap memakai `mockup/design-explanation-report/` (`image21.png`, `image27.png`, `image34.png`).


## Arsip pemisahan lengkap

Seluruh layar dari kelima berkas `mockup/Group/` sudah dipotong dan disimpan di folder ini, total 57 berkas:

| Folder | Jumlah layar | Dipakai di deck |
| --- | --- | --- |
| `group-essential/` | 20 | 7 |
| `group-daftar-kelas-yoga/` | 5 | 2 |
| `group-beli-tiket-kelas/` | 21 | 2 |
| `group-auth/` | 6 | 0 |
| `group-launch-on-boarding/` | 5 | 0 |

Berkas yang belum dipakai deck diberi nama `layar-NN.png` di folder sumbernya dan tercatat lengkap dengan `bbox`, ukuran, serta SHA-256 di `manifest.json`.
