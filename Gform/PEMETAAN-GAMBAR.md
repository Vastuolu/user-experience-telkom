# Pemetaan Gambar Stimulus ke Placeholder `Code.gs`

> **Status (18 November 2026): seluruh 21 gambar stimulus sudah dibuat dan tersimpan di `Gform/stimulus/`.** Tiap berkas dinamai persis dengan kuncinya di objek `GAMBAR` (mis. `st1_profil_lama.png` untuk kunci `st1_profil_lama`), sehingga tinggal diunggah ke Google Drive lalu ID-nya ditempel ke `Code.gs`.
>
> Cara mengisi objek `GAMBAR`: unggah satu berkas dari `Gform/stimulus/` ke Drive, buka `https://drive.google.com/file/d/<ID>/view` untuk mengambil ID-nya, lalu tempel ke kunci yang sama di `Code.gs`. Kunci yang dibiarkan kosong akan tampil sebagai penanda `[Sisipkan gambar: <kunci>]` di form dan bisa diganti manual lewat editor form (Insert, lalu Image).

---

## 1. Tabel pemetaan 21 kunci

Kolom "Berkas di `Gform/stimulus/`" adalah nama file yang sudah jadi. Kolom "Asal bahan" menjelaskan dari mana file itu dibuat, untuk dokumentasi dan kalau perlu digambar ulang.

| Kunci di `GAMBAR` | Butir | Isi | Berkas di `Gform/stimulus/` | Asal bahan |
|---|---|---|---|---|
| `st1_profil_lama` | 5 | Halaman Profil versi lama, kotak "Kuota : 0 Pertemuan" | `st1_profil_lama.png` | Salin `gambar/versi-lama/profil.png` |
| `st3_sisa_pertemuan` | 6 | Kartu "Sisa Pertemuan: 6" bersih (tanpa baris penjelasan) | `st3_sisa_pertemuan.png` | Digambar: kartu blush, label marun, angka 6 + satuan "pertemuan" |
| `st4_tiket_kelas` | 7 | Kartu "Tiket Kelas: 6" bersih | `st4_tiket_kelas.png` | Digambar, pola sama, satuan "tiket" |
| `st5_kuota_booking` | 8 | Kartu "Kuota Booking Kelas: 6" bersih | `st5_kuota_booking.png` | Digambar, pola sama, satuan "booking" |
| `st6_sisa_tempat` | 9 | Kartu "Sisa tempat: 16 orang" (kartu pembanding kapasitas kelas) | `st6_sisa_tempat.png` | Digambar, pola sama, satuan "orang" |
| `st7_concept_c1` | pengantar C1 | Sketsa konsep C1 "Empat Tab, Satu Jalur" | `st7_concept_c1.png` | Salin `gambar/project6_concept_01.png` |
| `st8_concept_c2` | pengantar C2 | Sketsa konsep C2 "Sisa Pertemuan, Dijelaskan di Tempat" | `st8_concept_c2.png` | Salin `gambar/project6_concept_04.png` |
| `st9_concept_c3` | pengantar C3 | Sketsa konsep C3 "Pink Bertingkat" | `st9_concept_c3.png` | Salin `gambar/project6_concept_08.png` |
| `st11_letak_info` | 11 | A/B: chip kecil vs kartu hero (tanpa caption, label Kiri/Kanan) | `st11_letak_info.png` | Gabungan `variasi/c1/v1.png` + `c1/v2.png`, caption dipotong |
| `st12_penanda_tab` | 12 | A/B: pil pink vs garis bawah (label Kiri/Kanan) | `st12_penanda_tab.png` | Digambar ulang: wireframe ponsel utuh, tab aktif kiri memakai pil, kanan memakai garis bawah |
| `st13_susunan_tab` | 13 | Tiga kolom: lima tab, Jadwal posisi 2, Jadwal posisi 3 | `st13_susunan_tab.png` | Digambar ulang: nav bar tiap kolom sesuai label (5 tab / 4 tab posisi 2 / 4 tab posisi 3) |
| `st14_tambahan_1` | 14 | Grid: badge angka + ikon tanpa label | `st14_tambahan_1.png` | Gabungan `c1/v4.png` + `c1/v7.png` |
| `st15_state_nol` | 15 | Layar saat sisa pertemuan 0 | `st15_state_nol.png` | Salin `c1/v8.png` |
| `st16_tambahan_2` | 16 | Grid: deep link + Top Up mengambang | `st16_tambahan_2.png` | Gabungan `c1/v9.png` + `c1/v10.png` |
| `st17_bentuk_penjelasan` | 17 | A/B: kalimat di kartu vs ikon tanya (tanpa caption) | `st17_bentuk_penjelasan.png` | Gabungan `c2/v3.png` + `c2/v4.png` |
| `st18_isi_kartu` | 18 | Grid 3 kolom: contoh angka, dua kolom, bar progres | `st18_isi_kartu.png` | Gabungan `c2/v5.png` + `v6.png` + `v7.png` |
| `st19_cara_muncul` | 19 | Grid 3 kolom: coach mark, Pusat Bantuan, microcopy | `st19_cara_muncul.png` | Gabungan `c2/v8.png` + `v9.png` + `v10.png` |
| `st20_kekuatan_warna` | 20 | A/B: datar satu tone vs bertingkat | `st20_kekuatan_warna.png` | Digambar ulang: kiri semua blush tanpa variasi, kanan kartu putih + hero blush + nav rose |
| `st21_unsur_visual` | 21 | Grid 4 kolom: ilustrasi, hierarki, empty state, badge | `st21_unsur_visual.png` | Gabungan `c3/v2.png` + `v3.png` + `v5.png` + `v9.png` |
| `st22_penyajian` | 22 | Grid: accordion + CTA menempel | `st22_penyajian.png` | Gabungan `c3/v4.png` + `c3/v10.png` |
| `st23_momen` | 23 | Grid 3 kolom: loading, kartu hero, konfirmasi | `st23_momen.png` | Gabungan `c3/v6.png` + `v7.png` + `v8.png` |

---

## 2. Aturan gabungan dan caption

Fungsi `gambar()` menyisipkan satu gambar per kunci. Karena itu panel yang diuji bersama sudah digabung jadi satu berkas. Dua aturan yang diterapkan:

**A/B (st11, st12, st17, st20): caption asli dipotong.** Partisipan hanya melihat label "Kiri" dan "Kanan" plus visual. Kalau caption ikut tampil ("Chip pindah ke dalam kartu hero"), jawaban langsung terbantu dari teks, bukan dari pengamatan visual.

**Grid multi-panel (st13, st14, st16, st18, st19, st21, st22, st23): caption asli dipertahankan.** Di grid "perlu atau tidak perlu", caption membantu partisipan tahu apa yang dinilai. Label kecil ditambahkan di atas tiap panel (mis. "v5 Contoh angka", "v6 Dua kolom") dan urutannya sama dengan baris pada grid.

**Empat kartu istilah (st3 sampai st6) tanpa baris penjelasan.** Hanya label dan angka. Baris penjelas seperti "1 kelas = 1 tiket" atau "6 pertemuan = bisa ikut 6 kelas" sengaja tidak disertakan karena akan membocorkan jawaban micro-check butir 5 sampai 9. Bahan panel `variasi/c2/v1-v3` tidak dipakai untuk kartu ini karena sudah memuat baris penjelas.

**Satuan yang membedakan.** st3 memakai "pertemuan", st4 "tiket", st5 "booking", dan st6 "orang". Perbedaan satuan ini yang sedang diuji: apakah partisipan cukup dari kata "orang" untuk memahami bahwa st6 berbicara soal kursi kelas, bukan jatah pribadi.

---

## 3. Catatan tambahan

**`st2` dan `st10` tidak ada, dan itu memang begitu.** Objek `GAMBAR` melompat dari `st1` ke `st3`, dan dari `st9` ke `st11`. Butir 31 (semantic differential, bagian "Kesan tampilan") dibangun dengan `isiSkalaGrid` tanpa `gambar()`, jadi butir itu tidak menampilkan gambar pembanding gaya lama versus C3. Padahal butir 31 dan 32 meminta perbandingan "tampilan kanan (C3)" dan "sebelum ke sesudah". Kalau ingin partisipan melihat pembandingnya, tambahkan dua kunci gambar di `Code.gs` (mis. `st2_gaya_lama` dari `gambar/versi-lama/homepage.png` dan `st10_gaya_sesudah` dari `variasi/c3/v1.png`), lalu sisipkan sebelum butir 31 dengan `gambar(form, 'st2_gaya_lama')` dan `gambar(form, 'st10_gaya_sesudah')`. Ini pilihan, bukan keharusan.

**Lebar gambar.** Semua `gambar()` dipanggil tanpa argumen `lebar`, jadi memakai default 480 px. Gambar gabungan 3 atau 4 kolom (st13, st18, st19, st21, st23) sudah berukuran lebar 685 sampai 918 px dan akan dikecilkan Google Form ke 480 px. Kalau panelnya terasa kekecilan di ponsel, ubah pemanggilannya menjadi `gambar(form, 'st21_unsur_visual', 720)`.

**Butir yang tidak butuh gambar.** Butir 1 sampai 4 (administrasi), butir 10 dan 10.1 (pilih istilah), butir `A` (pemeriksa perhatian), butir `M` (mode pengisian), butir `P` (keluhan konsep), butir 24 sampai 30 (penilaian dan perbandingan), butir 31 sampai 35 (kesan dan penutup), serta butir `V` (voice note).

**Alur pengisian cepat.** Unggah 21 berkas dari `Gform/stimulus/` ke satu folder Drive, lalu isi objek `GAMBAR` di `Code.gs` dari atas ke bawah mengikuti nama berkas pada tabel bagian 1 (tambahkan `.png` pada kuncinya). Jalankan `main`, dan periksa Execution log: baris "Gambar yang belum disisipkan" harus kosong.
