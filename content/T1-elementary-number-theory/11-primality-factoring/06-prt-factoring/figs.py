"""The six pictures of T1 11.6: three people at the door, the cut square, two hidden tables, the rho, 32 times 200 and the road."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import RHO2003, TAIL2003

TEXT = {
    'en': dict(
        tiles='tiles', perhaps='perhaps', shoes='two pairs of shoes', a='10 · 10 − 3 · 3', b='7 · 13', hidden='hidden table, {} places', after='after 5040 steps', hit='the cup stands on 1', miss='the cup stands on 46', door='2,021,027',
        start='start', tail='38 places on the way in', loop='circle of 15', meet='after 45 rounds both are here', rest='leftover', no='no square', yes='a square',
        road=[('Tiles', 'the difference of squares'), ('Hidden table', 'walks along unseen'), ('A number of steps', 'small primes in p − 1'),
              ('Two walkers', 'meet in the circle'), ('1009', 'the door is open'), ('Two leftovers', 'for larger numbers')],
        titles=['A door in a hill with the number 2021027. Before it Alice with a box of tiles, Professor Abel with a paper and Oliver with shoes',
                'On the left a square of 10 by 10 with a corner of 3 by 3 missing, on the right the rectangle of 7 by 13',
                'Two rows of places. In the one with 1009 places the cup stands on 1 after 5040 steps, in the one with 2003 places on 46',
                'A tail of 38 points that begins at 2 and leads into a circle of 15 points',
                '41 squared has the rest 32 and 43 squared the rest 200. Neither is a square, but together they are 80 squared',
                'Six steps: tiles, hidden table, a number of steps, two walkers, 1009, two leftovers']),
    'vi': dict(
        tiles='gạch', perhaps='có lẽ', shoes='hai đôi giày', a='10 · 10 − 3 · 3', b='7 · 13', hidden='bàn ẩn {} chỗ', after='sau 5040 bước', hit='cốc đứng ở chỗ 1', miss='cốc đứng ở chỗ 46', door='2 021 027',
        start='xuất phát', tail='đường vào: 38 chỗ', loop='vòng tròn 15 chỗ', meet='sau 45 lượt, cả hai ở đây', rest='thừa', no='không chính phương', yes='số chính phương',
        road=[('Lát gạch', 'hiệu hai bình phương'), ('Bàn ẩn', 'lặng lẽ đi theo'), ('Đoán số bước', 'p − 1 toàn ước nhỏ'),
              ('Hai người đi bộ', 'gặp nhau trong vòng'), ('1009', 'cửa mở'), ('Hai phần thừa', 'cho những số lớn hơn')],
        titles=['Cánh cửa trên sườn đồi mang số 2021027. Trước cửa là Alice với hộp gạch, giáo sư Abel với tờ giấy và Oliver với hai đôi giày',
                'Bên trái là hình vuông 10 nhân 10 khuyết góc 3 nhân 3, bên phải là hình chữ nhật 7 nhân 13',
                'Hai hàng chỗ ngồi. Ở bàn 1009 chỗ, sau 5040 bước cốc đứng ở số 1, ở bàn 2003 chỗ thì đứng ở số 46',
                'Một cái đuôi 38 điểm bắt đầu từ 2, dẫn vào vòng tròn 15 điểm',
                '41 bình phương thừa 32, 43 bình phương thừa 200. Cả hai không chính phương, nhân lại được 80 bình phương',
                'Sáu bước: lát gạch, bàn ẩn, đoán số bước, hai người đi bộ, 1009, hai phần thừa']),
}


def door(t, num):
    s = Sheet(700, 310)
    s.path('M0 280Q90 90 330 40Q600 20 700 150V280Z', fill='#dfe8d6', stroke='#8fa77f', width=1.5)
    s.path('M268 280V130a72 60 0 0 1 144 0V280Z', fill='#c9a06a', stroke=INK, width=2)
    s.rect(280, 138, 120, 40, '#f4ecd8', INK, 1.5, 4)
    s.text(340, 165, t['door'], size=20, bold=True)
    s.dot(394, 214, '#d8b440', 6)
    s.line(0, 280, 700, 280, INK, 2)
    s.add(kit.person('alice', 96, 280, 1.25))
    s.rect(128, 246, 62, 34, SAND, INK, 1.5)
    for i in range(3):
        s.rect(134 + 18 * i, 230, 16, 16, BLUE, INK, 1, opacity=.6)
    s.text(150, 302, t['tiles'], size=15)
    s.add(kit.person('abel', 484, 280, 1.25, look=-1))
    s.rect(414, 184, 60, 28, '#fff', INK, 1.2)
    s.text(444, 203, t['perhaps'], size=14, italic=True)
    s.add(kit.person('oliver', 610, 280, 1.25, look=-1))
    for x in (632, 646, 664, 678):
        s.path(f'M{x} 280v-15h6v8q8 0 8 7Z', fill=ORANGE, stroke=INK, width=1.2)
    s.text(616, 302, t['shoes'], size=15)
    return s


def tiles(t, num):
    s = Sheet(700, 300)
    u = 22
    for i in range(10):
        for j in range(10):
            x, y = 40 + j * u, 48 + i * u
            if j > 6 and i > 6:
                s.rect(x, y, u, u, '#fff', '#c8c8c8', 1)
            else:
                s.rect(x, y, u, u, ORANGE if i > 6 else BLUE, '#fff', 1.4, opacity=.75)
    s.text(150, 32, t['a'], size=19, bold=True)
    s.arrow(284, 150, 344, 150, INK, 2.6)
    for i in range(7):
        for j in range(13):
            s.rect(372 + j * u, 80 + i * u, u, u, ORANGE if j > 9 else BLUE, '#fff', 1.4, opacity=.75)
    s.text(515, 62, t['b'], size=19, bold=True)
    s.text(515, 256, 13, size=17)
    s.text(674, 163, 7, size=17)
    s.text(150, 290, 10, size=17)
    s.text(26, 163, 10, size=17)
    return s


def hidden(t, num):
    s = Sheet(700, 330)
    s.text(350, 26, t['after'], bold=True)
    for y, p, k, words, colour in ((92, 1009, 1, t['hit'], ORANGE), (240, 2003, 46, t['miss'], BLUE)):
        s.text(30, y - 32, t['hidden'].format(p), at='start', bold=True)
        s.text(670, y - 32, f'{p - 1} = ' + ('2·2·2·2·3·3·7' if p == 1009 else '2·7·11·13'), at='end', size=16)
        x = 50
        for place in (0, 1, 2, 3, None, 45, 46, 47, None, p - 1):
            if place is None:
                for i in range(3):
                    s.dot(x - 10 + 10 * i, y + 4, GREY, 2.4)
            else:
                here = place == k
                s.dot(x, y + 4, colour if here else '#fff', 23)
                s.ring(x, y + 4, 23, 23, INK, 1.5, dash='')
                s.text(x, y + 10, place, colour='#fff' if here else INK, size=16, bold=here)
                if here:
                    s.arrow(x, y + 56, x, y + 32, colour, 2.4, head=9)
                    s.text(x - 20 if k == 1 else x, y + 74, words, at='start' if k == 1 else 'middle', bold=True)
            x += 66
    return s


def rho(t, num):
    s = Sheet(700, 330)
    cx, cy, r = 520, 146, 104
    n = len(RHO2003) - TAIL2003
    loop = [(cx + r * cos(2 * pi * i / n + pi * .75), cy - r * sin(2 * pi * i / n + pi * .75)) for i in range(n)]
    ends = loop[0]
    pts = []
    for i in range(TAIL2003):
        q = i / TAIL2003
        pts.append((50 + (ends[0] - 50) * q, 110 + (ends[1] - 110) * q + 62 * sin(3 * pi * q) * (1 - q)))
    s.curve(pts + [ends], GREY, 1.6)
    s.ring(cx, cy, r, r, GREY, 1.6, dash='')
    for x, y in pts:
        s.dot(x, y, BLUE, 5)
    s.dot(*pts[0], INK, 7)
    for i, (x, y) in enumerate(loop):
        s.dot(x, y, ORANGE if i == 7 else BLUE, 11 if i == 7 else 6)
    s.text(40, 90, t['start'] + ' 2', at='start', size=15)
    s.text(200, 300, t['tail'], bold=True)
    s.text(cx, cy + 6, t['loop'], bold=True)
    x, y = loop[7]
    s.text(690, 308, t['meet'], at='end', size=15)
    s.arrow(x + 4, 290, x + 2, y + 14, GREY, 1.6, head=9)
    return s


def rests(t, num):
    s = Sheet(700, 270)
    for x, a, b in ((180, 41, 32), (520, 43, 200)):
        s.rect(x - 130, 24, 260, 92, SAND, INK, 1.5, 8)
        s.text(x, 58, f'{a} · {a} = 1649 + {b}', size=20, bold=True)
        s.text(x, 94, f"{t['rest']} {b}: {t['no']}", size=16)
    s.arrow(200, 122, 300, 174, INK, 2)
    s.arrow(500, 122, 400, 174, INK, 2)
    s.rect(190, 180, 320, 72, ORANGE, INK, 1.5, 8, .4)
    s.text(350, 212, '32 · 200 = 80 · 80', size=21, bold=True)
    s.text(350, 240, t['yes'], size=16)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((door, tiles, hidden, rho, rests, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
