"""The six pictures of N2 16.2, drawn from the numbers in sums.py."""
import math
from fractions import Fraction as F

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import PLACE, PLACES, STEP, bites, eat, eater, height

TEXT = {
    'en': dict(
        east='east', north='north', reads='reads', bill='Bill', cat='for Euclid: 1 step', start='hollow 800', top='summit 1600', more='every step: a little more', whole='together 2π',
        one='1 bite: 0', four='4 bites: 0.75',
        road=[('One step', 'eaten at one place'), ('dx and dy', 'each reads one number'), ('A form', 'an eater at each place'), ('df', 'counts contour lines'), ('Many bites', 'each at its place'), ('The integral', 'for df: end less start')],
        titles=['A part of the map with the step 3 to the east and 1 to the north, a black cat beside it, and a bill with 3 times 4 plus 1 times 1 is 13',
                'Axes with the same step at four places, and the numbers 13 at (1, 2), 5 at (2, 1), 0 at (0, 0) and 3 at (0, minus 1)',
                'Parallel lines with the numbers 0 to 13 and a step from the line 0 to the line 13',
                'Left the bent path with one straight bite from (0, 0) to (1, 1) and the answer 0. Right the same path with four bites and their answers, together 0.75',
                'Left the contour map with a bent path from the hollow, 800, to the summit, 1600. Right a circle of twelve arrows, each with a plus',
                'Six boxes: one step, dx and dy, a form, df, many bites, the integral']),
    'vi': dict(
        east='đông', north='bắc', reads='đọc', bill='Hóa đơn', cat='của Euclid: 1 bước', start='chỗ trũng 800', top='đỉnh 1600', more='mỗi bước thêm một ít', whole='cả vòng: 2π',
        one='1 miếng: 0', four='4 miếng: 0,75',
        road=[('Một bước', 'bị nuốt tại một điểm'), ('dx và dy', 'mỗi kẻ đọc một số'), ('Một dạng', 'điểm nào cũng có một kẻ'), ('df', 'đếm đường mức'), ('Nhiều miếng', 'miếng nào chỗ nấy'), ('Tích phân', 'với df: cuối trừ đầu')],
        titles=['Một góc bản đồ với bước đi 3 về đông và 1 về bắc, con mèo đen ở bên cạnh, và tờ hóa đơn ghi 3 nhân 4 cộng 1 nhân 1 bằng 13',
                'Hệ trục với cùng một bước tại bốn điểm, và các số 13 tại (1; 2), 5 tại (2; 1), 0 tại (0; 0), 3 tại (0; trừ 1)',
                'Các đường song song đánh số từ 0 tới 13 và một bước đi từ đường số 0 tới đường số 13',
                'Bên trái là con đường cong với một miếng thẳng từ (0; 0) tới (1; 1), câu trả lời là 0. Bên phải là con đường ấy với bốn miếng và các câu trả lời, cộng lại được 0,75',
                'Bên trái là bản đồ đường mức với con đường cong từ chỗ trũng, 800, lên đỉnh, 1600. Bên phải là vòng tròn gồm mười hai mũi tên, mũi tên nào cũng mang dấu cộng',
                'Sáu ô: một bước, dx và dy, một dạng, df, nhiều miếng, tích phân']),
}


def contour(f, level, x0, x1, y0, y1, n):
    """Short pieces of the line f = level, from a fine net of squares."""
    out, hx, hy = [], (x1 - x0) / n, (y1 - y0) / n
    for i in range(n):
        for j in range(n):
            q = [(x0 + (i + a) * hx, y0 + (j + b) * hy) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
            v = [f(*p) - level for p in q]
            cut = []
            for k in range(4):
                a, b = v[k], v[(k + 1) % 4]
                if (a < 0) != (b < 0):
                    t = a / (a - b)
                    cut.append(tuple(q[k][m] + t * (q[(k + 1) % 4][m] - q[k][m]) for m in (0, 1)))
            out += [(cut[m], cut[m + 1]) for m in range(0, len(cut) - 1, 2)]
    return out


def pair(t, num, x, y):
    """A place with the separator of the language."""
    return f"({num(x)}{';' if num(.5) == '0,5' else ','} {num(y)})"


def bill(t, num):
    s = Sheet(700, 300)
    s.rect(14, 14, 430, 272, '#eef2f5', GREY, 1.5, r=6)
    u, x0, y0 = 105, 62, 222

    def p(x, y):
        return x0 + u * (x - 1), y0 - u * (y - 2)
    for k in range(4):
        s.line(*p(1 + k, 1.55), *p(1 + k, 3.75), '#cfd8de', 1.2)
    for k in range(2):
        s.line(*p(.7, 2 + k), *p(4.45, 2 + k), '#cfd8de', 1.2)
    a, b, c = p(*PLACE), p(PLACE[0] + STEP[0], PLACE[1]), p(PLACE[0] + STEP[0], PLACE[1] + STEP[1])
    s.line(*a, *b, BLUE, 3, dash='7 5'), s.line(*b, *c, ORANGE, 3, dash='7 5')
    s.arrow(*a, *c, INK, 4.5, head=15), s.dot(*a, INK, 6)
    s.text((a[0] + b[0]) / 2, a[1] + 27, f"dx {t['reads']} 3", BLUE, bold=True)
    s.text(b[0] - 10, (b[1] + c[1]) / 2 + 22, f"dy {t['reads']} 1", ORANGE, at='end', bold=True, size=16)
    s.text(a[0] - 4, a[1] + 27, pair(t, num, *PLACE), size=15)
    s.add(kit.cat(150, 128, .8))
    s.rect(478, 40, 204, 200, SAND, INK, 1.5, r=4)
    s.text(580, 74, t['bill'], bold=True, size=20)
    s.text(580, 104, t['cat'], size=15)
    s.line(496, 120, 664, 120, GREY, 1)
    s.text(580, 156, '3 · 4 + 1 · 1', size=19)
    s.text(580, 206, str(eat(eater(*PLACE), STEP)), bold=True, size=34)
    return s


def four_places(t, num):
    s = Sheet(700, 400)
    p = s.plane(220, 290, 92, (-1, 4), (-1, 2), grid=True, names=(t['east'], t['north']))
    for q in PLACES:
        x, y = p(*q)
        tip = p(q[0] + STEP[0] / 3, q[1] + STEP[1] / 3)
        s.arrow(x, y, *tip, ORANGE, 4, head=13), s.dot(x, y, BLUE, 7)
        s.text(tip[0] + 12, tip[1] + 8, str(eat(eater(*q), STEP)), at='start', bold=True, size=24)
    return s


def lines(t, num):
    s = Sheet(700, 300)
    row, u, x0, y0 = eater(*PLACE), 168, 92, 200
    for k in range(14):
        # 4 a + b = k for b from -0.45 to 1.45
        a, b = ((k - -.42) / row[0], -.42), ((k - 1.0) / row[0], 1.0)
        s.line(x0 + u * a[0], y0 - u * a[1], x0 + u * b[0], y0 - u * b[1], BLUE if k in (0, 13) else '#9db4c4', 3 if k in (0, 13) else 1.8)
        s.text(x0 + u * a[0] + 3, y0 - u * a[1] + 20, str(k), size=15, bold=k in (0, 13))
    s.arrow(x0, y0, x0 + u * STEP[0], y0 - u * STEP[1], ORANGE, 5, head=16)
    s.dot(x0, y0, INK, 7)
    s.text(x0 - 14, y0 + 22, pair(t, num, *PLACE), at='end', size=15)
    return s


def one_and_four(t, num):
    s = Sheet(700, 360)
    for x0, n in ((60, 1), (400, 4)):
        p = s.plane(x0, 300, 245, (0, 1), (0, 1), grid=False, numbers=False)
        s.curve([p(k / 40, k * k / 1600) for k in range(41)], '#9db4c4', 7)
        for k in range(n):
            a, b = k / n, (k + 1) / n
            s.arrow(*p(a, a * a), *p(b, b * b), ORANGE, 4, head=12), s.dot(*p(a, a * a), BLUE, 6)
            value = F(k * k + 2 * k * k + k, n**3)
            m = p((a + b) / 2, (a * a + b * b) / 2)
            s.text(m[0] - 12, m[1] - 8, str(value).replace('/', ' / '), at='end', bold=True, size=16)
        s.text(x0 + 130, 346, t['one' if n == 1 else 'four'], bold=True, size=18)
        s.text(p(0, 0)[0] - 6, p(0, 0)[1] + 20, pair(t, num, 0, 0), size=14), s.text(p(1, 1)[0], p(1, 1)[1] - 14, pair(t, num, 1, 1), size=14)
    assert bites(4) == sum(F(3 * k * k + k, 64) for k in range(4)) == .75
    return s


def height_and_round(t, num):
    s = Sheet(700, 360)
    p = s.plane(180, 180, 105, (-1, 1), (-1, 1), grid=False, names=(t['east'], t['north']), numbers=False)
    for level in range(900, 1600, 100):
        for a, b in contour(height, level, -1.2, 1.2, -1.2, 1.2, 30):
            s.line(*p(*a), *p(*b), '#b5b5b5', 1.3)
    s.curve([p(-math.cos(k / 40 * math.pi) + .28 * math.sin(k / 20 * math.pi), -1 + 2 * (k / 40) ** 1.5) for k in range(41)], ORANGE, 5)
    s.dot(*p(-1, -1), BLUE, 8), s.dot(*p(1, 1), BLUE, 8)
    s.text(p(-1, -1)[0] - 20, p(-1, -1)[1] + 32, t['start'], at='start', bold=True), s.text(p(1, 1)[0], p(1, 1)[1] - 20, t['top'], bold=True)
    x0, y0, r = 530, 170, 105
    for k in range(12):
        a, b = math.radians(30 * k), math.radians(30 * k + 25)
        s.arrow(x0 + r * math.cos(a), y0 - r * math.sin(a), x0 + r * math.cos(b), y0 - r * math.sin(b), BLUE, 4.5, head=13)
        m = (a + b) / 2
        s.text(x0 + 1.24 * r * math.cos(m), y0 - 1.24 * r * math.sin(m) + 7, '+', bold=True, size=20)
    s.text(x0, y0 + 7, t['whole'], bold=True, size=18)
    s.text(x0, 334, t['more'], size=16)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((bill, four_places, lines, one_and_four, height_and_round, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
