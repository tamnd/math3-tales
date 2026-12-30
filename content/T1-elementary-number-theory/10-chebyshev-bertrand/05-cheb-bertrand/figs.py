"""The six pictures of T1 10.5, drawn from the chain, the wall and the bricks in sums.py."""
from math import log2, log10, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CHAIN, PRIMES, bricks, wall

LIGHT = '#f6c945'
TEXT = {
    'en': dict(
        parts=['small houses', 'middle houses', 'the four sevens', 'the houses that are not there'],
        gives=['each at most 2n', 'together less than 4²ⁿᐟ³', 'nothing', 'nothing tonight'], marks=['1', '√2n', '2n/3', 'n', '2n'],
        hole='missing: n/3 · log₁₀ 4', fill='small houses: (1 + √2n) · log₁₀ 2n', stone='stone n', digits='digits',
        wall='the wall', at_least='at least', build='the bricks', small='small houses', middle='middle houses', missing='missing',
        less='less than', chain='the chain', bill='the bill with the bricks', on='and on', squares='squares',
        titles=['A road from 2 to 631 with eleven houses. An arc goes from each house to the next',
                'A road with four parts and what each of them gives to the number in the middle',
                'Two curves over n from 0 to 1000 that cross at 467',
                'Two columns. The wall is at least ten to the power of 598, the bricks stay below ten to the power of 549, and about 50 digits are missing',
                'The road from 1 to 144 with long marks at the squares and points at the primes',
                'Two bars. The chain reaches from 1 to 630, the bill from 512 on, and they overlap']),
    'vi': dict(
        parts=['nhà nhỏ', 'nhà ở giữa', 'bốn chú 7', 'những nhà không có ở đó'],
        gives=['mỗi nhà không quá 2n', 'cả nhóm dưới 4²ⁿᐟ³', 'không góp gì', 'đêm nay không góp gì'], marks=['1', '√2n', '2n/3', 'n', '2n'],
        hole='chỗ thiếu: n/3 · log₁₀ 4', fill='nhà nhỏ: (1 + √2n) · log₁₀ 2n', stone='mốc n', digits='chữ số',
        wall='bức tường', at_least='ít nhất', build='số gạch', small='nhà nhỏ', middle='nhà ở giữa', missing='còn thiếu',
        less='dưới', chain='dây nhà', bill='bảng kê gạch', on='và đi tiếp', squares='số chính phương',
        titles=['Con đường từ 2 đến 631 có mười một nhà. Mỗi nhà có một cung nối đến nhà sau',
                'Con đường chia bốn khúc và phần mỗi khúc góp cho số ở giữa',
                'Hai đường cong theo n từ 0 đến 1000, cắt nhau ở 467',
                'Hai cột. Bức tường ít nhất là 10 mũ 598, gạch chưa tới 10 mũ 549, còn thiếu chừng 50 chữ số',
                'Con đường từ 1 đến 144, vạch dài ở các số chính phương, chấm ở các số nguyên tố',
                'Hai thanh. Dây nhà phủ từ 1 đến 630, bảng kê gạch từ 512 trở đi, hai phần gối lên nhau']),
}


def house(s, x, y, w=26, wall=BLUE):
    h = w * .8
    s.poly([(x - w * .62, y - h), (x, y - h - w * .55), (x + w * .62, y - h)], fill=INK)
    s.rect(x - w / 2, y - h, w, h, wall)
    s.rect(x - w * .2, y - h * .72, w * .4, w * .4, LIGHT, INK, 1)


def chain(t, num):
    s = Sheet(700, 156)

    def at(p):
        return 36 + 76 * (log2(p) - 1)
    for a, b in zip(CHAIN, CHAIN[1:], strict=False):
        x, z = at(a), at(b)
        s.path(f'M{x:.1f} 58Q{(x + z) / 2:.1f} {58 - .75 * (z - x):.1f} {z:.1f} 58', stroke=ORANGE, width=2.5)
    s.line(16, 98, 684, 98, INK, 2)
    for p in CHAIN:
        house(s, at(p), 98)
        s.text(at(p), 122, p, size=16, bold=True)
    s.add(kit.cat(350, 150, .36))
    return s


def parts(t, num):
    s = Sheet(700, 236)
    xs = (24, 160, 300, 420, 676)
    for i, (fill, op) in enumerate(((BLUE, .35), (BLUE, .18), (SAND, .6), ('#4a4a52', .85))):
        s.rect(xs[i], 84, xs[i + 1] - xs[i], 50, fill, opacity=op)
    s.line(24, 134, 676, 134, INK, 2.5)
    for i, x in enumerate(xs):
        s.line(x, 76, x, 142, INK, 2)
        s.text(x, 162, t['marks'][i], size=16, bold=True)
    for i in range(4):
        x = (xs[i] + xs[i + 1]) / 2
        s.text(x, (34, 62)[i % 2], t['parts'][i], size=15, bold=True)
        s.text(x, (196, 222)[i % 2], t['gives'][i], size=15)
        if i % 2 == 0:
            s.line(x, 42, x, 78, GREY, 1.5)
            s.line(x, 140, x, 180, GREY, 1.5)
        else:
            s.line(x, 140, x, 206, GREY, 1.5)
    return s


def curves(t, num):
    s = Sheet(700, 362)
    p = s.plane(56, 306, .6, (0, 1000), (0, 200), unit_y=1.35, grid=False, numbers=False)
    for j in range(50, 201, 50):
        s.line(*p(0, j), *p(1000, j), PALE, 1)
        s.text(46, p(0, j)[1] + 5, j, at='end', size=14)
    for i in range(200, 1001, 200):
        s.text(p(i, 0)[0], 326, f'{i:,}' if i == 1000 and t['stone'] == 'stone n' else i, size=14)
    s.curve([p(n, n / 3 * log10(4)) for n in range(0, 991, 10)], BLUE, 3)
    s.curve([p(n, (1 + sqrt(2 * n)) * log10(2 * n)) for n in range(1, 1000, 6)], ORANGE, 3)
    x, y = p(467.5, 467.5 / 3 * log10(4))
    s.line(x, y, x, 306, GREY, 1.5, '5 5')
    s.dot(x, y, INK, 6)
    s.text(x, 326, 467, size=15, bold=True)
    s.text(p(760, 0)[0], p(0, 178)[1], t['hole'], at='end', size=16, bold=True)
    s.text(p(985, 0)[0], p(0, 78)[1], t['fill'], at='end', size=16, bold=True)
    s.text(356, 354, t['stone'], size=15)
    s.text(66, 22, t['digits'], at='start', size=15)
    return s


def columns(t, num):
    s, u, base = Sheet(700, 344), .42, 286
    small, middle = bricks(1000)
    h, a, b = u * wall(1000), u * middle, u * small
    s.rect(130, base - h, 150, h, SAND, INK, 2)
    for i in range(1, 12):
        y = base - i * h / 12
        s.line(130, y, 280, y, GREY, 1)
        for x in range(150 + 20 * (i % 2), 280, 40):
            s.line(x, y, x, y + h / 12, GREY, 1)
    s.rect(400, base - a, 150, a, BLUE, INK, 2, 0, .75)
    s.rect(400, base - a - b, 150, b, ORANGE, INK, 2, 0, .8)
    s.rect(400, base - h, 150, h - a - b, '#fff', INK, 2)
    s.line(280, base - h, 400, base - h, INK, 1.5, '6 5')
    s.line(90, base, 610, base, INK, 2)
    s.text(205, 310, t['wall'], size=16, bold=True)
    s.text(205, 332, f"{t['at_least']} 10⁵⁹⁸", size=16)
    s.text(475, 310, t['build'], size=16, bold=True)
    s.text(475, 332, f"{t['less']} 10⁵⁴⁹", size=16)
    s.text(562, base - a / 2 + 5, t['middle'], at='start', size=15)
    s.text(562, base - a - b / 2 + 5, t['small'], at='start', size=15)
    s.text(562, base - h + 15, t['missing'], at='start', size=15, bold=True)
    return s


def squares(t, num):
    s = Sheet(700, 170)
    for m in range(1, 13):
        x = 22 + 4.55 * m * m
        s.line(x, 52, x, 116, INK, 2)
        if m != 2:
            s.text(x, 40, m * m, size=15, bold=True)
    s.text(22 + 4.55 * 4 + 1, 40, 4, size=15, bold=True)
    s.line(16, 100, 690, 100, INK, 2)
    for q in PRIMES:
        if q > 144:
            break
        s.dot(22 + 4.55 * q, 100, ORANGE, 5.5)
    s.line(22, 146, 60, 146, INK, 0)
    s.line(250, 136, 250, 156, INK, 2)
    s.text(262, 152, t['squares'], at='start', size=15)
    s.dot(430, 146, ORANGE, 5.5)
    s.text(442, 152, {'squares': 'primes'}.get(t['squares'], 'số nguyên tố'), at='start', size=15)
    return s


def boards(t, num):
    s = Sheet(700, 200)
    s.rect(30, 46, 350, 44, BLUE, INK, 2, 4, .4)
    s.text(195, 74, t['chain'], size=17, bold=True)
    s.path('M300 98H640L664 120L640 142H300Z', ORANGE, INK, 2, .55)
    s.text(512, 126, t['bill'], size=17, bold=True)
    for x, w in ((30, 1), (300, 512), (380, 630)):
        s.line(x, 40, x, 156, GREY, 1.5, '5 5')
        s.text(x, 178, w, size=16, bold=True)
    s.text(640, 178, t['on'], size=15)
    s.add(kit.cat(560, 96, .55))
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((chain, parts, curves, columns, squares, boards), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
