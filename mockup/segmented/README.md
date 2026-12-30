# Mockup Tersegmentasi

Folder ini menyimpan potongan layar prototipe Danta Yoga Studio dari desain baru di `mockup/Group/`. Semua berkas berasal dari aset tim sendiri, tanpa gambar generatif. Total ada 57 berkas dan seluruhnya sudah memakai nama deskriptif sesuai isi layar.

## Asal dan cara potong

- `group-essential/`, `group-daftar-kelas-yoga/`, dan `group-beli-tiket-kelas/` berasal dari `mockup/Group/Essential.png`, `mockup/Group/Daftar Kelas Yoga.png`, dan `mockup/Group/Beli Tiket Kelas.png`.
- `group-auth/` berasal dari `mockup/Group/Auth.png`.
- `group-launch-on-boarding/` berasal dari `mockup/Group/Launch Screen & On Boarding.png`.

Setiap layar dipotong mengikuti komponen alpha yang terpisah pada lembar sumber. Koordinat `bbox` tercatat dalam piksel dengan format `[x0, y0, x1, y1]` dari pojok kiri atas sumber. Saluran alpha dipertahankan sehingga sudut membulat layar tetap transparan saat ditempel di atas latar blush. SHA-256, judul, dan pemakaian tiap potongan ada di `manifest.json`.

## Daftar berkas

| Berkas | Sumber | bbox | Ukuran | Dipakai di |
| --- | --- | --- | --- | --- |
| `masuk-dulu-yuk.png` | `mockup/Group\Auth.png` | 124, 124, 526, 998 | 402x874 | Arsip pemisahan lengkap |
| `buat-akunmu.png` | `mockup/Group\Auth.png` | 564, 124, 966, 998 | 402x874 | Arsip pemisahan lengkap |
| `lupa-password-kirim-otp.png` | `mockup/Group\Auth.png` | 1004, 124, 1406, 998 | 402x874 | Arsip pemisahan lengkap |
| `verifikasi-kode-otp.png` | `mockup/Group\Auth.png` | 1444, 124, 1846, 998 | 402x874 | Arsip pemisahan lengkap |
| `buat-password-baru.png` | `mockup/Group\Auth.png` | 1884, 124, 2286, 998 | 402x874 | Arsip pemisahan lengkap |
| `ubah-password.png` | `mockup/Group\Auth.png` | 1004, 1036, 1406, 1910 | 402x874 | Arsip pemisahan lengkap |
| `group-beli-tiket-kelas/beli-tiket-kelas-paket.png` | `mockup/Group\Beli Tiket Kelas.png` | 124, 124, 526, 998 | 402x874 | Slide 13 |
| `kode-qr-berhasil-diunduh.png` | `mockup/Group\Beli Tiket Kelas.png` | 606, 124, 1008, 998 | 402x874 | Arsip pemisahan lengkap |
| `pembayaran-belum-diterima-sheet.png` | `mockup/Group\Beli Tiket Kelas.png` | 1088, 124, 1490, 998 | 402x874 | Arsip pemisahan lengkap |
| `group-beli-tiket-kelas/memproses-pembayaran.png` | `mockup/Group\Beli Tiket Kelas.png` | 1570, 124, 1972, 998 | 402x874 | Slide 9 |
| `pembayaran-belum-diterima-cek-lagi.png` | `mockup/Group\Beli Tiket Kelas.png` | 2517, 529, 2919, 998 | 402x469 | Arsip pemisahan lengkap |
| `memproses-pembayaran-sheet.png` | `mockup/Group\Beli Tiket Kelas.png` | 2068, 676, 2470, 998 | 402x322 | Arsip pemisahan lengkap |
| `bayar-tiket-metode-bank-mandiri.png` | `mockup/Group\Beli Tiket Kelas.png` | 124, 1511, 526, 2454 | 402x943 | Arsip pemisahan lengkap |
| `bayar-tiket-metode-bank-rakyat-indonesia.png` | `mockup/Group\Beli Tiket Kelas.png` | 606, 1511, 1008, 2454 | 402x943 | Arsip pemisahan lengkap |
| `bayar-tiket-metode-bank-negara-indonesia.png` | `mockup/Group\Beli Tiket Kelas.png` | 1088, 1511, 1490, 2454 | 402x943 | Arsip pemisahan lengkap |
| `bayar-tiket-metode-bank-central-asia.png` | `mockup/Group\Beli Tiket Kelas.png` | 1570, 1511, 1972, 2454 | 402x943 | Arsip pemisahan lengkap |
| `bayar-tiket-metode-qris.png` | `mockup/Group\Beli Tiket Kelas.png` | 2052, 1511, 2454, 2454 | 402x943 | Arsip pemisahan lengkap |
| `bayar-mandiri-virtual-account.png` | `mockup/Group\Beli Tiket Kelas.png` | 124, 2602, 526, 3476 | 402x874 | Arsip pemisahan lengkap |
| `bayar-bri-virtual-account.png` | `mockup/Group\Beli Tiket Kelas.png` | 606, 2602, 1008, 3476 | 402x874 | Arsip pemisahan lengkap |
| `bayar-bni-virtual-account.png` | `mockup/Group\Beli Tiket Kelas.png` | 1088, 2602, 1490, 3476 | 402x874 | Arsip pemisahan lengkap |
| `bayar-bca-virtual-account.png` | `mockup/Group\Beli Tiket Kelas.png` | 1570, 2602, 1972, 3476 | 402x874 | Arsip pemisahan lengkap |
| `bayar-qris-kode-qr.png` | `mockup/Group\Beli Tiket Kelas.png` | 2052, 2602, 2454, 3513 | 402x911 | Arsip pemisahan lengkap |
| `pembayaran-berhasil-daftarkan-kelas.png` | `mockup/Group\Beli Tiket Kelas.png` | 124, 3624, 526, 4501 | 402x877 | Arsip pemisahan lengkap |
| `pembayaran-berhasil-varian-1.png` | `mockup/Group\Beli Tiket Kelas.png` | 626, 3624, 1028, 4498 | 402x874 | Arsip pemisahan lengkap |
| `pembayaran-berhasil-varian-2.png` | `mockup/Group\Beli Tiket Kelas.png` | 1088, 3624, 1490, 4498 | 402x874 | Arsip pemisahan lengkap |
| `pembayaran-berhasil-varian-3.png` | `mockup/Group\Beli Tiket Kelas.png` | 1570, 3624, 1972, 4498 | 402x874 | Arsip pemisahan lengkap |
| `pembayaran-berhasil-varian-4.png` | `mockup/Group\Beli Tiket Kelas.png` | 2052, 3624, 2454, 4498 | 402x874 | Arsip pemisahan lengkap |
| `daftar-kelas-cari-kelasmu.png` | `mockup/Group\Daftar Kelas Yoga.png` | 124, 124, 526, 998 | 402x874 | Arsip pemisahan lengkap |
| `group-daftar-kelas-yoga/detail-kelas-hatha-yoga.png` | `mockup/Group\Daftar Kelas Yoga.png` | 560, 124, 962, 998 | 402x874 | Slide 10, 13 |
| `group-daftar-kelas-yoga/kelas-berhasil-didaftarkan.png` | `mockup/Group\Daftar Kelas Yoga.png` | 996, 124, 1398, 1028 | 402x904 | Slide 9 |
| `detail-kelas-hatha-yoga-batalkan-kelas.png` | `mockup/Group\Daftar Kelas Yoga.png` | 1438, 124, 1840, 998 | 402x874 | Arsip pemisahan lengkap |
| `detail-kelas-hatha-yoga-tiket-habis.png` | `mockup/Group\Daftar Kelas Yoga.png` | 560, 1096, 962, 1970 | 402x874 | Arsip pemisahan lengkap |
| `group-essential/beranda-coachmark-sisa-tiket.png` | `mockup/Group\Essential.png` | 124, 91, 526, 965 | 402x874 | Slide 9 |
| `group-essential/beranda-enam-tiket-kelas.png` | `mockup/Group\Essential.png` | 566, 91, 968, 967 | 402x876 | Slide 1, 10, 13 |
| `riwayat-transaksi-pending.png` | `mockup/Group\Essential.png` | 1239, 124, 1641, 1235 | 402x1111 | Arsip pemisahan lengkap |
| `group-essential/riwayat-pembelian-tiket.png` | `mockup/Group\Essential.png` | 1679, 124, 2081, 998 | 402x874 | Slide 10, 13 |
| `profil-pengguna-15-tiket.png` | `mockup/Group\Essential.png` | 2262, 124, 2664, 1151 | 402x1027 | Arsip pemisahan lengkap |
| `edit-profil.png` | `mockup/Group\Essential.png` | 2702, 124, 3104, 1155 | 402x1031 | Arsip pemisahan lengkap |
| `syarat-dan-ketentuan.png` | `mockup/Group\Essential.png` | 3164, 119, 3566, 1529 | 402x1410 | Arsip pemisahan lengkap |
| `group-essential/pusat-bantuan-aturan-tiket.png` | `mockup/Group\Essential.png` | 3604, 119, 4006, 1170 | 402x1051 | Slide 9 |
| `hubungi-kami.png` | `mockup/Group\Essential.png` | 4044, 119, 4446, 1227 | 402x1108 | Arsip pemisahan lengkap |
| `group-essential/jadwal-saya-terisi.png` | `mockup/Group\Essential.png` | 4486, 124, 4888, 998 | 402x874 | Slide 13 |
| `beranda-belum-punya-tiket-kelas.png` | `mockup/Group\Essential.png` | 124, 1091, 526, 1965 | 402x874 | Arsip pemisahan lengkap |
| `notifikasi-pengingat-dan-pembayaran.png` | `mockup/Group\Essential.png` | 621, 1091, 951, 1967 | 330x876 | Arsip pemisahan lengkap |
| `pembayaran-berhasil-unduh-bukti.png` | `mockup/Group\Essential.png` | 1679, 1045, 2081, 1919 | 402x874 | Arsip pemisahan lengkap |
| `bottom-sheet-konfirmasi-batalkan-kelas.png` | `mockup/Group\Essential.png` | 4486, 1089, 4888, 1521 | 402x432 | Arsip pemisahan lengkap |
| `riwayat-kelas-kosong.png` | `mockup/Group\Essential.png` | 1239, 1374, 1641, 2248 | 402x874 | Arsip pemisahan lengkap |
| `bottom-sheet-bukti-pembayaran-diunduh.png` | `mockup/Group\Essential.png` | 2119, 1598, 2521, 1919 | 402x321 | Arsip pemisahan lengkap |
| `bottom-sheet-kelas-dibatalkan.png` | `mockup/Group\Essential.png` | 4486, 1553, 4888, 2062 | 402x509 | Arsip pemisahan lengkap |
| `riwayat-tiket-kosong.png` | `mockup/Group\Essential.png` | 1679, 1967, 2081, 2841 | 402x874 | Arsip pemisahan lengkap |
| `group-essential/bottom-sheet-apa-itu-tiket-kelas.png` | `mockup/Group\Essential.png` | 549, 2058, 951, 2382 | 402x324 | Slide 9 |
| `group-essential/jadwal-saya-kosong.png` | `mockup/Group\Essential.png` | 4486, 2099, 4888, 2973 | 402x874 | Slide 9 |
| `launch-screen-logo-danta.png` | `mockup/Group\Launch Screen & On Boarding.png` | 124, 124, 526, 998 | 402x874 | Arsip pemisahan lengkap |
| `onboarding-cari-kelas-favoritmu.png` | `mockup/Group\Launch Screen & On Boarding.png` | 574, 124, 976, 998 | 402x874 | Arsip pemisahan lengkap |
| `onboarding-bayar-praktis.png` | `mockup/Group\Launch Screen & On Boarding.png` | 1014, 124, 1416, 998 | 402x874 | Arsip pemisahan lengkap |
| `onboarding-mulai-dengan-kami.png` | `mockup/Group\Launch Screen & On Boarding.png` | 1454, 124, 1856, 998 | 402x874 | Arsip pemisahan lengkap |
| `welcome-masuk-daftar-akun-baru.png` | `mockup/Group\Launch Screen & On Boarding.png` | 1904, 124, 2306, 998 | 402x874 | Arsip pemisahan lengkap |

## Ringkasan arsip

| Folder | Jumlah layar | Dipakai di deck |
| --- | --- | --- |
| `group-essential/` | 20 | 7 |
| `group-daftar-kelas-yoga/` | 5 | 2 |
| `group-beli-tiket-kelas/` | 21 | 2 |
| `group-auth/` | 6 | 0 |
| `group-launch-on-boarding/` | 5 | 0 |

## Catatan pemakaian

Slides 9, 10, dan 13 memakai layar desain baru dari `mockup/Group/`. Desain lama di slide 10 kiri tetap memakai `mockup/design-explanation-report/` (`image21.png`, `image27.png`, `image34.png`). Potongan yang belum dipakai deck tetap diarsipkan dengan nama deskriptif dan status `Arsip pemisahan lengkap` di `manifest.json`.
