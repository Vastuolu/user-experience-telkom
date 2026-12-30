# Design

Dokumen ini mencatat sistem visual dan hasil finish review untuk deck presentasi **Design Explanation Report - Danta Yoga Studio**. Sumber kebenaran tampilan ada di `presentasi/index.html`. Versi PPTX dihasilkan dari skrip `presentasi/build_pptx.py` dengan token yang sama.

## Arah

Deck editorial data-driven untuk presentasi kelas 15 menit. Setiap slide menjawab satu pertanyaan dan membawa satu bukti utama berupa angka, tabel, diagram, atau screenshot prototipe. Tidak ada grid kartu seragam dan tidak ada hero-statistik generik.

## Token warna

| Peran | Nilai | Pemakaian |
|---|---|---|
| Blush | `#FBF0F4` | Latar utama semua slide |
| Blush soft | `#F4DCE5` | Baris tabel disorot, panel pendukung, chip |
| Deep rose | `#9E2A55` | Panel penekanan, angka kunci, penanda bagian |
| Rose dark | `#7A1E41` | Judul kecil di atas panel terang |
| Ink | `#2A1A20` | Judul dan teks utama |
| Body | `#4A3039` | Paragraf dan isi tabel |
| Muted | `#7A5A66` | Caption, catatan tabel, footer |
| White | `#FFFFFF` | Bidang bukti dan kartu |

Teks di atas deep rose memakai `#FFFFFF` dan `#F6DDE7`. Pasangan teks utama terhadap blush dan putih berada di atas 4,5 banding 1. Status tidak hanya dibedakan lewat warna, setiap angka membawa label dan satuan.

## Tipografi

- Display: Georgia, bold, tracking negatif tipis untuk judul besar. Judul slide 54 px, judul cover 104 px, kutipan 31-44 px.
- Isi: Lato. Paragraf 21-27 px, tabel 21-24 px, caption 18 px, footer 18 px.
- Hierarki: eyebrow 18 px, judul, lead atau tabel, caption. Maksimal tiga tingkat dalam satu slide.
- Angka uang, persen, dan durasi memakai varian numerik tabular agar kolom tabel sejajar.

## Tata letak dan spasi

- Panggung tetap 1920 x 1080 px, rasio 16:9, padding tepi 100 px.
- Grid 12 kolom longgar. Pola berulang: tabel bukti di kiri dan panel temuan di kanan, diagram penuh, pasangan before-after, panel kutipan.
- Garis rambut `rgba(42,26,32,0.16)` untuk pemisah ringan. Header tabel memakai garis ink 2 px.
- Footer konsisten: kiri judul laporan, kanan label bagian dan nomor `NN / 18`.
- Tidak ada bayangan dekoratif. Kedalaman dibangun lewat bidang putih di atas blush, panel rose solid, dan garis.

## Peta slide dan waktu

| Slide | Bagian | Isi | Waktu |
|---|---|---|---|
| 01 | Pembuka | Cover, judul, identitas empat anggota tim, screenshot Beranda | 0:30 |
| 02 | Introduction dan Background | Baseline Project 01, opini 4,84, task melihat kuota 4,7, misclick 47,1% | 0:50 |
| 03 | Introduction dan Background | Arah Elevate dan tiga predisposition, guardrail SUS 77,8 | 0:40 |
| 04 | Methods | Kerangka PRInCiPleS, penelusuran bukti | 1:00 |
| 05 | Methods | Prosedur riset lapangan, 8 partisipan, sesi 60 menit | 1:00 |
| 06 | Methods | Perjalanan 10 konsep menjadi 14 fitur dan uji hi-fi | 1:00 |
| 07 | Results | Hasil baseline Project 03, 7 dari 8 salah arti kuota | 0:35 |
| 08 | Results | Diagram PRInCiPleS | 0:30 |
| 09 | Results | Concept test dan refinement, Tiket Kelas menang 3-0 | 0:35 |
| 10 | Results | Perbandingan before-after prototipe | 0:40 |
| 11 | Results | SUS 86,9, success 100%, opinion 4,90 | 0:40 |
| 12 | Results | Yang belum tercapai, comprehension dan P08 | 0:30 |
| 13 | Results | Semantic differential dan Sesi Banding Desain 39 dari 40 | 0:30 |
| 14 | Discussion | Skenario Mira dan makna hasil | 1:20 |
| 15 | Discussion | Tiga pembelajaran utama | 1:20 |
| 16 | Discussion | Rekomendasi lanjutan dan batasan yang diakui | 1:20 |
| 17 | Conclusion | Kesimpulan | 0:50 |
| 18 | Conclusion | Tindak lanjut dan terima kasih | 1:10 |

Total waktu bicara 15 menit dengan pembagian Introduction dan Background 2:00, Methods 3:00, Results 4:00, Discussion 4:00, dan Conclusion 2:00. Bila waktu mepet, slide 08 dan 09 bisa dipercepat.

## Komponen

- Tabel data: header ink, garis bawah 2 px, baris disorot blush soft untuk task yang memburuk atau temuan kunci, caption tabel di bawah.
- Panel rose: bidang deep rose dengan sudut membulat 20 px, teks putih, angka besar Georgia atau Lato black.
- Panel temuan: bidang putih, ikon penanda kecil, judul tebal 23-24 px, penjelasan 21-24 px.
- Chip istilah: pil putih bergaris rambut, dipakai untuk istilah kandidat.
- Frame screenshot: bingkai putih dengan garis rambut, gambar discale agar muat tanpa crop isi penting.

## Gerak dan navigasi

- HTML: panah kiri dan kanan, spasi, Home, End, tombol layar, dan mode `?slide=N` untuk tangkapan layar. Tanpa animasi otomatis dan tanpa transisi yang mengganggu proyektor.
- PPTX: tanpa animasi, satu slide satu halaman, bisa disunting langsung di PowerPoint.

## Aksesibilitas

- Kontras teks minimal 4,5 banding 1.
- Ukuran isi minimal 18 px pada panggung 1920 x 1080, setara bacaan proyektor.
- Setiap gambar memiliki alt text di HTML.
- Navigasi keyboard penuh di HTML.
- Status dan angka tidak hanya bergantung pada warna. Label teks selalu menyertai.

## Finish review

- Semua 18 slide HTML dirender pada 1920 x 1080 dan diperiksa satu per satu di `presentasi/review/slide-01.png` sampai `slide-18.png`.
- Kepadatan slide 13 sampai 17 dirapikan setelah tinjauan pertama. Tabel dan daftar batasan diperbesar dan diisi ulang agar bidang bawah tidak kosong.
- Ketepatan slide 13 dikoreksi. P08 konsisten memberi skor rendah 2-3. Tujuh partisipan memberi 5 pada ketenangan dan kenyamanan membaca. Enam partisipan memberi 5 pada keyakinan pembatalan dan P01 memberi 4.
- Semua 18 slide PPTX diekspor lewat PowerPoint ke `presentasi/review/pptx/slide-01.png` sampai `slide-18.png` dan dibandingkan dengan render HTML. Tata letak, tabel, dan gambar sesuai.
- Integrasi gambar tahap akhir: cover memakai potongan Beranda dari `mockup/Group/Essential.png`, slide 09 memakai enam layar State After PR02 dan PR03 yang dipisah dari lembar Project 08, dan slide 13 menampilkan lima layar Sesi Banding Desain di baris bawah. Mode tangkapan `?slide=N` untuk cover diperbaiki agar tetap memakai grid dua kolom.
- Verdict: PASS. Tidak ada teks terpotong, tumpang tindih, atau sel tabel pecah di kedua format.

## Pemeriksaan teks

- Titik koma di teks yang terlihat: 0 di HTML, 0 di PPTX.
- Em dash dan en dash: 0 di HTML, 0 di PPTX.
- Ejaan "Missclick", "dibawah", karakter pengganti, dan tanda tanya hasil ekspor docx: 0 di HTML dan PPTX.
- Istilah "Tiket Kelas" dan "Sisa tempat: X orang" dipakai konsisten di slide dan prototipe.

## Provenance gambar

Semua gambar raster berasal dari aset laporan dan prototipe milik tim. Tidak ada gambar hasil generatif AI.

| Berkas | Sumber | Dipakai di |
|---|---|---|
| `mockup/segmented/group-essential/beranda-enam-tiket-kelas.png` | Potongan `mockup/Group/Essential.png`, bbox 566, 91, 968, 967 | Slide 01 |
| `mockup/segmented/state-after-project-08/pr02-*.png` | Potongan `mockup/redesign/State After - Project 08 (PR01-PR04).png` | Slide 09 |
| `mockup/segmented/state-after-project-08/pr03-*.png` | Potongan `mockup/redesign/State After - Project 08 (PR01-PR04).png` | Slide 09 |
| `mockup/hero-flow/01-beranda.png` | Screenshot prototipe hi-fi Project 11-12 | Slide 10, 13 |
| `mockup/hero-flow/03-detail-kelas.png` | Screenshot prototipe hi-fi Project 11-12 | Slide 10, 13 |
| `mockup/hero-flow/14-riwayat.png` | Screenshot prototipe hi-fi Project 11-12 | Slide 10, 13 |
| `mockup/hero-flow/06-jadwal-saya.png` | Screenshot prototipe hi-fi Project 11-12 | Slide 13 |
| `mockup/hero-flow/09-topup-paket.png` | Screenshot prototipe hi-fi Project 11-12 | Slide 13 |
| `mockup/design-explanation-report/image2.png` | Diagram PRInCiPleS laporan | Slide 08 |
| `mockup/design-explanation-report/image21.png` | Tangkapan layar Beranda desain lama | Slide 10 |
| `mockup/design-explanation-report/image27.png` | Tangkapan layar Detail Kelas desain lama | Slide 10 |
| `mockup/design-explanation-report/image34.png` | Tangkapan layar Riwayat desain lama | Slide 10 |

Daftar lengkap potongan beserta `bbox`, ukuran, dan SHA-256 ada di `mockup/segmented/manifest.json` dan `mockup/segmented/README.md`. Saluran alpha dipertahankan.

Render tinjauan di `presentasi/review/` adalah tangkapan layar dari deck sendiri, bukan aset yang dikirim ke audiens.
