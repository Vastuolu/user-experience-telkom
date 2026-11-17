# Penjelasan Perubahan: Data P1–P8 (n = 8)

**Danta Yoga Studio · SE-48-01 · disusun 17 November 2026**

> **Status:** dokumen induk untuk folder `perbaikan/`. Isinya (1) apa yang berubah, (2) apakah perubahan itu memengaruhi keputusan D1–D16 yang sudah diambil tim, dan (3) daftar perubahan per file.
>
> **Aturan main:** file asli di root **tidak disentuh**. Semua revisi ada di folder ini. Setelah tim menyetujui, salin isi `perbaikan/*.md` menimpa file root yang bersangkutan.

---

## 1. Ringkasan dalam satu paragraf

Data pengujian Maze dan kuesioner yang sebelumnya berisi **6 partisipan** kini lengkap menjadi **8 partisipan**, setelah P7 dan P8 diwawancarai pada 21 Oktober 2026 dan ikut mengisi kuesioner. Konsekuensinya, seluruh angka yang bersumber dari dua file CSV itu harus dihitung ulang, dan hasilnya **tidak seragam**: sebagian membaik, sebagian memburuk, satu temuan justru makin kuat, dan satu rencana meleset sama sekali — **P7 dan P8 ternyata mahasiswa, bukan remaja**, sehingga segmen 16–18 tahun tidak punya satu pun data. Tidak satu pun keputusan D1–D16 yang harus dibatalkan, tetapi **D7 dan D8 perlu dipertimbangkan ulang** karena buktinya kini jauh lebih kuat, dan tiga keputusan baru (D17–D19) harus diambil.

---

## 2. Sumber data baru

| Sumber | Isi | Status |
|---|---|---|
| `temuan/Hasil Maze Usability Testing - Sheet1.csv` | Metrik per task, 8 response per task | **Diperbarui** (angka lama diarsipkan) |
| `temuan/Arsip Hasil Maze Usability Testing (6 partisipan).csv` | Angka 6 partisipan | **Baru** — arsip, jangan dihapus |
| `temuan/Hasil Kuisioner.csv` | SUS + semantic differential + jawaban terbuka, 8 baris (P7, P8 sudah masuk) | **Sudah lengkap sebelumnya**, baru sekarang diolah |
| `temuan/P7.txt`, `temuan/P8.txt` | Transkrip wawancara dan think-aloud P7 dan P8 | **Sudah ada**, belum tercatat di dokumen mana pun |

Catatan penting soal Maze: deskripsi task di laporan Maze masih menyebut *"navigations drawer"* dan *"halaman profile"*, artinya **prototipe yang diuji masih versi lama**. Jadi ini **bukan** usability testing v2, melainkan kelengkapan pengujian yang sama seperti Project 03. Prototype testing baru dilakukan setelah prototipe hi-fi jadi.

---

## 3. Perubahan angka

Semua angka di bawah dihitung ulang langsung dari CSV dan **diperiksa silang terhadap distribusi jawaban mentah** — rata-rata yang tertulis bisa direproduksi dari jumlah responden per pilihan skor, jadi tidak ada angka yang dikarang.

### 3.1 Metrik Maze per task

| Task | Skor | Misclick | Durasi | Success |
|---|---|---|---|---|
| T1 Cek jadwal dibooking | 5,0 → **5,0** | 22,7% → **18,5%** | 12,4 s → 12,3 s | 100% → 100% |
| T2 Daftar kelas | 4,2 → **4,3** | 20,0% → **31,3%** | 21,7 s → **25,7 s** | 83,3% → **87,5%** |
| T3 Riwayat top-up | 4,8 → **4,9** | 22,2% → 24,1% | 34,5 s → **30,1 s** | 100% → 100% |
| T4 Top-up | 5,0 → **5,0** | 38,5% → **35,5%** | 31,7 s → **35,6 s** | 100% → 100% |
| T5 Lihat kuota | 4,7 → **4,4** | 35,7% → **32,8%** | 42,2 s → **43,8 s** | 100% → 100% |
| T6 Batalkan kelas | 4,5 → **4,5** | 27,1% → **24,7%** | 48,3 s → **42,0 s** | 100% → 100% |

**Rata-rata opinion: 4,70 → 4,67/5** (4,75 bila Task booking dikecualikan dari interpretasi).

**Yang memburuk dan wajib dilaporkan:**

* **Skor T5 lihat kuota turun 4,7 → 4,4.** Ini perubahan paling menonjol karena T5 selama ini jadi narasi "membaik dibanding baseline". Narasi itu sekarang harus ditulis ulang: misclick-nya membaik, tetapi **persepsi kemudahannya justru turun**.
* **Misclick T2 booking naik 20,0% → 31,3%** dan durasinya memanjang 21,7 → 25,7 s, walau success-nya naik.
* **Misclick T4 top-up tetap yang tertinggi (35,5%)** dan durasinya memanjang 35,6 s. Kepuasannya tetap 5,0, jadi kesimpulan "alur tidak perlu diubah" masih berlaku, tapi misclick-nya tetap PR.

**Yang membaik:** misclick T1 22,7% → 18,5%; T6 misclick 27,1% → 24,7% dan durasi 48,3 → 42,0 s; T3 durasi 34,5 → 30,1 s dan skor 4,8 → 4,9; T2 success 83,3% → 87,5%.

### 3.2 SUS

| Partisipan | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | Rata-rata |
|---|---|---|---|---|---|---|---|---|---|
| Skor | 95,0 | 67,5 | 92,5 | 72,5 | 70,0 | 67,5 | **65,0** | **92,5** | **77,8** |

* Rata-rata **77,5 → 77,8** (naik tipis, tetap kategori Good).
* **Partisipan di bawah patokan 68 bertambah: 2 → 3** (P2, P6, **P7**).
* Rentang **67,5–95,0 → 65,0–95,0** (bawahnya makin turun).
* Jarak ke ambang Excellent (85,3): 7,8 poin → **7,5 poin**.

Peringatan: kenaikan rata-rata 0,3 poin **tidak boleh dibaca sebagai perbaikan**. Yang terjadi adalah datangnya dua skor ekstrem berlawanan arah (P7 65,0 dan P8 92,5). Yang justru memburuk adalah sebarannya: makin banyak orang di bawah 68.

### 3.3 Semantic differential (skala 1–7)

| Dimensi | n=6 | n=8 | Arah |
|---|---|---|---|
| Kerumitan | 5,7 | 5,8 | → |
| Kejelasan | 6,0 | **5,9** | ↓ |
| Kepraktisan | 6,0 | 6,0 | → |
| Prediktif | 6,2 | **6,3** | ↑ |
| Ketertarikan | 5,3 | **5,1** | ↓ |
| Kesan | 5,5 | 5,5 | → |
| **Inovatif Design** | **3,8** | **4,0** | ↑ |
| Perasaan saat memakai | 5,7 | 5,9 | ↑ |
| Tampilan | 5,8 | 5,8 | → |
| Keseluruhan | 6,0 | 6,0 | → |

* **Inovatif Design naik 3,8 → 4,0, tetap dimensi terendah.** Temuan inti O3 tidak berubah.
* **Ketertarikan turun 5,3 → 5,1** — ini yang harus dicermati, karena O3 menyasar justru sisi ini.
* Gap pragmatik (5,9–6,3) vs hedonik (4,0–5,5) **tetap lebar**. Dasar Opportunity 3 tidak goyah.

### 3.4 Jawaban terbuka kuesioner

| Temuan | n=6 | n=8 | Arah |
|---|---|---|---|
| Salah arti "kuota" (dianggap batas peserta kelas) | 5 dari 6 = **83,3%** | 7 dari 8 = **87,5%** | **Menguat** |
| Tidak tahu / salah soal konsekuensi pembatalan | 3 dari 6 = **50,0%** | 5 dari 8 = **62,5%** | **Menguat** |

Tujuh dari 8 partisipan menjawab **persis sama**: "batas jumlah peserta dalam satu kelas". Hanya P3 yang benar, dan pemahaman P3 tidak stabil (di wawancara ia sempat menjawab "pembatasan jumlah aplikan"). Temuan terminologi kini **lebih kuat dari sebelumnya**.

Untuk pembatalan: P4, P7, P8 menjawab "tidak tahu, aplikasi tidak menjelaskan"; P5 dan P6 menjawab "hangus". Padahal aturannya pertemuan **dikembalikan**. Ini bukti baru yang mengangkat bobot temuan emergent.

---

## 4. Apakah ini memengaruhi keputusan yang sudah diambil?

Inti pertanyaannya. Jawaban ringkasnya: **tidak ada satu pun keputusan yang harus dibatalkan**, tetapi dua perlu dipertimbangkan ulang dan satu sudah selesai.

| ID | Keputusan | Dampak perubahan data | Status |
|---|---|---|---|
| **D1** | Data 6, target 8 menyusul | **Tuntas.** P7–P8 masuk, n=8, seluruh perhitungan sudah diulang sesuai konsekuensi yang dijanjikan keputusan ini | ✅ Selesai |
| **D2** | P1 = Mahasiswa (ikut data, bukan rencana) | Tidak berubah. P1 tetap Mahasiswa. Keputusan ini justru terbukti benar: kini P7 dan P8 juga Mahasiswa, sehingga "ikut data" makin terbukti perlu | ✅ Tetap |
| **D3** | Baseline kuota 4,7 | **Tidak berubah.** Angka baseline berasal dari `pengujianAwal.md`, tes yang terpisah dan berbeda. Data baru tidak menyentuhnya | ✅ Tetap |
| **D4** | Baseline batal 4,9 | Idem D3 | ✅ Tetap |
| **D5** | Misclick baseline pakai Tabel 3.2 | Idem D3 | ✅ Tetap |
| **D6** | Penomoran task T1–T6 + tabel mapping | Tidak berubah, tetapi **tabel mappingnya belum juga dibuat**. Dengan adanya dua dataset (arsip 6 dan baru 8), mapping makin perlu supaya tidak tertukar | ✅ Tetap, pekerjaan belum selesai |
| **D7** | Temuan emergent pembatalan **bukan** opportunity | **Keputusan tetap, bobot buktinya berubah.** Bukti naik dari 50% (3 dari 6) menjadi **62,5% (5 dari 8)** — mayoritas pengguna tidak paham konsekuensi pembatalan. Menurut aturan yang ada, temuan ini tetap boleh muncul sebagai **kritik desain lama** (memang dicakup DP1.2 soal momen pembatalan), tetapi tidak dinaikkan jadi opportunity. **Ini yang paling layak dibuka lagi di rapat** — bukan karena keputusannya salah, melainkan karena bobot buktinya kini jauh lebih berat. | ⚠️ Pertimbangkan ulang |
| **D8** | Task booking 4,2 dihitung + catatan eksklusi | **Keputusan tetap, angka berubah 4,2 → 4,3.** Catatan eksklusi masih perlu karena masih ada 1 dari 8 (12,5%) drop-off akibat dead-end prototipe. Yang belum dicek: apakah orang yang drop-off masih P3 (kasus dead-end lama) atau sudah orang lain | ⚠️ Angka berubah |
| **D9** | Istilah "Sisa Pertemuan", belum final | **Keputusan tetap, urgensi naik.** Salah arti 83,3% → 87,5% berarti alasan mengganti "kuota" makin kuat. Statusnya tetap "perlu rapat" | ✅ Tetap |
| **D10** | Metode dilaporkan apa adanya | Tidak berubah. Malah **makin bisa dipenuhi**: transkrip P7 dan P8 memperlihatkan jalannya sesi (diskusi terbuka → Maze → kuesioner), jadi klaim metode kini punya bukti | ✅ Tetap |
| **D11** | `.md` jadi acuan | Tidak berubah | ✅ Tetap |
| **D12** | Bias acquiescence P5 diungkap | **Keputusan tetap, sudah diverifikasi.** P7 (pola 3,2,4,1,3,3,2,1,4,3) dan P8 (4,1,5,1,5,1,5,1,4,2) menjawab konsisten — item negatif diberi skor rendah. Jadi P5 tetap **satu-satunya** kasus acquiescence, dan catatannya tetap perlu ditulis | ✅ Tetap |
| **D13** | Penomoran DP<opportunity>.<n> | Tidak berubah | ✅ Tetap |
| **D14** | Diagram PRInCiPleS sederhana | Tidak berubah | ✅ Tetap |
| **D15** | Project 05 memakai 3 opportunity | **Tidak berubah, dan makin kuat.** Ketiga kelompok bukti justru menguat: O1 didukung langsung oleh P7 yang meminta "menu nya jadi di bawah"; O2 didukung 87,5% salah arti; O3 didukung Inovatif yang tetap terendah plus keluhan P8 "terlalu simpel" | ✅ Tetap |
| **D16** | Project 06 memilih C1/C2/C3 | **Tidak berubah, dan C1 mendapat dukungan langsung.** P7 menjawab "menu nya jadi di bawah, bukan di atas" sebagai hal yang ingin diubah — persis konsep C1 Empat Tab. Ini kutipan yang layak masuk laporan | ✅ Tetap |

### Keputusan baru yang perlu diambil

| ID | Pertanyaan | Opsi | Rekomendasi |
|---|---|---|---|
| **D17** | Bagaimana melaporkan komposisi partisipan? | (a) tulis aktual 6 mahasiswa + 2 IRT + keterbatasan · (b) lain | **(a).** Menulis apa adanya sekaligus mengakui persona utama (IRT) hanya 2 dari 8. Ini jauh lebih aman daripada mempertahankan angka rencana 3/3/2 yang tidak bisa dibuktikan |
| **D18** | Apakah klaim segmen remaja dihapus dari semua dokumen? | (a) hapus total · (b) tetap sebagai target pengujian berikutnya | **(b) untuk target ke depan, (a) untuk klaim temuan.** Tidak ada data remaja sama sekali, jadi klaim hasil soal 16–18 tahun harus gugur. Kriteria partisipan concept test boleh tetap menyebut remaja sebagai target yang belum terpenuhi |
| **D19** | Anonimkan nama asli | — | **Wajib, tanpa perlu rapat.** Nama responden masih ada di `temuan/P7.txt`, `temuan/P8.txt`, dan kolom Partisipan `Hasil Kuisioner.csv` (bentuk "P1(Naufal)" dst). Ini kelanjutan isu B17 dan **harus beres sebelum dokumen dikumpulkan** |

---

## 5. Temuan baru yang muncul dari P7 dan P8

Selain angka, P7 dan P8 menyumbang hal yang tidak ada sebelumnya:

1. **P7 mengusulkan struktur navigasi yang kini jadi konsep C1.** Jawabannya untuk "jika boleh mengubah satu hal" adalah *"menu nya jadi di bawah, bukan di atas"*. Ini **dukungan pengguna langsung** untuk bottom navigation — bukan lagi sekadar tafsir tim atas keluhan P2 soal navigasi atas. Layak dikutip di Project 05 dan 06.
2. **P8 memperkuat alasan O3:** *"design nya lebih di unikkan, terlalu simpel"* — pola keluhan yang sama dengan P1 ("terlalu polos") dan P4 ("terlalu membosankan"), kini lintas tiga partisipan.
3. **P7 dan P8 tetap menghargai warna pink.** P7: *"oke, lucu karna pink"*. Ini memperkuat D-arah desain bahwa pink dipertahankan dan yang ditambah variasi, bukan warna baru.
4. **P7 menyoroti soal instruksi, bukan hanya antarmuka:** *"lebih ke instruksinya, kata 'profil' baru muncul di akhir kalimat"*. Ini mengingatkan bahwa sebagian kesulitan berasal dari penyusunan skenario Maze, bukan desain. Perlu dicatat sebagai keterbatasan instrumen.
5. **Transkrip bertambah 4 → 7 berkas.** Klaim lama "hanya 4 transkrip tersedia" kini salah dan harus diperbaiki di mana pun muncul. Perkembangan terakhir: transkrip **P4** juga ditemukan (`temuan/P4.txt`), sehingga hanya P2 yang benar-benar kuesioner saja. Transkrip P4 memuat kutipan tajam soal visual ("soo fucking boring", "the most mediocre app") dan interpretasi "kuota" yang bergeser dua kali.

---

## 6. Inkonsistensi baru yang harus dibuka

Ini temuan yang justru muncul **karena** data baru masuk, dan tidak tercatat di audit sebelumnya:

| # | Masalah | Bukti | Tindakan |
|---|---|---|---|
| **N1** | **P7 dan P8 tertulis "Mahasiswa", bukan "Remaja"** | Kolom Partisipan `Hasil Kuisioner.csv`: "P7(Rifky) Mahasiswa", "P8(Rifky) Mahasiswa" | Konfirmasi ke tim: apakah rencana rekrutmen remaja batal dan diganti mahasiswa, atau ada kesalahan pencatatan? Ini menentukan D17–D18 |
| **N2** | **Komposisi segmen jauh dari rencana** | Aktual 6 mahasiswa + 2 IRT + 0 remaja vs rencana 3/3/2 | Tulis sebagai keterbatasan; persona utama hanya 25% sampel |
| **N3** | **Nama asli responden terekspos** | `temuan/P7.txt` dan `temuan/P8.txt` memuat nama dalam pembukaan sesi; CSV memuat "P1(Naufal)" dst | Anonimkan sebelum dikumpulkan (D19) |
| **N4** | **Jumlah transkrip tidak sinkron dengan dokumen** | Ada **7** transkrip (P1 dua, P3, **P4**, P5, P6, P7, P8), dokumen menulis 4 | Perbaiki di `project3.md` (sudah dikerjakan di folder ini) dan di mana pun disebut. Catatan: transkrip P4 diterima belakangan (17 Nov 2026), jadi versi awal revisi sempat menulis "P2 dan P4 hanya kuesioner" — sudah dikoreksi |
| **N6** | **Transkrip P4 memuat nama asli** | `temuan/P4.txt` dan transkrip P7/P8 memuat nama responden | Anonimkan sebelum dikumpulkan (D19) |
| **N5** | **Angka 4,70/5 dan 4,80/5 sudah tidak berlaku** | Sekarang 4,67/5 dan 4,75/5 | Sudah diperbarui; cek ulang kalau ada yang terlewat |

---

## 7. Daftar perubahan per file

Semua file di folder ini adalah salinan dari file root yang **sudah diperbarui**. `project3.md`, `project4.md`, dan `project6.md` sekaligus dikonversi dari cp1252 ke **UTF-8** (mojibake em dash dan tanda kutip pulih, 20 non-breaking space dinormalkan) — merangkap pekerjaan Tahap 5 dan isu C1/C2/E11.

### 7.0 Peta dokumen perubahan (rincian before/after)

Kutipan **SEBELUM vs SESUDAH** yang exact per subbab tidak ditulis di dokumen ini, melainkan dipecah per file:

| Dokumen rincian | Membahas file | Cakupan |
|---|---|---|
| `Perubahan project3.md` | `project3.md` | Metodologi, tabel partisipan (P1/P7/P8), Observation 1.1–1.7 + 2.1/2.7 + 3.1/3.2/3.8, Key Findings, paragraf baru transkrip, kutipan baru P4/P6/P7/P8, perbandingan baseline per item, kontribusi. **+ koreksi transkrip P4 (bagian 12)** |
| `Perubahan project4.md` | `project4.md` | Observation PD1–PD3, Insight I1–I5, rangkuman, kontribusi. **+ koreksi transkrip P4 (bagian 9)** |
| `Perubahan project5.md` | `project5.md` | Value/Be-Goals, fakta O1–O3, tabel PRInCiPleS, Design Critique, kontribusi |
| `Perubahan project6.md` | `project6.md` | Asumsi 1/7/9, bagian desain lama, justifikasi Step 3–4, pemetaan konsep, guardrail + narasi C3. **Concept Test Plan tidak diubah** |
| `Perubahan agents.md` | `agents.md` | Aturan Kerja 3, D1/D12/D17–D19, tabel Angka Acuan, Status Project 03, guardrail, Langkah Berikutnya, bagian Partisipan, 11 baris isu di tabel inkonsistensi. **+ koreksi transkrip P4 (bagian 12)** |
| `Perubahan justifikasi & jawaban monev.md` | `justifikasi-project-1-6.md` + `jawaban-pertanyaan-monev.md` | 35 pola "cari → ganti" + lokasi per bagian + 4 hal yang perlu dicek ulang manual |

**Urutan membaca yang disarankan:** dokumen ini dulu (untuk dampak ke keputusan tim), baru `Perubahan X.md` (kalau perlu mengutip before/after ke laporan atau mengecek reviewer).

| File | Perubahan inti | Sisa pekerjaan |
|---|---|---|
| `agents.md` | Aturan Kerja 3, tabel Angka Acuan (Maze, SUS, semantic differential), bagian Partisipan, status D1, D12, ditambah **D17–D19**; guardrail SUS 77,8 | Tabel "Status Project" dan "Inkonsistensi" masih memuat status lama untuk isu non-data (P0 #1–#6, P1 #7–#28) |
| `project3.md` | Metodologi (3 sumber data, 8 partisipan), tabel partisipan (P1 Mahasiswa, P7/P8 Mahasiswa), 10 observation statement, key findings, kutipan bertambah 9 baris (P6 tambahan + P7 + P8), perbandingan baseline, penomoran list 1–5 diperbaiki, transkrip 6 berkas, nama Nabillansyah | Isu lama yang **bukan** urusan data: T0 belum dijalankan (#10), referensi tidak sinkron (#11), lampiran secondary research kosong (#12), bias acquiescence P5 belum dicatat (#15), placeholder gambar base64 (#4 dari P0) |
| `project4.md` | PD1-I1 (dipisah klaim top-up vs jadwal, sekalian memperbaiki isu B23), obs 1.2/1.5/2.1/2.4/3.1/3.6, I1/I3/I4 PD1 dan PD2, I1/I4 PD3, rangkuman insight, kontribusi Rifky dan nama Nabillansyah, kalimat P3 diperbaiki (isu B22) | Isu lama: PD2-I2 belum masuk Problem Space (#18), JTBD #5 belum menunjuk PS4 (#19), PS5 masih merujuk I5 (#24) |
| `project5.md` | Value/Be-Goals, fakta ketiga opportunity, kutipan insight di tabel PRInCiPleS (4 baris), design critique (3 baris), kontribusi diisi dan nama diperbaiki | Isu lama: **O3 masih DP2.1/DP2.2** (E2, sudah diputuskan D13 jadi DP3.x), **tabrakan O1/DP1.1** (E3, perlu keputusan tim), target O1 masih menyebut Stimulation (E4), baris critique untuk DP2.1/DP2.2 belum ada (E6), placeholder gambar contoh (E7) |
| `project6.md` | Asumsi #1 dan #9, bagian desain lama, justifikasi Step 3–4, kutipan insight di pemetaan konsep, catatan guardrail | **Concept Test Plan masih versi lama** (Maze + SUS) — ini memang pekerjaan terpisah yang sudah didraft di `draft/concept-test-plan-baru.md` dan `draft/simulasi-sesi-concept-test.md`. Jangan menimpanya sebelum rencana survei termoderasi disetujui |
| `justifikasi-project-1-6.md` | 17 pola angka diganti (bagian Project 03, 05, 06, dan Batas Klaim) | Beberapa kalimat masih memuat frasa kontekstual seperti "enam partisipan, jadi kami membacanya sebagai arah" yang perlu dibaca ulang manual |
| `jawaban-pertanyaan-monev.md` | 14 pola angka diganti (bagian A1–A2, B1–B2, C1–C4, D1–D2, E1–E2, cheat sheet, tabel "jangan salah ucap") | Idem — baca ulang untuk frasa kontekstual |

### Pola penggantian yang dipakai

Dikerjakan massal karena jumlahnya banyak dan polanya unambiguous, misalnya `83,3% → 87,5%`, `35,7% → 32,8%`, `42,2 detik → 43,8 detik`, `3,8/7 → 4,0/7`, `SUS 77,5 → 77,8`, `skor 4,2 → skor 4,3`, `enam partisipan → delapan partisipan`, `Nabilansyah → Nabillansyah`. Angka baseline (`4,84`, `4,7`, `4,9`, `47,1%`, `98,7 detik`, dan sebagainya) **sengaja tidak disentuh** karena berasal dari `pengujianAwal.md` yang merupakan tes terpisah.

---

## 8. Batas klaim baru

Baris ini menggantikan bagian yang sama di `justifikasi-project-1-6.md`. Kalau ada yang mempertanyakan, jawab dengan batas ini.

| Hal | Batas yang benar | Cara menjawab |
|---|---|---|
| Jumlah partisipan | **8 (P1–P8)**, sudah lengkap | "Datanya sudah delapan, diambil pada 14 dan 21 Oktober 2026." |
| Komposisi segmen | **6 mahasiswa + 2 IRT + 0 remaja** | "Rencananya tiga IRT, tiga mahasiswa, dua remaja. Realisasinya tanpa remaja dan IRT hanya dua, jadi kami tidak membuat klaim soal segmen 16–18 tahun." |
| SUS | **77,8**, tiga partisipan di bawah 68 (P2, P6, P7) | "Naik tipis dari 77,5, tapi itu karena dua skor ekstrem baru. Yang benar-benar berubah: makin banyak yang di bawah 68." |
| Salah arti "kuota" | **7 dari 8 = 87,5%** | "Malah naik dari 83,3%. Hanya P3 yang benar, dan itu pun tidak stabil." |
| Konsekuensi pembatalan | **5 dari 8 = 62,5%** tidak tahu atau salah | "Ini temuan emergent yang makin berat. Kami tetap tidak menjadikannya opportunity sesuai D7, tapi kami angkat sebagai kritik desain lama." |
| Task booking | Skor **4,3**, success 87,5%, drop-off 12,5% | "Masih ada satu yang gagal karena dead-end prototipe. Angkanya tetap kami laporkan, tapi tidak kami pakai menyimpulkan alur pendaftaran buruk." |
| Task lihat kuota | Skor **turun ke 4,4**, misclick 32,8%, durasi 43,8 s | "Misclick-nya membaik dibanding baseline, tapi skornya turun. Kami laporkan keduanya, tidak memilih yang enak saja." |
| Data Maze vs kuesioner | Keduanya kini n=8 | "Sama-sama delapan, jadi persentasenya sebanding." |
| Transkrip | **6 berkas** (P1 dua, P3, P5, P6, P7, P8) | "P2 dan P4 hanya kuesioner. Kutipan mereka bukan hasil wawancara." |
| Data P5 acquiescence | Masih berlaku, P5 tetap satu-satunya | "Sudah kami cek untuk P7 dan P8, keduanya konsisten. Jadi catatannya tetap untuk P5." |

---

## 9. Yang TIDAK berubah — jangan ikut diubah

Supaya tidak ada yang "memperbaiki" hal yang justru sudah benar:

1. **Seluruh angka baseline** di `pengujianAwal.md`, `project1.md`, dan `project2.md` — 4,84/5, 4,7, 4,9, 47,1%, 98,7 detik, dan sebagainya. Itu berasal dari **tes yang berbeda** dan tidak tersentuh data baru.
2. **Arah Elevate dan tiga predisposition** — malah makin terkonfirmasi.
3. **Tiga opportunity (D15) dan tiga konsep C1–C3 (D16)** — buktinya makin kuat, tidak perlu ditambah atau dikurangi.
4. **PD1 sebagai guardrail**, bukan opportunity. Angkanya naik tipis dari 77,5 ke 77,8, tetapi sifatnya tetap pagar, bukan masalah.
5. **D7 secara formal** — tetap berlaku. Yang berubah hanya bobot buktinya, dan itu layak dibahas di rapat, bukan diubah sepihak.
6. **Format insight abduktif** ("Karena… kemungkinan… sebab…") dan pemetaan be/do/motor-goal — tidak disentuh, hanya angkanya yang diperbarui.
7. **Draf Concept Test Plan** di `draft/` — pekerjaan terpisah soal pengujian konsep lo-fi. Perubahan data ini **tidak mengubah rancangan itu** karena concept test memang tidak memakai metrik Maze dan SUS.

---

## 10. Langkah berikutnya

1. **Rapat singkat D17–D19** (± 30 menit), khususnya konfirmasi soal P7–P8 yang ternyata mahasiswa. Ini satu-satunya hal yang menahan penulisan keterbatasan riset.
2. **Anonimkan nama** di `temuan/P7.txt`, `temuan/P8.txt`, dan `Hasil Kuisioner.csv` (D19). Wajib sebelum dikumpulkan.
3. **Review silang** isi folder `perbaikan/`, khususnya `justifikasi-project-1-6.md` dan `jawaban-pertanyaan-monev.md` yang diganti massal — baca ulang untuk frasa kontekstual yang mungkin terasa janggal.
4. **Timpa file root** dengan isi folder ini setelah disetujui.
5. **Kerjakan sisa isu non-data** yang tercatat di kolom "Sisa pekerjaan" tabel bagian 7 (DP3.x di project5, tabrakan DP1.1, referensi project3, placeholder gambar, dan sebagainya).
6. **Concept test plan** lanjut lewat `draft/concept-test-plan-baru.md` — rencana survei termoderasi dengan GForm, sudah ada pula mockupnya di `simulasi-gform.html`.
