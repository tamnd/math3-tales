"""The three pictures of the workshop of A2 Chapter 9: two tied rods, a cube in four states, and a circle on a pack of paper."""
from math import atan2, cos, degrees, pi, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import GOLD, PLATES, SHEAR, faces, on_rods, run

TEXT = {
    'en': dict(
        plate='the plate on these rods', upper='upper corner', lower='lower corner', rods=['rod 1', 'rod 2'], answers=['answer 1', 'answer 2'], arm='long arm at {}°',
        sides=('top', 'left', 'front'), states=['start', 'after 1 round', 'after 2 rounds', 'after 3 rounds'], before='before', after='after the push',
        titles=['Two thick rods at a right angle, turned by 20 degrees, with thin arrows for their answers. Beside them a plate with four numbers',
                'Four cubes seen from a corner, with a letter on each of three faces. The letters go round the corner',
                'A pile of paper with a circle and a cross in it. After the push the circle is an egg, and the cross is at a right angle again']),
    'vi': dict(
        plate='tấm biển theo hai thanh này', upper='ô góc trên', lower='ô góc dưới', rods=['thanh 1', 'thanh 2'], answers=['trả lời 1', 'trả lời 2'], arm='cánh dài ở {}°',
        sides=('trên', 'trái', 'trước'), states=['lúc đầu', 'sau 1 vòng', 'sau 2 vòng', 'sau 3 vòng'], before='lúc đầu', after='sau khi đẩy',
        titles=['Hai thanh dày vuông góc, xoay đi 20 độ, cùng các mũi tên mảnh là câu trả lời. Bên cạnh là tấm biển có bốn số',
                'Bốn khối lập phương nhìn từ một đỉnh, trên ba mặt có ba chữ cái. Các chữ cái đi vòng quanh đỉnh ấy',
                'Một chồng giấy có vẽ hình tròn và một chữ thập. Sau khi đẩy, hình tròn thành quả trứng, còn chữ thập lại vuông góc']),
}


def rods(t, num):
    s = Sheet(700, 340)
    x, y, u, angle = 190, 190, 52, radians(20)
    for q, word, answer, colour, dash in (((cos(angle), sin(angle)), t['rods'][0], t['answers'][0], BLUE, ''), ((-sin(angle), cos(angle)), t['rods'][1], t['answers'][1], ORANGE, '8 4')):
        a = run(PLATES[0], q)
        s.line(x - 150 * q[0], y + 150 * q[1], x + 150 * q[0], y - 150 * q[1], colour, 1.2, '3 6')
        s.arrow(x, y, x + u * a[0], y - u * a[1], colour, 2.5, dash)
        s.text(x + u * a[0] + 4, y - u * a[1] - 10, answer, colour, 'start', 14)
        s.line(x, y, x + u * q[0], y - u * q[1], colour, 9)
        s.text(x + 160 * q[0] + (4 if q[0] > .5 else -10), y - 160 * q[1] + (-4 if q[0] > .5 else 6), word, colour, 'start' if q[0] > .5 else 'end', 15, True)
    s.dot(x, y, INK, 5)
    (a, b), (c, d) = on_rods(PLATES[0], 20)
    for i, row in enumerate(((a, b), (c, d))):
        for j, v in enumerate(row):
            s.rect(430 + 112 * j, 98 + 82 * i, 104, 74, SAND if i != j else 'none', INK, 1.5, 7)
            s.text(482 + 112 * j, 142 + 82 * i, num(round(v, 2)), size=20, bold=i != j)
    s.text(538, 44, t['plate'], size=15, bold=True)
    s.text(594, 84, t['upper'], size=14)
    s.text(482, 282, t['lower'], size=14)
    return s


def cubes(t, num):
    s = Sheet(700, 220)
    r, h = 58, 58 * 3 ** .5 / 2
    for k, ((top, front, left), word) in enumerate(zip(faces(), t['states'], strict=True)):
        x, y = 95 + 170 * k, 96
        parts = (([(0, 0), (-h, -r / 2), (0, -r), (h, -r / 2)], (0, -r / 2), top, '#ffffff', t['sides'][0], (0, -r - 12, 'middle')),
                 ([(0, 0), (-h, -r / 2), (-h, r / 2), (0, r)], (-h / 2, r / 4), left, PALE, t['sides'][1], (-20, r + 8, 'end')),
                 ([(0, 0), (h, -r / 2), (h, r / 2), (0, r)], (h / 2, r / 4), front, SAND, t['sides'][2], (20, r + 8, 'start')))
        for shape, (cx, cy), letter, fill, side, (dx, dy, at) in parts:
            s.poly([(x + a, y + b) for a, b in shape], fill, INK, 2)
            s.text(x + cx, y + cy + 8, letter, {'A': BLUE, 'B': ORANGE, 'C': INK}[letter], size=24, bold=True)
            if k == 0:
                s.text(x + dx, y + dy, side, GREY, at, 14)
        s.dot(x, y, INK, 5)
        s.text(x, 206, word, size=15, bold=True)
    return s


def pile(t, num):
    s = Sheet(700, 330)
    u, n = 78, 21
    for x, m, word in ((130, [[1, 0], [0, 1]], t['before']), (465, SHEAR, t['after'])):
        y = 140

        def place(v, x=x, y=y, m=m):
            a, b = run(m, v)
            return x + u * a, y - u * b
        s.poly([place(v) for v in ((-1.25, -1.25), (1.25, -1.25), (1.25, 1.25), (-1.25, 1.25))], 'none', INK, 2)
        for k in range(1, n):
            z = -1.25 + 2.5 * k / n
            s.line(*place((-1.25, z)), *place((1.25, z)), '#ddd6c6', 1.2)
        s.poly([place((cos(k * pi / 60), sin(k * pi / 60))) for k in range(121)], 'none', INK, 3)
        size = (1 + GOLD ** 2) ** .5
        for v, colour, dash in (((1, GOLD), BLUE, ''), ((-GOLD, 1), ORANGE, '8 4')):
            p = tuple(c / size for c in v)
            s.line(*place(tuple(-c for c in p)), *place(p), colour, 4, dash)
        s.dot(*place((0, 0)), INK, 5)
        s.text(x, 286, word, size=15, bold=True)
        a, b = run(m, (1, GOLD))
        s.text(x, 310, t['arm'].format(num(round(degrees(atan2(b, a)), 1))), BLUE, size=14)
    return s


def draw(lang, t, num):
    pictures = (rods, cubes, pile)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
