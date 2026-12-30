"""The six pictures of the workshop of T1 Chapter 10, drawn from the walk, the gifts and the strips in sums.py."""
from math import log

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CARD, FIRST, GIFT, PRIMES, after, reach, walk

LIGHT, GLOW, WATER = '#f6c945', '#f6e7b0', '#8fb3d9'
TEXT = {
    'en': dict(
        out='light up to stone 124', dark='no light', cups=['1 cup', '2 cups'], names=['all stones', 'the houses', 'the squares'], ten='10 gifts:',
        sums=['2.02 cups', '1.53 cups', '0.56 cups'], houses='the ten houses', powers='with the powers', cm='centimetres', pair='{} strips of 2, {} strips of 3', ask='Is there a house at this stone?',
        titles=['A table with a road of 160 stones and nine houses joined by arcs, and a chair with house 163',
                'Stones 113 to 127. The light ends at 124, and the house at 127 is dark',
                'Three bowls with ten layers each. The first is above two cups, the second between one and two, the third near one half',
                'Two rows of paper strips above a ruler of 30 centimetres. They end at 22.6 and at 28.5',
                'Two pairs of rows. The first pair differs a little at the end, the second pair seems to be equal',
                'A door with a card, and Oliver, Alice and the cat in front of it']),
    'vi': dict(
        out='đèn sáng đến mốc 124', dark='đèn tắt', cups=['1 chén', '2 chén'], names=['mọi mốc', 'các nhà', 'số chính phương'], ten='10 lần rót:',
        sums=['2,02 chén', '1,53 chén', '0,56 chén'], houses='mười ngôi nhà', powers='thêm các lũy thừa', cm='xentimét', pair='{} băng số 2, {} băng số 3', ask='Ở mốc này có nhà không?',
        titles=['Cái bàn có con đường 160 mốc và các nhà nối nhau bằng những cung tròn, bên cạnh là chiếc ghế với nhà 163',
                'Các mốc từ 113 đến 127. Đèn sáng đến mốc 124, còn nhà ở mốc 127 thì tối',
                'Ba cái bát, mỗi bát mười lớp nước. Bát thứ nhất quá hai chén, bát thứ hai ở giữa một và hai, bát thứ ba gần một nửa chén',
                'Hai dãy băng giấy bên trên cây thước 30 xentimét, dài đến 22,6 và 28,5',
                'Hai cặp dãy băng giấy. Cặp đầu lệch nhau một chút ở cuối, cặp sau trông như bằng nhau',
                'Cánh cửa có gắn tấm thiệp, trước cửa là Oliver, Alice và con mèo']),
}


def house(s, x, y, w=26, wall=BLUE, lamp=LIGHT):
    h = w * .8
    s.poly([(x - w * .62, y - h), (x, y - h - w * .55), (x + w * .62, y - h)], fill=INK)
    s.rect(x - w / 2, y - h, w, h, wall)
    s.rect(x - w * .2, y - h * .72, w * .4, w * .4, lamp, INK, 1)


def table(t, num):
    s = Sheet(700, 292)

    def x(n):
        return 20 + 3.72 * n
    s.rect(14, 150, 606, 12, SAND, INK, 2, 3)
    for leg in (138, 520):
        s.rect(leg, 162, 12, 112, SAND, INK, 2)
    s.rect(618, 178, 66, 9, SAND, INK, 2, 2)
    for leg in (623, 670):
        s.rect(leg, 187, 8, 87, SAND, INK, 2)
    s.rect(676, 100, 8, 78, SAND, INK, 2)
    for n in range(10, 161, 10):
        s.line(x(n), 150, x(n), 157, INK, 1.5)
    way = walk(2, 1, 150)
    for p in PRIMES:
        if p <= 160:
            s.rect(x(p) - 1.6, 140, 3.2, 10, BLUE if p in way else GREY)
    for a, b in zip(way, way[1:], strict=False):
        y0, y1 = 138, 138 if b < 160 else 158
        m = (x(a) + x(b)) / 2
        s.path(f'M{x(a):.1f} {y0}Q{m:.1f} {y0 - 1.55 * (x(b) - x(a)) ** .86:.1f} {x(b) if b < 160 else 640:.1f} {y1}', stroke=ORANGE, width=2.5)
    for p in (23, 43, 83):
        s.text(x(p), 182, p, size=16, bold=True)
    s.text(16, 182, '2, 3, 5, 7, 13', at='start', size=13)
    s.text(x(160) - 20, 182, 160, size=16)
    house(s, 648, 178, 24)
    s.text(650, 208, 163, size=16, bold=True)
    s.add(kit.person('alice', 230, 278, .6, 1, 20))
    s.add(kit.person('oliver', 420, 278, .6, -1, 20))
    s.add(kit.cat(325, 278, .7))
    s.line(20, 279, 690, 279, INK, 2)
    return s


def light(t, num):
    s = Sheet(700, 210)

    def x(n):
        return 50 + 42 * (n - 113)
    assert reach(113, 10) == 124 and after(113) == 127
    s.rect(x(113), 44, x(124) - x(113), 106, GLOW)
    s.line(x(124), 44, x(124), 150, ORANGE, 3, '7 5')
    s.line(20, 150, 690, 150, INK, 3)
    for n in range(113, 128):
        s.line(x(n), 150, x(n), 158, INK, 1.5)
        s.text(x(n), 178, n, size=15, bold=n in (113, 124, 127))
    house(s, x(113), 150, 34)
    house(s, x(127), 150, 34, GREY, INK)
    s.text(x(124), 32, t['out'], at='end', size=17, bold=True)
    s.text(x(125.5), 100, t['dark'], size=15)
    return s


def bowls(t, num):
    s = Sheet(700, 300)
    for i, key in enumerate(('stones', 'houses', 'squares')):
        x, y = 90 + 210 * i, 226
        for k, g in enumerate(GIFT[key]):
            s.rect(x, y - 84 * g, 120, 84 * g, WATER if k % 2 == 0 else BLUE)
            y -= 84 * g
        for k in (1, 2):
            s.line(x - 12, 226 - 84 * k, x + 120, 226 - 84 * k, ORANGE, 2.5, '7 5')
            if i == 0:
                s.text(x - 18, 231 - 84 * k, t['cups'][k - 1], at='end', size=16)
        s.path(f'M{x} 24V226H{x + 120}V24', stroke=INK, width=3)
        s.text(x + 60, 252, t['names'][i], size=17, bold=True)
        s.text(x + 60, 276, f"{t['ten']} {t['sums'][i]}", size=15)
    return s


def strips(t, num):
    s = Sheet(700, 262)
    u = 21.5
    more = [(p ** k, p) for p in FIRST for k in range(1, 5) if p ** k <= 30]
    for y, row, words in ((40, [(p, p) for p in FIRST], 'houses'), (128, sorted(more), 'powers')):
        x = 28
        s.text(x, y - 12, t[words], at='start', size=16, bold=True)
        for q, p in row:
            w = u * log(p)
            s.rect(x, y, w, 36, ORANGE if q > p else PALE, INK, 1.5)
            s.text(x + w / 2, y + 24, q, size=14 if w > 17 else 13, colour='#fff' if q > p else INK, bold=True)
            x += w
        s.text(x + 8, y + 24, num(round((x - 28) / u, 1)), at='start', size=17, bold=True)
    s.line(28, 190, 28 + 30 * u, 190, INK, 3)
    for n in range(31):
        s.line(28 + n * u, 190, 28 + n * u, 202 if n % 5 == 0 else 197, INK, 1.5)
        if n % 5 == 0:
            s.text(28 + n * u, 220, n, size=15)
    s.text(350, 246, t['cm'], size=15)
    return s


def equal(t, num):
    s = Sheet(700, 270)
    u = 48
    for y, a, b in ((36, 8, 5), (160, 19, 12)):
        for dy, count, p, fill in ((0, a, 2, BLUE), (34, b, 3, ORANGE)):
            w = u * log(p)
            for k in range(count):
                s.rect(28 + k * w, y + dy, w, 32, fill, '#fff', 1.5)
                s.text(28 + (k + .5) * w, y + dy + 22, p, size=16, colour='#fff', bold=True)
        end = 28 + u * max(a * log(2), b * log(3))
        s.line(end, y - 10, end, y + 76, INK, 1.2)
        s.text(28, y - 10, t['pair'].format(a, b), at='start', size=16, bold=True)
        s.text(end - 6, y + 90, f'2: {num(round(a * log(2), 2))} cm, 3: {num(round(b * log(3), 2))} cm', at='end', size=16)
    return s


def door(t, num):
    s = Sheet(700, 330)
    s.rect(20, 14, 520, 300, SAND, INK, 3, 4)
    s.dot(516, 180, INK, 7)
    s.rect(54, 46, 430, 176, '#fff', INK, 2, 3)
    s.dot(269, 58, ORANGE, 5)
    digits = str(CARD)
    for k in range(4):
        s.text(269, 92 + 28 * k, digits[25 * k:25 * k + 25], size=23)
    s.text(269, 208, t['ask'], size=17, italic=True)
    s.add(kit.person('oliver', 590, 314, .95, -1, 24))
    s.add(kit.person('alice', 655, 314, .95, -1, None))
    s.add(kit.cat(440, 312, .9, look=-1))
    s.line(10, 315, 690, 315, INK, 2.5)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((table, light, bowls, strips, equal, door), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
