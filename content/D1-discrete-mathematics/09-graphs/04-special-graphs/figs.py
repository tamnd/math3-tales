"""The seven pictures of D1 9.4: the shelf, four friends, the hats, two sides, the lamps, and the ten watches."""
from math import cos, pi, sin

import kit
from sheet import BLUE, INK, ORANGE, Sheet, both
from sums import PETERSEN, RING5, complete, cube, degrees, path, ring, sides, star

TEXT = {
    'en': dict(
        boxes=['Path', 'Ring', 'Star', 'Complete', 'Two sides', 'Cube', 'Petersen'], feast='feast', red='r', white='w', left='left', right='right', sum='degrees', dot='dots', line='lines', lamp=['one lamp', 'two lamps', 'three lamps'],
        road=[('The shelf', 'maps that come back'), ('Path, ring, star', 'and the complete graph'), ('The last hat', 'an odd ring says no'),
              ('Two sides', 'equal sums'), ('Three lamps', 'two copies, twins joined'), ('Petersen', 'try your rule on him')],
        titles=['A shelf with seven boxes and a box for the feast. Alice points at a name, Oliver holds a hat, and the cat sits on the floor',
                'A path, a ring, a star and a complete graph with five dots each',
                'A ring of four with the hats r, w, r, w. A ring of five with r, w, r, w and a question mark',
                'Three dots on the left, four on the right, all twelve lines between them. The degrees are 4 on the left and 3 on the right',
                'The dots 0 and 1 with a line, the square of 00, 01, 10, 11, and the cube of the eight signals. The lines between the twins are orange',
                'The ten pairs from 1 to 5 as dots, five outside and five inside, with fifteen lines. A ring of five is orange',
                'Six steps from the shelf to the graph of Petersen']),
    'vi': dict(
        boxes=['Đường Đi', 'Vòng', 'Ngôi Sao', 'Đầy Đủ', 'Hai Phía', 'Khối Vuông', 'Petersen'], feast='hội hè', red='đ', white='t', left='trái', right='phải', sum='bậc', dot='chấm', line='đường', lamp=['một ngọn đèn', 'hai ngọn đèn', 'ba ngọn đèn'],
        road=[('Cái kệ', 'những bản đồ cứ quay lại'), ('Đường, vòng, sao', 'và đồ thị đầy đủ'), ('Mũ cuối cùng', 'vòng lẻ thì không được'),
              ('Hai phía', 'hai tổng bằng nhau'), ('Ba ngọn đèn', 'hai bản sao, nối sinh đôi'), ('Petersen', 'đem quy tắc ra thử')],
        titles=['Cái kệ với bảy hộp và một hộp đồ hội hè. Alice chỉ vào một cái tên, Oliver cầm mũ, con mèo ngồi dưới sàn',
                'Đường đi, vòng, ngôi sao và đồ thị đầy đủ, mỗi đồ thị có năm chấm',
                'Vòng bốn chấm với các mũ đ, t, đ, t. Vòng năm chấm với đ, t, đ, t và một dấu hỏi',
                'Ba chấm bên trái, bốn chấm bên phải, đủ mười hai đường ở giữa. Bậc bên trái là 4, bên phải là 3',
                'Hai chấm 0 và 1 với một đường, hình vuông 00, 01, 10, 11, và khối lập phương của tám tín hiệu. Đường nối các chấm sinh đôi màu cam',
                'Mười cặp lấy từ 1 đến 5 là các chấm, năm chấm ngoài và năm chấm trong, có mười lăm đường. Một vòng năm chấm màu cam',
                'Sáu bước từ cái kệ đến đồ thị Petersen']),
}
RED, WOOD, STRAW = '#c2410c', '#a87b4f', '#e9d9bd'


def circle(x, y, r, n, turn=0):
    return [(x + r * sin(2 * pi * i / n + turn), y - r * cos(2 * pi * i / n + turn)) for i in range(n)]


def hat(s, x, y, colour, letter):
    """A paper hat on the pin at (x, y)."""
    s.poly([(x - 19, y - 6), (x + 19, y - 6), (x, y - 38)], RED if colour == 'red' else '#fff', INK, 2)
    s.text(x, y - 11, letter, '#fff' if colour == 'red' else INK, bold=True, size=15)


def shelf(t, num):
    s = Sheet(700, 330)
    s.rect(14, 118, 672, 12, WOOD, INK, 1)
    for i, name in enumerate([*t['boxes'], t['feast']]):
        x = 20 + 83 * i
        s.rect(x, 44, 79, 74, STRAW if i < 7 else '#d9c3a8', INK, 1.5, r=3)
        s.rect(x - 1, 72, 81, 24, '#fff', INK, 1, r=2)
        s.text(x + 39.5, 89, name, size=14)
    s.rect(14, 316, 672, 6, WOOD)
    s.add(kit.person('alice', 470, 316, 1.35, 1, 62), kit.person('oliver', 210, 316, 1.35, 1, 24), kit.cat(330, 316, 1.1))
    hat(s, 268, 212, 'red', '')
    s.rect(560, 270, 90, 46, STRAW, INK, 1.5, r=3)
    for x, c in ((580, 'red'), (604, 'white'), (628, 'red')):
        hat(s, x, 277, c, '')
    s.rect(560, 268, 90, 48, STRAW, INK, 1.5, r=3)
    return s


def four(t, num):
    s = Sheet(700, 230)
    for k, (graph, words) in enumerate(((path(5), t['boxes'][0]), (ring(5), t['boxes'][1]), (star(4), t['boxes'][2]), (complete(5), t['boxes'][3]))):
        x = 92 + 172 * k
        at = [(x - 64 + 32 * i, 96 + 22 * (-1) ** i) for i in range(5)] if k == 0 else [(x, 96), *circle(x, 96, 60, 4, pi / 4)] if k == 2 else circle(x, 100, 60, 5)
        for a, b in graph[1]:
            s.line(*at[a], *at[b], INK, 3)
        for p in at:
            s.dot(*p, BLUE, 10)
        s.text(x, 192, words, bold=True)
        s.text(x, 215, f'5 {t["dot"]}, {len(graph[1])} {t["line"]}', size=15)
    return s


def hats(t, num):
    s = Sheet(700, 300)
    for x, n in ((180, 4), (520, 5)):
        at = circle(x, 165, 88, n, pi / 4 if n == 4 else 0)
        order = at if n == 4 else at[1:] + at[:1]
        for a, b in ring(n)[1]:
            s.line(*order[a], *order[b], INK, 3)
        for i, (u, v) in enumerate(order):
            s.dot(u, v, BLUE, 8)
            if i == 4:
                s.text(u, v - 16, '?', ORANGE, size=30, bold=True)
            else:
                hat(s, u, v, 'red' if i % 2 == 0 else 'white', t['red'] if i % 2 == 0 else t['white'])
    return s


def twosides(t, num):
    s = Sheet(700, 320)
    graph = sides(3, 4)
    at = [(230, 80 + 80 * i) for i in range(3)] + [(470, 45 + 77 * i) for i in range(4)]
    for a, b in graph[1]:
        s.line(*at[a], *at[b], INK, 2.5)
    for i, (d, (x, y)) in enumerate(zip(degrees(graph), at, strict=True)):
        s.dot(x, y, RED if i < 3 else '#fff', 16)
        if i > 2:
            s.ring(x, y, 16, colour=INK, width=2.5, dash='')
        s.text(x, y + 6, d, '#fff' if i < 3 else INK, bold=True)
    s.text(150, 155, t['left'], bold=True)
    s.text(150, 180, '4 + 4 + 4 = 12')
    s.text(570, 155, t['right'], bold=True)
    s.text(580, 180, '3 + 3 + 3 + 3 = 12')
    return s


def lamps(t, num):
    s = Sheet(700, 300)
    spots = [{'0': (70, 200), '1': (70, 100)},
             {'00': (210, 200), '01': (210, 100), '10': (310, 200), '11': (310, 100)},
             {'000': (440, 220), '001': (440, 110), '010': (550, 220), '011': (550, 110), '100': (510, 165), '101': (510, 55), '110': (620, 165), '111': (620, 55)}]
    for d, at in enumerate(spots, 1):
        dots, lines = cube(d)
        for a, b in sorted(lines, key=lambda e: e[0][0] != e[1][0]):
            new = a[0] != b[0]
            s.line(*at[a], *at[b], ORANGE if new else INK, 4 if new else 3)
        for v in dots:
            x, y = at[v]
            s.dot(x, y, BLUE, 8)
            right = d == 2 and v[0] == '1' or d == 3 and v[1] == '1'
            s.text(x + (14 if right else -14), y + (20 if d == 3 and right else -8), v, at='start' if right else 'end', bold=True, size=15)
        s.text((70, 260, 530)[d - 1], 280, t['lamp'][d - 1])
    return s


def watches(t, num):
    s = Sheet(700, 370)
    outer, inner = circle(350, 190, 155, 5), circle(350, 190, 82, 5)
    # outside: 12, 34, 15, 23, 45, a ring of five; inside: the one common partner of each
    names = [*RING5, '35', '25', '24', '14', '13']
    at = dict(zip(names, [*outer, *inner], strict=True))
    assert sorted(names) == sorted(PETERSEN[0])
    for a, b in PETERSEN[1]:
        on = a in RING5 and b in RING5
        s.line(*at[a], *at[b], ORANGE if on else INK, 5 if on else 3)
    for v, (x, y) in at.items():
        s.dot(x, y, BLUE, 17, v)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((shelf, four, hats, twosides, lamps, watches, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
