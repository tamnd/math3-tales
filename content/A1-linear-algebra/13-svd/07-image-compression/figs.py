"""The nine pictures of A1 13.7: a photograph of the town, its pieces, a page of sand, three lines, a kite in the fog, two houses in colour, and four waves."""
import struct
import zlib
from base64 import b64encode
from math import cos, pi

from sheet import GREY, INK, ORANGE, Sheet, both
from sums import COLOUR, HAND, KITE, PHOTO, SANDY, WAVES, M, N, built, pieces

TOP, LEFT, SIDE = 57, 36, 8                                 # the small frame of the first picture
TEXT = {
    'en': dict(
        eight='8 rows and 8 columns of the 19 200 numbers', left='left strip', top='upper strip', weight='weight 24 439', count=['1 piece', '5 pieces', '10 pieces', '20 pieces'], town='the town', sand='the sand',
        axis=['weight of the pieces 2 to 20', 'piece 1 is not drawn: it weighs'], lines=['lies flat', 'stands upright', 'slants'], needs=['1 piece', '1 piece', '8 pieces'], late=['10 pieces', '20 pieces', '40 pieces', 'photograph'],
        kite='kite', cord='cord', tables=['in colour', 'red table', 'green table', 'blue table'], bright='bright', dark='dark',
        road=[('Photograph', 'a table from 0 to 255'), ('Pieces', 'strip, strip, weight'), ('Heavy ones first', 'k(m + n + 1) numbers'), ('Cut off', 'below 0, above 255'), ('Look at it', 'and send more pieces')],
        titles=['A grey photograph of a small town with houses, a river, a lighthouse and a kite. A small frame at the second house is enlarged into 64 numbers',
                'A strip of light and dark at the left, another on top, and between them a picture of level bands, light above and dark below',
                'Four pictures of the town. With one piece there are only bands, with five there are houses, with ten a cloud over the second house, with twenty the cord of the kite',
                'The town and the sand from ten pieces. The bars of the town fall fast, the bars of the sand hardly at all',
                'Three squares of eight times eight dots with a flat line, an upright line and a slanted line. They need 1, 1 and 8 pieces',
                'The same detail four times. With ten pieces it is a cloud, with twenty a blurred cord appears, with forty kite and cord can be seen',
                'Two houses with red roofs in colour, and their red, green and blue tables in grey. In the red table the roofs are lighter than in the two others',
                'Four squares of eight times eight dots with waves: slow to the right, down and up again, both together, and as fine as a chessboard',
                'Five boxes: photograph, pieces, heavy ones first, cut off, look at it']),
    'vi': dict(
        eight='8 hàng, 8 cột trong số 19 200 con số', left='dải bên trái', top='dải phía trên', weight='trọng số 24 439', count=['1 mảnh', '5 mảnh', '10 mảnh', '20 mảnh'], town='thị trấn', sand='bãi cát',
        axis=['trọng số của mảnh 2 đến mảnh 20', 'không vẽ mảnh 1, trọng số'], lines=['nằm ngang', 'thẳng đứng', 'chéo'], needs=['1 mảnh', '1 mảnh', '8 mảnh'], late=['10 mảnh', '20 mảnh', '40 mảnh', 'ảnh gốc'],
        kite='con diều', cord='dây diều', tables=['ảnh màu', 'bảng đỏ', 'bảng lục', 'bảng lam'], bright='sáng', dark='tối',
        road=[('Tấm ảnh', 'bảng số từ 0 đến 255'), ('Tách mảnh', 'hai dải, một trọng số'), ('Mảnh nặng đi trước', 'k(m + n + 1) con số'), ('Cắt phần thừa', 'dưới 0 và trên 255'), ('Nhìn lại', 'rồi gửi thêm mảnh')],
        titles=['Ảnh xám chụp một thị trấn nhỏ có nhà, sông, hải đăng và con diều. Khung nhỏ ở ngôi nhà thứ hai được phóng to thành 64 con số',
                'Một dải sáng tối ở bên trái, một dải ở phía trên, ở giữa là tấm ảnh chỉ có những vệt ngang, trên sáng dưới tối',
                'Bốn tấm ảnh thị trấn. Một mảnh thì chỉ có vệt ngang, năm mảnh đã có nhà, mười mảnh có đám mây trên ngôi nhà thứ hai, hai mươi mảnh thì thấy dây diều',
                'Thị trấn và bãi cát ghép từ mười mảnh. Các thanh của thị trấn giảm nhanh, các thanh của bãi cát gần như không giảm',
                'Ba hình vuông tám hàng tám cột, có đường nằm ngang, đường thẳng đứng và đường chéo. Số mảnh cần là 1, 1 và 8',
                'Cùng một góc ảnh, bốn lần. Mười mảnh thì là đám mây, hai mươi mảnh hiện sợi dây mờ, bốn mươi mảnh thì thấy cả diều lẫn dây',
                'Hai ngôi nhà mái đỏ có màu, cùng ba bảng đỏ, lục, lam vẽ bằng màu xám. Ở bảng đỏ, mái nhà sáng hơn ở hai bảng kia',
                'Bốn hình vuông tám hàng tám cột có hình sóng: đổi chậm sang phải, giảm rồi tăng từ trên xuống, cả hai cùng lúc, và nhỏ như bàn cờ',
                'Năm ô: tấm ảnh, tách mảnh, mảnh nặng đi trước, cắt phần thừa, nhìn lại']),
}


def photo(s, rows, x, y, d):
    """A table as a picture with dots of the size d: grey for numbers, coloured for three numbers. The dots are stored without packing, so that each computer writes the same file."""
    colour = isinstance(rows[0][0], tuple)
    raw = b''.join(b'\0' + bytes(max(0, min(255, round(v))) for c in r for v in (c if colour else (c,))) for r in rows)
    blocks = [raw[i:i + 65535] for i in range(0, len(raw), 65535)]
    packed = b'\x78\x01' + b''.join(struct.pack('<BHH', i == len(blocks) - 1, len(b), len(b) ^ 0xffff) + b for i, b in enumerate(blocks)) + struct.pack('>I', zlib.adler32(raw))
    png, w, h = b'\x89PNG\r\n\x1a\n', len(rows[0]), len(rows)
    for kind, data in ((b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2 if colour else 0, 0, 0, 0)), (b'IDAT', packed), (b'IEND', b'')):
        png += struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data))
    s.add(f'<image x="{x}" y="{y}" width="{w * d:g}" height="{h * d:g}" preserveAspectRatio="none" style="image-rendering:pixelated" '
          f'href="data:image/png;base64,{b64encode(png).decode()}"/>')
    s.rect(x, y, w * d, h * d, 'none', INK, 1.2)


def hall(t, num):
    s, d = Sheet(700, 306), 2.3
    photo(s, PHOTO, 14, 14, d)
    x, y, w = 14 + LEFT * d, 14 + TOP * d, SIDE * d
    s.rect(x, y, w, w, 'none', ORANGE, 2.5)
    a, b, c = 424, 14, 32
    s.line(x + w, y, a, b, ORANGE, 1.2, '4 4')
    s.line(x + w, y + w, a, b + 8 * c, ORANGE, 1.2, '4 4')
    for i in range(SIDE):
        for j in range(SIDE):
            v = PHOTO[TOP + i][LEFT + j]
            s.rect(a + c * j, b + c * i, c, c, f'#{v:02x}{v:02x}{v:02x}', '#fff', .8)
            s.text(a + c * j + c / 2, b + c * i + c / 2 + 5, num(v), INK if v > 120 else '#fff', size=14)
    s.rect(a, b, 8 * c, 8 * c, 'none', ORANGE, 2.5)
    s.text(a + 4 * c, 296, t['eight'], size=14)
    return s


def heaviest(t, num):
    s, d = Sheet(700, 344), 2.2
    w, u, v = pieces(PHOTO)[0]
    side = 1 if sum(u) > 0 else -1
    x, y = 192, 66
    photo(s, [[255 * side * e / max(map(abs, v)) for e in v]] * 10, x, y - 36, d)
    photo(s, [[255 * side * e / max(map(abs, u))] * 10 for e in u], x - 36, y, d)
    photo(s, built(PHOTO, 1), x, y, d)
    s.text(x + 80 * d, 20, t['top'])
    s.text(x - 46, y + 60 * d, t['left'], at='end')
    s.text(x + 160 * d + 14, y + 60 * d, t['weight'], at='start', size=15, bold=True)
    for k in range(6):
        s.rect(14 + 20 * k, 306, 20, 16, f'#{51 * k:02x}{51 * k:02x}{51 * k:02x}', GREY, .8)
    s.text(14, 298, t['dark'], at='start', size=14)
    s.text(134, 298, t['bright'], at='end', size=14)
    return s


def grown(t, num):
    s, d = Sheet(700, 590), 2.1
    for n, k in enumerate((1, 5, 10, 20)):
        x, y = 10 + 344 * (n % 2), 30 + 290 * (n // 2)
        s.text(x + 80 * d, y - 9, t['count'][n], bold=True)
        photo(s, built(PHOTO, k), x, y, d)
    return s


def sand(t, num):
    s, d = Sheet(700, 438), 1.7
    for n, (table, name) in enumerate(((PHOTO, t['town']), (SANDY, t['sand']))):
        x = 40 + 348 * n
        s.text(x + 80 * d, 22, f"{name}, {t['count'][2]}", bold=True)
        photo(s, built(table, 10), x, 34, d)
        base = 380
        s.line(x, base, x + 160 * d, base, INK, 1.5)
        for k, (w, _, _) in enumerate(pieces(table)[1:20]):
            s.rect(x + 14.2 * k + 2, base - w / 18, 10.4, w / 18, ORANGE if k < 9 else GREY)
        s.text(x + 80 * d, base + 24, t['axis'][0], size=14)
        s.text(x + 80 * d, base + 44, f"{t['axis'][1]} {round(pieces(table)[0][0]):,}".replace(',', ' '), size=14)
        s.text(x + 4, base - pieces(table)[1][0] / 18 - 6, num(round(pieces(table)[1][0])), at='start', size=14)
        s.text(x + 160 * d, base - pieces(table)[19][0] / 18 - 6, num(round(pieces(table)[19][0])), at='end', size=14)
    return s


def three(t, num):
    s, c = Sheet(700, 270), 24
    for n, dark in enumerate((lambda i, j: i == 3, lambda i, j: j == 3, lambda i, j: i == j)):
        x = 30 + 224 * n
        s.text(x + 4 * c, 22, t['lines'][n], bold=True)
        for i in range(8):
            for j in range(8):
                s.rect(x + c * j, 36 + c * i, c, c, INK if dark(i, j) else '#fff', GREY, 1)
        s.text(x + 4 * c, 36 + 8 * c + 26, t['needs'][n], ORANGE if n == 2 else INK, bold=True)
    return s


def smoke(t, num):
    s, d, i0, j0, h, w = Sheet(700, 270), 4, 2, 36, 50, 41
    for n, k in enumerate((10, 20, 40, None)):
        x = 8 + 172 * n
        table = PHOTO if k is None else built(PHOTO, k)
        s.text(x + w * d / 2, 22, t['late'][n], bold=True)
        photo(s, [r[j0:j0 + w] for r in table[i0:i0 + h]], x, 34, d)
    x = 8 + 172 * 3
    s.text(x + (KITE[1] - j0) * d + 34, 34 + 24, t['kite'], at='start', size=14)
    slope = (HAND[1] - KITE[1]) / (HAND[0] - KITE[0])
    s.text(x + (KITE[1] - j0 + 12 * slope) * d + 16, 34 + (KITE[0] - i0 + 12) * d, t['cord'], at='start', size=14)
    return s


def colours(t, num):
    s, d = Sheet(700, 340), 4.8
    crop = [row[2:68] for row in COLOUR[48:76]]
    for n in range(4):
        x, y = 16 + 352 * (n % 2), 30 + 164 * (n // 2)
        s.text(x + 33 * d, y - 9, t['tables'][n], bold=True)
        photo(s, crop if n == 0 else [[c[n - 1] for c in r] for r in crop], x, y, d)
    return s


def waves(t, num):
    s, c = Sheet(700, 186), 19
    for n, (a, b) in enumerate(WAVES):
        x = 16 + 172 * n
        photo(s, [[127.5 * (1 + cos((2 * i + 1) * a * pi / 16) * cos((2 * j + 1) * b * pi / 16)) for j in range(8)] for i in range(8)], x, 16, c)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=204)
    return s


assert len(PHOTO) == M and len(PHOTO[0]) == N


def draw(lang, t, num):
    pictures = (hall, heaviest, grown, sand, three, smoke, colours, waves, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
