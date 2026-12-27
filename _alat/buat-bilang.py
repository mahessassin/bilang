# Bangun ~/alih-aksara-bilang/index.html dari halaman Jawa (mengikuti buat-kanayatn.py dan buat-bima.py)
# Lontara Bilang-bilang ditulis dengan kode Unicode Bugis (Lontara) dan ditampilkan dengan font Elong Maliung
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
LEBAR = json.load(open(os.path.join(os.path.dirname(__file__), 'lebar.json')))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def bb(*teks, spasi=False):
    js = 'const B=require(%s);console.log(JSON.stringify(%s.map(t=>B.alihAksara(t,{spasi:%s}))))' % (
        json.dumps(MESIN), json.dumps(list(teks)), 'true' if spasi else 'false')
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

def lebar_em(t):
    return sum(LEBAR.get('%04X' % ord(c), 0 if 0x1A17 <= ord(c) <= 0x1A18 or ord(c) == 0x1A1B else 500) for c in t) / 1000

(TABE, JUDUL, TERIMA, PAPPASENG_A, HURUF_A, SENGAU_A, TANDA_A, BACA_A, TANYA_A, GAMBAR_A) = bb(
    "Tabe'", 'Bilang-bilang', 'Terima kasih', 'Pappaseng', 'Huruf', 'Sengau', 'Tanda vokal', 'Pallawa', 'Tanya jawab', 'Gambar')
C_BA, C_KA, C_RA, C_JA, C_CA, C_GA, C_NGKA, C_NRA, C_SIRI, C_BUGIS, C_SENGKANG, C_SAMPANG = bb('ba', 'ka', 'ra', 'ja', 'ca', 'ga', 'ngka', 'nra', "siri'", 'Bugis', 'Sengkang', 'sampang')
KA = 'ᨀ'
LANG = 'bug-x-bilang'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke Lontara Bilang-bilang, sandi aksara Bugis dari angka Arab, secara langsung, lengkap dengan tanda vokal, huruf sengau, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Bilang-bilang · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Bilang-bilang Online: Latin ke Lontara Bilang-bilang (Sandi Bugis) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Bilang-bilang: Latin ⇄ Lontara Bilang-bilang')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/bilang')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/bilang'")
s = s.replace('aksara-jawa.png', 'aksara-bilang.png')
rep('content="#efe5d6" media', 'content="#eceef1" media')
rep('content="#1e1712" media', 'content="#11151a" media')
rep('content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', 'content="Alih aksara Bilang-bilang: tulisan Bilang-bilang pada gulungan lontara"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/ElongMaliung-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke Lontara Bilang-bilang dan sebaliknya. Bilang-bilang adalah sandi aksara Lontara Bugis yang hurufnya diambil dari angka Arab Timur menurut nilai abjad: ba = 2, ka = 20, ra = 200. Tanda vokal dan tanda baca tetap tanda Lontara. Bilang-bilang belum ada di Unicode, jadi ditulis dengan kode Unicode Bugis (Lontara) dan ditampilkan dengan font Elong Maliung, turunan font Bilangbilang karya Ridwan Maulana. Ada huruf sengau ngka, mpa, nra, nca, uraian tiap suku kata, editor gambar, serta pappaseng Bugis. Tampilannya berwarna abu-abu batu tulis, dengan gulungan lontara bertulis Bilang-bilang yang bergoyang mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Bilang';src:url('fonts/ElongMaliung-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:150%;unicode-range:U+25CC,U+1A00-1A15,U+1A17-1A1B,U+1A1E-1A1F}\n"
       "@font-face{font-family:'Aksara Lontara';src:url('../lontara/fonts/NotoSansBuginese-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+1A16-1A1B}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Bilang','Aksara Lontara'")
s = s.replace('"Aksara Jawa"', '"Aksara Bilang"')

# Palet abu-abu batu tulis dan tinta
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#eceef1,#11151a);--g1:light-dark(#b4bdc7,#36414d);--g2:light-dark(#c7cfd8,#2c3640);--g3:light-dark(#d8dee5,#222a33);--g4:light-dark(#e5e9ee,#1a2027);\n'
       ' --aksen:light-dark(#3f4c5a,#b8c6d4);\n'
       ' --lempeng-garis:light-dark(#2b2418,#efe3c8);--lempeng-isi:light-dark(#ead7a6,#4a3f26);--kilau:light-dark(#ffffff,#f7ecd2);--bulan:light-dark(#f5f7f9,#1a2027);--aksen-ink:light-dark(#ffffff,#0d1116);\n'
       ' --kayu:light-dark(#7b5a35,#8a6a42);--tali:light-dark(#9b2f2a,#e08a7c);\n'
       ' --bg:light-dark(#f6f7f9,#0d1013);--card:light-dark(#ffffff,#151a1f);--ink:light-dark(#1d242c,#e7ebf0);\n'
       ' --soft:light-dark(#5d6873,#a7b1bb);--line:light-dark(#e0e4e9,#28313a);--hover:light-dark(#eef1f4,#1c232a);\n'
       ' --aks:light-dark(#1d242c,#eef2f6);')
for a, b in [('#3a2717', '#1d242c'), ('%233a2717', '%231d242c'), ('#8b5a2b', '#3f4c5a'), ('#e0b787', '#b8c6d4'),
             ('#6e4520', '#2b2418'), ('#f8f1e6', '#f2f4f6')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "lontar: ['#efe0b8', '#d9c08a']")
rep("sogan: ['#5a3518', '#26140a']", "tinta: ['#3f4c5a', '#161c22']")
s = s.replace("['#3f4c5a', 'soga']", "['#3f4c5a', 'abu batu tulis']").replace("['#1d242c', 'cokelat sogan']", "['#1d242c', 'tinta gelap']")

# ---------------- Hero: gulungan lontara bertulis Bilang-bilang ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 120px}\n'
    '.lempeng-svg text{font-family:\'Aksara Bilang\',\'Aksara Lontara\',sans-serif;fill:var(--lempeng-garis)}'
    '\n.hero-aks span[data-l="-"]{top:-.48em}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:52px;right:-18px;height:200px;width:auto;max-width:none}')

TEKS_PITA = ['Resopa temmangingngi', 'namalomo naletei', 'pammase dewata', 'Mahesa Muhammad Elba', 'Allah subhanahu wa taala']
BARIS = bb(*TEKS_PITA)
PITA_Y = [222, 304, 386, 468, 550]
DAUN = 'M150,150 L374,150 L374,640 L150,640 Z'
LEBAR_PITA = 196
pita = ''.join(
    f'<path d="M160,{y+30} L364,{y+30}" stroke="var(--lempeng-garis)" stroke-width="1.4" opacity=".35"/>'
    f'<text x="262" y="{y+8}" text-anchor="middle" font-size="{min(30, LEBAR_PITA / (lebar_em(BARIS[k]) * 1.5)):.1f}">{BARIS[k]}</text>'
    for k, y in enumerate(PITA_Y))
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".7"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <clipPath id="atap-klip"><path d="{DAUN}"/></clipPath>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="390" r="236" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,180 C40,166 90,192 160,180 S280,166 340,180"/>
      <path d="M300,640 C360,626 410,654 470,640 S560,628 600,638"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Gulungan lontara tergantung pada tali. Daunnya bertulis Bilang-bilang: pappaseng Bugis "Resopa temmangingngi
           namalomo naletei pammase dewata", nama pembuat "Mahesa Muhammad Elba", dan nama Allah Subhanahu wa Ta'ala. -->
      <g id="lempeng" role="presentation">
        <path d="M262,70 L170,138 M262,70 L354,138" fill="none" stroke="var(--tali)" stroke-width="3.4" stroke-linecap="round"/>
        <circle cx="262" cy="68" r="7" fill="var(--kayu)"/>
        <path d="{DAUN}" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.6" stroke-linejoin="round"/>
        <g clip-path="url(#atap-klip)">{pita}
          <rect x="140" y="140" width="244" height="510" fill="url(#kilau)" opacity=".9"/>
        </g>
        <!-- Kayu penggulung atas dan bawah -->
        <rect x="132" y="128" width="260" height="24" rx="12" fill="var(--kayu)" stroke="var(--lempeng-garis)" stroke-width="2.4"/>
        <rect x="132" y="638" width="260" height="24" rx="12" fill="var(--kayu)" stroke="var(--lempeng-garis)" stroke-width="2.4"/>
        <circle cx="132" cy="140" r="9" fill="var(--tali)"/><circle cx="392" cy="140" r="9" fill="var(--tali)"/>
        <circle cx="132" cy="650" r="9" fill="var(--tali)"/><circle cx="392" cy="650" r="9" fill="var(--tali)"/>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: gulungan lontara berayun dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik gulungan: kilau menyapu dari atas ke bawah")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * -3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = 40 + (1 - (1 - p) ** 3) * 600;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Bilang-bilang';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../lontara/" title="Alih aksara Lontara">Aksara Lontara</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Bilang-bilang</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#pappaseng">Pappaseng</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{TABE}</span> Tabé\'</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Bilang-bilang</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#pappaseng">Pappaseng</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../lontara/">Aksara Lontara</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Sandi aksara Bugis yang hurufnya diambil dari angka Arab. Ketik dalam huruf Latin, Bilang-bilang langsung muncul, lengkap dengan tanda vokal Lontara. <a href="#belum-unicode">Belum ada di Unicode</a>, jadi situs ini memakai kode aksara Lontara.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const B=require(%s);console.log(JSON.stringify(B.analisis("Bilang-bilang").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Bilang-bilang di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Sipakatau, sipakalebbi, sipakainge.
Taro ada taro gau.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Pappaseng acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan Bilang-bilang yang disalin dari situs ini, atau teks aksara Lontara biasa. Konsonan akhir tidak tertulis, jadi hasilnya hanya suku kata terbuka; betulkan sendiri bila perlu.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Aturannya sama dengan aksara Lontara: <b>konsonan akhir tidak ditulis</b>, misalnya <b>siri\'</b> → <span class="aks">{C_SIRI}</span>. '
       f'<b>e</b> = pepet, <b>é</b> = taling (ketik <b>.e</b> bila tidak ada é). <b>ngk mp nr nc</b> di depan vokal punya huruf sendiri: <b>sampang</b> → <span class="aks">{C_SAMPANG}</span>. '
       f'Bilang-bilang tidak punya ha, jadi <b>h</b> ditulis dengan ha Lontara. Titik dan koma menjadi pallawa, § menjadi tanda akhir bagian. Angka tetap 0–9. '
       f'Seperti naskah aslinya, kata ditulis <b>tanpa spasi</b>; pilih <b>Berspasi</b> agar lebih mudah dibaca.</p>')
rep('<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Bilang-bilang</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis Bilang-bilang di aplikasi lain?</b> Teks yang disalin memakai kode aksara Lontara. Di perangkat lain tampil sebagai aksara Lontara, atau sebagai Bilang-bilang bila font Elong Maliung dipasang. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="fonts/ElongMaliung-Regular.ttf" download>Unduh font Elong Maliung</a>')
rep('title="Tulisan baku: kata disambung tanpa spasi, konsonan akhir kata disambung pasangan"', 'title="Seperti naskah lontara: kata disambung tanpa spasi"')
rep('title="Kata dipisah spasi agar mudah dibaca, konsonan akhir kata diberi pangkon"', 'title="Kata dipisah spasi agar mudah dibaca"')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Bilang','Aksara Lontara',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus{display:none}\n')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, KONS, SENGAU, VOKAL, A, PALLAWA, BAGIAN, NAMA_VOKAL } = window.AksaraBilang;")
s = s.replace("'aksj-'", "'aksbb-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Bilang-bilang')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Bilang-bilang';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Bilang-bilang' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    f"    hasil.lang = a === 'maju' ? '{LANG}' : 'bug';\n    latin.lang = a === 'maju' ? 'bug' : '{LANG}';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Bilang-bilang', 'Bugis', 'Boné', 'Wajo', 'Sengkang', 'Soppeng', 'Sidenreng', 'Élong', 'Lontara'];")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  const NAMA_K = { ng: 'nga', ny: 'nya', ngk: 'ngka', mp: 'mpa', nr: 'nra', nc: 'nca' };
  const NILAI = { b: '2', j: '3', d: '4', n: '5', w: '6', p: '8', y: '10', k: '20', l: '30', m: '40', s: '60', r: '200', t: '400',
                  g: 'ka + titik', c: 'ja + 3 titik', ny: 'ya + 3 titik', ng: '3 titik' };
  const DASAR = ['k', 'g', 'ng', 'p', 'b', 'm', 't', 'd', 'n', 'c', 'j', 'ny', 'y', 'r', 'l', 'w', 's'];
  $('g-wyanjana').innerHTML = DASAR.map(l => tile(KONS[l], NAMA_K[l] || l + 'a', NILAI[l] || '', (NAMA_K[l] || l + 'a'))).join('') + tile(A, 'a', '1');
  $('g-ngimbang').innerHTML = ['ngk', 'mp', 'nr', 'nc'].map(l => tile(SENGAU[l], NAMA_K[l], l === 'mp' ? 'pa + palang' : 'dengan garis')).join('');
  $('g-sandhangan').innerHTML = ['i', 'u', 'é', 'o', 'e'].map(v => tile(KONS.k + VOKAL[v], 'k' + v, NAMA_VOKAL[v].replace(/^tanda /, ''))).join('');
  $('g-akhir').innerHTML = tile(PALLAWA, '.', 'pallawa') + tile(BAGIAN, '§', 'akhir bagian') + tile(KONS.h, 'ha', 'ha Lontara');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin dengan kode aksara Lontara. Pasang font Elong Maliung agar tampil sebagai Bilang-bilang, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Pappaseng (pengganti paribasan) ----------------
PAPPASENG = [
    {'l': 'Sipakatau, sipakalebbi, sipakainge', 'a': 'Saling memanusiakan, saling memuliakan, saling mengingatkan.', 's': 'Pappaseng Bugis'},
    {'l': 'Taro ada taro gau', 'a': 'Kata sejalan dengan perbuatan: apa yang diucapkan, itu yang dikerjakan.', 's': 'Pappaseng Bugis'},
    {'l': 'Resopa temmangingngi namalomo naletei pammase dewata', 'a': 'Hanya kerja keras tanpa kenal lelah yang akan dititi rahmat Tuhan.', 's': 'Pappaseng Bugis'},
    {'l': 'Mali siparappe, rebba sipatokkong, malilu sipakainge', 'a': 'Hanyut saling menepikan, rebah saling menegakkan, khilaf saling mengingatkan.', 's': 'Pappaseng Bugis'},
    {'l': 'Élong maliung bettuanna', 'a': 'Puisi yang dalam maknanya: syair Bugis yang artinya tersembunyi, salah satu kegunaan Bilang-bilang.', 's': 'Sastra Bugis'},
    {'l': "Basa to bakke'", 'a': 'Permainan kata Bugis yang maknanya harus ditebak, sering ditulis dengan Bilang-bilang.', 's': 'Sastra Bugis'},
]
for k in PAPPASENG:
    k['x'] = bb(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x'])}</p><p class="l" lang="bug">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(PAPPASENG))
PAPPASENG_HTML = f'''<section class="kt" id="pappaseng"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{PAPPASENG_A}</span> Pappaseng</p>
    <h2>Pappaseng dan sastra Bugis</h2>
    <p class="isi">Pesan leluhur Bugis dan jenis sastra yang biasa ditulis dengan Bilang-bilang. Klik <b>Tulis di alat</b> untuk melihat uraian tiap suku katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', PAPPASENG_HTML)

KT_CSS = '''
/* Pappaseng */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.9;color:var(--aks);margin:0;overflow-wrap:anywhere}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', KT_CSS + '\n/* Arah & uraian */')

KT_JS = '''<script>
{
  // Pappaseng: tulis ke alat atau jadikan gambar
  const { alihAksara } = window.AksaraBilang;
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  const segarkan = () => {
    const spasi = $('m-spasi').getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.kutip').forEach(f => { f.querySelector('.aks').textContent = alihAksara(DATA[f.dataset.i], { spasi }); });
  };
  ['m-spasi', 'm-rapat'].forEach(id => $(id).addEventListener('click', segarkan));
  segarkan();
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: $('m-spasi').getAttribute('aria-pressed') === 'true' }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Pappaseng acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([k['l'] for k in PAPPASENG], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', KT_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf dan tanda Bilang-bilang</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin. Angka kecil di bawah huruf adalah nilai abjad huruf Arab yang menjadi asal bentuknya.</p>
    <p class="cat">Bentuk huruf diambil dari font Bilangbilang karya Ridwan Maulana (Writing Tradition Project). Kodenya kode Unicode Bugis (Lontara), karena Bilang-bilang belum ada di Unicode.</p>
  </div>
  <h3>Huruf <span class="aks" aria-hidden="true">{HURUF_A}</span><small>17 huruf dari angka Arab dan titik, ditambah huruf a</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Huruf sengau <span class="aks" aria-hidden="true">{SENGAU_A}</span><small>ngk, mp, nr, nc di depan vokal</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Tanda vokal <span class="aks" aria-hidden="true">{TANDA_A}</span><small>sama dengan tanda vokal Lontara</small></h3>
  <div class="grid" id="g-sandhangan"></div>
  <h3>Tanda baca dan ha <span class="aks" aria-hidden="true">{BACA_A}</span><small>pallawa, tanda akhir bagian, dan ha Lontara</small></h3>
  <div class="grid" id="g-akhir"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: B. F. Matthes, <i>Boegineesche chrestomathie</i> (1883); R. Tol, &ldquo;Fish food on a tree branch: hidden meanings in Bugis poetry&rdquo;, <i>Bijdragen tot de Taal-, Land- en Volkenkunde</i> 148 (1992); '
               '<a href="https://en.wikipedia.org/wiki/Lontara_Bilang-bilang">Lontara Bilang-bilang</a> (Wikipedia); <a href="https://www.omniglot.com/writing/bilangbilang.htm">Omniglot</a>; '
               'C. Miller, <a href="https://www.unicode.org/notes/tn35/">Indonesian and Philippine Scripts and extensions not yet encoded</a> (Unicode Technical Note 35).')
FAQ = [
    ('Apa itu Lontara Bilang-bilang?',
     'Lontara Bilang-bilang adalah sandi dari aksara Lontara Bugis. Huruf-hurufnya diganti bentuk angka Arab Timur, sedangkan tanda vokal dan tanda baca tetap tanda Lontara. Bilang-bilang dipakai dalam sastra Bugis, misalnya untuk menulis basa to bakke\' (permainan kata) dan élong maliung bettuanna (puisi bermakna tersembunyi), juga untuk catatan pribadi. Asal-usulnya diceritakan berbeda-beda: ada yang menyebut abad ke-18 di masa Kerajaan Gowa, ada pula yang mengaitkannya dengan Colliq Pujié, bangsawan dan pujangga Bugis abad ke-19.',
     'Lontara Bilang-bilang adalah <b>sandi</b> dari aksara <a href="../lontara/">Lontara</a> Bugis. Huruf-hurufnya diganti bentuk angka Arab Timur, sedangkan tanda vokal dan tanda baca tetap tanda Lontara. Bilang-bilang dipakai dalam sastra Bugis, misalnya untuk menulis <i>basa to bakke\'</i> (permainan kata) dan <i>élong maliung bettuanna</i> (puisi bermakna tersembunyi), juga untuk catatan pribadi. Asal-usulnya diceritakan berbeda-beda: ada yang menyebut abad ke-18 di masa Kerajaan Gowa, ada pula yang mengaitkannya dengan Colliq Pujié, bangsawan dan pujangga Bugis abad ke-19.'),
    ('Kenapa Bilang-bilang belum ada di Unicode?',
     'Unicode adalah standar huruf komputer. Bilang-bilang sudah dicatat sebagai aksara yang belum dikodekan (Unicode Technical Note 35), tetapi sampai sekarang belum ada usulan resmi untuk hurufnya. Karena aturan ejaannya sama dengan Lontara, situs ini menulis Bilang-bilang dengan kode Unicode Bugis (Lontara), dan font Elong Maliung yang disertakan situs ini menampilkan kode itu dengan bentuk Bilang-bilang. Teks yang disalin ke tempat lain tampil sebagai aksara Lontara, sehingga tetap bisa dibaca.',
     'Unicode adalah standar huruf komputer. Bilang-bilang sudah dicatat sebagai aksara yang belum dikodekan (Unicode Technical Note 35), tetapi sampai sekarang belum ada usulan resmi untuk hurufnya. Karena aturan ejaannya sama dengan Lontara, situs ini menulis Bilang-bilang dengan <b>kode Unicode Bugis (Lontara)</b>, dan font <b>Elong Maliung</b> yang disertakan situs ini menampilkan kode itu dengan bentuk Bilang-bilang. Teks yang disalin ke tempat lain tampil sebagai aksara Lontara, sehingga tetap bisa dibaca. Untuk dibagikan dengan bentuk Bilang-bilang, jadikan gambar dengan <a href="#gambar">editor gambar</a>, atau <a href="fonts/ElongMaliung-Regular.ttf" download>unduh font Elong Maliung</a>.'),
    ('Bagaimana huruf Bilang-bilang dibentuk dari angka?',
     'Setiap huruf Arab punya nilai angka (abjad): alif 1, ba 2, jim 3, dal 4, nun 5, wau 6, fa 8, ya 10, kaf 20, lam 30, mim 40, sin 60, ra 200, ta 400. Huruf Lontara diganti angka dari huruf Arab yang bunyinya sama, digambar berbaring. Karena itu ba, ka, dan ra sama-sama berbentuk angka 2, dibedakan oleh panjang garis tegaknya: pendek untuk 2, sedang untuk 20, panjang untuk 200. Bunyi yang tidak ada dalam bahasa Arab diberi titik seperti huruf Jawi: ca adalah ja dengan tiga titik, ga adalah ka dengan satu titik. Huruf sengau ngka, nra, dan nca diberi garis diakritik.',
     f'Setiap huruf Arab punya nilai angka (<i>abjad</i>): alif 1, ba 2, jim 3, dal 4, nun 5, wau 6, fa 8, ya 10, kaf 20, lam 30, mim 40, sin 60, ra 200, ta 400. Huruf Lontara diganti angka dari huruf Arab yang bunyinya sama, digambar berbaring. Karena itu <b>ba</b> {A_(C_BA)}, <b>ka</b> {A_(C_KA)}, dan <b>ra</b> {A_(C_RA)} sama-sama berbentuk angka 2, dibedakan oleh panjang garis tegaknya: pendek untuk 2, sedang untuk 20, panjang untuk 200. Bunyi yang tidak ada dalam bahasa Arab diberi titik seperti huruf Jawi: <b>ca</b> {A_(C_CA)} adalah ja {A_(C_JA)} dengan tiga titik, <b>ga</b> {A_(C_GA)} adalah ka dengan satu titik. Huruf sengau <b>ngka</b> {A_(C_NGKA)}, <b>nra</b> {A_(C_NRA)}, dan nca diberi garis diakritik.'),
    ('Bagaimana cara mengubah tulisan Latin ke Bilang-bilang?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Bilang-bilang langsung muncul di sebelahnya. Aturannya sama dengan aksara Lontara: konsonan di akhir suku kata tidak ditulis, e dibaca pepet dan é taling, dan ngk, mp, nr, nc di depan vokal memakai huruf sengau. Seperti naskah Lontara, Bilang-bilang ditulis tanpa spasi antarkata, dengan pallawa di akhir kalimat; pilih Berspasi bila ingin lebih mudah dibaca. Sorot atau sentuh suku kata untuk melihat uraiannya. Untuk arah sebaliknya, pilih Aksara → Latin.',
     f'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Bilang-bilang langsung muncul di sebelahnya. Aturannya sama dengan aksara Lontara: konsonan di akhir suku kata tidak ditulis, misalnya <i>Sengkang</i> {A_(C_SENGKANG)}; <i>e</i> dibaca pepet dan <i>é</i> taling; dan <i>ngk, mp, nr, nc</i> di depan vokal memakai huruf sengau. Seperti naskah Lontara, Bilang-bilang ditulis <b>tanpa spasi</b> antarkata, dengan pallawa di akhir kalimat; pilih <b>Berspasi</b> bila ingin lebih mudah dibaca. Sorot atau sentuh suku kata untuk melihat uraiannya. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Kenapa tidak ada huruf ha?',
     'Bahasa Bugis asli tidak punya bunyi h, dan tabel Bilang-bilang tidak memuat padanan untuk huruf ha Lontara. Situs ini menulis h dengan ha Lontara biasa. Huruf a dan ya juga sama-sama berbentuk garis tegak, sesuai tabelnya; pembaca membedakannya dari konteks.',
     'Bahasa Bugis asli tidak punya bunyi h, dan tabel Bilang-bilang tidak memuat padanan untuk huruf ha Lontara. Situs ini menulis <b>h</b> dengan ha Lontara biasa. Huruf <b>a</b> dan <b>ya</b> juga sama-sama berbentuk garis tegak, sesuai tabelnya; pembaca membedakannya dari konteks.'),
    ('Dari mana bentuk huruf di situs ini?',
     'Bentuk hurufnya berasal dari font Bilangbilang karya Ridwan Maulana (Writing Tradition Project), yang dirilis dengan lisensi SIL Open Font License 1.1. Font aslinya menaruh aksara di slot huruf Latin. Situs ini memindahkannya ke kode Unicode Bugis (Lontara) dan menambahkan penempatan tanda vokal otomatis. Karena nama Bilangbilang dicadangkan untuk font aslinya, font turunan ini diberi nama Elong Maliung. Nama font diambil dari élong maliung bettuanna, puisi Bugis bermakna tersembunyi. Font ini berlisensi SIL Open Font License 1.1.',
     'Bentuk hurufnya berasal dari <b>font Bilangbilang karya Ridwan Maulana</b> (<a href="https://bit.ly/Font_MenulisTradisi">Writing Tradition Project</a>), yang dirilis dengan lisensi SIL Open Font License 1.1. Font aslinya menaruh aksara di slot huruf Latin. Situs ini memindahkannya ke kode Unicode Bugis (Lontara) dan menambahkan penempatan tanda vokal otomatis. Karena nama <i>Bilangbilang</i> dicadangkan untuk font aslinya, font turunan ini diberi nama <b>Elong Maliung</b>. Nama font diambil dari <i>élong maliung bettuanna</i>, puisi Bugis bermakna tersembunyi. Font ini berlisensi SIL Open Font License 1.1.<br><small>' + SUMBER_HTML + '</small>'),
    ('Apakah alih aksara Bilang-bilang ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Bilang-bilang ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, Batak, Rejang, Lontara, Burung, Jawi, Minangkabau, Pallawa, Incung, Bima, dan Kanayatn, serta font Sunda Pasangan, Tambo Alam, Yupa, Sangaji Kai, dan Adil Talino.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="belum-unicode"' if i == 1 else ''
    daftar.append(f'''    <details{idnya}{' open' if i in (0, 1) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../minang/">Minangkabau</a>, <a href="../pallawa/">Pallawa</a>, <a href="../incung/">Incung</a>, <a href="../bima/">Bima</a>, dan <a href="../kanayatn/">Kanayatn</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar Bilang-bilang</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
rep('</body>', '''<script>
{
  const buka = () => { if (location.hash === '#belum-unicode') document.getElementById('belum-unicode').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#belum-unicode"]')) document.getElementById('belum-unicode').open = true; });
}
</script>
</body>''')

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/bilang/'; node['image'] = 'https://aksara.terus.in/bilang/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/bilang/#aplikasi'; node['name'] = 'Alih Aksara Bilang-bilang'
        node['url'] = 'https://aksara.terus.in/bilang/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/bilang/og.png'
        node['featureList'] = ['Alih aksara Latin ke Lontara Bilang-bilang', 'Alih aksara Bilang-bilang ke Latin', 'Tanda vokal Lontara',
                               'Huruf sengau ngka, mpa, nra, nca', 'Uraian tiap suku kata', 'Editor gambar Bilang-bilang', 'Pappaseng Bugis', 'Font Elong Maliung (turunan font Bilangbilang karya Ridwan Maulana)']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/bilang/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Bilang-bilang di halaman ini ditampilkan dengan font <a href="fonts/ElongMaliung-Regular.ttf" download>Elong Maliung</a>, turunan font Bilangbilang karya Ridwan Maulana (SIL Open Font License 1.1), dengan kode Unicode Bugis (Lontara); huruf ha memakai Noto Sans Buginese.\n    Ingin menulis aksara lain? Buka alih aksara <a href="../lontara/">Lontara</a>, <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../minang/">Minangkabau</a>, <a href="../pallawa/">Pallawa</a>, <a href="../incung/">Incung</a>, <a href="../bima/">Bima</a>, <a href="../kanayatn/">Kanayatn</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Elong Maliung: turunan font Bilangbilang © 2016–2023 Ridwan Maulana (Writing Tradition Project), diubah oleh Mahesa Muhammad Elba, SIL Open Font License 1.1. Font Noto Sans Buginese © The Noto Project Authors, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20Lontara%20Bilang-bilang%2C%20sandi%20aksara%20Bugis')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fbilang%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraBilang')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Di WhatsApp atau Instagram, teks yang disalin tampil sebagai aksara Lontara atau kotak-kotak. Agar tetap berbentuk Bilang-bilang,')
rep('Agar tetap berbentuk Bilang-bilang, Jadikan gambar saja:', 'Agar tetap berbentuk Bilang-bilang, jadikan gambar:')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraBilang.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Bilang-bilang', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Pappaseng',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Taro ada\\ntaro gau', jenis: 'dua', ukuran: 96, ukuranLatin: 32, y: .46 })")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = 'ᨀᨁᨂᨃᨄᨅᨆᨇᨈᨉᨊᨋᨌᨍᨎᨏᨐᨑᨒᨓᨔᨕ';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan Bilang-bilang di aksara.terus.in/bilang';")
rep("document.fonts.load('400 100px \"Aksara Bilang\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Bilang\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Bilang\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Bilang\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Bilang-bilang').replace('alih aksara Jawa ini', 'alih aksara Bilang-bilang ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/bilang')
s = s.replace('aksara Jawa', 'Bilang-bilang').replace('Aksara Jawa', 'Bilang-bilang')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor: tulisan tanpa spasi dipotong per suku kata
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /[\\u1A17-\\u1A1B]/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g[0])) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian pappaseng */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
s = motif.pasang(s, 'bilang', '#1d242c')
rep('.lead{', '.lead a{color:var(--aksen)}\n.lead{')
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

# Tautan ke halaman Belajar
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<a href="#tanya">Tanya jawab</a><a class="ganti-basa"', '<a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa"')
rep('nilai abjad huruf Arab yang menjadi asal bentuknya.</p>', 'nilai abjad huruf Arab yang menjadi asal bentuknya.</p>' + '\n    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">4 pelajaran Bilang-bilang</a>, lengkap dengan latihan.</p>')
s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
import versi
versi.pasang()
print('selesai', len(s))
