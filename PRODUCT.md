# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Static HTML/CSS/JS slide deck (16:9) plus a native PPTX export generated with python-pptx. No build framework.

## Users

Dosen penguji dan mahasiswa kelas Pengalaman Pengguna (SE-48-01, S1 Rekayasa Perangkat Lunak, Universitas Telkom). Mereka menonton presentasi kelas sekitar 15 menit dan perlu mengikuti alur laporan dari latar belakang sampai kesimpulan tanpa membaca dokumen lengkap.

## Product Purpose

Deck presentasi untuk Design Explanation Report redesain aplikasi pemesanan kelas Danta Yoga Studio Bandung. Deck menjelaskan bagaimana tim bergerak dari baseline, riset, insight, konsep, prototipe, sampai evaluasi Project 12. Presentasi berhasil bila audiens memahami lima bagian laporan (Introduction dan Background 2 menit, Methods 3 menit, Results 4 menit, Discussion 4 menit, Conclusion 2 menit) dan bisa menelusuri setiap angka ke bukti di laporan.

## Positioning

Presentasi akademik berbasis bukti dari 12 project yang tidak menyembunyikan regresi. Setiap klaim dan angka berasal dari `design_explanation_report.md` dan gambar di `mockup/design-explanation-report/` atau `mockup/hero-flow/`.

## Operating Context

Ditampilkan di proyektor kelas atau dibaca di laptop. Rasio 16:9, bahasa Indonesia, angka desimal memakai koma, istilah final "Tiket Kelas" dan "Sisa tempat: X orang". Deck dipakai sebagai pendamping presentasi langsung dan sumber visual bila nanti direkam.

## Capabilities and Constraints

- 18 slide dengan urutan lima bagian laporan dan pembagian waktu 2, 3, 4, 4, 2 menit.
- Semua angka, persentase, durasi, dan kutipan diambil dari `design_explanation_report.md`. Tidak ada angka atau klaim karangan.
- Tidak memakai em dash dan tidak memakai titik koma di teks slide.
- Slide memuat identitas tim empat anggota: Rifky Muhammad Prayudhi, Muhamad Naufal Nabillansyah, Aruna Jannu Rezasyah, Joanne Agnesia Nempung.
- Keluaran berupa HTML deck yang bisa dipresentasikan di browser dan file PPTX yang bisa disunting di PowerPoint.
- Catatan keterbatasan wajib tampil: komposisi 6 mahasiswa, 2 IRT, 0 remaja, T5 tidak sebanding karena onboarding, P08 SUS 65, dan target comprehension 85% belum tercapai.

## Brand Commitments

Identitas Danta Yoga Studio: palet pink blush `#FBF0F4`, kartu putih, hero deep rose `#9E2A55`, logo teratai dari screenshot prototipe, dan istilah "Tiket Kelas". Nada visual hangat, rapi, dan akademik.

## Evidence on Hand

- `design_explanation_report.md` (laporan final, 991 baris, sinkron dengan docx).
- `mockup/design-explanation-report/image1.png` sampai `image62.png` (diagram PRInCiPleS, perbandingan desain lama dan baru, State Before/After, sketsa konsep).
- `mockup/hero-flow/01-beranda.png` sampai `17-coachmark.png` (screenshot prototipe hi-fi resolusi 720x1600).
- `AGENTS.md` (keputusan D1-D31, aturan istilah, angka acuan).

## Product Principles

1. Setiap slide menjawab satu pertanyaan audiens dan bisa ditelusuri ke bagian laporan.
2. Tampilkan yang membaik dan yang memburuk dengan bobot yang sama.
3. Satu fokus utama per slide, sisanya mendukung.
4. Bahasa Indonesia yang lugas, tanpa jargon kosong dan tanpa angka tanpa sumber.

## Accessibility & Inclusion

Kontras teks minimal 4,5 banding 1, ukuran judul dan isi terbaca dari proyektor, hierarki heading berurutan, dan tidak mengandalkan warna saja untuk status.
