"""The pictures of T1 1.7."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import EVENINGS, STRIP, VISITED, WEIGHTS


def place(cx, cy, r, k, n):
    """Place k of n on a circle: 0 at the top, then clockwise."""
    a = 2 * pi * k / n
    return cx + r * sin(a), cy - r * cos(a)


TEXT = {
    'en': dict(t1='The first five moves of the salt', chairs='97 chairs', evening='evening', chair='chair', t2='Fourteen products', square='squaring: 9', three='times 3: 5', t3='The weights that make 1000', on='on the scales', off='not needed',
               t4='The two rows of the inverse', rest='remainder', times='times 36', minus=('less {} times', 'the last'), inv='−35 is chair 62', t6='The chairs that the salt visits', yes='salt: 48 chairs', no='none: 48 chairs', zero='not counted',
               t5='The road of this tale', road=[('Evening 1000', 'three times each evening'), ('Halve and square', '14 products'), ('Weights', 'the binary digits'), ('Rounds of 96', 'for the exponent'),
                                                 ('Two rows', 'the inverse of 36'), ('Forty-eight', 'half of the chairs')]),
    'vi': dict(t1='Năm lần chuyển đầu tiên của lọ muối', chairs='97 ghế', evening='tối', chair='ghế', t2='Mười bốn phép nhân', square='bình phương: 9', three='nhân 3: 5', t3='Những quả cân hợp thành 1000', on='trên đĩa cân', off='không cần',
               t4='Hai hàng để tìm nghịch đảo', rest='số dư', times='mấy lần 36', minus=('bớt {} lần', 'ô trước'), inv='−35 là ghế 62', t6='Các ghế lọ muối ghé qua', yes='có muối: 48 ghế', no='không: 48 ghế', zero='không tính',
               t5='Con đường của truyện này', road=[('Tối 1000', 'mỗi tối gấp ba'), ('Chia đôi, bình phương', '14 phép nhân'), ('Quả cân', 'chữ số nhị phân'), ('Vòng 96', 'dành cho số mũ'),
                                                    ('Hai hàng', 'nghịch đảo của 36'), ('Bốn mươi tám', 'một nửa số ghế')]),
}


def draw(lang, t, num):
    s = Sheet(700, 330)
    cx, cy, r = 350, 165, 122
    for k in range(97):
        s.dot(*place(cx, cy, r, k, 97), GREY, 2.6)
    way = VISITED[:6]
    for a, b in zip(way, way[1:], strict=False):
        x1, y1 = place(cx, cy, r - 5, a, 97)
        x2, y2 = place(cx, cy, r - 11, b, 97)
        s.arrow(x1, y1, x2, y2, BLUE, 2.4, head=10)
    for k in way:
        s.dot(*place(cx, cy, r, k, 97), ORANGE, 7)
        x, y = place(cx, cy + 6, r + 26, k, 97)
        s.text(x, y, k, bold=True, size=18)
    s.text(12, 30, t['chairs'], at='start', bold=True)
    for i, k in enumerate(way):
        s.text(528, 104 + 27 * i, f'{t["evening"]} {i}', at='start')
        s.text(690, 104 + 27 * i, f'{t["chair"]} {k}', at='end', bold=True)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 268)
    at = [(66 + 142 * k, 78) for k in range(5)] + [(634 - 142 * k, 186) for k in range(5)]
    for (x1, y1), (x2, y2) in zip(at, at[1:], strict=False):
        if y1 == y2:
            d = 1 if x2 > x1 else -1
            s.arrow(x1 + 36 * d, y1, x2 - 38 * d, y2, INK, 2.6)
        else:
            s.arrow(x1, y1 + 42, x2, y2 - 42, INK, 2.6)
    for i, ((x, y), (e, k)) in enumerate(zip(at, EVENINGS, strict=True)):
        s.rect(x - 34, y - 24, 68, 48, SAND if i < 9 else ORANGE, INK, 2, 8)
        s.text(x, y + 7, k, '#fff' if i == 9 else INK, bold=True, size=20)
        s.text(x, y - 32 if i < 5 else y + 42, f'{t["evening"]} {e}', size=15)
        if e % 2 and i:
            s.dot(x - 34 if i < 5 else x + 34, y + 24 if i < 5 else y - 24, BLUE, 13)
            s.text(x - 34 if i < 5 else x + 34, y + 29 if i < 5 else y - 19, '·3', '#fff', bold=True, size=14)
    s.arrow(206, 252, 246, 252, INK, 2.6)
    s.text(254, 257, t['square'], at='start', size=15)
    s.dot(430, 251, BLUE, 12)
    s.text(430, 256, '·3', '#fff', bold=True, size=14)
    s.text(450, 257, t['three'], at='start', size=15)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 250)
    for i, (w, k) in enumerate(reversed(WEIGHTS)):
        x, used = 52 + 66 * i, bool(1000 & w)
        h = 74 - 5 * i
        s.poly([(x - 20, 128), (x + 20, 128), (x + 25, 128 - h), (x - 25, 128 - h)], ORANGE if used else '#fff', INK if used else GREY, 2)
        s.ring(x, 128 - h - 7, 6, 6, INK if used else GREY, 2, dash=None)
        s.text(x, 122, w, '#fff' if used else INK, bold=True, size=16)
        s.text(x, 176, k, INK if used else GREY, bold=used, size=18 if used else 15)
    s.line(20, 130, 680, 130, INK, 3)
    s.text(20, 154, t['chair'], at='start', size=14)
    s.poly([(204, 234), (226, 234), (229, 214), (201, 214)], ORANGE, INK, 1.6)
    s.text(238, 231, t['on'], at='start', size=15)
    s.poly([(404, 234), (426, 234), (429, 214), (401, 214)], '#fff', GREY, 1.6)
    s.text(438, 231, t['off'], at='start', size=15)
    s.save('03', lang, t['t3'])

    r, c, q = STRIP
    s = Sheet(700, 254)
    s.text(12, 88, t['rest'], at='start', size=15)
    s.text(12, 148, t['times'], at='start', size=15)
    for i, (a, b) in enumerate(zip(r, c, strict=True)):
        x = 112 + 82 * i
        last = i == len(r) - 1
        s.cell(x, 58, 62, 46, num(a), BLUE, .2, bold=True)
        s.cell(x, 118, 62, 46, num(b), ORANGE, .95 if last else .2, '#fff' if last else INK, True)
        if i > 1:
            s.path(f'M{x - 133} 52C{x - 118} 22 {x + 16} 22 {x + 29} 48', stroke=GREY if i % 2 else INK, width=1.8)
            s.poly([(x + 31, 56), (x + 25, 45), (x + 35, 44)], fill=GREY if i % 2 else INK)
            s.text(x + 31, 186, t['minus'][0].format(q[i - 2]), size=14)
            s.text(x + 31, 204, t['minus'][1], size=14)
    s.text(674, 236, t['inv'], at='end', bold=True)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('05', lang, t['t5'])

    s = Sheet(700, 270)
    for k in range(97):
        x, y, got = 12 + 35 * (k % 14), 12 + 35 * (k // 14), k in VISITED
        s.rect(x, y, 32, 32, ORANGE if got else '#fff', INK if k else None, 1.4, 5)
        s.text(x + 16, y + 22, k, '#fff' if got else INK if k else GREY, bold=got)
    for x, y, d in ((12, 12, 32), (522, 176, 26)):
        s.path(f'M{x} {y}h{d}v{d}h-{d}z', stroke=GREY, width=1.6, extra='stroke-dasharray="4 4"')
    s.text(535, 194, 0, GREY, size=14)
    s.text(558, 195, t['zero'], at='start', size=14, bold=True)
    s.rect(522, 88, 26, 26, ORANGE, INK, 1.4, 5)
    s.text(558, 107, t['yes'], at='start', size=14, bold=True)
    s.rect(522, 132, 26, 26, '#fff', INK, 1.4, 5)
    s.text(558, 151, t['no'], at='start', size=14, bold=True)
    s.save('06', lang, t['t6'])


both(draw, TEXT)
