"""The pictures of the workshop of A2 Chapter 2: two walkers on one line, nine beans, seven coins, what the eye sees, and the closed boiler."""
from math import cos, hypot, pi, sin

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import ALICE, BEANS, COINS, GROUPS, OLIVER, VIEWS, name, slat, total, turn

BRASS, IRON = '#b58b45', '#d8d4c8'
STOKER = ('clara', dict(coat='#8a3b2a', hair='#5b5b5b'))
TEXT = {
    'en': dict(line='slat 1', nail='nail', blind='blind', laid='the friend has laid', turned='coin 6 turned', heads='heads', worth='worth', see='sees {}', look='direction of the eye',
               dials=[('behind the hatch', 'x + y'), ('heat', '2x + 2y'), ('hard coal', 'x')], shut='closed',
               titles=['The floor with the line of slat 1. Oliver stands at (1, 1), Alice at (3, 2), and a question mark stands beside each of them',
                       'Nine beans in three rows, and four arrows with the directions (1, 0), (1, 1), (2, 1) and (3, 1)',
                       'Seven coins with heads at 2, 3 and 7, and the same row with heads at 2, 3, 6 and 7. Below each row the three groups with their number of heads',
                       'Four rows of dots: 3 dots, 5 dots, 7 dots and 9 dots, each with the number of beans on its line',
                       'A closed boiler with three dials. The pointers stand at 0, at 0 and at 1']),
    'vi': dict(line='nan 1', nail='đinh', blind='mành', laid='người bạn vừa xếp', turned='đã lật đồng 6', heads='số đồng ngửa', worth='giá trị', see='thấy {}', look='hướng của mắt',
               dials=[('sau cửa lò', 'x + y'), ('sức nóng', '2x + 2y'), ('than cứng', 'x')], shut='đã đóng',
               titles=['Sàn nhà với vệt sáng của nan 1. Oliver đứng ở (1, 1), Alice đứng ở (3, 2), bên cạnh mỗi người có một dấu hỏi',
                       'Chín hạt đậu xếp ba hàng, và bốn mũi tên chỉ các hướng (1, 0), (1, 1), (2, 1) và (3, 1)',
                       'Bảy đồng xu với các đồng 2, 3 và 7 ngửa, và vẫn hàng ấy với các đồng 2, 3, 6 và 7 ngửa. Dưới mỗi hàng là ba nhóm cùng số đồng ngửa',
                       'Bốn hàng chấm: 3 chấm, 5 chấm, 7 chấm và 9 chấm, mỗi chấm ghi số hạt đậu nằm trên đường của nó',
                       'Cái lò đã đóng với ba mặt số. Ba kim chỉ 0, chỉ 0 và chỉ 1']),
}


def walkers(t, num):
    s, p = Sheet(700, 440), Plane(310, 290, 44)
    for x in range(-6, 9):
        s.line(*p(x, -3), *p(x, 6), PALE, 1)
    for y in range(-3, 7):
        s.line(*p(-6, y), *p(8, y), PALE, 1)
    s.line(*p(0, -3), *p(0, 6), IRON, 7)
    s.text(p(0, 6)[0], 18, t['blind'], GREY, size=15, bold=True)
    s.line(*p(-6, -2.5), *p(8, 4.5), ORANGE, 3.5)
    s.text(p(8, 4.5)[0] - 4, p(8, 4.5)[1] - 16, t['line'], ORANGE, 'end', 16, bold=True)
    s.dot(*p(0, 0), BRASS, 7)
    s.text(p(0, 0)[0] + 12, p(0, 0)[1] + 20, t['nail'], at='start', size=15)
    for q in ALICE[:2]:
        s.dot(*p(*q), '#fff', 7)
        s.ring(*p(*q), 7, colour=INK, width=2, dash='')
    for q, word, colour, dx, dy in ((OLIVER, 'Oliver', BLUE, 16, 24), (ALICE[2], 'Alice', INK, 16, 24)):
        assert slat(q) == 1
        x, y = p(*q)
        s.dot(x, y, colour, 9)
        s.text(x + dx, y + dy, f'{word} ({q[0]}, {q[1]})', colour, 'start', 16, bold=True)
        s.arrow(x - 2, y - 12, x - 10, y - 62, colour, 2.5)
        s.text(x - 12, y - 72, '?', colour, size=24, bold=True)
    return s


def beans(t, num):
    s, p = Sheet(700, 320), Plane(110, 260, 100)
    s.rect(60, 20, 300, 285, '#fbf8f0', GREY, 1.2, r=6)
    for b in BEANS:
        x, y = p(*b)
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="10" fill="#a8603a" stroke="{INK}" stroke-width="1.5"/>')
    a, b = p(0, 0), p(1, 0)
    s.size(a[0], a[1] + 30, b[0], b[1] + 30)
    s.text((a[0] + b[0]) / 2, a[1] + 24, '5 cm', size=15)
    ox, oy = 430, 255
    for d in VIEWS:
        long = 185 / hypot(*d)
        ex, ey = ox + d[0] * long, oy - d[1] * long
        light = d == (2, 1)
        s.arrow(ox, oy, ex, ey, ORANGE if light else BLUE, 3)
        s.text(ex + 10, ey + 6, f'({d[0]}, {d[1]})', ORANGE if light else BLUE, 'start', 17, bold=True)
    s.text(ox + 110, 296, t['look'], size=15)
    return s


def trick(t, num):
    s, x0, gap = Sheet(700, 470), 150, 58
    for top, heads, words in ((50, set(COINS), t['laid']), (285, turn(COINS, total(COINS)), t['turned'])):
        s.text(x0 - 24, top - 28, words, at='start', size=16, bold=True)
        s.text(x0 + 7 * gap + 50, top + 42, t['heads'], size=15)
        s.text(x0 - 112, top + 42, t['worth'], GREY, size=15)
        for k in range(1, 8):
            x = x0 + (k - 1) * gap
            s.dot(x, top + 6, ORANGE if k in heads else '#efece2', 21)
            s.ring(x, top + 6, 21, colour=INK, width=1.5, dash='')
            s.text(x, top + 12, k, '#fff' if k in heads else INK, size=18, bold=True)
        for row, (letter, (worth, group)) in enumerate(zip('ABC', GROUPS.items(), strict=True)):
            y, n = top + 64 + row * 34, len(set(group) & heads)
            s.rect(x0 - 26, y - 14, 7 * gap - 6, 28, SAND if row % 2 == 0 else '#fbf8f0', r=5)
            s.text(x0 - 62, y + 6, letter, size=17, bold=True)
            s.text(x0 - 112, y + 6, worth, GREY, size=17)
            for k in group:
                s.dot(x0 + (k - 1) * gap, y, ORANGE if k in heads else GREY, 8 if k in heads else 4)
            s.text(x0 + 7 * gap + 50, y + 6, n, ORANGE if n % 2 else INK, size=19, bold=True)
    return s


def seen(t, num):
    s, u, mid = Sheet(700, 330), 150, 350
    for row, (d, n) in enumerate(VIEWS.items()):
        y, long = 50 + row * 76, hypot(*d)
        many = {}
        for b in BEANS:
            many[name(b, d)] = many.get(name(b, d), 0) + 1
        assert len(many) == n and sum(many.values()) == 9
        centre = (min(many) + max(many)) / 2
        s.text(40, y + 6, f'({d[0]}, {d[1]})', ORANGE if d == (2, 1) else BLUE, 'start', 18, bold=True)
        s.line(mid - 230, y, mid + 230, y, PALE, 2)
        for v, k in many.items():
            x = mid + (v - centre) / long * u
            s.dot(x, y, '#a8603a', 17)
            s.text(x, y + 6, k, '#fff', size=16, bold=True)
        s.text(600, y + 6, t['see'].format(n), at='start', size=17, bold=True)
    return s


def boiler(t, num):
    s = Sheet(700, 330)
    s.rect(40, 40, 500, 230, IRON, INK, 2, r=40)
    s.rect(60, 270, 40, 34, IRON, INK, 2)
    s.rect(480, 270, 40, 34, IRON, INK, 2)
    s.rect(225, 214, 130, 42, '#8b8478', INK, 2, r=6)
    s.text(290, 240, t['shut'], '#fff', size=16, bold=True)
    for k, ((word, rule), value) in enumerate(zip(t['dials'], (1 - 1, 2 - 2, 1), strict=True)):
        x, y = 130 + 160 * k, 104
        s.dot(x, y, '#fff', 50)
        s.ring(x, y, 50, colour=INK, width=2, dash='')
        for v in (-1, 0, 1):
            a = pi / 2 - v * pi / 4
            s.line(x + 42 * cos(a), y + 24 - 42 * sin(a), x + 35 * cos(a), y + 24 - 35 * sin(a), INK, 2)
            s.text(x + 50 * cos(a), y + 29 - (50 if v else 53) * sin(a), num(v), size=14)
        a = pi / 2 - value * pi / 4
        s.line(x, y + 24, x + 32 * cos(a), y + 24 - 32 * sin(a), ORANGE if value else BLUE, 4)
        s.dot(x, y + 24, INK, 5)
        s.text(x, y + 70, word, size=15, bold=True)
        s.text(x, y + 90, rule, size=16, italic=True)
    s.line(20, 304, 680, 304, GREY, 1.5)
    s.add(person(STOKER, 580, 304, 1.05, -1))
    s.add(person('alice', 645, 304, 1.05, -1))
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((walkers, beans, trick, seen, boiler), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
