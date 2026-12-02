/**********************************************************************
 * GENERATOR GOOGLE FORM — CONCEPT TEST DANTA YOGA STUDIO (PROJECT 07)
 *
 * Mode: survei mandiri daring (unmoderated, self-administered).
 * Cara pakai:
 *   1. Buka https://script.google.com  ->  New project
 *   2. Hapus isi Code.gs, tempel seluruh file ini, Save (Ctrl+S)
 *   3. Isi GAMBAR di bawah dengan ID file Drive (opsional; kalau kosong,
 *      form tetap jadi dan gambar tinggal disisipkan manual)
 *   4. Pilih fungsi "buatFormConceptTest" -> Run -> izinkan akses
 *   5. Buka menu Executions / View logs untuk mengambil tautan form
 *
 * Nomor butir (b5, b11, ...) mengikuti penomoran project7.md supaya
 * rekap bisa dipetakan langsung ke tabel Parameter 1-5.
 **********************************************************************/

const KONFIG = {
  JUDUL: 'Concept Test - Danta Yoga Studio',

  DESKRIPSI: [
    'Pengujian konsep, bukan aplikasi jadi. Kami menilai idenya, bukan kerapihan gambarnya, dan bukan Anda yang dinilai.',
    'Tidak ada jawaban benar atau salah. Jawaban yang paling berguna adalah pendapat jujur Anda.',
    'Perkiraan waktu 20-25 menit. Anda boleh berhenti kapan saja; jawaban yang sudah terkirim tidak dapat diubah.',
    'Data dilaporkan dengan kode partisipan (bukan nama).'
  ].join('\n\n'),

  // true = judul butir diberi akhiran "(b11)" agar mudah dipetakan ke laporan.
  // false = bersih untuk partisipan. Pemetaan tetap dicetak di log.
  TAMPILKAN_NOMOR_BUTIR: false,

  // Butir pemeriksa perhatian di awal Bagian 5. Matikan bila dirasa mengganggu.
  ATTENTION_CHECK: true,

  // true  = kartu "sisa tempat" ditanyakan SEBELUM tiga kandidat istilah.
  // false = urutan sesuai project7.md (tiga kandidat dulu, sisa tempat terakhir).
  SISA_TEMPAT_DULU: false,

  // Target rekap per segmen (dipakai di pembuka, bukan validasi form).
  KUOTA_SEGMEN: '2-4 ibu rumah tangga, 6-8 mahasiswa, 2-4 remaja 16-18 tahun',

  // true = menambah butir "Sesi ini diisi bagaimana?" di Bagian 1 (tidak wajib).
  // Nyalakan kalau sebagian sesi didampingi fasilitator dan sebagian mandiri.
  TANYA_MODE_SESI: true
};

/* -------------------------------------------------------------------
 * STIMULUS: tempel ID file Google Drive di sini.
 * ID ada di URL file: https://drive.google.com/file/d/<ID>/view
 * Biarkan '' kalau belum siap -> form tetap dibuat, muncul penanda
 * [Sisipkan gambar: kunci] yang bisa Anda ganti manual di editor form.
 * ------------------------------------------------------------------- */
const GAMBAR = {
  st1_profil_lama: '',      // halaman Profil versi lama, kotak "Kuota : 0 Pertemuan"
  st3_sisa_pertemuan: '',   // kartu "Sisa Pertemuan: 6"
  st4_tiket_kelas: '',      // kartu "Tiket Kelas: 6"
  st5_kuota_booking: '',    // kartu "Kuota Booking Kelas: 6"
  st6_sisa_tempat: '',      // kartu "Sisa tempat: 16 orang"

  st7_concept_c1: '',       // concept board C1
  st8_concept_c2: '',       // concept board C2
  st9_concept_c3: '',       // concept board C3

  st11_letak_info: '',      // A/B chip vs kartu hero
  st12_penanda_tab: '',     // A/B pil vs garis bawah
  st13_susunan_tab: '',     // lima tab vs empat tab
  st14_tambahan_1: '',      // badge angka, ikon tanpa label
  st15_state_nol: '',       // layar saat sisa pertemuan 0
  st16_tambahan_2: '',      // deep link, tombol Top Up mengambang

  st17_bentuk_penjelasan: '', // A/B kalimat vs ikon tanya
  st18_isi_kartu: '',         // contoh angka, dua kolom, bar progres
  st19_cara_muncul: '',       // coach mark, Pusat Bantuan, microcopy

  st20_kekuatan_warna: '',    // A/B tiga tone vs datar
  st21_unsur_visual: '',      // ilustrasi, hierarki, empty state, badge
  st22_penyajian: '',         // accordion, CTA menempel
  st23_momen: '',             // loading, kartu hero, konfirmasi dampak
};

/* Panel yang diaktifkan. Hapus satu kunci di sini untuk memangkas
 * pertanyaan (disarankan bila ingin form lebih pendek). */
const PANEL_AKTIF = {
  c1: ['letak', 'penanda', 'susunan', 'tambahan1', 'state0', 'tambahan2'],
  c2: ['bentuk_penjelasan', 'isi_kartu', 'cara_muncul'],
  c3: ['kekuatan_warna', 'unsur', 'penyusunan', 'momen']
};

/* ===================================================================
 * JANGAN MENGUBAH APA PUN DI BAWAH INI
 * =================================================================== */

const LOG_ITEM = [];

function aktif(konsep, kunci) {
  const daftar = PANEL_AKTIF[konsep];
  if (!daftar) return false;
  return daftar.indexOf(kunci) !== -1;
}

function judul(nomor, teks) {
  return KONFIG.TAMPILKAN_NOMOR_BUTIR && nomor ? teks + ' (b' + nomor + ')' : teks;
}

function catat(nomor, teks) {
  LOG_ITEM.push('b' + nomor + '  |  ' + teks);
}

function bagian(form, judulBagian, bantuan) {
  const p = form.addPageBreakItem().setTitle(judulBagian);
  if (bantuan) p.setHelpText(bantuan);
  return p;
}

function gambar(form, kunci, lebar) {
  const id = GAMBAR[kunci];
  if (!id) {
    form.addSectionHeaderItem().setTitle('[Sisipkan gambar: ' + kunci + ']');
    return;
  }
  const blob = DriveApp.getFileById(id).getBlob();
  form.addImageItem()
    .setImage(blob)
    .setWidth(lebar || 480)
    .setAlignment(FormApp.Alignment.CENTER);
}

function isiTeks(form, nomor, teks, wajib, bantuan, pola) {
  const item = form.addTextItem().setTitle(judul(nomor, teks));
  if (bantuan) item.setHelpText(bantuan);
  if (pola) {
    item.setValidation(
      FormApp.createTextValidation()
        .requireTextMatchesPattern(pola)
        .setHelpText('Format: ' + pola)
        .build()
    );
  }
  item.setRequired(!!wajib);
  catat(nomor, teks);
  return item;
}

function isiParagraf(form, nomor, teks, wajib, bantuan) {
  const item = form.addParagraphTextItem().setTitle(judul(nomor, teks));
  if (bantuan) item.setHelpText(bantuan);
  item.setRequired(!!wajib);
  catat(nomor, teks);
  return item;
}

function isiPilihan(form, nomor, teks, opsi, wajib, bantuan) {
  const item = form.addMultipleChoiceItem()
    .setTitle(judul(nomor, teks))
    .setChoiceValues(opsi);
  if (bantuan) item.setHelpText(bantuan);
  item.setRequired(!!wajib);
  catat(nomor, teks);
  return item;
}

function isiGrid(form, nomor, teks, baris, kolom, wajib, bantuan) {
  const item = form.addCheckboxGridItem()
    .setTitle(judul(nomor, teks))
    .setRows(baris)
    .setColumns(kolom);
  if (bantuan) item.setHelpText(bantuan);
  item.setRequired(!!wajib);
  catat(nomor, teks);
  return item;
}

/* Grid pilihan tunggal; kalau API-nya tidak tersedia, jatuh ke scale item. */
function isiSkalaGrid(form, nomor, teks, baris, min, max, labelMin, labelMax, wajib) {
  const kolom = [];
  for (let i = min; i <= max; i++) kolom.push(String(i));

  if (typeof form.addMultipleChoiceGridItem === 'function') {
    const item = form.addMultipleChoiceGridItem()
      .setTitle(judul(nomor, teks))
      .setRows(baris)
      .setColumns(kolom)
      .setRequired(!!wajib);
    catat(nomor, teks);
    return item;
  }

  baris.forEach(function (b) {
    form.addScaleItem()
      .setTitle(b)
      .setBounds(min, max)
      .setLabels(labelMin, labelMax)
      .setRequired(!!wajib);
  });
  catat(nomor, teks + ' (dipecah per baris)');
  return null;
}

function buatFormConceptTest() {
  const form = FormApp.create(KONFIG.JUDUL)
    .setDescription(KONFIG.DESKRIPSI)
    .setCollectEmail(false)
    .setLimitOneResponsePerUser(false)
    .setProgressBar(true)
    .setConfirmationMessage(
      'Terima kasih. Jawaban Anda tersimpan dan akan dipakai untuk menentukan konsep mana yang dilanjutkan ke prototipe.'
    );

  /* ---------------- BAGIAN 1: persetujuan & data ---------------- */
  form.addSectionHeaderItem().setTitle('Bagian 1 dari 8 - Persetujuan');

  isiPilihan(form, 1,
    'Saya sudah membaca penjelasan di atas, bersedia menjadi partisipan, dan setuju jawaban saya dipakai untuk tugas kuliah ini.',
    ['Ya, saya bersedia', 'Tidak bersedia'], true,
    'Kalau Anda memilih "Tidak bersedia", cukup tutup halaman ini. Tidak ada data yang tersimpan.');

  isiTeks(form, 2, 'Kode partisipan Anda',
    true,
    'Kode diberikan oleh tim lewat pesan pribadi, misalnya P001. Jangan menulis nama.', '^P[0-9]{3}$');

  isiPilihan(form, 3, 'Anda termasuk kelompok mana?',
    ['Ibu rumah tangga, 30-50 tahun', 'Mahasiswa, 18-23 tahun', 'Remaja, 16-18 tahun'], true);

  isiPilihan(form, 4, 'Apakah Anda pernah memakai aplikasi Danta Yoga?',
    ['Belum pernah', 'Pernah'], true);

  if (KONFIG.TANYA_MODE_SESI) {
    isiPilihan(form, 'M',
      '[Diisi tim, boleh dilewati] Sesi ini diisi bagaimana?',
      ['Diisi sendiri oleh partisipan',
       'Didampingi fasilitator (pertanyaan dibacakan, jawaban diketikkan apa adanya)',
       'Lainnya'],
      false,
      'Boleh dilewati kalau Anda mengisi sendiri tanpa pendamping. Fasilitator tidak boleh menjelaskan arti istilah di Bagian 2.');
  }

  /* ---------------- BAGIAN 2: pemahaman istilah ---------------- */
  bagian(form, 'Bagian 2 dari 8 - Arti beberapa tulisan',
    'Di bagian ini Anda akan melihat lima tulisan pendek. Untuk masing-masing, tulis isinya menurut Anda sendiri. ' +
    'Belum ada penjelasan apa pun di halaman ini dan itu memang disengaja. Kalau belum yakin, tulis apa adanya, ' +
    'contoh: "belum yakin". Jangan kembali ke halaman sebelumnya setelah membuka bagian ini.');

  gambar(form, 'st1_profil_lama');
  isiParagraf(form, 5,
    'Menurut Anda, "kuota" pada tulisan itu isinya apa?',
    true, 'Tulis dengan kata-kata sendiri, satu atau dua kalimat cukup.');

  if (!KONFIG.SISA_TEMPAT_DULU) {
    gambar(form, 'st3_sisa_pertemuan');
    isiParagraf(form, 6,
      'Kalau Anda melihat tulisan ini di aplikasi, kira-kira isinya apa?',
      true, 'Jawab dengan kata-kata sendiri.');

    gambar(form, 'st4_tiket_kelas');
    isiParagraf(form, 7, 'Kalau yang ini, kira-kira isinya apa?', true, 'Jawab dengan kata-kata sendiri.');

    gambar(form, 'st5_kuota_booking');
    isiParagraf(form, 8, 'Kalau yang ini, kira-kira isinya apa?', true, 'Jawab dengan kata-kata sendiri.');

    gambar(form, 'st6_sisa_tempat');
    isiParagraf(form, 9, 'Kalau yang ini, isinya apa? Apa bedanya dengan tulisan-tulisan tadi?', true);
  } else {
    gambar(form, 'st6_sisa_tempat');
    isiParagraf(form, 9, 'Kalau yang ini, isinya apa?', true, 'Jawab dengan kata-kata sendiri.');

    gambar(form, 'st3_sisa_pertemuan');
    isiParagraf(form, 6, 'Kalau Anda melihat tulisan ini di aplikasi, kira-kira isinya apa?', true);

    gambar(form, 'st4_tiket_kelas');
    isiParagraf(form, 7, 'Kalau yang ini, kira-kira isinya apa?', true);

    gambar(form, 'st5_kuota_booking');
    isiParagraf(form, 8, 'Kalau yang ini, kira-kira isinya apa?', true);
  }

  /* ---------------- BAGIAN 3: pilih istilah ---------------- */
  bagian(form, 'Bagian 3 dari 8 - Pilih yang paling jelas',
    'Sekarang ketiga istilah boleh Anda lihat berdampingan. Pilih berdasarkan yang paling mudah Anda pahami, bukan yang paling Anda sukai.');

  isiPilihan(form, 10, 'Dari tiga istilah tadi, mana yang paling jelas menurut Anda?',
    ['Sisa Pertemuan', 'Tiket Kelas', 'Kuota Booking Kelas'], true);

  isiParagraf(form, 10.1, 'Kenapa yang itu yang paling jelas?', false, 'Satu kalimat cukup.');

  /* ---------------- BAGIAN 4: penjelasan konsep ---------------- */
  bagian(form, 'Bagian 4 dari 8 - Penjelasan tiga ide yang diuji',
    'Mulai di sini kami boleh menjelaskan. Bacalah dulu tiga ide berikut sebelum menilai; istilah yang dipakai di dalamnya ' +
    'adalah istilah kerja tim, belum tentu istilah final.');

  form.addSectionHeaderItem()
    .setTitle('C1 - Empat Tab, Satu Jalur')
    .setHelpText(
      'Navigasi bawah dengan empat tab: Beranda, Kelas, Jadwal Saya, dan Profil, sehingga hanya ada satu jalur menuju tiap halaman. ' +
      'Kartu sisa pertemuan selalu terlihat di Beranda dan Top Up hanya ada di dalam kartu itu. ' +
      'Riwayat top-up menjadi pintasan di halaman Jadwal Saya, bukan menu terpisah.'
    );
  gambar(form, 'st7_concept_c1');

  form.addSectionHeaderItem()
    .setTitle('C2 - Sisa Pertemuan, Dijelaskan di Tempat')
    .setHelpText(
      'Istilah jatah kelas selalu tampil bersama satu kalimat penjelas dan contoh angka, misalnya "6 pertemuan, artinya bisa ikut 6 kelas". ' +
      'Istilah ini dipisahkan tegas dari "sisa tempat", yaitu jumlah kursi yang masih kosong di satu kelas. ' +
      'Kalimat penjelas yang sama dipakai di Pusat Bantuan dan Notifikasi.'
    );
  gambar(form, 'st8_concept_c2');

  form.addSectionHeaderItem()
    .setTitle('C3 - Pink Bertingkat')
    .setHelpText(
      'Pink tetap warna utama, tetapi dipakai dalam tiga tingkat (muda, sedang, tua) supaya halaman punya kedalaman. ' +
      'Hierarki tulisan tiga tingkat, ilustrasi garis, latar bertekstur halus, dan gerak ringan setelah mendaftar atau top-up. ' +
      'Kontras teks dijaga minimal 4,5:1.'
    );
  gambar(form, 'st9_concept_c3');

  isiParagraf(form, 'P',
    'Ada bagian dari tiga ide di atas yang belum jelas atau terasa aneh? (boleh dikosongkan)',
    false, 'Jawaban Anda di sini tidak dinilai; gunanya hanya menandai bagian yang perlu diperjelas.');

  /* ---------------- BAGIAN 5: panel C1 ---------------- */
  bagian(form, 'Bagian 5 dari 8 - Layar Beranda dan navigasi',
    'Untuk setiap pasangan, pilih yang menurut Anda lebih jelas. Tidak ada jawaban benar; kami hanya ingin tahu mana yang lebih cepat terbaca.');

  if (KONFIG.ATTENTION_CHECK) {
    isiPilihan(form, 'A',
      'Pemeriksa perhatian: untuk memastikan halaman ini terbaca, pilih "Ragu-ragu" pada pilihan di bawah.',
      ['Setuju', 'Ragu-ragu', 'Tidak setuju'], true);
  }

  if (aktif('c1', 'letak')) {
    gambar(form, 'st11_letak_info');
    isiPilihan(form, 11,
      'Anda baru membuka aplikasi dan ingin tahu sisa pertemuan Anda. Dari dua tampilan ini, mana yang lebih cepat membuat Anda menemukannya?',
      ['Kiri - informasi kecil di bagian atas (chip)', 'Kanan - informasi besar di dalam kartu'], true);
    isiParagraf(form, 11.1, 'Kenapa?', false, 'Satu kalimat cukup.');
  }

  if (aktif('c1', 'penanda')) {
    gambar(form, 'st12_penanda_tab');
    isiPilihan(form, 12,
      'Penanda mana yang lebih cepat Anda sadari sebagai "halaman yang sedang saya buka"?',
      ['Kiri - pil pink', 'Kanan - garis bawah'], true);
    isiParagraf(form, 12.1, 'Kenapa?', false);
  }

  if (aktif('c1', 'susunan')) {
    gambar(form, 'st13_susunan_tab');
    isiPilihan(form, 13, 'Menurut Anda mana yang lebih enak dipakai sehari-hari?',
      ['Lima tab, Riwayat punya tab sendiri',
       'Empat tab, Jadwal di posisi kedua (Beranda, Jadwal, Kelas, Profil)',
       'Empat tab, Jadwal di posisi ketiga (Beranda, Kelas, Jadwal, Profil)'], true);
    isiParagraf(form, 13.1, 'Kenapa?', false);
  }

  if (aktif('c1', 'tambahan1')) {
    gambar(form, 'st14_tambahan_1');
    isiGrid(form, 14, 'Dua usulan kecil. Untuk masing-masing, pilih perlu atau tidak perlu.',
      ['Angka sisa pertemuan ditempel di tab Profil',
       'Tab hanya berisi ikon, tanpa tulisan'],
      ['Perlu', 'Tidak perlu'], true);
  }

  if (aktif('c1', 'state0')) {
    gambar(form, 'st15_state_nol');
    isiParagraf(form, 15,
      'Bayangkan sisa pertemuan Anda tinggal 0. Menurut Anda, apa yang seharusnya terlihat di layar?',
      true, 'Sebutkan apa yang Anda harapkan muncul: peringatan, tombol, penjelasan aturan, atau lainnya.');
  }

  if (aktif('c1', 'tambahan2')) {
    gambar(form, 'st16_tambahan_2');
    isiGrid(form, 16, 'Dua usulan lagi, perlu atau tidak perlu.',
      ['Dibuka dari notifikasi, halaman yang dituju langsung ditandai aktif',
       'Tombol Top Up mengambang di atas navigasi'],
      ['Perlu', 'Tidak perlu'], true);
  }

  /* ---------------- BAGIAN 6: panel C2 ---------------- */
  bagian(form, 'Bagian 6 dari 8 - Cara menjelaskan jatah kelas',
    'Bagian ini soal bentuk penjelasan, bukan pilihan kata istilahnya.');

  if (aktif('c2', 'bentuk_penjelasan')) {
    gambar(form, 'st17_bentuk_penjelasan');
    isiPilihan(form, 17, 'Penjelasan mana yang lebih membantu?',
      ['Kiri - satu kalimat langsung di kartu',
       'Kanan - ikon tanya, dibuka kalau perlu',
       'Keduanya - kalimat pendek, ikon tanya untuk rincian'], true);
    isiParagraf(form, 17.1, 'Kenapa?', false);
  }

  if (aktif('c2', 'isi_kartu')) {
    gambar(form, 'st18_isi_kartu');
    isiGrid(form, 18, 'Untuk masing-masing, perlu atau tidak perlu.',
      ['Contoh angka langsung di kartu ("6 pertemuan, artinya bisa ikut 6 kelas")',
       'Milik Anda dan punya kelas dibuat dua kolom berdampingan',
       'Bar progres pemakaian pertemuan'],
      ['Perlu', 'Tidak perlu'], true);
  }

  if (aktif('c2', 'cara_muncul')) {
    gambar(form, 'st19_cara_muncul');
    isiGrid(form, 19, 'Perlu atau tidak perlu.',
      ['Petunjuk sekali muncul di kunjungan pertama, lalu hilang',
       'Aturan ditulis tiga poin pendek di Pusat Bantuan',
       'Setelah daftar atau batal muncul "1 pertemuan terpakai, sisa 7"'],
      ['Perlu', 'Tidak perlu'], true);
  }

  /* ---------------- BAGIAN 7: panel C3 ---------------- */
  bagian(form, 'Bagian 7 dari 8 - Tampilan dan umpan balik',
    'Bagian ini soal kesan tampilan dan pesan yang muncul setelah transaksi.');

  if (aktif('c3', 'kekuatan_warna')) {
    gambar(form, 'st20_kekuatan_warna');
    isiPilihan(form, 20, 'Tampilan mana yang lebih enak dilihat?',
      ['Kiri - datar, satu warna', 'Kanan - bertingkat, ada variasi pink'], true);
    isiParagraf(form, 20.1, 'Kenapa?', false);
  }

  if (aktif('c3', 'unsur')) {
    gambar(form, 'st21_unsur_visual');
    isiGrid(form, 21, 'Perlu atau tidak perlu.',
      ['Ilustrasi di kartu kelas',
       'Hierarki tulisan tiga tingkat (judul besar, keterangan kecil)',
       'Gambar di halaman kosong, misalnya saat jadwal masih kosong',
       'Badge "sisa tempat" dengan warna menonjol'],
      ['Perlu', 'Tidak perlu'], true);
  }

  if (aktif('c3', 'penyusunan')) {
    gambar(form, 'st22_penyajian');
    isiGrid(form, 22, 'Perlu atau tidak perlu.',
      ['Ketentuan panjang diringkas, sisanya bisa dibuka',
       'Tombol Daftar selalu terlihat di bawah layar'],
      ['Perlu', 'Tidak perlu'], true);
  }

  if (aktif('c3', 'momen')) {
    gambar(form, 'st23_momen');
    isiGrid(form, 23, 'Perlu atau tidak perlu.',
      ['Tombol berubah menjadi "memproses..." saat pembayaran',
       'Kartu sisa pertemuan dibuat paling besar di halaman',
       'Pesan berhasil disertai dampak ke sisa pertemuan'],
      ['Perlu', 'Tidak perlu'], true);
  }

  /* ---------------- BAGIAN 8: penilaian tiga konsep ---------------- */
  bagian(form, 'Bagian 8 dari 8 - Penilaian dan penutup',
    'Terakhir, beri nilai untuk ketiga ide tadi. Skala 1 = sangat tidak setuju, 5 = sangat setuju.');

  const dimensi = ['Menarik bagi saya', 'Menjawab masalah saya', 'Masuk akal dan bisa dipercaya', 'Berbeda dari aplikasi lain'];
  const konsep = [
    { kode: 'C1', nama: 'C1 - Empat Tab, Satu Jalur', nomor: 24 },
    { kode: 'C2', nama: 'C2 - Sisa Pertemuan, Dijelaskan di Tempat', nomor: 26 },
    { kode: 'C3', nama: 'C3 - Pink Bertingkat', nomor: 28 }
  ];

  konsep.forEach(function (k) {
    form.addSectionHeaderItem().setTitle(k.nama);
    isiSkalaGrid(form, k.nomor, 'Beri nilai 1 sampai 5 untuk ' + k.nama,
      dimensi, 1, 5, 'Sangat tidak setuju', 'Sangat setuju', true);
    isiPilihan(form, k.nomor + 1, 'Kalau ide ini jadi, pasti akan Anda pakai?',
      ['Ya', 'Ragu', 'Tidak'], true);
  });

  isiParagraf(form, 30,
    'Dari tiga ide tadi: mana yang paling menarik, mana yang paling membingungkan, dan apa yang kurang? Sebutkan kodenya (C1, C2, atau C3).',
    true);

  form.addSectionHeaderItem().setTitle('Kesan tampilan');
  isiSkalaGrid(form, 31,
    'Untuk tiap pasangan kata, pilih angka yang paling sesuai dengan kesan Anda pada tampilan kanan (C3). 1 = kata kiri, 7 = kata kanan.',
    ['Membosankan - menarik', 'Polos - berwarna', 'Kuno - modern', 'Biasa saja - inovatif', 'Berantakan - rapi'],
    1, 7, 'Kata kiri', 'Kata kanan', true);

  isiParagraf(form, 32,
    'Dari tampilan sebelum ke sesudah, apa saja yang berubah menurut Anda, dan mana yang lebih baik?',
    true, 'Kalau Anda belum pernah memakai aplikasi ini, tulis kesan pertama Anda saja.');

  isiParagraf(form, 33, 'Dari tiga ide tadi, mana yang paling membantu Anda? Kenapa?', false);
  isiParagraf(form, 34, 'Ada yang membuat bingung, janggal, atau terlalu ramai?', false);
  isiParagraf(form, 35,
    'Kalau aplikasinya nanti jadi seperti ini, mau Anda pakai? Apa yang membuat mau atau tidak mau?', false);

  try {
    form.addFileUploadItem()
      .setTitle('(Opsional) Voice note: kalau lebih nyaman menjawab lisan, unggah rekaman 1-2 menit di sini.')
      .setHelpText('Maksimal 10 MB. Format mp3/m4a/wav.')
      .setRequired(false);
    catat('V', 'Unggah voice note (opsional)');
  } catch (e) {
    form.addParagraphTextItem()
      .setTitle('(Opsional) Kalau lebih nyaman menjawab lisan, kirim voice note ke nomor WhatsApp tim setelah mengirim form ini.')
      .setRequired(false);
    catat('V', 'Voice note via WhatsApp (file upload tidak tersedia)');
  }

  /* ---------------- keluaran ---------------- */
  Logger.log('=== FORM SELESAI ===');
  Logger.log('Edit  : ' + form.getEditUrl());
  Logger.log('Isi   : ' + form.getPublishedUrl());
  Logger.log('');
  Logger.log('=== PEMETAAN BUTIR -> ITEM FORM (untuk tabel Parameter 1-5) ===');
  LOG_ITEM.forEach(function (baris) { Logger.log(baris); });
  Logger.log('');
  Logger.log('Kuota segmen yang direncanakan: ' + KONFIG.KUOTA_SEGMEN);
  Logger.log('Gambar yang belum disisipkan: ' + Object.keys(GAMBAR).filter(function (k) { return !GAMBAR[k]; }).join(', '));

  return form;
}

/* Pintu masuk. Jalankan fungsi ini, bukan fungsi pembantu di atas. */
function main() {
  return buatFormConceptTest();
}
