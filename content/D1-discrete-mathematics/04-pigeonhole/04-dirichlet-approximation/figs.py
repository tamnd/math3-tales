"""The seven pictures of D1 4.4: the wrong wheel, ten flashes, the same seven jumps, ten gaps, fractions near pi, a step of 3/8, and the road."""
from math import cos, pi, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import FLASH, PIECE, STEP, gaps

WOOD, STRAW, FEATHER, LIGHT, SEA = '#ead9b5', '#d9b65a', '#8fa3b5', '#f6d873', '#dfe9ee'
TEXT = {
    'en': dict(
        across='diameter', around='circumference of the drum', wheel='the wheel: 1 turn', drum='the drum: 3.14 turns', home='pigeon house', flash='flash {}', back='3.2° back', piece='two in one piece',
        full='360 degrees', small='3.2', mean='average gap: 36°', number='π', big='enlarged', start='start', turn='step: 3/8 of a turn', bottom='the fractions with the bottom 7',
        road=[('Cut the circle', 'nine equal pieces'), ('Ten flashes', 'two in one piece'), ('Subtract', 'from 1 to 8 are 7 jumps'),
              ('Near the start', 'after 7 jumps'), ('Whole turns', '7 jumps are nearly 22'), ('A good fraction', '22/7 is near π')],
        titles=['A large wheel drives a small drum with a lamp on it. The diameter of the wheel is as long as the circumference of the drum',
                'Ten rays from the centre of a circle with the numbers 0 to 9, and nine pieces of 40 degrees. The rays 1 and 8 are in one piece, and 2 and 9 in another',
                'Two circles. On the left the rays of flash 1 and flash 8, on the right the rays of flash 0 and flash 7. In both the later ray is 3.2 degrees behind',
                'A line from 0 to 360 degrees with the ten directions of the lamp. The smallest gaps are only 3.2 degrees wide, and the average gap is 36 degrees',
                'A number line from 2.8 to 3.5 with the fractions 20/7 to 24/7. The number pi is almost at 22/7. An enlarged piece shows pi a little to the left of 22/7, at a distance of 0.00126',
                'Eight rays, numbered in the order of the flashes 0 to 7. Flash 8 is at the place of flash 0',
                'Six boxes: cut the circle, ten flashes, subtract, near the start, whole turns, a good fraction']),
    'vi': dict(
        across='đường kính', around='chu vi cái trống', wheel='bánh xe: 1 vòng', drum='trống: 3,14 vòng', home='nhà bồ câu', flash='lần {}', back='lùi 3,2°', piece='hai lần trong một miếng',
        full='360 độ', small='3,2', mean='trung bình mỗi khoảng: 36°', number='π', big='phóng to', start='xuất phát', turn='mỗi bước 3/8 vòng', bottom='các phân số có mẫu số 7',
        road=[('Cắt vòng tròn', 'chín miếng bằng nhau'), ('Mười lần lóe', 'hai lần trong một miếng'), ('Lấy hiệu', 'từ 1 đến 8 là 7 bước'),
              ('Gần chỗ xuất phát', 'sau 7 bước'), ('Số vòng nguyên', '7 bước gần bằng 22 vòng'), ('Một phân số tốt', '22/7 gần số π')],
        titles=['Một bánh xe lớn kéo cái trống nhỏ có gắn đèn. Đường kính bánh xe dài bằng chu vi cái trống',
                'Mười tia từ tâm vòng tròn, đánh số từ 0 đến 9, và chín miếng 40 độ. Tia 1 và tia 8 ở chung một miếng, tia 2 và tia 9 ở chung một miếng khác',
                'Hai vòng tròn. Bên trái là tia của lần 1 và lần 8, bên phải là tia của lần 0 và lần 7. Ở cả hai, tia sau lùi 3,2 độ so với tia trước',
                'Một đoạn thẳng từ 0 đến 360 độ với mười hướng của đèn. Những khoảng nhỏ nhất chỉ rộng 3,2 độ, còn trung bình mỗi khoảng là 36 độ',
                'Trục số từ 2,8 đến 3,5 với các phân số từ 20/7 đến 24/7. Số pi nằm gần như ngay tại 22/7. Phần phóng to cho thấy số pi ở bên trái 22/7 một chút, cách 0,00126',
                'Tám tia, đánh số theo thứ tự các lần lóe từ 0 đến 7. Lần 8 ở đúng chỗ của lần 0',
                'Sáu khung: cắt vòng tròn, mười lần lóe, lấy hiệu, gần chỗ xuất phát, số vòng nguyên, một phân số tốt']),
}


def at(x, y, r, degrees):
    """The point at the distance r, degrees from the top, with the clock."""
    return x + r * sin(radians(degrees)), y - r * cos(radians(degrees))


def house(s, x, y, k=1.0):
    s.poly([(x - 17 * k, y), (x - 17 * k, y - 20 * k), (x, y - 34 * k), (x + 17 * k, y - 20 * k), (x + 17 * k, y)], WOOD, INK, 1.4)
    for j in range(9):
        s.dot(x + (j % 3 - 1) * 9 * k, y - (4.5 + j // 3 * 7) * k, '#5a4632', 2.4 * k)


def wedge(s, x, y, r, a, b, fill, opacity):
    (x1, y1), (x2, y2) = at(x, y, r, a), at(x, y, r, b)
    s.path(f'M{x} {y}L{x1:.1f} {y1:.1f}A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}Z', fill, opacity=opacity)


def wheel(t, num):
    s = Sheet(700, 330)
    x, y, big = 170, 160, 132
    small = big / pi
    X, Y = 450, y - big + small       # the rope is level at the top
    s.line(x, y - big, X, Y - small, '#a07b4a', 3)
    s.line(x + 30, y + big * .974, X + 9, Y + small * .974, '#a07b4a', 3)
    for cx, cy, r in ((x, y, big), (X, Y, small)):
        s.dot(cx, cy, '#f3e7cd', r)
        s.ring(cx, cy, r, colour=INK, width=3, dash='')
        for k in range(6 if r == big else 3):
            a = radians(k * (30 if r == big else 60) + 20)
            s.line(cx - r * cos(a), cy - r * sin(a), cx + r * cos(a), cy + r * sin(a), GREY, 1.3)
        s.dot(cx, cy, INK, 5)
    s.line(x - big, y, x + big, y, ORANGE, 5)
    s.ring(X, Y, small, colour=ORANGE, width=5, dash='')
    s.rect(x - 68, y + 8, 136, 26, '#f3e7cd', r=4)
    s.text(x, y + 27, t['across'], bold=True)
    s.poly([(X, Y), (X + 190, Y - 26), (X + 190, Y + 26)], LIGHT, opacity=.8)
    s.dot(X, Y, LIGHT, 11)
    s.ring(X, Y, 11, colour=INK, width=1.4, dash='')
    s.text(x, 318, t['wheel'], bold=True)
    s.text(X + 34, Y + small + 14, t['drum'], at='start', bold=True)
    s.line(X - big, 220, X + big, 220, ORANGE, 5)
    s.text(X, 246, t['around'], bold=True)
    return s


def ten(t, num):
    s = Sheet(700, 400)
    x, y, r = 350, 208, 150
    s.dot(x, y, SEA, r)
    for p in set(PIECE):
        if PIECE.count(p) > 1:
            wedge(s, x, y, r, p * 40, p * 40 + 40, ORANGE, .4 if p == 1 else .18)
    for k in range(9):
        s.line(x, y, *at(x, y, r, 40 * k), GREY, 1.3, '5 4')
    s.ring(x, y, r, colour=INK, dash='')
    for k, d in enumerate(FLASH):
        s.line(x, y, *at(x, y, r, d), ORANGE if k in (1, 8, 2, 9) else BLUE, 2.6)
        shift = {1: 2.6, 8: -2.6, 2: 2.6, 9: -2.6, 7: -4, 0: 3}.get(k, 0)
        px, py = at(x, y, r + 17, d + shift)
        s.dot(px, py, ORANGE if k in (1, 8, 2, 9) else BLUE, 12)
        s.text(px, py + 5, k, '#fff', size=15, bold=True)
    s.dot(x, y, LIGHT, 10)
    s.ring(x, y, 10, colour=INK, dash='')
    house(s, x, 27, .75)
    s.text(x + 22, 20, t['home'], at='start')
    s.line(*at(x, y, r * .72, 60), 525, 108, INK, 1.2)
    s.text(528, 104, t['piece'], at='start', size=15)
    s.line(*at(x, y, r * .72, 113), 525, 292, INK, 1.2)
    s.text(528, 298, t['piece'], at='start', size=15)
    return s


def seven(t, num):
    s = Sheet(700, 290)
    for x, a, b in ((180, 1, 8), (520, 0, 7)):
        y, r = 170, 104
        s.dot(x, y, SEA, r)
        s.ring(x, y, r, colour=INK, dash='')
        wedge(s, x, y, r + 24, FLASH[b], FLASH[a] or 360, ORANGE, .75)
        s.line(x, y, *at(x, y, r + 24, FLASH[a]), BLUE, 2.8)
        s.line(x, y, *at(x, y, r + 24, FLASH[b]), INK, 2.8)
        s.dot(x, y, LIGHT, 10)
        s.ring(x, y, 10, colour=INK, dash='')
        px, py = at(x, y, r + 34, FLASH[a])
        s.text(px + 6, py + 10 if a else py + 6, t['flash'].format(a), BLUE, at='start', bold=True)
        px, py = at(x, y, r + 34, FLASH[b])
        s.text(px - 4, py - 2 if a else py + 6, t['flash'].format(b), INK, at='middle' if a else 'end', bold=True)
        s.text(x, y + 60, t['back'], bold=True, size=18)
        # the way of seven jumps, one full turn less a little
        s.path('M' + 'L'.join('{:.1f} {:.1f}'.format(*at(x, y, 30 + k / 10, FLASH[a] + k * (360 - 3.2) / 60)) for k in range(4, 56)), stroke=GREY, width=1.6)
        s.arrow(*at(x, y, 35.4, FLASH[a] + 54 * 356.8 / 60), *at(x, y, 35.8, FLASH[a] + 58 * 356.8 / 60), GREY, 1.6, head=8)
    return s


def unrolled(t, num):
    s = Sheet(700, 190)
    x0, u, y = 34, 632 / 360, 84
    small = [g for g in gaps(FLASH) if g[0] < 4]
    s.line(x0, y, x0 + 360 * u, y, INK, 3)
    for _, a, b in small:
        s.line(x0 + a * u, y, x0 + b * u, y, ORANGE, 9)
    for k, d in enumerate(FLASH):
        x = x0 + d * u
        s.line(x, y - 14, x, y + 14, BLUE, 2.4)
        s.text(x + {1: 8, 8: -8, 2: 8, 9: -8, 7: -8}.get(k, 0), y - 22, k, BLUE, bold=True)
    s.line(x0 + 360 * u, y - 14, x0 + 360 * u, y + 14, BLUE, 2.4, '4 3')
    s.text(x0 + 360 * u + 4, y - 22, 0, BLUE, bold=True)
    s.size(x0 + 170 * u, 40, x0 + 206 * u, 40)
    s.text(x0 + 188 * u, 26, t['mean'])
    for _, a, b in small:
        s.text(x0 + (a + b) / 2 * u, y + 34, t['small'], '#a34f00', bold=True)
    s.size(x0, 150, x0 + 360 * u, 150, t['full'])
    return s


def near(t, num):
    s = Sheet(700, 270)
    u, y = 940, 96

    def x(v):
        return 40 + (v - 2.82) * u
    s.line(20, y, 680, y, INK, 2.5)
    for p in range(20, 25):
        s.line(x(p / 7), y - 11, x(p / 7), y + 11, INK, 2)
        s.text(x(p / 7), y + 36, f'{p}/7', bold=True)
    s.line(x(pi), y - 34, x(pi), y, ORANGE, 3)
    s.dot(x(pi), y, ORANGE, 5)
    s.text(x(pi), y - 44, t['number'], '#a34f00', bold=True, size=18)
    s.size(x(23 / 7), y - 26, x(24 / 7), y - 26)
    s.text(x(23.5 / 7), y - 36, '1/7')
    s.text(36, 40, t['bottom'], at='start', size=15)
    left, wide, z = 3.1405, 110000, 210

    def big(v):
        return 160 + (v - left) * wide
    for v, end in ((left, 160), (left + .0035, 160 + .0035 * wide)):
        s.line(x(v), y + 6, end, z - 32, GREY, 1.2, '4 4')
    s.rect(160, z - 32, .0035 * wide, 82, '#f6f2ea', GREY, 1.2)
    s.line(166, z, 154 + .0035 * wide, z, INK, 2.5)
    s.line(big(22 / 7), z - 11, big(22 / 7), z + 11, INK, 2)
    s.text(big(22 / 7) + 18, z + 34, '22/7', bold=True)
    s.dot(big(pi), z, ORANGE, 6)
    s.text(big(pi) - 14, z + 34, t['number'], '#a34f00', bold=True, size=18)
    s.size(big(pi), z - 18, big(22 / 7), z - 18)
    s.text((big(pi) + big(22 / 7)) / 2, z + 24, num(.00126, 5), size=15)
    s.text(560, z + 6, t['big'], at='start', size=15)
    return s


def eight(t, num):
    s = Sheet(700, 320)
    x, y, r = 300, 168, 118
    s.dot(x, y, SEA, r)
    s.ring(x, y, r, colour=INK, dash='')
    for k in range(8):
        d = 135 * k % 360
        s.line(*at(x, y, r, d), *at(x, y, r, d + 135), GREY, 1.2)
    for k in range(8):
        d = 135 * k % 360
        s.line(x, y, *at(x, y, r, d), ORANGE if k == 0 else BLUE, 2.6)
        px, py = at(x, y, r + 17, d)
        s.dot(px, py, ORANGE if k == 0 else BLUE, 13)
        s.text(px, py + 5, k, '#fff', size=15, bold=True)
    s.dot(x, y, LIGHT, 10)
    s.ring(x, y, 10, colour=INK, dash='')
    s.dot(x + 32, 33, ORANGE, 13)
    s.text(x + 32, 38, 8, '#fff', size=15, bold=True)
    s.text(x + 54, 38, t['start'], at='start')
    s.text(470, 176, t['turn'], at='start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert round(STEP, 1) == 51
    for n, (picture, title) in enumerate(zip((wheel, ten, seven, unrolled, near, eight, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
