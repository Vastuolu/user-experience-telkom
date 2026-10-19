# AGENTS.md - Danta Yoga Studio Project

## Project Overview
**Danta Yoga Studio** - Aplikasi mobile pemesanan kelas yoga untuk Studio Danta Yoga
**Kelas:** SE-48-01 | **Program Studi:** S1 Rekaya Perangkat Lunak | **Universitas Telkom**

### Team Members
| NIM | Nama | Role |
|-----|------|------|
| 103022400003 | Rifky Muhammad Prayudhi | Project Lead, UI/UX Design, Analisis Predisposition |
| 103022400073 | Muhamad Naufal Nabillansyah | Maze Setup, Research Methodology |
| 103022430015 | Aruna Jannu Rezasyah | Interviewer, Scenario Design, Research Output |
| 103022400114 | Joanne Agnesia Nempung | Experience Model, Participant Recruitment, Schedule |

---

## Project 01: Baseline & Predispositions

### Key Metrics (Maze Usability Testing)
- **Average Opinion Scale:** 4.84/5 (mendekati "Sangat Mudah")
- **Success Rate:** 100% untuk semua 6 task
- **Weakest Item:** Scenario 1 - menemukan halaman kuota kelas: 4.6/5
  - Misclick Rate: 47.1%
  - Completion Time: 98.7 detik

### Predisposition Statements (Arah: **Elevate**)
1. Fungsi inti (daftar kelas, top-up, pembatalan) sudah mudah digunakan → redesign fokus pada **kualitas pengalaman**, bukan mengubah alur utama
2. Istilah "kuota" ambigu + menu atas terlalu banyak → perlu **perjelas terminologi & sederhanakan navigasi**
3. Visual lebih menarik & konsisten → **tingkatkan hedonic quality** dalam palet pink brand

### Experience Model (Produk Sebelumnya)
| Pragmatic Quality | Hedonic Quality |
|-------------------|-----------------|
| Pengguna salah arti "kuota" | Rasa tidak kompeten akibat ambigu |
| 90.7 detik cari kuota | Proses terasa berat & membosankan |
| Tidak ada navigation bar | Eksplorasi membingungkan |
| Tidak ada konfirmasi batal | Rasa tidak aman & cemas |

### Problem/Opportunity Map
| Kategori | Temuan |
|----------|--------|
| Terminologi & Kejelasan (Masalah) | "Kuota" dikira kapasitas ruangan, bukan jatah user |
| Navigasi & Struktur Menu (Masalah) | Login/sign up tidak di posisi lazim, menu atas terlalu banyak |
| Daya Tarik Visual (Peluang) | Pink = brand identity, tapi pengolahan visual bisa ditingkatkan |
| Responsivitas & Feedback (Masalah) | Tombol profil lag/ngelay |
| Konsistensi UI (Masalah) | "Kuota"/"Top up"/"Topup" bercampur, nominal notifikasi tidak sinkron |

---

## Project 02: Problem Framing & Design Research Plan

### Problem Framing Statements
1. **Terminologi Kuota:** Pengguna baru bingung "kuota" = batas peserta vs jatah pertemuan → Fokus: penyeragaman istilah & tampilan kuota (di luar alur top-up yang sudah baik: 5.0/5)
2. **Navigasi Awal:** Login/sign up tidak familiar, menu atas terlalu banyak → Fokus: restructuring navigasi & posisi login (di luar fitur daftar/batal yang sudah 5.0/4.9)
3. **Akses Fitur Berulang:** Jadwal Saya, riwayat, kuota tersebar + tombol profil nge-leg → Fokus: sederhanakan jalur & responsivitas (di luar batal & beli paket)
4. **Visual Experience:** Tampilan fungsional tapi kurang menarik → Fokus: strengthen hedonic (tone, kontras, tipografi, ilustrasi, micro-interaksi) dalam palet pink (di luar logo & warna utama)

### Research Methodology (Triangulation)
1. **Semi-structured Interview** (~10 min) - Mengapa "kuota" membingungkan, kebiasaan user
2. **Usability Walkthrough + Think-aloud** (~25 min) - Prototipe Figma lama, task T0-T6
3. **Post-session Questionnaire** (~10 min) - Opinion scale 1-5, SUS 10-item, semantic differential

### Participants (8 orang)
| Segmen | Jumlah | Karakteristik |
|--------|--------|---------------|
| Ibu rumah tangga 30-50 th (persona utama) | 3 | Literasi digital menengah, 1-2 baru Danta Yoga |
| Mahasiswa 18-23 th | 3 | Literasi tinggi, 1-2 pernah pakai Danta Yoga |
| Remaja 16-18 th | 2 | Peka visual, butuh izin ortu |

Min. 4 pengguna baru, 4 pengguna lama.

### Tasks Evaluated (Baseline Maze)
| Kode | Task | Baseline |
|------|------|----------|
| T0 | Buka app & login/daftar (khusus user baru) | - |
| T1 | Temukan halaman kuota kelas | 4.6 (n=10) |
| T2 | Top-up/pembelian kuota | 5.0 (n=8) |
| T3 | Temukan riwayat top-up | 4.9 (n=8) |
| T4 | Daftar kelas yoga | 5.0 (n=7) |
| T5 | Temukan Jadwal Saya (kelas dibooking) | 4.7 (n=7) |
| T6 | Batalkan kelas | 4.9 (n=7) |

### Comparison Criteria vs Baseline
- Opinion scale rata-rata < 4.5 atau selisih > 0.5 dari baseline → prioritas
- Success rate, waktu, kesalahan vs baseline 100%
- SUS score → baseline formal (patokan 68)

---

## Project 03: Design Research Report

### Research Focus (5 Areas)
1. **Tujuan & Situasi Pemakaian** → be/do/motor goals per persona
2. **Pemaknaan "Kuota"** → menguji Predisposition 2, jelaskan skor T1 4.6/5
3. **Navigasi & Hambatan** → menu pertama diketuk, titik ragu, login/sign up, T5 4.7/5, profil nge-leg, misclick 47.1%
4. **Kesan Visual** → warna, layout, tipografi, kenyamanan dalam palet pink → Predisposition 3
5. **Perbandingan Baseline** → opinion scale, success rate, waktu, kesalahan, SUS vs Maze

### Participant Profiles
| Kode | Profil | Relevansi |
|------|--------|-----------|
| P1 | IRT 30-50 th, user baru | PD2, PF1, PF2 - persona utama |
| P2 | IRT 30-50 th, user baru | PD2, PF1, PF2 - validasi segmen utama |
| P3 | IRT 30-50 th, user lama | PD1, PF3 - pemakaian berulang |
| P4 | Mahasiswa 18-23 th, user baru | PD2, PD3, PF2, PF4 - melek digital |
| P5 | Mahasiswa 18-23 th, user lama | PD3, PF3, PF4 - banding pengalaman |
| P6 | Mahasiswa 18-23 th, user lama | PD1, PD3, PF3 - efisiensi & responsivitas |
| P7 | Remaja 16-18 th, user baru (Teams) | PD3, PF2, PF4 - peka visual |
| P8 | Remaja 16-18 th, user baru (Teams) | PD3, PF4 - calon anggota termuda |

### Team Roles During Research
- **Aruna Jannu Rezasyah** - Pewawancara (Interviewer)
- **Rifky Muhammad Prayudhi** - Observer
- **Muhamad Naufal Nabillansyah** - Observer
- **Joanne Agnesia Nempung** - Pencatatan (Notetaker)

### Session Structure (60 min)
- 5 min: Pembukaan & perkenalan
- 10 min: Wawancara pembuka
- 25 min: Task walkthrough + think-aloud (T0-T6)
- 10 min: Kuesioner (SUS + semantic differential)
- 5 min: Penutupan

### Expected Outputs
1. User goals (be/do/motor per persona)
2. Pain points (istilah kuota, menu berlebihan, akses jadwal/riwayat, tombol lag)
3. User needs (info kuota jelas, login familiar, tampilan menarik)
4. Behavioral findings (jalur klik, titik ragu, arti "kuota")
5. Baseline comparison (skor task, success rate, waktu, SUS)
6. Design opportunities (hedonic improvement dalam brand pink)

---

## Key Insights for Redesign (Elevate Direction)

### Priority 1: Terminologi & Information Architecture
- Ganti/perjelas "Kuota" → "Sisa Pertemuan" / "Jatah Kelas" / "Kredit Kelas"
- Konsistenkan label: "Top Up" (bukan "Topup"), nominal sinkron
- Navigation bar di bagian bawah untuk akses cepat: Beranda, Kelas, Jadwal Saya, Profil

### Priority 2: Navigasi & Onboarding
- Login/Sign Up di posisi standar (pojok kanan atas / layar pertama)
- Sederhanakan menu atas (hamburger menu / bottom nav)
- "Jadwal Saya" accessible dari bottom nav, tidak perlu lewat Profil

### Priority 3: Visual & Hedonic Quality
- Tetap pink sebagai brand identity
- Tambah: variasi tone pink, kontras lebih baik, tipografi hierarkis, ilustrasi custom, micro-interaksi (loading, transisi, feedback tombol)
- Perbaiki responsivitas tombol profil (lag)

### Priority 4: System Feedback & Confidence
- Konfirmasi visual setelah pembatalan (kuota dikembalikan/hangus)
- Status transaksi yang jelas (berhasil/pending/gagal)
- Error handling yang informatif

---

## Research Artifacts Location
- `pengujianAwal.md` - Laporan Usability Testing Week 13 (Maze, 5 partisipan)
- `project1.md` - Baseline & Predisposition Analysis
- `project2.md` - Problem Framing & Design Research Plan
- `project3.md` - Design Research Report (template, perlu diisi hasil riset)
- `source/` - File .docx asli

---

## Next Steps (Project 04+)
1. Isi **Project 03** dengan hasil riset aktual (observation statements, key findings, quotes, visual evidence)
2. **Affinity Diagramming** untuk clustering pain points & opportunities
3. **Design Ideation** berdasarkan prioritas Elevate
4. **High-Fidelity Prototype** redesign
5. **Usability Testing v2** (bandingkan dengan baseline Maze & SUS 68)