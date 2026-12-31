"""The seven pictures of P1 9.5."""
import runpy
from collections import Counter
from math import exp, pi, sqrt
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import LARGE, SMALL, USUAL, lognormal, wavy

ONE = runpy.run_path(str(Path(__file__).parent.with_name('01-gf-pgf') / 'figs.py'))
TEXT = {
    'en': dict(
        door='the door', two='the two dice', usual='two usual dice', odd='the odd dice', small='the small die', large='the large die',
        heap=['die 1', 'die 2'], faces='faces', one='one error, variance 1', two_hills='the sum, variance 2', thick='thickness',
        smooth='X = e to the Z', wave='another law',
        road=[('36 pairs', 'the same numbers of ways'), ('Two products', '1221 × 10,111,101'), ('Eight cards', 'two of them are free'),
              ('Other questions', 'equal numbers differ'), ('Same curve', 'the same law'), ('A condition', 'finite around 0')],
        titles=['The door of the cupboard lies on the floor, two dice lie beside it, and Oliver, Alice and the archivist look at them',
                'Two rows of columns with squares for the sums 2 to 12. The heights 1 to 6 and down to 1 are the same for both pairs of dice',
                'Eight cards in two heaps, first shared equally and then with both orange cards in the second heap',
                'Two squares of 36 cells. With usual dice six cells on the diagonal have equal numbers, with the odd dice four cells',
                'A narrow and a wide hill with the same middle. The wide one is lower',
                'A smooth curve with one top and a wavy curve that swings around it',
                'Six boxes: 36 pairs, two products, eight cards, other questions, same curve, a condition']),
    'vi': dict(
        door='cánh cửa tủ', two='hai con xúc xắc', usual='hai con xúc xắc thường', odd='hai con xúc xắc lạ', small='con nhỏ', large='con lớn',
        heap=['con thứ nhất', 'con thứ hai'], faces='các mặt', one='một sai số, phương sai 1', two_hills='tổng, phương sai 2', thick='độ dày',
        smooth='X = e mũ Z', wave='một phân phối khác',
        road=[('36 cặp', 'số cách bằng nhau'), ('Hai tích bằng nhau', '1221 × 10 111 101'), ('Tám tấm bìa', 'hai tấm được chọn chỗ'),
              ('Hỏi câu khác', 'cặp số giống nhau thì khác'), ('Cùng đường cong', 'cùng phân phối'), ('Một điều kiện', 'hữu hạn quanh số 0')],
        titles=['Cánh cửa tủ nằm trên sàn, bên cạnh là hai con xúc xắc, Oliver, Alice và ông giữ kho đứng nhìn',
                'Hai dãy cột xếp bằng ô vuông cho các tổng 2 đến 12. Độ cao từ 1 lên 6 rồi xuống 1, giống nhau ở cả hai cặp xúc xắc',
                'Tám tấm bìa chia hai nhóm, lần đầu chia đều, lần sau cả hai tấm màu cam vào nhóm thứ hai',
                'Hai bảng vuông 36 chỗ. Với xúc xắc thường có sáu chỗ hai số giống nhau, với xúc xắc lạ có bốn chỗ',
                'Một ngọn đồi hẹp và một ngọn đồi rộng cùng tâm. Ngọn rộng thấp hơn',
                'Một đường cong trơn có một đỉnh và một đường cong gợn sóng quanh đường ấy',
                'Sáu ô: 36 cặp, hai tích bằng nhau, tám tấm bìa, hỏi câu khác, cùng đường cong, một điều kiện']),
}
PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)]}
PIPS[5] = PIPS[4] + [(0, 0)]
PIPS[6] = PIPS[4] + [(-1, 0), (1, 0)]
PIPS[8] = PIPS[6] + [(0, -1), (0, 1)]
FREE = '1 − s + s²'


def face(s, x, y, w, k, colour=INK):
    """One face of a die with k points; (x, y) is the upper left corner."""
    s.rect(x, y, w, w, '#fff', INK, 2, r=w / 6)
    for dx, dy in PIPS[k]:
        s.dot(x + w / 2 + dx * w * .27, y + w / 2 + dy * w * .27, colour, w * .08)


def hill(x, v):
    return exp(-x * x / 2 / v) / sqrt(2 * pi * v)


def draw(lang, t, num):
    names = iter(t['titles'])

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 240, '#f1efe8')
    s.rect(0, 240, 700, 90, '#d9d2c2')
    s.rect(60, 40, 120, 206, ONE['WOOD'], INK, 2.5, r=5)
    s.rect(72, 52, 96, 184, '#5a4a38', INK, 1.5)
    s.line(72, 140, 168, 140, ONE['WOOD'], 5)
    s.poly([(150, 306), (330, 306), (366, 262), (186, 262)], '#dcbf90', INK, 2.5)
    s.ring(262, 283, 34, 13, INK, 2, '')
    s.rect(300, 274, 26, 5, INK, r=2)
    s.text(240, 326, t['door'], size=15)
    for x, k in ((420, 3), (478, 8)):
        face(s, x, 268, 38, k)
    s.text(470, 326, t['two'], size=15)
    s.add(kit.person('oliver', 400, 246, .95, 1), kit.person('alice', 520, 246, .95, -1), kit.person(ONE['ARCHIVIST'], 610, 246, 1.05, -1))
    s.save('01', lang, next(names))

    s = Sheet(700, 330)
    for i, (a, b) in enumerate(((USUAL, USUAL), (SMALL, LARGE))):
        ways = Counter(x + y for x in a for y in b)
        x0 = 24 + 345 * i
        for k in range(2, 13):
            x = x0 + 28 * (k - 2)
            for j in range(ways[k]):
                s.rect(x, 246 - 27 * (j + 1), 25, 24, BLUE if i == 0 else ORANGE, opacity=.75, r=3)
            s.text(x + 12.5, 246 - 27 * ways[k] - 8, ways[k], bold=True, size=15)
            s.text(x + 12.5, 268, k, GREY, size=14)
        s.line(x0 - 4, 248, x0 + 308, 248, GREY, 1.5)
        s.text(x0 + 152, 296, t['usual' if i == 0 else 'odd'], bold=True)
        s.text(x0 + 152, 318, '1 2 3 4 5 6,  1 2 3 4 5 6' if i == 0 else '1 2 2 3 3 4,  1 3 4 5 6 8', GREY, size=14)
    s.save('02', lang, next(names))

    s = Sheet(700, 420)
    for i, extra in enumerate((1, 0)):
        top = 34 + 200 * i
        s.text(12, top, t['usual' if i == 0 else 'odd'], at='start', bold=True)
        for j in range(2):
            y = top + 14 + 68 * j
            s.rect(12, y, 676, 60, SAND, GREY, 1.2, r=8)
            s.text(22, y + 36, t['heap'][j], at='start', size=15)
            cards = ['s', '1 + s', '1 + s + s²'] + [FREE] * (extra if j == 0 else 2 - extra)
            x = 122
            for words in cards:
                w = {1: 34, 5: 64, 10: 100}[len(words)]
                s.rect(x, y + 12, w, 36, '#fff', ORANGE if words == FREE else BLUE, 2.5, r=5)
                s.text(x + w / 2, y + 36, words, size=15, bold=True)
                x += w + 8
            die = USUAL if extra else (SMALL, LARGE)[j]
            for m, k in enumerate(die):
                s.rect(561 + 20.5 * m, y + 19, 18, 22, '#fff', INK, 1.5, r=3)
                s.text(570 + 20.5 * m, y + 35, k, size=14)
    s.save('03', lang, next(names))

    s = Sheet(700, 330)
    for i, (a, b) in enumerate(((USUAL, USUAL), (SMALL, LARGE))):
        x0, y0 = 76 + 340 * i, 62
        for r, u in enumerate(a):
            s.text(x0 - 16, y0 + 38 * r + 24, u, BLUE, bold=True)
            for c, v in enumerate(b):
                if r == 0:
                    s.text(x0 + 38 * c + 17, y0 - 10, v, BLUE, bold=True)
                s.rect(x0 + 38 * c, y0 + 38 * r, 34, 34, ORANGE if u == v else SAND, r=4, opacity=.85 if u == v else 1)
                if u == v:
                    s.text(x0 + 38 * c + 17, y0 + 38 * r + 23, f'{u} {v}', '#fff', bold=True, size=15)
        s.text(x0 + 112, 26, t['usual' if i == 0 else 'odd'], bold=True)
        s.text(x0 + 112, 314, f'{sum(u == v for u in a for v in b)}/36', bold=True, size=18)
    s.save('04', lang, next(names))

    s = Sheet(700, 300)
    q = Plane(350, 240, 62, 420)
    s.arrow(q(-5, 0)[0], 240, 680, 240, GREY, 1.5, head=8)
    for v in range(-4, 5, 2):
        s.text(q(v, 0)[0], 262, num(v), GREY, size=14)
    for var, colour in ((1, BLUE), (2, ORANGE)):
        points = [q(x / 20, hill(x / 20, var)) for x in range(-100, 101)]
        s.poly([q(-5, 0), *points, q(5, 0)], colour, opacity=.22)
        s.curve(points, colour, 3)
    s.text(q(1.15, 0)[0], q(0, .33)[1], t['one'], at='start', bold=True)
    s.text(q(2.35, 0)[0], q(0, .13)[1], t['two_hills'], at='start', bold=True)
    s.save('05', lang, next(names))

    s = Sheet(700, 340)
    q = Plane(80, 290, 110, 200)
    for v in (.5, 1):
        s.line(*q(0, v), *q(5.2, v), PALE, 1)
        s.text(70, q(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    s.arrow(80, 290, 670, 290, GREY, 1.5, head=8)
    s.arrow(80, 290, 80, 34, GREY, 1.5, head=8)
    s.text(80, 24, t['thick'], size=15)
    for v in range(6):
        s.text(q(v, 0)[0], 312, v, GREY, size=14)
    for f, colour in ((wavy, ORANGE), (lognormal, BLUE)):
        s.curve([q(0, 0)] + [q(x / 200, f(x / 200)) for x in range(4, 1041)], colour, 3)
    s.arrow(330, 206, *q(1.65, lognormal(1.65) + .02), BLUE, 1.5, head=8)
    s.text(336, 204, t['smooth'], at='start', bold=True)
    s.arrow(270, 118, *q(1.3, wavy(1.3) + .02), ORANGE, 1.5, head=8)
    s.text(276, 114, t['wave'], at='start', bold=True)
    s.save('06', lang, next(names))

    s = Sheet(700, 214)
    s.road(t['road'], w=206)
    s.save('07', lang, next(names))


if __name__ == '__main__':
    both(draw, TEXT)
