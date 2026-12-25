# Bangun ~/alih-aksara-bilang/dokumen/index.html dari halaman Dokumen Kawi
# Bilang-bilang ditulis dengan kode Unicode Bugis (Lontara) dan ditampilkan dengan font Elong Maliung
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Bilang-bilang: Tulis dalam Latin, Jadi Lontara Bilang-bilang, Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam Lontara Bilang-bilang, sandi aksara Bugis dari angka Arab, langsung di browser. Ketik huruf Latin, aksaranya muncul otomatis lengkap dengan tanda vokal dan huruf sengau. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#eceef1" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#11151a" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/ElongMaliung-Regular.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Bilang';src:url('../fonts/ElongMaliung-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:150%;unicode-range:U+25CC,U+1A00-1A15,U+1A17-1A1B,U+1A1E-1A1F}"
    "\n@font-face{font-family:'Aksara Lontara';src:url('../../lontara/fonts/NotoSansBuginese-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+1A16-1A1B}")
# Palet abu-abu batu tulis dari halaman alih aksara Bilang-bilang
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#eceef1,#11151a);--g1:light-dark(#b4bdc7,#36414d);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#3f4c5a,#b8c6d4);--aksen-ink:light-dark(#ffffff,#0d1116);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#f6f7f9,#0d1013);--card:light-dark(#ffffff,#151a1f);--ink:light-dark(#1d242c,#e7ebf0);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#5d6873,#a7b1bb);--line:light-dark(#e0e4e9,#28313a);--hover:light-dark(#eef1f4,#1c232a);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#1d242c,#eef2f6);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#e6e9ed,#080a0d);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#1d242c').replace('#c98a66', '#7d8a98').replace('#d9bba8', '#c3ccd6').replace('#f6ede6', '#eef1f4').replace('#55443a', '#45505c')
# Tanda vokal Bilang-bilang di atas dan bawah huruf: baris kertas tetap lega
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.3;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.3;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">\u1A00</span><h1>Dokumen Bilang-bilang</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Seperti naskah lontara: kata disambung tanpa spasi"')
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       '      <div class="papan" id="papan" role="group" aria-label="Sisipkan huruf"><button type="button" data-h="é" title="é (taling)" aria-label="Sisipkan é">é</button><button type="button" data-h="§" class="tanda" title="Tanda akhir bagian" aria-label="Sisipkan tanda akhir bagian">§</button>'
       '</div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat">Ditulis tanpa spasi seperti naskah lontara. Konsonan akhir tidak ditulis. <b>e</b> = pepet, <b>é</b> = taling. <b>ngk mp nr nc</b> di depan vokal punya huruf sendiri. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('.papan button:hover{border-color:var(--aksen)}', '.papan button:hover{border-color:var(--aksen)}\n.papan button.tanda{font:500 13px var(--sans);padding:0 10px}')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Pappaseng"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', '''    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam Bilang-bilang di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Aturannya sama dengan aksara Lontara: <b>konsonan akhir tidak ditulis</b>, misalnya <i>Sengkang</i> → <span class="aks" data-aks="Sengkang"></span>.</li>
      <li><b>e</b> dibaca pepet dan <b>é</b> taling: <i>Boné</i> → <span class="aks" data-aks="Boné"></span>. <b>ngk, mp, nr, nc</b> di depan vokal punya huruf sendiri: <i>sampang</i> → <span class="aks" data-aks="sampang"></span>.</li>
      <li>Bilang-bilang tidak punya ha, jadi <b>h</b> ditulis dengan ha Lontara. Titik dan koma menjadi pallawa, § menjadi tanda akhir bagian. Angka tetap 0–9.</li>
    </ul>
''')
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', '''    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teksnya dengan kode Unicode Bugis (Lontara), karena Bilang-bilang belum ada di Unicode. Di Word, pasang font <a href="../fonts/ElongMaliung-Regular.ttf" download>Elong Maliung</a> agar tampil sebagai Bilang-bilang; dengan font lain, teksnya tampil sebagai aksara Lontara. Untuk dikirim ke orang lain, PDF lebih aman.</p>
''')
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya ditulis dengan angka biasa, misalnya 1, 2.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraBilang;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // di antara suku kata Lontara, tanpa memisahkan tanda vokal dari hurufnya
  const putus = t => t.replace(/(?<=[^\\s])(?=[\\u1A00-\\u1A16\\p{Nd}])/gu, '\\u200B');""")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Pappaseng' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Sipakatau, sipakalebbi, sipakainge.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam Bilang-bilang. Tulis dengan huruf Latin, aksaranya langsung muncul.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin. Di Word, pakai font Elong Maliung agar tampil sebagai Bilang-bilang.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraBilang;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.textContent = A.alihAksara(el.dataset.aks); el.lang = 'bug-x-bilang';")

rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });", "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi });")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Bilang','Aksara Lontara'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('beraksara Kawi', 'beraksara Bilang-bilang').replace('angka Kawi', 'angka biasa')
s = s.replace('Alih aksara Kawi', 'Alih aksara Bilang-bilang').replace('Dokumen aksara Kawi', 'Dokumen Bilang-bilang').replace('Dokumen Aksara Kawi', 'Dokumen Bilang-bilang')
s = s.replace('aksara Kawi', 'Bilang-bilang').replace('Aksara Kawi', 'Bilang-bilang')
s = s.replace('/kawi/', '/bilang/').replace('aksara-kawi', 'aksara-bilang').replace('dokumen-kawi', 'dokumen-bilang')
s = s.replace('kaw-Kawi', 'bug-x-bilang').replace('kaw-Latn', 'bug').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "bug"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah|pasangan).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))
import versi
versi.pasang()
