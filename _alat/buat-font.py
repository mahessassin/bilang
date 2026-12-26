# Membuat font "Elong Maliung": huruf Lontara Bilang-bilang yang ditaruh pada kode Unicode Bugis/Lontara (U+1A00–U+1A1F).
# Elong Maliung adalah Versi Modifikasi (SIL Open Font License 1.1) dari font Bilangbilang karya Ridwan Maulana
# (Writing Tradition Project, bit.ly/Font_MenulisTradisi); berkas aslinya ada di _alat/sumber/.
# Font asli menaruh aksara di slot huruf Latin (k = ka, i = tanda i, ...). Di sini glifnya dipindah ke kode Unicode Bugis,
# slot Latin dibuang, dan ditambah jangkar GPOS agar tanda vokal atas/bawah tepat di tengah huruf.
# "Bilangbilang" adalah Reserved Font Name milik font asli, jadi font turunan ini memakai nama lain: Elong Maliung
# (élong maliung bettuanna, puisi Bugis bermakna tersembunyi yang biasa ditulis dengan Bilang-bilang).
# Lontara ha tidak punya padanan Bilang-bilang, jadi U+1A16 sengaja tidak ada di font ini (tampil dengan font Lontara biasa).
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, psMat, os, json, math

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
f = fontforge.open(os.path.join(AKAR, '_alat', 'sumber', 'BilangBilang-Regular.ttf'))
f.em = 1000               # skala ulang dari 2048
f.is_quadratic = False    # kerja dengan kurva kubik; diubah lagi saat dibuat TTF
SKRIP = (('DFLT', ('dflt',)), ('bugi', ('dflt',)))
JARAK = 45                # jarak jangkar dari tepi huruf

# Slot Latin font asli (lihat bagan "Huruf – Aksara – Keyboard") → kode Unicode Bugis
HURUF = {'k': 0x1A00, 'g': 0x1A01, 'N': 0x1A02, 'K': 0x1A03, 'p': 0x1A04, 'b': 0x1A05, 'm': 0x1A06, 'P': 0x1A07,
         't': 0x1A08, 'd': 0x1A09, 'n': 0x1A0A, 'R': 0x1A0B, 'c': 0x1A0C, 'j': 0x1A0D, 'Y': 0x1A0E, 'C': 0x1A0F,
         'y': 0x1A10, 'r': 0x1A11, 'l': 0x1A12, 'w': 0x1A13, 's': 0x1A14, 'a': 0x1A15}
TANDA = {'i': (0x1A17, 'atas'), 'u': (0x1A18, 'bawah'), 'h': (0x1A1B, 'atas')}   # tanda i, u, e pepet
BERJARAK = {'e': 0x1A19, 'o': 0x1A1A, '.': 0x1A1E}                                # tanda é (di depan), o (di belakang), pallawa


def salin(dari, ke):
    f.selection.select(('unicode',), ord(dari)); f.copy()
    f.createChar(ke)
    f.selection.select(('unicode',), ke); f.paste()
    return f[ke]


f.addLookup('jangkar-atas', 'gpos_mark2base', (), (('mark', SKRIP),))
f.addLookupSubtable('jangkar-atas', 'jangkar-atas-1')
f.addAnchorClass('jangkar-atas-1', 'atas')
f.addLookup('jangkar-bawah', 'gpos_mark2base', (), (('mark', SKRIP),), 'jangkar-atas')
f.addLookupSubtable('jangkar-bawah', 'jangkar-bawah-1')
f.addAnchorClass('jangkar-bawah-1', 'bawah')


def jangkar_dasar(g):
    x0, y0, x1, y1 = g.boundingBox()
    g.glyphclass = 'baseglyph'
    g.addAnchorPoint('atas', 'base', (x0 + x1) / 2, y1 + JARAK)
    g.addAnchorPoint('bawah', 'base', (x0 + x1) / 2, y0 - JARAK)


for ch, kode in HURUF.items():
    jangkar_dasar(salin(ch, kode))
for ch, kode in BERJARAK.items():
    jangkar_dasar(salin(ch, kode))
for ch, (kode, jangkar) in TANDA.items():
    g = salin(ch, kode)
    x0, y0, x1, y1 = g.boundingBox()
    # Pusatkan tanda di x = 0; tanda atas bertumpu pada jangkar, tanda bawah menggantung dari jangkar
    g.transform(psMat.translate(-(x0 + x1) / 2, -y0 if jangkar == 'atas' else -y1))
    g.width = 0
    g.glyphclass = 'mark'
    g.addAnchorPoint(jangkar, 'mark', 0, 0)


def lingkar(pen, x, y, r):
    k = r * 0.5523
    pen.moveTo((x, y + r)); pen.curveTo((x + k, y + r), (x + r, y + k), (x + r, y)); pen.curveTo((x + r, y - k), (x + k, y - r), (x, y - r))
    pen.curveTo((x - k, y - r), (x - r, y - k), (x - r, y)); pen.curveTo((x - r, y + k), (x - k, y + r), (x, y + r)); pen.closePath()


# Tanda akhir bagian (U+1A1F) tidak ada di font asli: empat titik membentuk belah ketupat, setebal titik pallawa
g = f.createChar(0x1A1F, 'akhir-bagian'); pen = g.glyphPen()
for x, y in [(80, 400), (180, 500), (280, 400), (180, 300)]: lingkar(pen, x, y, 38)
pen = None; g.width = 360; jangkar_dasar(g)
# Lingkaran putus-putus untuk menampilkan tanda sendirian
g = f.createChar(0x25CC, 'uni25CC'); pen = g.glyphPen()
for t in range(12): lingkar(pen, 230 + 150 * math.cos(t * 0.5236), 420 + 150 * math.sin(t * 0.5236), 18)
pen = None; g.width = 460; jangkar_dasar(g)

# Buang slot Latin dan fitur font asli (pecahan, ligatur Latin)
for l in list(f.gsub_lookups):
    f.removeLookup(l)
SIMPAN = set(HURUF.values()) | set(BERJARAK.values()) | {k for k, _ in TANDA.values()} | {0x1A1F, 0x25CC, 0x20, 0xA0, 0x200B, 0x200C, 0x200D}
for g in list(f.glyphs()):
    if g.glyphname == '.notdef': continue
    if g.unicode not in SIMPAN: f.removeGlyph(g)
for kode, lebar in [(0xA0, 280), (0x200B, 0), (0x200C, 0), (0x200D, 0)]:
    if kode not in [g.unicode for g in f.glyphs()]:
        f.createChar(kode).width = lebar
f[0x20].width = 280; f[0xA0].width = 280
for g in f.glyphs():
    if g.unicode >= 0x1A00 and g.unicode <= 0x1A1F: g.glyphname = 'bugi%04X' % g.unicode

f.fontname, f.familyname, f.fullname = 'ElongMaliung-Regular', 'Elong Maliung', 'Elong Maliung Regular'
f.version = '1.0'
f.copyright = ('Copyright (c) 2016-2023, Ridwan Maulana (bit.ly/Font_MenulisTradisi), with Reserved Font Name Bilangbilang. '
               'Copyright (c) 2026, Mahesa Muhammad Elba (aksara.terus.in/bilang): Elong Maliung, a modified version moved to the Unicode Buginese block.')
nama = [x for x in f.sfnt_names if x[1] == 'Trademark']
f.sfnt_names = tuple(nama) + (
    ('English (US)', 'Copyright', f.copyright),
    ('English (US)', 'Family', 'Elong Maliung'), ('English (US)', 'SubFamily', 'Regular'),
    ('English (US)', 'Fullname', 'Elong Maliung Regular'), ('English (US)', 'PostScriptName', 'ElongMaliung-Regular'),
    ('English (US)', 'Version', 'Version 1.0'),
    ('English (US)', 'Designer', 'Ridwan Maulana (original glyphs); Mahesa Muhammad Elba (Unicode Buginese encoding, mark positioning)'),
    ('English (US)', 'Vendor URL', 'https://aksara.terus.in/bilang/'),
    ('English (US)', 'License', 'This Font Software is licensed under the SIL Open Font License, Version 1.1.'),
    ('English (US)', 'License URL', 'https://openfontlicense.org'),
)
f.selection.all(); f.round()
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
for ext in ('woff2', 'ttf'):
    f.generate(os.path.join(AKAR, 'fonts', 'ElongMaliung-Regular.' + ext))
json.dump({'%04X' % g.unicode: g.width for g in f.glyphs() if g.unicode > 0}, open(os.path.join(AKAR, '_alat', 'lebar.json'), 'w'))  # dipakai buat-bilang.py
print('font selesai', len([g for g in f.glyphs()]))
