# Mockup Tersegmentasi

Folder ini menyimpan potongan layar prototipe Danta Yoga Studio yang dipakai di deck presentasi (`presentasi/index.html` dan `presentasi/build_pptx.py`). Semua berkas berasal dari aset tim sendiri, tanpa gambar generatif.

## Asal dan cara potong

- `group-essential/` berasal dari `mockup/Group/Essential.png`.
- `state-after-project-08/` berasal dari `mockup/redesign/State After - Project 08 (PR01-PR04).png`.

Setiap layar dipotong mengikuti komponen alpha yang terpisah pada lembar sumber. Koordinat `bbox` tercatat dalam piksel dengan format `[x0, y0, x1, y1]` dari pojok kiri atas sumber. Saluran alpha dipertahankan sehingga sudut membulat layar tetap transparan saat ditempel di atas latar blush.

## Daftar berkas

| Berkas | Sumber | bbox | Ukuran | Dipakai di |
| --- | --- | --- | --- | --- |
| `group-essential/beranda-enam-tiket-kelas.png` | `mockup/Group/Essential.png` | 566, 91, 968, 967 | 402x876 | Slide 1, sampul HTML dan PPTX |
| `state-after-project-08/pr02-coachmark-tiket-kelas.png` | `mockup/redesign/State After - Project 08 (PR01-PR04).png` | 1340, 1080, 1700, 1880 | 360x800 | Slide 9, kelompok PR02 |
| `state-after-project-08/pr02-bottom-sheet-apa-itu-tiket-kelas.png` | sama | 920, 1080, 1280, 1880 | 360x800 | Slide 9, kelompok PR02 |
| `state-after-project-08/pr02-pusat-bantuan-aturan-tiket.png` | sama | 1760, 1080, 2120, 1880 | 360x800 | Slide 9, kelompok PR02 |
| `state-after-project-08/pr03-jadwal-saya-empty-state.png` | sama | 905, 2235, 1265, 3035 | 360x800 | Slide 9, kelompok PR03 |
| `state-after-project-08/pr03-bayar-qris-memproses.png` | sama | 1325, 2235, 1685, 3035 | 360x800 | Slide 9, kelompok PR03 |
| `state-after-project-08/pr03-kelas-berhasil-didaftarkan.png` | sama | 1760, 2235, 2120, 3035 | 360x800 | Slide 9, kelompok PR03 |

Metadata lengkap, termasuk SHA-256 dan judul tiap potongan, ada di `manifest.json`.

## Catatan pemakaian

Lima layar Sesi Banding Desain di slide 13 memakai berkas yang sudah ada di `mockup/hero-flow/` (`01-beranda.png`, `03-detail-kelas.png`, `14-riwayat.png`, `06-jadwal-saya.png`, dan `09-topup-paket.png`). Slide 10 tetap memakai pasangan lama dan baru dari `mockup/design-explanation-report/` dan `mockup/hero-flow/`.
