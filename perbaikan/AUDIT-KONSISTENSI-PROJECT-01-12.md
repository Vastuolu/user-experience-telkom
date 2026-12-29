# Audit Konsistensi Project 01–12

**Disusun:** 29 Desember 2026
**Status:** Temuan sudah ditindaklanjuti pada `perbaikan/project1.md`–`perbaikan/project12.md` (dan `perbaikan/project10-perbandingan-per-fitur.md`); file root tidak diubah. Kontribusi Project 09 sudah diisi sesuai data tim (total 99,98% karena pembulatan).
**Cakupan:** `project1.md`–`project12.md`, `perbaikan/project3.md`–`project6.md`, `pengujianAwal.md`, `project10-perbandingan-per-fitur.md`, serta file legacy `project6-clean.md` dan `project4-insight-tiap-predisposition.md`.

**Acuan yang dipakai untuk menilai konsistensi:**
- `AGENTS.md` (pembaruan 29 Desember 2026), terutama D1–D31, angka acuan, dan daftar inkonsistensi terbuka.
- `perbaikan/PENJELASAN PERUBAHAN.md` (revisi data P7–P8, n=8, 17 November 2026).
- `temuan/` dan `Gform/PEMETAAN-NOMOR-BUTIR.md` untuk verifikasi angka/penomoran.
- `pengujianAwal.md` Tabel 3.2 untuk angka baseline.

**Tingkat prioritas:**
- **Kritis** — data/angka/istilah/penomoran bertentangan dan langsung terbaca di laporan akhir.
- **Tinggi** — klaim, rujukan, atau tabel yang rusak dan mengubah makna.
- **Sedang** — kelengkapan lampiran, tautan, gambar, atau konsistensi antardokumen.
- **Rendah** — kerapian, ejaan, encoding, penomoran list.

---

## 0. Ringkasan Eksekutif

Ada **enam kelompok masalah utama** yang harus dibereskan sebelum laporan disusun:

1. **Versi sumber bercampur.** Root `project3.md`–`project5.md` masih data 6 partisipan; versi n=8 ada di `perbaikan/`. `project6.md` justru terbelah: root punya Concept Test Plan baru + gambar relatif, sedangkan `perbaikan/project6.md` punya angka n=8 tetapi masih memuat Concept Test Plan lama dan gambar base64.
2. **Istilah final belum diterapkan seragam.** `Sisa Pertemuan` masih dipakai sebagai istilah kerja di Project 05–08, padahal D23 sudah menetapkan `Tiket Kelas`. Project 08 dan 09 juga menulis istilah final sebagai "D9", padahal D9 sudah ditutup dan diganti D23.
3. **Penomoran design principle bertabrakan.** O3 masih `DP2.1/DP2.2` di `project5.md`, sementara `DP1.1 Satu istilah, satu makna` diletakkan di O1 (navigasi), lalu dikutip untuk O2 di Project 07–08. Project 11 sudah memakai `DP3.1/DP3.2`.
4. **Angka n=6 dan angka lama masih tersisa.** `4,6`, `77,5`, `83,3%`, `35,7%`, `3,8/7`, `6 partisipan` masih muncul di Project 01–06.
5. **Struktur/lampiran belum lengkap.** 6 gambar base64 di Project 08, 4 gambar base64 di Project 03, 4 placeholder bukti visual di Project 12, 26 sel `_(menyusul)_` di Project 11, tabel traceability rusak di Project 08, kontribusi kosong di Project 09, tautan final konsep kosong di Project 08.
6. **Konflik antardokumen.** Jumlah keluhan pola titik (4 vs 6), jumlah butir form (54 vs 55), nama paket top-up (Superior/Master vs Superstar/Hacker), dan tabel 13 baris Project 11 yang belum memuat F14.

---

## 1. Peta Versi File: Root vs `perbaikan/`

| File | Status isi | Yang dipakai untuk kerja | Catatan |
|---|---|---|---|
| `project1.md` | Root, 27 Okt 2026 | Root + revisi kecil | Masih ada angka 4,6, 90.7 dtk, NIM salah, mojibake |
| `project2.md` | Root, 27 Okt 2026 | Root + revisi kecil | Masih ada 4,6, T3 4,9, NIM salah, jadwal P6 hilang, rencana remaja |
| `project3.md` | **Root = lama (n=6, P7/P8 Remaja)** | **Pakai `perbaikan/project3.md`** | Versi perbaikan sudah n=8 & P1/P7/P8 Mahasiswa, tetapi masih punya sisa isu |
| `project4.md` | **Root = lama (n=6)** | **Pakai `perbaikan/project4.md`** | Versi perbaikan sudah n=8; sisa isu PS/JTBD |
| `project5.md` | **Root = lama (n=6)** | **Pakai `perbaikan/project5.md`** | Keduanya masih bermasalah DP numbering, guardrail 77,5, "Sisa Pertemuan" |
| `project6.md` | Root, 18 Nov 2026 | **Gabungkan root + `perbaikan/project6.md`** | Root: plan baru + gambar relatif, tetapi angka n=6. Perbaikan: angka n=8, tetapi plan lama + base64 |
| `project7.md` | Root, final | Root | Angka utama konsisten; ada konflik 54/55 butir & 4/6 keluhan |
| `project8.md` | Root, final | Root | Placeholder, tabel rusak, D9, DP1.1, tautan kosong |
| `project9.md` | Root, final | Root | Kontribusi kosong, D9, PR04, encoding |
| `project10.md` | Root, final | Root | Microcopy konfirmasi, aset F02, label O2, nama paket |
| `project10-perbandingan-per-fitur.md` | Lampiran Project 10 | Lampiran | Nama paket sama dengan `project10.md` (Superior/Master); konflik dengan Project 11 |
| `project11.md` | Root, final | Root | `_(menyusul)_`, F14 belum ada baris, nama paket, kalimat P1–P8 |
| `project12.md` | Root, hasil ekspor docx | Root + bersih-bersih | Banyak isu ekspor: "13 fitur", nomor partisipan, P005/P006, base64, encoding |
| `project6-clean.md` | **Legacy n=6**, 4 Nov 2026 | Jangan dikutip | Masih 6 partisipan, 83,3, 35,7, 3,8, 77,5 |
| `project4-insight-tiap-predisposition.md` | **Draft lama n=6**, 20 Okt 2026 | Jangan dikutip | Masih 6 partisipan, 83,3, 77,5 |

---

## 2. Temuan per Project

### Project 01 — Baseline & Predispositions

| No | Lokasi | Temuan | Usulan | Prioritas |
|---|---|---|---|---|
| 1.1 | L8, L42 | Skor baseline halaman kuota ditulis **4,6/5**; D3 menetapkan **4,7/5** (hanya 4,7 yang mereproduksi headline 4,84) | Ganti 4,6 → 4,7 di kedua baris | Kritis |
| 1.2 | L42 | Ditulis "**1 dari 5 responden** memberi skor 3"; Tabel 3.2 baseline memakai n=10 untuk T1. Jumlah responden tidak konsisten | Samakan dengan sumber baseline; jika mengutip distribusi, pakai angka yang bisa dilacak ke `pengujianAwal.md` dan catat ketidakpastian n T1 | Tinggi |
| 1.3 | L32 | Waktu menemukan kuota ditulis **90.7 detik**; baseline T1 adalah **98,7 detik** | Ganti 90.7 → 98,7 | Kritis |
| 1.4 | L54 | NIM Naufal `10302240007` kurang satu digit | Ganti ke `103022400073` | Tinggi |
| 1.5 | L1, L8, L10–L13, dst. | Mojibake/encoding (21 karakter rusak; em dash/tanda kutip) | Simpan ulang UTF-8 | Rendah |
| 1.6 | L43 | "2 dari 7 responden" untuk jadwal — cocok dengan n=7 (2/7 ≈ 29% "mudah") | Tidak perlu diubah | — |

### Project 02 — Problem Framing & Design Research Plan

| No | Lokasi | Temuan | Usulan | Prioritas |
|---|---|---|---|---|
| 2.1 | L9, L20, L36, L71 | Baseline kuota masih **4,6/5** | Ganti ke 4,7 sesuai D3 | Kritis |
| 2.2 | L73 | Baseline T3 Riwayat transaksi ditulis **4,9 (n=8)**; Tabel 3.2 `pengujianAwal.md` menulis **4,8** | Ganti ke 4,8; cek ulang seluruh baris tabel terhadap Tabel 3.2 | Kritis |
| 2.3 | L181 | NIM Aruna `103022430005` | Ganti ke `103022430015` | Tinggi |
| 2.4 | L127–L128 | Jadwal Hari 4 melompat dari peserta 5 ke peserta 7; sesi P6 tidak ada | Tambahkan sesi peserta 6 (atau perbaiki penomoran) | Tinggi |
| 2.5 | L95–L97, L118, L146 | Rencana komposisi 3 IRT + 3 mahasiswa + **2 remaja**, termasuk izin orang tua; aktual 6 mahasiswa + 2 IRT + **0 remaja** | Beri penanda "rencana" vs "aktual" (D17–D18), jangan mengklaim segmen remaja | Tinggi |
| 2.6 | L1, L50; L30–L44 | Mojibake dan penomoran list "1." berulang | UTF-8 dan urutkan 1., 2., 3. | Rendah |

### Project 03 — Design Research Report

**Root `project3.md` (versi lama, jangan dipakai):** masih n=6 (`L135`, `L140`, `L174`, `L175`), P1 masih Ibu Rumah Tangga (`L83`), P7/P8 masih Remaja 16–18 tahun (`L89`–`L90`), SUS 77,5, salah arti 83,3%, dan baseline 4,6.

**`perbaikan/project3.md` (versi n=8, sumber kerja):**

| No | Lokasi | Temuan | Usulan | Prioritas |
|---|---|---|---|---|
| 3.1 | L12, L76 | Baseline kuota masih **4,6/5** | Ganti ke 4,7 (D3) | Kritis |
| 3.2 | L64 | Definisi **PD1** ditulis "pengguna rutin masih mengalami hambatan kecil saat mencari fitur…" — **berbeda** dengan PD1 Project 01 ("fungsi inti sudah mudah digunakan…") dan bertentangan dengan judul bagian serta Key Findings di file yang sama (L131, L174: "Fungsi inti sudah baik") | Tulis ulang L64 memakai Predisposition 1 Project 01 | Kritis |
| 3.3 | L83–L90 vs L92 | Tabel partisipan mencantumkan status "belum/sudah pernah memakai Danta Yoga", tetapi L92 menyatakan status itu tidak ditanyakan langsung; AGENTS juga menyatakan status pengguna baru vs lama tidak diukur di baseline | Hapus kolom status dari tabel atau beri sumber yang sah + catat sebagai keterbatasan | Tinggi |
| 3.4 | L199, L239, L241 | 4 gambar masih `data:image/png;base64...` | Ganti dengan `gambar/project3_image1.png`–`project3_image4.png` + caption | Tinggi |
| 3.5 | L201–L202 | Bagian "Bukti secondary research (ringkasan literatur)" kosong; hanya judul lalu langsung heading berikutnya | Isi ringkasan 3–5 literatur atau hapus heading kosong | Tinggi |
| 3.6 | L52–L60 vs L247–L251 | Teks mengutip **Dykes (2026), Cardello (2014), Lavie & Tractinsky (2004)**, tetapi tabel referensi berisi Nielsen, Brooke, Kurosu, Hassenzahl, Budiu; tiga penulis yang dikutip tidak ada di tabel | Satukan daftar referensi dengan sitasi teks | Tinggi |
| 3.7 | L13, L15 | Masih menyebut **T0** ("T0-T6"), padahal T0 tidak pernah dijalankan (isu #10 AGENTS) | Hapus T0 atau nyatakan klaimnya bersandar baseline | Tinggi |
| 3.8 | — | Belum ada **tabel mapping T1–T6 ↔ Maze Task 1–6** (D6) dan belum ada catatan **bias acquiescence P5** (D12) | Buat tabel mapping; tambahkan catatan P5 (sudah dicek P7/P8 tidak menunjukkan pola) | Tinggi |
| 3.9 | L261 | Task mendaftar ditulis **4,25**; di tabel/key finding ditulis **4,3** | Samakan pembulatan (4,3) atau beri catatan 4,25 sebagai nilai mentah | Rendah |

### Project 04 — Insight & Opportunities

**Root `project4.md` (versi lama):** masih n=6 (`L10`, `L13`, `L14`, `L25`, `L33`, `L45`, `L77`). Gunakan `perbaikan/project4.md`.

**`perbaikan/project4.md` (n=8):**

| No | Lokasi | Temuan | Usulan | Prioritas |
|---|---|---|---|---|
| 4.1 | L86 | Problem Space 1 hanya merujuk "PD2 Insight I1, I3, I4"; **I2 tidak masuk Problem Space mana pun** | Tambahkan I2 ke PS1 | Tinggi |
| 4.2 | L90 | PS5 merujuk "PD1 Insight I2, I3, I4, **I5**"; I5 adalah gap hedonic/Stimulation, bukan konsistensi pengalaman | Hapus I5 dari rujukan PS5 | Tinggi |
| 4.3 | L99 | JTBD #3 menunjuk Problem Space "Transparansi feedback dan konsekuensi tindakan", padahal PS itu tidak ada di tabel Problem Space (L85–L90) | Perbaiki rujukan PS atau biarkan dengan catatan D7; jangan dipakai di Project 05 | Tinggi |
| 4.4 | L101 | JTBD #5 hanya menunjuk PS "Kualitas visual dan hierarki informasi"; PS4 "Persepsi kredibilitas dan rasa aman" tidak tercantum | Tambahkan PS4 ke kolom Problem Space JTBD #5 | Tinggi |
| 4.5 | L108 | Kontribusi Rifky menyebut "wawancara tambahan P7 dan P8", sedangkan `perbaikan/project3.md` L121–L125 menetapkan Aruna sebagai Pewawancara | Konfirmasi ke tim siapa yang mewawancarai P7/P8 lalu samakan | Rendah |

### Project 05 — Design Opportunities & Principles

**Root `project5.md` (versi lama n=6):** SUS 77,5 (`L11`), 5 dari 6 / 83,3% (`L55`), 3,8/7 (`L79`), misclick 35,7%/42,2 dtk (`L101`/`L104`), guardrail 77,5 (`L113`).

**`perbaikan/project5.md` (n=8):**

| No | Lokasi | Temuan | Usulan | Prioritas |
|---|---|---|---|---|
| 5.1 | L113 | Guardrail SUS ditulis "tidak boleh turun di bawah **77,5**" | Ganti ke **77,8** | Kritis |
| 5.2 | L160, L162, L173–L174 | Prinsip Opportunity 3 masih `DP2.1 Pink yang hidup` dan `DP2.2 Sekali pandang, terpercaya`; bertabrakan dengan DP2.1/DP2.2 milik O2 | Ganti ke **DP3.1** dan **DP3.2** di semua tempat, termasuk Design Critique | Kritis |
| 5.3 | L128, L132–L134 | DP1.1 "Satu istilah, satu makna" (terminologi) diletakkan di bawah **Opportunity 1 (Navigasi)**; O1 juga dinarasikan soal istilah | Pindahkan prinsip terminologi ke O2, atau ubah DP1.1 agar benar-benar prinsip navigasi (butuh keputusan tim) | Kritis |
| 5.4 | L103 | PD2-I3 menulis "(P3, P5, P6)"; `perbaikan/project4.md` sudah membarui menjadi (P3, P4, P5, P6, P7, P8) | Samakan dengan Project 04 terbaru | Tinggi |
| 5.5 | L128, L140–L142 dll. | Masih memakai **"Sisa Pertemuan"**; D23 sudah menetapkan **"Tiket Kelas"** | Ganti ke "Tiket Kelas" untuk dokumen versi final (atau beri label historis bila dipertahankan) | Tinggi |
| 5.6 | L166–L174 | Design Critique tidak punya baris untuk DP2.1 "Belajar sambil jalan" dan DP2.2 "Penjelasan selalu satu ketukan dari istilahnya" (baris L173–L174 sebenarnya milik O3 yang salah label) | Tambahkan 1–2 baris critique untuk O2 (onboarding, Pusat Bantuan) | Tinggi |
| 5.7 | L183–L184 | Kontribusi menyebut "Design Principle DP2.1-DP2.2" (Joanne) dan "DP1.1-DP1.2" (Aruna) | Perbarui label setelah penomoran DP diputuskan | Rendah |

### Project 06 — Concept Exploration & Concept Test Plan

**Root `project6.md` (18 Nov 2026):**

| No | Lokasi | Temuan | Usulan | Prioritas |
|---|---|---|---|---|
| 6.1 | L33 | Guardrail SUS masih **77,5** | Ganti ke 77,8 | Kritis |
| 6.2 | L39 | "Kegagalan daftar kelas **83,3%**" → angka lama; n=8 success daftar kelas **87,5%** (1 dari 8 drop-off) | Ganti ke 87,5% | Kritis |
| 6.3 | L41 | "Data tetap **6 partisipan**, P7 dan P8 belum diolah" | Ganti ke data 8 partisipan (6 mahasiswa + 2 IRT, 0 remaja) sesuai D17 | Kritis |
| 6.4 | L46 | "83,3% partisipan" dan "misclick 35,7%" | Ganti ke 87,5% dan 32,8% | Kritis |
| 6.5 | L52 | "Inovative Design rendah yaitu **3,8/7**" | Ganti ke 4,0/7 | Kritis |
| 6.6 | L79 | "misclick 35,7% dengan durasi 42,2" | Ganti ke 32,8% dan 43,8 dtk | Kritis |
| 6.7 | L80 | "5 dari 6 partisipan (83,3%)" | Ganti ke "7 dari 8 (87,5%)" | Kritis |
| 6.8 | L81 | "3,8/7", "pragmatik 6,0" | Ganti ke 4,0/7 dan 5,9–6,3 | Kritis |
| 6.9 | L160–L165 | Kutipan Insight PD2 I3/I4 masih versi lama: "(P3, P5, P6)" dan "35.7% / 42.2 detik" | Samakan dengan `perbaikan/project4.md` (I3 lengkap; I4 32,8%/43,8 dtk) | Tinggi |
| 6.10 | L170 | Guardrail "di bawah 77,5" dan typo `***Catatan****`, "Batasan. alur" | Ganti 77,8; perbaiki format/typo | Sedang |
| 6.11 | L176 | "Inovatif Design 3,8/7" | Ganti ke 4,0/7 | Kritis |
| 6.12 | L35 | "Sisa Pertemuan dipakai sebagai istilah kerja, belum final" | Sudah ditutup D23; beri catatan historis atau ganti istilah final | Tinggi |
| 6.13 | L236–L240 | Rencana partisipan concept test mencantumkan 2 remaja; aktual 0 remaja | Pertahankan sebagai rencana, tetapi beri status aktual di Project 07/laporan | Tinggi |

**`perbaikan/project6.md` (n=8):** angka sudah diperbarui (L33 77,8; L46 87,5%/32,8%; L52 4,0/7; L80 87,5%; L162/163/164 sudah angka n=8; L176 4,0/7), tetapi:

| No | Lokasi | Temuan | Usulan | Prioritas |
|---|---|---|---|---|
| 6.14 | L186–L233 | Masih memuat **Concept Test Plan lama** (Maze/SUS, "pengujian 6 partisipan" L191, "77,5" L200, rencana 1–2 IRT/2 remaja L219–L221) | Gabungkan bagian Concept Test Plan dari root `project6.md` ke versi perbaikan (atau sebaliknya) | Kritis |
| 6.15 | L170, L189 | Guardrail masih **77,5** | Ganti ke 77,8 | Kritis |
| 6.16 | L162 | I3 masih "(P3, P5, P6)" | Samakan dengan Project 04 terbaru | Tinggi |
| 6.17 | L63 dll. | Gambar masih base64 placeholder; root sudah memakai `gambar/project6_concept_*.png` | Pakai aset relatif dari root | Tinggi |
| 6.18 | L35 | Masih "Sisa Pertemuan" belum final | Beri catatan D23 / ganti untuk versi final | Tinggi |

### Project 07 — Concept Test Report

| No | Lokasi | Temuan | Usulan | Prioritas |
|---|---|---|---|---|
| 7.1 | L38, L82, L111, L132, L291 | Konflik jumlah butir: dokumen menyebut **54 butir**, tetapi L38 menyebut penomoran Google Form **1–55**, L111 "nomor form 55", L132 "soal 53–55", sedangkan L82/L291 "soal 52–54". `Gform/PEMETAAN-NOMOR-BUTIR.md` menyatakan auto-number **1–55**; AGENTS D20/D21 menulis 54 butir/1–54 | Putuskan satu angka kanonik (54 pertanyaan vs 55 item auto-number) dan samakan semua rujukan butir | Kritis |
| 7.2 | L310, L324 | "Pola titik ditolak 2 dari 8 (**empat keluhan**)" — berbeda dengan Project 08 L43/L167/L216 dan AGENTS: **enam keluhan** (P003 3x, P005 3x) | Verifikasi ulang ke CSV respons; samakan dengan Project 08 | Tinggi |
| 7.3 | L48 | I3 masih "(P3, P5, P6)" | Samakan dengan Project 04 terbaru | Tinggi |
| 7.4 | L30, L308 | "Sisa Pertemuan belum final" / "istilah final belum dapat ditentukan" — benar pada saat Project 07, tetapi sudah ditutup D23 | Beri catatan historis ("pada saat pengujian belum final; D23 kemudian menetapkan Tiket Kelas") | Sedang |
| 7.5 | L364 | Menulis "kutipan P7" untuk partisipan baseline; di dokumen ini kode partisipan concept test P007 | Tulis "P7 (baseline)" agar tidak tertukar dengan P007 | Rendah |
| 7.6 | L12 dll. | Istilah "kuota" dipakai untuk desain lama dan kutipan; itu sah | Tidak perlu diubah | — |

### Project 08 — Concept Refinement

| No | Lokasi | Temuan | Usulan | Prioritas |
|---|---|---|---|---|
| 8.1 | L50, L113, L196 | Istilah final "Tiket Kelas" dirujuk sebagai **keputusan D9**; seharusnya **D23** (D9 = Sisa Pertemuan, sudah ditutup D23) | Ganti rujukan D9 → D23 | Kritis |
| 8.2 | L61, L69, L103, L111, L144, L152 | 6 gambar masih `data:image/png;base64...` | Ganti dengan screenshot/sketsa aset (`gambar/project6_concept_01/04/08.png` untuk Before; screenshot Figma untuk After) | Tinggi |
| 8.3 | L208–L218 | Tabel traceability rusak: baris lanjutan (I2, I3, I5, I3, I4, I5) hanya berisi satu sel; kalimat pengantar tabel hilang; L218 belum diawali "Catatan:" | Kembalikan tiap baris menjadi 5 sel; kembalikan kalimat pengantar; beri awalan "Catatan:" | Tinggi |
| 8.4 | L15, L23, L29, L37, L80, L88, L94, L122, L129, L135, L164, L171, L177, L186, L192, L199 | Penomoran list "1." berulang | Urutkan 1., 2., 3., … | Rendah |
| 8.5 | L131 | Mengutip **DP1.1 (Satu istilah, satu makna)** untuk Opportunity 2, padahal di Project 05 DP1.1 berada di bawah O1 (navigasi) dan O2 memakai DP2.x | Selesaikan setelah keputusan penomoran DP di Project 05 | Kritis |
| 8.6 | L43, L167, L216 | Menyatakan pola titik dikeluhkan **enam kali** oleh P003 & P005 (masing-masing tiga kali); L167 menyebut P005 "dua kali" — perlu dipastikan hitungannya; berbeda dengan Project 07 ("empat keluhan") | Verifikasi CSV dan samakan angka di Project 07 & 08 | Tinggi |
| 8.7 | L235 | Bagian "Tautan/lampiran konsep versi final" kosong (tidak ada tautan) | Isi tautan Figma yang dipakai di Project 09 | Sedang |
| 8.8 | L228, L194 | Rencana pengujian berikutnya menyebut "minimal 2 remaja"; Project 12 aktual 0 remaja | Tandai sebagai rencana yang belum terpenuhi | Sedang |
| 8.9 | L1 dll. (51 mojibake) | Encoding cp1252/mojibake (em dash, panah jadi `?`) | Simpan ulang UTF-8 | Rendah |

### Project 09 — Batasan Bisnis, Teknis & Desain

| No | Lokasi | Temuan | Usulan | Prioritas |
|---|---|---|---|---|
| 9.1 | L75–L79 | Tabel kontribusi masih kosong (4 baris hanya berisi sel kosong) | Isi nama, NIM, kontribusi, persentase sesuai pembagian tim | Tinggi |
| 9.2 | L43 | Istilah final "Tiket Kelas" dirujuk sebagai **D9** | Ganti ke **D23** | Kritis |
| 9.3 | L63, L66, L69 | Masih memakai penamaan frame/butir **PR04** dan "PR01-PR04"; D24 sudah memecah PR04 ke PR01 (state 0, deep link) dan PR03 (empty state, pembayaran memproses, konfirmasi) | Sesuaikan penamaan ke PR01–PR03 sesuai D24 | Tinggi |
| 9.4 | L1 dll. | Mojibake pada em dash/encoding | Simpan ulang UTF-8 | Rendah |
| 9.5 | L14–L57 | Batasan B1–B3, T1–T3, D1–D3 dan validasi opportunity sudah konsisten | Tidak perlu diubah | — |

### Project 10 — Hero-Flow, Design Specification & Effort

| No | Lokasi | Temuan | Usulan | Prioritas |
|---|---|---|---|---|
| 10.1 | L20, L52 | Microcopy konfirmasi di langkah 4 masih **"1 tiket dipesan, sisa 5 tiket"**, bertentangan dengan D28/P8 "1 tiket dipesan. 5 tiket lagi masih bebas." L52 sendiri mengakui belum disamakan | Samakan teks (dan gambar hero flow) dengan kalimat baku | Tinggi |
| 10.2 | L70 | F02 Bottom Navigation memakai gambar `project10_f01_beranda_kartu_hero.png` (sama dengan F01); tidak ada aset F02 terpisah | Verifikasi apakah screenshot sudah mewakili F02 atau perlu aset sendiri | Sedang |
| 10.3 | L115 | Prioritas 3 diberi label **"Riwayat (O2)"**; Riwayat adalah fitur navigasi (O1), O2 adalah terminologi & onboarding | Ganti label menjadi O1 (atau hapus label O2) | Sedang |
| 10.4 | L25 | Nama paket top-up: **Starter, Basic, Pro, Superior, Master** — berbeda dengan Project 11 (Starter, Basic, Pro, **Superstar, Hacker**) | Verifikasi ke Figma/prototipe; samakan di Project 10, 10-perbandingan, dan 11 | Tinggi |
| 10.5 | L131–L134 | Kontribusi sudah dibedakan: Naufal Design Spec, Aruna Perbandingan, Joanne Ringkasan+Tautan. Status AGENTS yang masih menyebut Joanne/Aruna sama perlu diperbarui | Perbarui catatan AGENTS, bukan file ini | Rendah |

### Project 11 — Prototype Interaktif & Test Plan

| No | Lokasi | Temuan | Usulan | Prioritas |
|---|---|---|---|---|
| 11.1 | L33–L45 | 13 baris × 2 kolom Screenshot/Link berisi `_(menyusul)_` (26 sel); docx Project 11 disebut memuat 25 gambar | Ekstrak gambar dari `source/Project 11 - Kulit Ayam Slebew.docx` ke `mockup/` lalu tautkan; cek selisih 25 vs 26 | Tinggi |
| 11.2 | L11–L25 | Tabel Dokumentasi hanya 13 baris (F01–F13); **F14 Elemen Beranda & Navigasi Lama yang Disederhanakan** tidak punya baris | Tambahkan baris F14 atau beri catatan bahwa F14 tercakup oleh baris 1–2, agar selaras dengan D29 (14 fitur) | Sedang |
| 11.3 | L59 vs L118 | L59: "mengulang pengujian Project 03 versi 8 partisipan **(P1-P8)**"; L118: partisipan **direkrut segar (bukan P1-P8)**. Kalimat L59 bisa dibaca seolah memakai ulang P1–P8 | Ubah L59 menjadi "mengulang metode/instrumen Project 03 dengan baseline n=8 (P1–P8), memakai partisipan segar" | Tinggi |
| 11.4 | L22, L42 | Nama paket top-up: Starter, Basic, Pro, **Superstar, Hacker**; berbeda dengan Project 10/10-perbandingan (Superior, Master) | Verifikasi Figma dan samakan | Tinggi |
| 11.5 | L200 | "Lembar panduan wawancara sesi banding desain menyusul" | Susun lembar panduan atau tautkan dokumennya | Sedang |
| 11.6 | L124–L126, L168 | Rencana lingkungan: partisipan memakai ponsel sendiri 360–390 px. Aktual Project 12: 3 Windows desktop, 3 Android, 2 iPad. | Pertahankan sebagai rencana; catat deviasi perangkat di laporan hasil | Sedang |
| 11.7 | L202 | Typo "perbandinga" | Perbaiki ejaan saat penyuntingan | Rendah |

### Project 12 — Prototype Test Report & Pitch Deck

| No | Lokasi | Temuan | Usulan | Prioritas |
|---|---|---|---|---|
| 12.1 | L9 vs L291 | Awal dokumen menyebut **"13 fitur prioritas"**, padahal Project 10/11 menetapkan **14 fitur F01–F14**; L291 sudah menulis 14 | Ganti L9 menjadi 14 fitur prioritas F01–F14 | Kritis |
| 12.2 | L70–L77 | Nomor urut partisipan dobel: P04 dan P05 sama-sama bernomor **5**; nomor **4** tidak ada | Perbaiki menjadi 1–8 (P04 = 4, P05 = 5) | Tinggi |
| 12.3 | L215, L217, L219, L235, L239, L315 | Kode mentah **P005** dan **P006** masih muncul (campur dengan P05/P06) | Normalkan ke P05/P06 sesuai D31 | Tinggi |
| 12.4 | L94 | P03 menyebut kendala "dipakai dengan **ipad**", sedangkan log Maze mencatat perangkat P03 **Android** (isu #48 AGENTS). Dokumen juga belum memuat tabel perangkat (3 Windows, 3 Android, 2 iPad) | Verifikasi perangkat P03; tambahkan tabel/catatan perangkat dan keterbatasan responsif tablet | Tinggi |
| 12.5 | L270, L272 | 4 bukti visual masih `data:image/png;base64...` (2 baris × 2 gambar) | Ekstrak 4 gambar dari `source/Project 12 - Kulit Ayam Slebew.docx` ke `mockup/` lalu ganti/tautkan | Tinggi |
| 12.6 | Banyak baris (L1, L13, L24–L27, L43, L94, L103, L112, L125–L133, L151, L154, L252, L261, dst.) | Encoding cp1252/mojibake (63 karakter rusak); `?` menggantikan `≥`, em dash, tanda kutip | Simpan ulang UTF-8 dan pulihkan simbol | Tinggi |
| 12.7 | L250–L251 | Typo/glitch: "PD1(fungsi", "Missclick", "dibawah", kalimat L251 tanpa titik setelah "56,8 detik" | Perbaiki ejaan, spasi, dan tanda baca | Rendah |
| 12.8 | L323, L327 | Tautan slide deck masih Canva; PDF final belum ada di repo. Tautan video menunjuk folder Google Drive | Unggah PDF slide deck final dan verifikasi tautan video | Sedang |
| 12.9 | L250–L270 | Tabel Relevansi 3 baris dan Rekomendasi 4 baris belum memuat kolom "Kode Temuan" (TM-01–TM-09) | Terapkan ulang kode TM bila format itu masih dipakai | Rendah |
| 12.10 | L133, L152, L250 | Nilai T3 ditulis 4,9 → 4,88 di tabel, tetapi 4,875 di narasi | Konsistenkan pembulatan (4,88) dengan catatan nilai mentah | Rendah |
| 12.11 | L70–L77 | Tabel partisipan belum mencatat status pernah/belum memakai aplikasi lama (4 pernah: P03, P05, P06, P07; 4 belum) | Tambahkan kolom/catatan bila laporan membutuhkannya | Sedang |

---

## 3. Temuan Lintas Project

### 3.1 Sumber data antarversi

- **Root Project 03–05 masih n=6.** Jangan kutip angka dari root; gunakan `perbaikan/project3–5.md`.
- **Project 06 harus di-merge.** Ambil bagian Concept Test Plan baru + aset gambar dari root `project6.md`, dan ambil angka n=8 dari `perbaikan/project6.md`.
- **File legacy:** `project6-clean.md` dan `project4-insight-tiap-predisposition.md` masih n=6; jangan dipakai atau tandai arsip.

### 3.2 Terminologi dan keputusan

- **"Tiket Kelas" (D23)** sudah dipakai di Project 08–12, tetapi Project 05–07 masih memakai "Sisa Pertemuan" sebagai istilah kerja. Project 08 dan 09 menyebut keputusan istilah final sebagai **D9**, padahal D9 sudah ditutup D23.
- **"Sisa tempat: X orang" (D28)** sudah konsisten di Project 10–12; Project 08 memakai "Sisa tempat: 16 orang". Di instrumen/Figma Project 12 masih ada label "Sisa tempat: 16 kursi" dan butir opinion scale T5 "kuota kelas" (AGENTS #47) — cek terpisah di Figma/Google Form, bukan di md.
- **"kuota"** masih muncul di Project 05–12 untuk mengutip desain lama/kutipan; itu sah. Yang perlu diganti hanya pemakaian sebagai istilah aktif.

### 3.3 Penomoran design principle

Konflik penomoran merembet ke beberapa file:
- `perbaikan/project5.md`: O3 masih `DP2.1/DP2.2`; DP1.1 terminologi berada di O1.
- `project7.md`: L123 memakai DP1.1 untuk pemisahan istilah (O2), padahal Project 05 menaruh DP1.1 di O1.
- `project8.md`: L131 mengutip DP1.1 untuk O2.
- `project11.md`: L76 menempatkan DP1.1–DP1.2 di O1 Navigasi.
- `project6.md`/`project7.md` juga mengutip DP2.1/DP2.2 dengan benar untuk O2.

**Butuh keputusan tim:** apakah DP1.1 dipindah ke O2 (dan O2 punya 3 prinsip) atau DP1.1 diubah menjadi prinsip navigasi, sementara prinsip terminologi masuk ke O2. Setelah itu, O3 wajib menjadi DP3.1/DP3.2.

### 3.4 Angka baseline (`pengujianAwal.md`)

Sumber baseline sendiri masih punya ketidaksepakatan internal (sudah dicatat AGENTS #21–#22 dan D4–D5):
- **L36**: "rata-rata opinion scale di atas 4.6" — angka final 4,84, tulis eksplisit.
- **L57–L63**: bagian 2.2 menyebut 5 partisipan, tetapi Tabel 3.2 memakai n per task 7–10 (total 47 jawaban). Jelaskan di laporan sebagai keterbatasan/metode Maze, atau samakan.
- **L152**: T6 ditulis 4,8; D4 menetapkan **4,9** (distribusi 86% sangat mudah/14% mudah pada n=7 menghasilkan 4,857 ≈ 4,9).
- **L169–L189**: misclick severity 48,2/32,8/27,8/24,3/35,5/8,8 bertentangan dengan Tabel 3.2 47,1/32,4/25,6/21,4/34,2/15,9. Menurut D5, **pakai Tabel 3.2** dan catat selisihnya.
- T1 Tabel 3.2 menulis 67%/22%/11% yang hanya mungkin n=9, sedangkan n tertulis 10 (catatan AGENTS) — perlu dicek ke ekspor Maze asli sebelum mengutip distribusi.
- **Nama asli** partisipan baseline ada di `pengujianAwal.md` L59–L63; jangan dikutip ke laporan (D19).

### 3.5 Konflik angka/klaim antardokumen

| Isu | Satu versi | Versi lain | Saran |
|---|---|---|---|
| Keluhan pola titik | Project 07: "2 dari 8 (empat keluhan)" | Project 08: "enam keluhan (P003 3x, P005 3x)"; AGENTS: 6 keluhan | Verifikasi CSV, pilih satu, samakan |
| Jumlah butir form | Project 07 & PEMETAAN: auto-number 1–55 | AGENTS D20/D21: 54 butir, penomoran 1–54 | Putuskan: "54 pertanyaan" vs "55 item auto-number" dan tulis definisinya |
| Rentang butir terbuka | Project 07 L82/L291: soal 52–54 | Project 07 L132: soal 53–55; L111: nomor form 55 | Samakan dengan pemetaan butir |
| Nama paket top-up | Project 10 & 10-perbandingan: Starter, Basic, Pro, Superior, Master | Project 11: Starter, Basic, Pro, Superstar, Hacker | Cek Figma/prototipe; samakan |
| Jumlah fitur | Project 12 L9: 13 fitur; Project 11 tabel: 13 baris (F01–F13) | Project 10/11/D29: 14 fitur F01–F14 | Perbaiki Project 12; tambah/beri catatan F14 di Project 11 |
| Rencana remaja | Project 02/06/08/11 merencanakan 2 remaja | Aktual Project 03, 07, 12: 0 remaja | Tandai rencana vs aktual; jangan klaim segmen 16–18 |
| Perangkat pengujian | Project 11: ponsel 360–390 px | Project 12 aktual: 3 Windows, 3 Android, 2 iPad; P03 form iPad vs Maze Android | Catat sebagai deviasi + keterbatasan; verifikasi P03 |
| Partisipan P1–P8 vs segar | Project 11 L59: "mengulang pengujian Project 03 versi 8 partisipan (P1-P8)" | L118 & D30/D31: partisipan segar P01–P08 (bukan P1–P8) | Perjelas kalimat L59 |

### 3.6 Status `AGENTS.md` yang perlu dicek ulang

- AGENTS masih menyebut kontribusi Joanne dan Aruna di Project 10 sama-sama "Design Specification & Effort"; di `project10.md` L131–L134 sudah dibedakan. Status AGENTS perlu diperbarui.
- AGENTS D20/D21 menulis 54 butir form 1–54; `Gform/PEMETAAN-NOMOR-BUTIR.md` dan Project 07 memakai auto-number 1–55. Perlu diputuskan sebelum mengutip jumlah butir di laporan.

---

## 4. Keputusan yang Perlu Diambil Tim Sebelum Editing

1. **Versi resmi n=8:** timpa root `project3.md`–`project5.md` dengan `perbaikan/` dan merge Project 06, atau tetap pertahankan `perbaikan/` sebagai sumber dan root sebagai arsip.
2. **Penomoran DP:** tentukan nasib DP1.1 (di O1 atau dipindah ke O2) dan pastikan O3 = DP3.1/DP3.2 di semua project.
3. **Istilah final:** sepakati "Tiket Kelas" (D23) sebagai satu-satunya istilah aktif; "Sisa Pertemuan" hanya untuk konteks historis Project 05–07.
4. **Rujukan keputusan:** ganti semua rujukan istilah final dari D9 ke D23.
5. **Baseline:** kunci T1 4,7; T3 4,8; T6 4,9; pakai Tabel 3.2 untuk misclick (D5); putuskan cara melaporkan selisih dengan narasi severity.
6. **Jumlah butir form:** 54 atau 55? Definisikan "pertanyaan" vs "item auto-number".
7. **Keluhan pola titik:** 4 atau 6? Cek respons mentah P003 dan P005.
8. **Nama paket top-up:** Superior/Master atau Superstar/Hacker? Cek frame Figma terbaru.
9. **Rencana vs aktual:** semua rencana remaja/perangkat/pengguna lama ditandai sebagai rencana, bukan hasil.

---

## 5. Urutan Perbaikan yang Disarankan

1. **Keringanan sumber:** merge/terapkan `perbaikan/project3–6.md`; selesaikan Project 06 (plan baru + data n=8).
2. **Kunci istilah & penomoran:** D23, DP3.1/DP3.2, DP1.1; perbaiki guardrail SUS 77,8 dan baseline 4,7/4,8/4,9.
3. **Bersihkan angka n=6:** Project 01–06 (4,6; 77,5; 83,3; 35,7; 3,8; 6 partisipan).
4. **Perbaiki struktur/tautan:** gambar base64 Project 03/08/12, tabel traceability Project 08, `_(menyusul)_` Project 11, kontribusi Project 09, tautan final Project 08.
5. **Sinkronkan konflik:** keluhan pola titik, 54/55 butir, nama paket, isu F14/13 vs 14 fitur, kalimat P1–P8 vs partisipan segar.
6. **Rapikan ekspor:** encoding UTF-8 dan simbol `?` di Project 01, 02, 03 root, 08, 09, 12; typo Project 12; nomor partisipan; P005/P006.
7. **Update AGENTS.md** yang statusnya sudah usang (kontribusi Project 10, dsb.) setelah semua file disetujui.

---

## 6. Yang Sudah Konsisten (Jangan Diubah Tanpa Alasan)

- Angka utama Project 12: SUS 86,9; success 100%; opinion 4,90; misclick T1–T6; durasi T1–T6; P08 65; comprehension 4/8, 6/8, 4/8; Sesi Banding 39/40.
- Angka baseline penelitian n=8 (Project 03 perbaikan): SUS 77,8; tiga di bawah 68 (P2, P6, P7); 87,5% salah arti kuota; 62,5% soal pembatalan; misclick/durasi task.
- Project 07: komposisi 8 responden (6 mahasiswa, 2 IRT, 0 remaja); hasil pemahaman istilah; skor concept screening; semantic differential.
- Project 08–11: tiga pilar PR01–PR03; 14 fitur F01–F14; batasan B1–B3, T1–T3, D1–D3; estimasi effort; guardrail SUS 77,8.
- Keputusan D7 (temuan pembatalan bukan opportunity) sudah diterapkan konsisten.
- Penggunaan kata "kuota" untuk kutipan/desain lama sudah benar.

---

*Dokumen ini catatan audit. Tindak lanjut perbaikan dilakukan pada salinan di `perbaikan/`; file `project*.md` di root tidak diubah.*
