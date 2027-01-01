"""The nine pictures of D11 5.3, drawn from the stain of sums.py."""
from itertools import combinations

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import NEEDLE, PARTS, PIECES, STAIN, TILES, whole_squares, widest

TILE, PAINT, TEAL = '#efe6d6', '#6f9fd0', '#2f7f6f'
YELLOW, BROWN = '#f2dc8c', '#b07f45'  # one layer of paper against the light, and two
TEXT = {
    'en': dict(corner=['a corner', 'of four tiles'], one='1 tile = 20 cm', wide='18 cm', high='19 cm', side='20 cm', places=['upper left', 'upper right', 'lower left', 'lower right'], single='one layer', double='two layers', bare='no paper', needle='needle',
               left='11 cm', top='7 cm', right='20 cm', down='20 cm', word='WELCOME', hole='hole and tack', leave='without these sides', thin='a thin streak', area=['area: 1 tile', 'area: almost 0'], covers=['covers 1 corner', 'covers 2 corners'],
               road=[('A mat like the stain', 'two corners under it?'), ('Neighbouring corners', 'fail: nowhere 20 cm wide'), ('Place in the tile', 'the box of a point'),
                     ('Area, not number', '436 is more than 400'), ('Two layers', 'one needle, two holes'), ('Whole tiles apart', 'two corners, two tacks')],
               titles=['A slanting stain on four tiles. Dots mark the corners of tiles, and one of them is covered',
                       'The stain on squared paper with the numbers 199, 46, 25 and 166 on its four tiles',
                       'The widest place of the stain is 18 cm, the highest 19 cm, and the side of a tile is 20 cm',
                       'Four pieces of the stain, each in the frame of its tile',
                       'The four pieces on one another in one frame, with a needle 11 cm from the left and 7 cm from the top',
                       'The stain with two holes, one tile to the side and one tile down from each other',
                       'The mat with both holes on corners of tiles',
                       'A tile without its right and lower side covers one corner, a thin slanting streak covers two',
                       'Six steps from the mat to the two tacks']),
    'vi': dict(corner=['góc của', 'bốn viên gạch'], one='1 viên gạch = 20 cm', wide='18 cm', high='19 cm', side='20 cm', places=['trên, bên trái', 'trên, bên phải', 'dưới, bên trái', 'dưới, bên phải'], single='một lớp', double='hai lớp', bare='không có giấy', needle='cây kim',
               left='11 cm', top='7 cm', right='20 cm', down='20 cm', word='XIN CHÀO', hole='lỗ kim và đinh', leave='bỏ hai cạnh này', thin='vệt mảnh', area=['diện tích: 1 viên gạch', 'diện tích: gần bằng 0'], covers=['che 1 góc', 'che 2 góc'],
               road=[('Thảm hình vết sơn', 'che được hai góc gạch?'), ('Hai góc cạnh nhau', 'hỏng: không đâu rộng 20 cm'), ('Vị trí trong viên gạch', 'là hộp của mỗi điểm'),
                     ('Diện tích thay số đếm', '436 lớn hơn 400'), ('Có chỗ hai lớp', 'một kim, hai lỗ'), ('Cách nhau chẵn viên', 'hai góc, hai đinh')],
               titles=['Vết sơn nằm xiên trên bốn viên gạch. Các chấm là góc gạch, vết sơn che một góc',
                       'Vết sơn trên giấy kẻ ô, với các số 199, 46, 25 và 166 trên bốn viên gạch',
                       'Chỗ rộng nhất của vết sơn là 18 cm, chỗ cao nhất là 19 cm, còn cạnh viên gạch là 20 cm',
                       'Bốn mảnh của vết sơn, mỗi mảnh trong khung của viên gạch mình',
                       'Bốn mảnh chồng trong một khung, cây kim cách mép trái 11 cm và cách mép trên 7 cm',
                       'Vết sơn với hai lỗ kim, lỗ này cách lỗ kia một viên sang ngang và một viên xuống dưới',
                       'Tấm thảm có hai lỗ kim đều nằm trên góc gạch',
                       'Viên gạch bỏ cạnh phải và cạnh dưới che một góc, vệt mảnh chạy chéo che hai góc',
                       'Sáu bước từ tấm thảm đến hai chiếc đinh']),
}


def grid(s, x0, y0, u, n, m, dots=True):
    for r in range(m):
        for c in range(n):
            s.rect(x0 + u * c, y0 + u * r, u, u, TILE, '#a59a88', 1.8)
    if dots:
        for r in range(1, m):
            for c in range(1, n):
                s.dot(x0 + u * c, y0 + u * r, INK, 4.5)


def shape(s, x0, y0, u, points, fill=PAINT, opacity=.85, width=2):
    s.poly([(x0 + u * x, y0 + u * y) for x, y in points], fill, INK, width, opacity)


def hole(s, x, y):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="#fff" stroke="{ORANGE}" stroke-width="3.5"/>')


def first(s, t):
    x0, y0, u = 130, 12, 90
    grid(s, x0, y0, u, 4, 3, dots=False)
    shape(s, x0 + u, y0, u, STAIN)
    for r in range(1, 3):
        for c in range(1, 4):
            s.dot(x0 + u * c, y0 + u * r, INK, 5.5)
    s.size(x0, y0 + 3 * u + 16, x0 + u, y0 + 3 * u + 16, '')
    s.text(x0 + u + 14, y0 + 3 * u + 21, t['one'], at='start', size=15)
    s.dot(530, 112, INK, 5.5)
    for k, w in enumerate(t['corner']):
        s.text(546, 117 + 20 * k, w, at='start', size=15)


def second(s, t):
    x0, y0, u = 199, 14, 160
    s.rect(x0, y0, 2 * u, 2 * u, '#fff')
    q = u / PARTS
    for c, r in PIECES:
        for i, j in whole_squares(c, r):
            s.rect(x0 + u * c + q * i, y0 + u * r + q * j, q, q, '#a9c7e6')
    for k in range(2 * PARTS + 1):
        s.line(x0 + q * k, y0, x0 + q * k, y0 + 2 * u, '#d5d5d5', .7)
        s.line(x0, y0 + q * k, x0 + 2 * u, y0 + q * k, '#d5d5d5', .7)
    shape(s, x0, y0, u, STAIN, 'none', 1, 2.4)
    for k in range(3):
        s.line(x0 + u * k, y0, x0 + u * k, y0 + 2 * u, INK, 2.4)
        s.line(x0, y0 + u * k, x0 + 2 * u, y0 + u * k, INK, 2.4)
    for (c, r), (x, y) in {(0, 0): (.5, .5), (1, 1): (.5, .5), (1, 0): (.56, .5), (0, 1): (.44, .5)}.items():
        px, py = x0 + u * (c + x), y0 + u * (r + y)
        s.rect(px - 20, py - 14, 40, 26, '#fff', r=6, opacity=.9)
        s.text(px, py + 6, TILES[c, r], bold=True, size=18)
    for k, (c, r) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
        s.text(x0 - 14 if c == 0 else x0 + 2 * u + 14, y0 + u * (r + .5) + 5, t['places'][k], at='end' if c == 0 else 'start', size=15)


def third(s, t):
    x0, y0, u = 250, 20, 130
    grid(s, x0, y0, u, 2, 2, dots=False)
    shape(s, x0, y0, u, STAIN, opacity=.6)
    w, y, x = widest(1)
    s.line(x0 + u * x, y0 + u * y, x0 + u * (x + w), y0 + u * y, ORANGE, 5)
    s.line(x0 - 12, y0 + u * y, x0 + u * x - 4, y0 + u * y, ORANGE, 1.5, dash='4 4')
    s.text(x0 - 20, y0 + u * y + 6, t['wide'], ORANGE, at='end', bold=True, size=18)
    h, x, y = widest(0)
    s.line(x0 + u * x, y0 + u * y, x0 + u * x, y0 + u * (y + h), TEAL, 5)
    s.line(x0 + u * x, y0 + u * (y + h) + 4, x0 + u * x, y0 + 2 * u + 12, TEAL, 1.5, dash='4 4')
    s.text(x0 + u * x, y0 + 2 * u + 30, t['high'], TEAL, bold=True, size=18)
    s.size(x0 + 2 * u + 22, y0, x0 + 2 * u + 22, y0 + u, '')
    s.text(x0 + 2 * u + 36, y0 + u / 2 + 6, t['side'], at='start', bold=True, size=18)


def fourth(s, t):
    u = 136
    for k, (c, r) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
        x0 = 24 + 172 * k
        s.rect(x0, 14, u, u, '#fff')
        shape(s, x0 - u * c, 14 - u * r, u, PIECES[c, r], '#e9d27c', 1)
        s.rect(x0, 14, u, u, stroke=INK, width=2.4)
        s.text(x0 + u / 2, 14 + u + 24, t['places'][k], size=15)


def stack(s, x0, y0, u):
    s.rect(x0, y0, u, u, '#fff')
    for c, r in PIECES:
        shape(s, x0 - u * c, y0 - u * r, u, PIECES[c, r], YELLOW, 1, 1.6)
    # where two pieces overlap: the one seen through the outline of the other
    for k, (a, b) in enumerate(combinations(PIECES, 2)):
        way = 'M' + 'L'.join(f'{x0 + u * (x - a[0]):.1f} {y0 + u * (y - a[1]):.1f}' for x, y in PIECES[a]) + 'Z'
        s.add(f'<clipPath id="stain-pair-{k}"><path d="{way}"/></clipPath><g clip-path="url(#stain-pair-{k})">')
        s.poly([(x0 + u * (x - b[0]), y0 + u * (y - b[1])) for x, y in PIECES[b]], BROWN)
        s.add('</g>')
    for c, r in PIECES:
        shape(s, x0 - u * c, y0 - u * r, u, PIECES[c, r], 'none', 1, 1.6)
    s.rect(x0, y0, u, u, stroke=INK, width=2.8)


def fifth(s, t):
    x0, y0, u = 210, 40, 240
    stack(s, x0, y0, u)
    x, y = x0 + u * NEEDLE[0] / PARTS, y0 + u * NEEDLE[1] / PARTS
    s.line(x0, y, x - 8, y, INK, 2, dash='5 4')
    s.line(x, y0, x, y - 8, INK, 2, dash='5 4')
    for px, py, w in ((x0 + 58, y - 15, t['left']), (x - 32, y0 + 24, t['top'])):
        s.rect(px - 27, py - 13, 54, 24, '#fff', r=5, opacity=.92)
        s.text(px, py + 5, w, bold=True, size=15)
    hole(s, x, y)
    s.line(x + 5, y - 5, 500, 30, GREY, 3)
    s.text(508, 32, t['needle'], at='start')
    for k, (fill, w) in enumerate((('#fff', t['bare']), (YELLOW, t['single']), (BROWN, t['double']))):
        s.rect(490, 130 + 42 * k, 28, 28, fill, INK, 1.6, r=3)
        s.text(530, 150 + 42 * k, w, at='start')


def sixth(s, t):
    x0, y0, u = 190, 16, 160
    grid(s, x0, y0, u, 2, 2, dots=False)
    shape(s, x0, y0, u, STAIN, opacity=.55)
    a, b = NEEDLE[0] / PARTS, NEEDLE[1] / PARTS
    p, q = (x0 + u * a, y0 + u * b), (x0 + u * (1 + a), y0 + u * (1 + b))
    s.line(*p, q[0], p[1], ORANGE, 3.5)
    s.line(q[0], p[1], *q, ORANGE, 3.5)
    for c, r in ((0, 0), (1, 1)):
        x, y = x0 + u * (c + a), y0 + u * (r + b)
        s.line(x0 + u * c, y, x, y, INK, 2, dash='5 4')
        s.line(x, y0 + u * r, x, y, INK, 2, dash='5 4')
    hole(s, *p)
    hole(s, *q)
    for x, y, w, colour in ((p[0] + 104, p[1] - 21, t['right'], ORANGE), (q[0] - 38, q[1] - 92, t['down'], ORANGE),
                            (x0 + 42, p[1] + 20, t['left'], INK), (x0 + u + 42, q[1] + 20, t['left'], INK), (p[0] + 31, y0 + 26, t['top'], INK), (q[0] + 33, y0 + u + 26, t['top'], INK)):
        s.rect(x - 27, y - 13, 54, 24, '#fff', r=6, opacity=.92)
        s.text(x, y + 5, w, colour, size=15, bold=True)


def seventh(s, t):
    x0, y0, u = 60, 12, 112
    grid(s, x0, y0, u, 4, 3, dots=False)
    a, b = NEEDLE[0] / PARTS, NEEDLE[1] / PARTS
    shape(s, x0 + u * (1 - a) + u, y0 + u * (1 - b), u, STAIN, '#e9d27c', .9)
    for r in range(1, 3):
        for c in range(1, 4):
            s.dot(x0 + u * c, y0 + u * r, INK, 4.5)
    cx, cy = x0 + 2.5 * u, y0 + 1.5 * u
    s.text(cx - 7, cy + 4, t['word'], BLUE, bold=True, size=14)
    for k in (0, 1):
        hole(s, x0 + u * (2 + k), y0 + u * (1 + k))
    hole(s, 540, 180)
    s.text(556, 185, t['hole'], at='start', size=15)


def eighth(s, t):
    for k, x0 in enumerate((70, 420)):
        u = 70
        grid(s, x0, 14, u, 3, 3, dots=False)
        if k == 0:
            x, y = x0 + u * .55, 14 + u * .6
            s.rect(x, y, u, u, PAINT, opacity=.85)
            s.line(x, y, x + u, y, INK, 3)
            s.line(x, y, x, y + u, INK, 3)
            s.line(x + u, y, x + u, y + u, ORANGE, 2.5, dash='5 5')
            s.line(x, y + u, x + u, y + u, ORANGE, 2.5, dash='5 5')
            s.line(x + u + 4, y + u * .5, x0 + 3 * u + 10, y + u * .5, ORANGE, 1.4)
            for j, w in enumerate(split(t['leave'])):
                s.text(x0 + 3 * u + 14, y + u * .5 - 4 + 20 * j, w, ORANGE, at='start', size=14)
        else:
            a, b = (x0 + u, 14 + u), (x0 + 2 * u, 14 + 2 * u)
            s.line(a[0] - 9, a[1] - 9, b[0] + 9, b[1] + 9, PAINT, 9)
        for r in (1, 2):
            for c in (1, 2):
                s.dot(x0 + u * c, 14 + u * r, INK, 5)
        s.text(x0 + 1.5 * u, 14 + 3 * u + 26, t['area'][k])
        s.text(x0 + 1.5 * u, 14 + 3 * u + 50, t['covers'][k], bold=True)


def split(words):
    parts = words.split()
    return [' '.join(parts[:2]), ' '.join(parts[2:])]


def draw(lang, t, num):
    for k, (paint, high) in enumerate(((first, 306), (second, 348), (third, 318), (fourth, 186), (fifth, 296), (sixth, 352), (seventh, 360), (eighth, 284), (lambda s, t: s.road(t['road'], w=212), 214))):
        s = Sheet(700, high)
        paint(s, t)
        s.save(f'0{k + 1}', lang, t['titles'][k])


both(draw, TEXT)
