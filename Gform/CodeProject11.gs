/**********************************************************************
 * GENERATOR GOOGLE FORM - USABILITY TESTING PROTOTYPE DANTA YOGA (PROJECT 11)
 * VERSI 2 - tanpa grid pilihan, memakai pilihan tunggal per layar
 *
 * Skrip membuat dua form.
 *   1. Form utama berisi identitas, SUS, semantic differential, pemahaman
 *      istilah, dan pertanyaan terbuka.
 *   2. Form Sesi Banding Desain berisi perbandingan desain lama dan baru.
 *
 * Isi form utama mengikuti instrumen baseline Project 03 versi 8 partisipan.
 * Form Sesi Banding Desain diisi terpisah setelah form utama dikirim agar
 * skor utama sudah terkunci.
 *
 * Cara pakai:
 *   1. Buka https://script.google.com lalu pilih New project.
 *   2. Hapus isi Code.gs, tempel seluruh file ini, lalu Save.
 *   3. Pilih fungsi main di dropdown, klik Run, dan berikan izin.
 *   4. Buka Execution log untuk mengambil tautan Edit dan Isi.
 **********************************************************************/

const KONFIG = {
  JUDUL_UTAMA: 'Usability Testing Prototype - Danta Yoga Studio (Project 11)',
  JUDUL_BANDING: 'Sesi Banding Desain - Danta Yoga Studio (Project 11)',

  DESKRIPSI_UTAMA: [
    'Kuesioner ini diisi setelah Anda menyelesaikan task T1-T6 pada prototype Danta Yoga.',
    'Tidak ada jawaban benar atau salah. Jawab sesuai pengalaman Anda sendiri tanpa berdiskusi dengan fasilitator.',
    'Bagian utama berisi penilaian pengalaman, pemahaman istilah, dan pertanyaan terbuka.',
    'Data dilaporkan memakai kode partisipan, bukan nama.'
  ].join('\n\n'),

  DESKRIPSI_BANDING: [
    'Form ini diisi setelah form utama Project 11 selesai dikirim dan skor utama terkunci.',
    'Fasilitator sudah menampilkan beranda lama, lalu lima pasang layar desain lama dan prototype baru.',
    'Jawab sesuai kesan Anda saat membandingkan kedua desain. Data dilaporkan memakai kode partisipan, bukan nama.'
  ].join('\n\n'),

  // Batasi kode partisipan menjadi P diikuti 1 sampai 3 angka, misalnya P011 atau P1.
  POLA_KODE: '^P[0-9]{1,3}$',

  // true membuat Form Sesi Banding Desain sebagai form terpisah.
  BUAT_FORM_BANDING: true
};

let LOG_ITEM = [];

function catat(kode, teks) {
  LOG_ITEM.push(kode + ' | ' + teks);
}

function bagianPertama(form, judul, bantuan) {
  const item = form.addSectionHeaderItem().setTitle(judul);
  if (bantuan) item.setHelpText(bantuan);
  return item;
}

function bagian(form, judul, bantuan) {
  const item = form.addPageBreakItem().setTitle(judul);
  if (bantuan) item.setHelpText(bantuan);
  return item;
}

function isiTeks(form, kode, teks, wajib, bantuan, pola) {
  const item = form.addTextItem().setTitle(teks);
  if (bantuan) item.setHelpText(bantuan);
  if (pola) {
    item.setValidation(
      FormApp.createTextValidation()
        .requireTextMatchesPattern(pola)
        .setHelpText('Format kode partisipan adalah P diikuti 1 sampai 3 angka, misalnya P011.')
        .build()
    );
  }
  item.setRequired(!!wajib);
  catat(kode, teks);
  return item;
}

function isiParagraf(form, kode, teks, wajib, bantuan) {
  const item = form.addParagraphTextItem().setTitle(teks);
  if (bantuan) item.setHelpText(bantuan);
  item.setRequired(!!wajib);
  catat(kode, teks);
  return item;
}

function isiPilihan(form, kode, teks, opsi, wajib, bantuan) {
  const item = form.addMultipleChoiceItem()
    .setTitle(teks)
    .setChoiceValues(opsi);
  if (bantuan) item.setHelpText(bantuan);
  item.setRequired(!!wajib);
  catat(kode, teks);
  return item;
}

function isiSkala(form, kode, teks, min, max, labelMin, labelMax, wajib, bantuan) {
  const item = form.addScaleItem()
    .setTitle(teks)
    .setBounds(min, max)
    .setLabels(labelMin, labelMax);
  if (bantuan) item.setHelpText(bantuan);
  item.setRequired(!!wajib);
  catat(kode, teks + ' (' + min + '-' + max + ')');
  return item;
}

function buatFormProject11() {
  LOG_ITEM = [];

  const form = FormApp.create(KONFIG.JUDUL_UTAMA)
    .setDescription(KONFIG.DESKRIPSI_UTAMA)
    .setCollectEmail(false)
    .setLimitOneResponsePerUser(false)
    .setProgressBar(true)
    .setConfirmationMessage(
      'Terima kasih. Jawaban utama Anda sudah tersimpan. Fasilitator akan memandu langkah berikutnya.'
    );

  /* ---------------- BAGIAN 1: identitas dan persetujuan ---------------- */
  bagianPertama(
    form,
    'Bagian 1 - Identitas dan persetujuan',
    'Isi kode partisipan yang diberikan fasilitator. Jangan menulis nama asli.'
  );

  isiPilihan(
    form,
    'P1',
    'Saya sudah membaca penjelasan, bersedia menjadi partisipan, dan setuju jawaban saya dipakai untuk evaluasi prototype ini.',
    ['Ya, saya bersedia', 'Tidak bersedia'],
    true,
    'Jika Anda memilih Tidak bersedia, cukup tutup halaman ini.'
  );

  isiTeks(
    form,
    'P2',
    'Kode partisipan',
    true,
    'Contoh P011 atau P1. Kode diberikan fasilitator lewat pesan pribadi.',
    KONFIG.POLA_KODE
  );

  isiPilihan(
    form,
    'P3',
    'Anda termasuk kelompok mana?',
    ['Mahasiswa, 18-23 tahun', 'Ibu rumah tangga, 30-50 tahun'],
    true
  );

  isiPilihan(
    form,
    'P4',
    'Apakah Anda pernah memakai aplikasi Danta Yoga versi lama?',
    ['Belum pernah', 'Pernah'],
    true,
    'Status familiaritas dipakai sebagai informasi sampel, bukan sebagai penilaian benar atau salah.'
  );

  /* ---------------- BAGIAN 2: SUS ---------------- */
  bagian(
    form,
    'Bagian 2 - Penilaian pengalaman (SUS)',
    'Beri nilai 1 sampai 5 untuk tiap pernyataan. 1 = sangat tidak setuju, 5 = sangat setuju. Jawab berdasarkan pengalaman Anda setelah mencoba prototype.'
  );

  const sus = [
    ['SUS1', 'Saya rasa saya akan sering menggunakan aplikasi ini.'],
    ['SUS2', 'Saya merasa aplikasi ini terlalu rumit tanpa perlu.'],
    ['SUS3', 'Saya merasa aplikasi ini mudah digunakan.'],
    ['SUS4', 'Saya rasa saya membutuhkan bantuan orang yang paham teknis untuk bisa memakai aplikasi ini.'],
    ['SUS5', 'Saya merasa berbagai fitur dalam aplikasi ini terpadu dengan baik.'],
    ['SUS6', 'Saya merasa ada terlalu banyak ketidakkonsistenan dalam aplikasi ini.'],
    ['SUS7', 'Saya membayangkan kebanyakan orang akan cepat belajar memakai aplikasi ini.'],
    ['SUS8', 'Saya merasa aplikasi ini sangat merepotkan untuk digunakan.'],
    ['SUS9', 'Saya merasa sangat percaya diri saat memakai aplikasi ini.'],
    ['SUS10', 'Saya perlu mempelajari banyak hal sebelum bisa mulai memakai aplikasi ini.']
  ];

  sus.forEach(function (butir) {
    isiSkala(
      form,
      butir[0],
      butir[1],
      1,
      5,
      'Sangat tidak setuju',
      'Sangat setuju',
      true
    );
  });

  /* ---------------- BAGIAN 3: semantic differential ---------------- */
  bagian(
    form,
    'Bagian 3 - Kesan terhadap prototype',
    'Nilai kesan Anda pada skala 1 sampai 7. Angka 1 berarti sisi kiri dan angka 7 berarti sisi kanan.'
  );

  const semantik = [
    ['SD1', 'Kerumitan', 'Rumit', 'Sederhana'],
    ['SD2', 'Kejelasan', 'Tidak jelas', 'Jelas'],
    ['SD3', 'Kepraktisan', 'Tidak praktis', 'Praktis'],
    ['SD4', 'Prediktif', 'Tidak prediktif', 'Prediktif'],
    ['SD5', 'Ketertarikan', 'Membosankan', 'Menarik'],
    ['SD6', 'Kesan', 'Biasa saja', 'Berkesan'],
    ['SD7', 'Inovatif Design', 'Tidak inovatif', 'Inovatif'],
    ['SD8', 'Perasaan saat memakai', 'Tidak nyaman', 'Nyaman'],
    ['SD9', 'Tampilan', 'Buruk', 'Bagus'],
    ['SD10', 'Keseluruhan', 'Buruk', 'Bagus']
  ];

  semantik.forEach(function (butir) {
    isiSkala(
      form,
      butir[0],
      butir[1],
      1,
      7,
      butir[2],
      butir[3],
      true
    );
  });

  /* ---------------- BAGIAN 4: comprehension check ---------------- */
  bagian(
    form,
    'Bagian 4 - Pemahaman istilah dan aturan pembatalan',
    'Jawab dengan kata-kata sendiri tanpa bertanya ke fasilitator. Halaman ini tidak memberi tahu jawaban benar, dan jawaban Anda tidak dikoreksi saat sesi berlangsung.'
  );

  isiParagraf(
    form,
    'C1',
    'Menurut Anda, apa arti "Tiket Kelas" di aplikasi ini?',
    true,
    'Tulis dengan kata-kata sendiri, satu atau dua kalimat cukup.'
  );

  isiParagraf(
    form,
    'C2',
    'Menurut Anda, apa arti "Sisa tempat: X orang" di aplikasi ini?',
    true,
    'Tulis dengan kata-kata sendiri, satu atau dua kalimat cukup.'
  );

  isiParagraf(
    form,
    'C3',
    'Apa maksud kalimat "1 tiket dipesan. 5 tiket lagi masih bebas."?',
    true,
    'Tulis pemahaman Anda sendiri.'
  );

  isiParagraf(
    form,
    'C4',
    'Menurut Anda, sampai kapan pembatalan kelas diperbolehkan?',
    true,
    'Tulis aturan yang Anda ingat dari prototype.'
  );

  isiParagraf(
    form,
    'C5',
    'Saat membatalkan kelas, apa yang menurut Anda terjadi pada Tiket Kelas Anda?',
    true,
    'Tulis dengan kata-kata sendiri.'
  );

  isiSkala(
    form,
    'C6',
    'Seberapa yakin Anda bahwa pembatalan kelas tadi berhasil?',
    1,
    5,
    'Sangat tidak yakin',
    'Sangat yakin',
    true
  );

  isiSkala(
    form,
    'C7',
    'Saat mengatur Tiket Kelas dan pembayaran, seberapa tenang dan yakin perasaan Anda?',
    1,
    5,
    'Sangat tidak tenang dan tidak yakin',
    'Sangat tenang dan yakin',
    true
  );

  isiSkala(
    form,
    'C8',
    'Seberapa nyaman Anda membaca teks dan tombol di aplikasi (ukuran dan kontras)?',
    1,
    5,
    'Sangat tidak nyaman',
    'Sangat nyaman',
    true
  );

  /* ---------------- BAGIAN 5: task tersulit dan pertanyaan terbuka ---------------- */
  bagian(
    form,
    'Bagian 5 - Task tersulit dan pertanyaan terbuka',
    'Jawab sesuai pengalaman Anda menjalankan task T1-T6 di Maze.'
  );

  isiPilihan(
    form,
    'O1',
    'Task mana yang paling sulit bagi Anda?',
    [
      'T1 - Melihat jadwal kelas yang sudah dibooking',
      'T2 - Mendaftar kelas sampai layar konfirmasi',
      'T3 - Melihat riwayat transaksi top-up',
      'T4 - Melakukan top-up atau pembelian Tiket Kelas',
      'T5 - Melihat jumlah Tiket Kelas yang dimiliki',
      'T6 - Membatalkan kelas yang pernah dibooking',
      'Tidak ada yang sulit'
    ],
    true
  );

  isiParagraf(
    form,
    'O2',
    'Apa yang membuat task tersebut sulit?',
    false,
    'Boleh dikosongkan jika tidak ada task yang sulit.'
  );

  isiParagraf(
    form,
    'O3',
    'Jika Anda boleh mengubah satu hal di aplikasi ini, apa itu?',
    true,
    'Tulis "tidak ada" jika tidak ada saran.'
  );

  isiParagraf(
    form,
    'O4',
    'Bagaimana kesan Anda tentang warna dan tampilan aplikasi ini?',
    true
  );

  Logger.log('=== FORM UTAMA PROJECT 11 SELESAI ===');
  Logger.log('Edit utama : ' + form.getEditUrl());
  Logger.log('Isi utama  : ' + form.getPublishedUrl());
  Logger.log('');
  Logger.log('=== PEMETAAN KODE BUTIR FORM UTAMA ===');
  LOG_ITEM.forEach(function (baris) { Logger.log(baris); });
  Logger.log('');

  return form;
}

function buatFormSesiBanding() {
  LOG_ITEM = [];

  const form = FormApp.create(KONFIG.JUDUL_BANDING)
    .setDescription(KONFIG.DESKRIPSI_BANDING)
    .setCollectEmail(false)
    .setLimitOneResponsePerUser(false)
    .setProgressBar(true)
    .setConfirmationMessage(
      'Terima kasih. Jawaban Sesi Banding Desain sudah tersimpan terpisah dari skor utama.'
    );

  bagianPertama(
    form,
    'Sesi Banding Desain',
    'Isi kode partisipan yang sama dengan form utama. Jangan menulis nama asli.'
  );

  isiTeks(
    form,
    'B0',
    'Kode partisipan',
    true,
    'Gunakan kode yang sama dengan saat mengisi form utama.',
    KONFIG.POLA_KODE
  );

  const layar = [
    'Beranda',
    'Detail Kelas',
    'Riwayat Transaksi',
    'Jadwal Saya',
    'Top Up'
  ];
  const kolom = ['Desain lama', 'Prototype baru', 'Sama saja'];

  isiParagraf(
    form,
    'B1',
    'Setelah melihat beranda desain lama, apa yang paling Anda ingat?',
    true,
    'Tulis reaksi spontan Anda.'
  );

  const kriteriaBanding = [
    ['B2', 'lebih mudah dipahami'],
    ['B3', 'lebih meyakinkan'],
    ['B4', 'lebih ingin Anda pakai']
  ];

  kriteriaBanding.forEach(function (kriteria) {
    layar.forEach(function (namaLayar, indeks) {
      isiPilihan(
        form,
        kriteria[0] + '-' + (indeks + 1),
        'Untuk layar ' + namaLayar + ', desain mana yang ' + kriteria[1] + '?',
        kolom,
        true
      );
    });
  });

  isiParagraf(
    form,
    'B5',
    'Bagian mana yang paling terasa bedanya antara desain lama dan prototype baru?',
    true
  );

  isiParagraf(
    form,
    'B6',
    'Ceritakan singkat alasan pilihan Anda untuk tiap layar.',
    true,
    'Sebutkan nama layarnya, misalnya Beranda atau Detail Kelas.'
  );

  isiParagraf(
    form,
    'B7',
    'Bagaimana kesan keseluruhan Anda setelah membandingkan desain lama dan prototype baru?',
    true
  );

  Logger.log('=== FORM SESI BANDING DESAIN SELESAI ===');
  Logger.log('Edit banding : ' + form.getEditUrl());
  Logger.log('Isi banding  : ' + form.getPublishedUrl());
  Logger.log('');
  Logger.log('=== PEMETAAN KODE BUTIR FORM BANDING ===');
  LOG_ITEM.forEach(function (baris) { Logger.log(baris); });
  Logger.log('');

  return form;
}

function main() {
  const utama = buatFormProject11();
  let banding = null;

  if (KONFIG.BUAT_FORM_BANDING) {
    banding = buatFormSesiBanding();
  }

  Logger.log('=== SELESAI ===');
  Logger.log('Form utama  : ' + utama.getPublishedUrl());
  Logger.log('Form banding: ' + (banding ? banding.getPublishedUrl() : 'tidak dibuat'));
  Logger.log('Urutan pengisian: Form utama dikirim dulu, lalu Form Sesi Banding Desain.');

  return { utama: utama, banding: banding };
}
