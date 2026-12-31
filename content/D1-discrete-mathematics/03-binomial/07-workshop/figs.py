"""The pictures of the workshop of D1 3: one reading, five coins, a covered step, six stones round one, the pigeon house."""
from math import comb

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import READING, remainders

NIGHT = '#26384f'
TEXT = {
    'en': dict(
        titles=['A jagged line of one reading of a hundred slips, with a ring at the first tie', 'Five coins and the way they make down to step 5', 'Steps 0 to 5 with remainders on division by 6, step 6 covered',
                'Six stones around the 10 on step 5', 'A pigeon house with nine dark holes, and one pigeon flying towards it'],
        ahead='yes is ahead by (votes)', end='slip 100', tie='a tie', first='the first tie', step='step', place='place', h='H', t='T', heads='H: heads, right', tails='T: tails, left', covered='?'),
    'vi': dict(
        titles=['Đường gấp khúc của một lần đọc một trăm lá phiếu, có vòng tròn ở lần hòa đầu tiên', 'Năm đồng xu và đường xuống bậc 5 mà chúng tạo ra', 'Các bậc từ 0 đến 5 với số dư khi chia cho 6, bậc 6 còn che',
                'Sáu viên đá quanh số 10 ở bậc 5', 'Chuồng bồ câu có chín ô tối, một con bồ câu đang bay về'],
        ahead='bên thuận hơn (số phiếu)', end='lá phiếu thứ 100', tie='hòa', first='lần hòa đầu tiên', step='bậc', place='vị trí', h='N', t='S', heads='N: ngửa, sang phải', tails='S: sấp, sang trái', covered='?'),
}


def reading(t, num):
    s = Sheet(700, 300)

    def at(i, v):
        return 60 + 6 * i, 236 - 7.6 * v
    s.line(60, 236, 660, 236, GREY, 2, '7 5')
    for v in (0, 10, 20):
        s.text(48, at(0, v)[1] + 5, v, at='end')
    s.curve([at(i, v) for i, v in enumerate(READING)], BLUE, 3)
    first = next(i for i, v in enumerate(READING) if i and v <= 0)
    x, y = at(first, READING[first])
    s.ring(x, y, 11, colour=ORANGE, width=3, dash='')
    s.text(x + 4, 278, t['first'], at='start', bold=True)
    s.text(60, 26, t['ahead'], at='start')
    s.text(660, 278, t['end'], at='end')
    s.text(664, 228, t['tie'], at='end')
    return s


def coins(t, num):
    s = Sheet(700, 330)
    way, place = (1, 0, 1, 1, 0), 0

    def at(n, k):
        return 420 + (k - n / 2) * 88, 30 + 50 * n
    for n in range(6):
        for k in range(n + 1):
            x, y = at(n, k)
            s.rect(x - 34, y - 17, 68, 34, SAND, GREY, r=6)
            if n == 5:
                s.text(x, y + 36, k)
    s.text(170, 316, t['place'], at='end')
    for n, hop in enumerate(way):
        a, place = at(n, place), place + hop
        b = at(n + 1, place)
        s.arrow(a[0], a[1], b[0], b[1], ORANGE if hop else BLUE, 3.5)
        s.ring(58, 55 + 50 * n, 19, colour=INK, width=2, dash='')
        s.text(58, 61 + 50 * n, t['h'] if hop else t['t'], bold=True)
    s.add(f'<ellipse cx="{at(5, place)[0] + 14}" cy="{at(5, place)[1] + 5}" rx="10" ry="7" fill="#fffdf5" stroke="{INK}" stroke-width="2"/>')
    s.text(96, 40, t['heads'], at='start', size=15)
    s.text(96, 62, t['tails'], at='start', size=15)
    return s


def covered(t, num):
    s = Sheet(700, 300)
    for n, row in enumerate(remainders(6, 7)):
        s.text(24, 34 + 39 * n, f"{t['step']} {n}", at='start', size=15)
        for k, v in enumerate(row):
            x, y = 380 + (k - n / 2) * 78, 28 + 39 * n
            s.rect(x - 34, y - 16, 68, 32, PALE if n == 6 else BLUE if v else '#fff', GREY if n == 6 or not v else BLUE, r=6)
            s.text(x, y + 6, t['covered'] if n == 6 else v, '#fff' if n < 6 and v else INK, bold=True)
    return s


def around(t, num):
    s = Sheet(700, 230)
    spots = {(4, 1): BLUE, (5, 3): BLUE, (6, 2): BLUE, (4, 2): ORANGE, (6, 3): ORANGE, (5, 1): ORANGE, (5, 2): INK}
    for n in (4, 5, 6):
        y = 45 + 70 * (n - 4)
        s.text(24, y + 6, f"{t['step']} {n}", at='start')
        for k in range(n + 1):
            if (n, k) in spots:
                x = 350 + (k - n / 2) * 116 + 58
                colour = spots[n, k]
                s.rect(x - 46, y - 24, 92, 48, '#fff' if colour == INK else colour, colour, 2, 8)
                s.text(x, y + 7, comb(n, k), INK if colour == INK else '#fff', bold=True, size=20)
    return s


def pigeon(s, x, y, k, colour):
    """A small pigeon that flies to the left."""
    s.path(f'M{x} {y}c{-6 * k} {-7 * k} {-14 * k} {-6 * k} {-16 * k} 0l{-5 * k} {2 * k}l{6 * k} {2 * k}c{6 * k} {9 * k} {20 * k} {9 * k} {30 * k} {2 * k}l{12 * k} {2 * k}l{-7 * k} {-8 * k}z', colour, INK, 1.5)
    s.path(f'M{x - 2 * k} {y}c{4 * k} {-14 * k} {14 * k} {-20 * k} {22 * k} {-20 * k}c{-4 * k} {8 * k} {-4 * k} {14 * k} {-8 * k} {20 * k}z', '#fff', INK, 1.5)


def house(t, num):
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, NIGHT)
    s.rect(0, 296, 700, 24, '#1a2738')
    s.rect(300, 262, 18, 40, '#7a5230', INK)
    s.rect(182, 262, 18, 40, '#7a5230', INK)
    s.rect(140, 74, 220, 192, '#c9a26d', INK, 2)
    s.poly([(120, 76), (250, 18), (380, 76)], '#8d4b2f', INK, 2)
    for row in range(3):
        for col in range(3):
            x, y = 184 + 66 * col, 104 + 60 * row
            s.path(f'M{x - 19} {y + 24}v-22a19 19 0 0 1 38 0v22z', '#141c28', INK, 2)
            s.rect(x - 25, y + 24, 50, 6, '#8d6a3d', INK, 1)
    pigeon(s, 512, 128, 1.5, '#b9c3d1')
    s.dot(630, 48, '#f3e6b3', 20)
    return s


def draw(lang, t, num):
    for n, picture in enumerate((reading, coins, covered, around, house), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
