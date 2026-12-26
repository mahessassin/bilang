# Alih Aksara Bilang-bilang

Kode sumber situs **[aksara.terus.in/bilang](https://aksara.terus.in/bilang/)**: alat gratis untuk menulis Lontara Bilang-bilang, sandi aksara Lontara Bugis yang hurufnya diambil dari angka Arab.

Setiap huruf Lontara diganti bentuk angka Arab Timur menurut nilai abjad huruf Arab yang bunyinya sama: ba = 2, ka = 20, ra = 200 (sama-sama angka 2, dibedakan panjang garis tegaknya), ja = 3, da = 4, na = 5, dan seterusnya. Bunyi yang tidak ada dalam bahasa Arab diberi titik seperti huruf Jawi (ga = ka + titik, ca = ja + tiga titik), dan huruf sengau diberi garis. Tanda vokal dan tanda baca tetap tanda Lontara. Bilang-bilang tidak punya huruf ha.

Bilang-bilang **belum ada di Unicode**. Karena ejaannya sama dengan Lontara, situs ini menulisnya dengan kode Unicode Bugis (U+1A00–U+1A1F) dan menampilkannya dengan font **Elong Maliung**, turunan font Bilangbilang karya Ridwan Maulana. Teks yang disalin tampil sebagai aksara Lontara di perangkat lain, jadi tetap terbaca.

- **Alih aksara**: ubah tulisan Latin ke Bilang-bilang dan sebaliknya.
- **Gambar**: jadikan tulisan aksara gambar untuk media sosial.
- **Dokumen**: tulis dokumen ber-Bilang-bilang, sisipkan gambar, lalu cetak atau simpan PDF.
- **Pappaseng**: pesan leluhur Bugis dan jenis sastra yang biasa ditulis dengan Bilang-bilang.

## Font Elong Maliung

Font ini memetakan kode Unicode Bugis ke bentuk Bilang-bilang. Glifnya berasal dari font **Bilangbilang** karya Ridwan Maulana ([Writing Tradition Project](https://bit.ly/Font_MenulisTradisi), SIL Open Font License 1.1), yang aslinya menaruh aksara di slot huruf Latin; berkas asli beserta OFL.txt dan FONTLOG.txt-nya disimpan di `_alat/sumber/`. `_alat/buat-font.py` memindahkannya ke kode Unicode Bugis, membuang slot Latin, dan menambah jangkar GPOS untuk tanda vokal. Karena "Bilangbilang" adalah Reserved Font Name, versi turunan ini bernama Elong Maliung. Huruf ha (U+1A16) sengaja tidak ada, dan halaman memakai Noto Sans Buginese untuk huruf itu. Fontnya dibangun oleh `_alat/buat-font.py` dengan FontForge (`fontforge -lang=py -script _alat/buat-font.py`).

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraBilang.alihAksara(teks)`, `AksaraBilang.analisis(teks)`, `AksaraBilang.balik(aksara)`), sama dengan mesin [Alih Aksara Lontara](https://github.com/mahessassin/lontara) ragam Bugis. `index.html` dibangun oleh `_alat/buat-bilang.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Elong Maliung** (turunan font Bilangbilang karya Ridwan Maulana): SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
