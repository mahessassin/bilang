# Membuat font "Elong Maliung": huruf Lontara Bilang-bilang yang ditaruh pada kode Unicode Bugis/Lontara (U+1A00–U+1A1F).
# Bilang-bilang adalah sandi aksara Lontara: setiap huruf diganti bentuk angka Arab Timur (nilai abjad huruf Arab
# padanannya) yang dibaringkan, sedangkan tanda vokal dan tanda baca tetap tanda Lontara. ba = 2 (٢), ka = 20, ra = 200:
# bentuk ٢ dengan garis tegak pendek, sedang, panjang. Huruf untuk bunyi Melayu dan Bugis diberi titik (ga, ca, nya, nga),
# huruf sengau diberi garis diakritik (ngka, nra, nca) atau palang (mpa). Lontara ha tidak punya padanan Bilang-bilang,
# jadi U+1A16 sengaja tidak ada di font ini (tampil dengan font Lontara biasa).
# Bentuk huruf mengikuti tabel Bilang-bilang (Matthes 1883, lewat Wikipedia dan Omniglot), digambar ulang dengan goresan bulat.
# Nama font dari élong maliung bettuanna, puisi Bugis bermakna tersembunyi yang biasa ditulis dengan Bilang-bilang.
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os, psMat, math

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEBAL = 44
H = 300              # tinggi badan huruf
SISI = 45

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'ElongMaliung-Regular', 'Elong Maliung', 'Elong Maliung Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '0.1'
f.em = 1000
f.ascent, f.descent = 850, 250
f.os2_winascent, f.os2_windescent = 950, 350
f.hhea_ascent, f.hhea_descent = 950, -350
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 850, -250, 0
SKRIP = (('DFLT', ('dflt',)), ('bugi', ('dflt',)))


def C(x1, y1, x2, y2, x, y):
    return ('c', x1, y1, x2, y2, x, y)


def lingkar(x, y, r):
    k = r * 0.5523
    return [(x, y + r), C(x + k, y + r, x + r, y + k, x + r, y), C(x + r, y - k, x + k, y - r, x, y - r),
            C(x - k, y - r, x - r, y - k, x - r, y), C(x - r, y + k, x - k, y + r, x, y + r)]


def gambar(g, jalur, tebal=TEBAL, titik_=()):
    lapis = fontforge.layer()
    for gores in jalur:
        c = fontforge.contour()
        c.moveTo(*gores[0])
        for t in gores[1:]:
            if t[0] == 'c': c.cubicTo((t[1], t[2]), (t[3], t[4]), (t[5], t[6]))
            else: c.lineTo(*t)
        lapis += c
    if jalur:
        lapis = lapis.stroke('circular', tebal, 'round', 'round')
    for x, y, r in titik_:
        k = r * 0.5523
        c = fontforge.contour()
        c.moveTo(x, y + r)
        c.cubicTo((x + k, y + r), (x + r, y + k), (x + r, y)); c.cubicTo((x + r, y - k), (x + k, y - r), (x, y - r))
        c.cubicTo((x - k, y - r), (x - r, y - k), (x - r, y)); c.cubicTo((x - r, y + k), (x - k, y + r), (x, y + r))
        c.closed = True
        lapis += c
    g.layers['Fore'] = g.layers['Fore'] + lapis
    g.removeOverlap()


T = 30   # jari-jari titik
# Bentuk dasar yang dipakai berulang (sumbu y ke atas, badan huruf 90–300)
MANGKUK = [(32, 150), C(60, 112, 100, 100, 148, 100), C(220, 104, 262, 160, 262, 300)]          # ٢ dibaringkan: mangkuk naik ke kanan
TEGAK_PENDEK = [(45, 300), (22, 92)]                                                              # ba (2)
TEGAK_SEDANG = [(42, 300), C(16, 215, 10, 110, 60, -5)]                                           # ka (20)
TEGAK_PANJANG = [(42, 300), C(8, 190, 18, 40, 80, -125)]                                          # ra (200)
def cermin(jalur, lebar=262):
    return [[(lebar - p[0], p[1]) if p[0] != 'c' else ('c', lebar - p[1], p[2], lebar - p[3], p[4], lebar - p[5], p[6]) for p in g] for g in jalur]
TIGA = [[(32, 150), C(52, 108, 175, 92, 195, 150)], [(195, 120), (199, 262)], [(195, 140), C(215, 100, 250, 98, 280, 100), C(330, 104, 352, 160, 350, 300)]]  # ٣: dua mangkuk dan gigi
EMPAT = [(308, 125), C(312, 230, 282, 296, 242, 296), C(202, 296, 184, 270, 186, 230), (190, 160), (40, 172)]                  # ٤: lengkung dan zig-zag
PALANG = [(-25, 248), (105, 258)]                                                                  # garis diakritik huruf sengau
TITIK3_ATAS = lambda x, y: [(x, y + 70, T), (x - 45, y, T), (x + 45, y, T)]
TITIK3_BAWAH = lambda x, y: [(x - 35, y, T), (x + 35, y, T), (x, y - 70, T)]
KONS = {
    # nama: (kode, jalur, titik)
    'ka':   (0x1A00, [TEGAK_SEDANG, MANGKUK], ()),
    'ga':   (0x1A01, [TEGAK_SEDANG, MANGKUK], [(185, 28, T)]),
    'nga':  (0x1A02, [[(0, 210), (130, 40), (260, 210)]], TITIK3_ATAS(130, 262)),
    'ngka': (0x1A03, [TEGAK_SEDANG, MANGKUK, PALANG], ()),
    'pa':   (0x1A04, [[(0, 40), (125, 300), (250, 40)]], ()),
    'ba':   (0x1A05, [TEGAK_PENDEK, MANGKUK], ()),
    'ma':   (0x1A06, [EMPAT + [(118, -15)]], ()),
    'mpa':  (0x1A07, [[(0, 40), (125, 300), (250, 40)], [(30, 135), (220, 135)]], ()),
    'ta':   (0x1A08, [EMPAT + [C(100, 110, 112, 0, 78, -120)]], ()),
    'da':   (0x1A09, [EMPAT + [(105, 52)]], ()),
    'na':   (0x1A0A, [[(300, 42), (300, 255), C(300, 305, 190, 315, 165, 270), C(145, 232, 175, 198, 235, 196)],
                      [(235, 196), C(135, 196, 95, 150, 110, 90), C(122, 50, 190, 38, 300, 42)]], ()),
    'nra':  (0x1A0B, [TEGAK_PANJANG, MANGKUK, PALANG], ()),
    'ca':   (0x1A0C, TIGA + [TEGAK_PENDEK], TITIK3_BAWAH(230, 20)),
    'ja':   (0x1A0D, TIGA + [TEGAK_PENDEK], ()),
    'nya':  (0x1A0E, [[(50, 205), (50, 50)]], TITIK3_ATAS(50, 268)),
    'nyca': (0x1A0F, TIGA + [TEGAK_PENDEK, PALANG], TITIK3_BAWAH(230, 20)),
    'ya':   (0x1A10, [[(50, 300), (50, 92)]], ()),
    'ra':   (0x1A11, [TEGAK_PANJANG, MANGKUK], ()),
    'la':   (0x1A12, TIGA + [TEGAK_SEDANG], ()),
    'wa':   (0x1A13, cermin([TEGAK_PENDEK, MANGKUK]), ()),
    'sa':   (0x1A14, cermin([TEGAK_SEDANG, MANGKUK]), ()),
    'a':    (0x1A15, [[(50, 300), (50, 92)]], ()),
}


def huruf(nama, kode, jalur, titik_):
    g = f.createChar(kode, nama)
    gambar(g, jalur, titik_=titik_)
    x0, y0, x1, y1 = g.boundingBox()
    g.transform(psMat.translate(SISI - x0, 0))
    g.width = int(x1 - x0 + 2 * SISI)
    cx = g.width / 2
    g.addAnchorPoint('atas', 'base', cx, max(y1, H) + 60)
    g.addAnchorPoint('bawah', 'base', cx, min(y0, 0) - 95)   # lebih rendah dari titik huruf ga agar tanda u tidak tertukar
    g.glyphclass = 'baseglyph'
    return g


f.addLookup('jangkar-atas', 'gpos_mark2base', (), (('mark', SKRIP),))
f.addLookupSubtable('jangkar-atas', 'jangkar-atas-1')
f.addAnchorClass('jangkar-atas-1', 'atas')
f.addLookup('jangkar-bawah', 'gpos_mark2base', (), (('mark', SKRIP),), 'jangkar-atas')
f.addLookupSubtable('jangkar-bawah', 'jangkar-bawah-1')
f.addAnchorClass('jangkar-bawah-1', 'bawah')

for nama, (kode, jalur, titik_) in KONS.items():
    huruf(nama, kode, jalur, titik_)


# ---------------- Tanda ----------------
def tanda(kode, nama, jangkar, jalur, titik_=(), tebal=TEBAL * 0.8):
    g = f.createChar(kode, nama)
    gambar(g, jalur, tebal=tebal, titik_=titik_)
    g.width = 0
    g.glyphclass = 'mark'
    g.addAnchorPoint(jangkar, 'mark', 0, 0)
    return g

def berjarak(kode, nama, jalur, titik_=(), tebal=TEBAL, sisi=30):
    g = f.createChar(kode, nama)
    gambar(g, jalur, tebal=tebal, titik_=titik_)
    x0, y0, x1, y1 = g.boundingBox()
    g.transform(psMat.translate(sisi - x0, 0))
    g.width = int(x1 - x0 + 2 * sisi)
    g.glyphclass = 'baseglyph'
    g.addAnchorPoint('atas', 'base', g.width / 2, H + 60)
    g.addAnchorPoint('bawah', 'base', g.width / 2, -60)
    return g

tanda(0x1A17, 'vokal-i', 'atas', [], titik_=[(0, 0, T)])                    # i: titik di atas
tanda(0x1A18, 'vokal-u', 'bawah', [], titik_=[(0, 0, T)])                   # u: titik di bawah
berjarak(0x1A19, 'vokal-e', [[(70, 190), (0, 130), (70, 70)]], sisi=12)            # é: kait di depan huruf
berjarak(0x1A1A, 'vokal-o', [[(0, 190), (70, 130), (0, 70)]], sisi=12)              # o: kait di belakang huruf
tanda(0x1A1B, 'vokal-pepet', 'atas', [[(-45, 0), (0, 45), (45, 0)]], tebal=TEBAL * 0.75)   # e pepet: kait di atas
berjarak(0x1A1E, 'pallawa', [], titik_=[(0, 90, T + 4), (0, 210, T + 4)], sisi=50)   # pallawa: dua titik
g = berjarak(0x1A1F, 'akhir-bagian', [lingkar(0, 150, 42), lingkar(84, 234, 42), lingkar(168, 150, 42), lingkar(84, 66, 42)], tebal=TEBAL * 0.75, sisi=50)

# Lingkaran putus-putus untuk menampilkan tanda sendirian
g = f.createChar(0x25CC, 'uni25CC')
gambar(g, [], titik_=[(200 + 110 * math.cos(t * 0.5236), 150 + 110 * math.sin(t * 0.5236), 15) for t in range(12)])
g.width = 400; g.glyphclass = 'baseglyph'
g.addAnchorPoint('atas', 'base', 200, H + 60); g.addAnchorPoint('bawah', 'base', 200, -60)

for kode, lebar in [(0x20, 280), (0xA0, 280), (0x200B, 0), (0x200C, 0), (0x200D, 0)]:
    g = f.createChar(kode); g.width = lebar

# Perbesar semua huruf 1,4 kali agar sebanding dengan tinggi huruf Latin
f.selection.all(); f.transform(psMat.scale(1.4))
for kode in (0x20, 0xA0):
    f[kode].width = 280
f.selection.all(); f.round(); f.canonicalContours(); f.canonicalStart()
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
for ext in ('woff2', 'ttf'):
    f.generate(os.path.join(AKAR, 'fonts', 'ElongMaliung-Regular.' + ext))
import json
json.dump({'%04X' % g.unicode: g.width for g in f.glyphs() if g.unicode > 0}, open(os.path.join(AKAR, '_alat', 'lebar.json'), 'w'))  # dipakai buat-bilang.py
print('font selesai', len([g for g in f.glyphs()]))
