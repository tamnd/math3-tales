"""The pictures of N1 15.4: the wave and its lamp, the slide 1/x, the flat valley, two curves with one lamp, and the fork."""
from math import sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import valley, wave

TEXT = {
    'en': dict(spans='height, spans', mark='mark', wave='the wave', after='wick {}', slide='the curve 1/x', lamp='its lamp', dark='dark', valley='the valley', both='wave and valley', hang='lamp above mark 1',
               road=[('A curve', 'all slopes at one mark'), ('The labels', 'slope n divided by n!'), ('Everywhere', 'the wave: the rest goes to 0'), ('Only in a ring', 'the slide, from 0 to 2'), ('At one mark only', 'the valley')],
               titles=['The wave and five polynomials that follow it', 'The curve 1/x and its lamp above mark 1', 'The valley under three powers near mark 0', 'The flat valley and the flat line of its lamp', 'The wave, and the wave with the valley added',
                       'From a curve to its labels, and three answers']),
    'vi': dict(spans='độ cao, gang', mark='vạch', wave='con sóng', after='sợi số {}', slide='đường cong 1/x', lamp='ngọn đèn', dark='tối', valley='thung lũng', both='sóng cộng thung lũng', hang='đèn trên vạch 1',
               road=[('Đường cong', 'mọi đạo hàm ở một vạch'), ('Các nhãn', 'đạo hàm cấp n chia cho n!'), ('Ở mọi vạch', 'con sóng: phần dư về 0'), ('Chỉ trong vòng sáng', 'cầu trượt, từ 0 đến 2'), ('Chỉ ở một vạch', 'thung lũng')],
               titles=['Con sóng và năm đa thức bám theo nó', 'Đường cong 1/x và ngọn đèn trên vạch 1', 'Thung lũng nằm dưới ba lũy thừa ở gần vạch 0', 'Thung lũng phẳng và nét nằm ngang của ngọn đèn', 'Con sóng, và con sóng cộng thung lũng',
                       'Từ đường cong đến các nhãn, và ba câu trả lời']),
}


def waves(t, num):
    s = Sheet(700, 396)
    x0, y0, u, h = 350, 196, 52, 70
    for v in (-2, -1, 0, 1, 2):
        s.line(30, y0 - v * h, 670, y0 - v * h, INK if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(24, y0 - v * h + 5, num(v), at='end', size=13)
    for x in (-4, -2, 2, 4):
        s.line(x0 + x * u, y0 - 4, x0 + x * u, y0 + 4, INK, 1.5)
        s.text(x0 + x * u, y0 + 22, num(x), size=14)
    xs = [k / 50 for k in range(-310, 311)]
    ends = {}
    for n in (1, 3, 5, 7, 9):
        pts = []
        for x in [v for v in xs if v >= 0]:
            y = float(wave(x, n)) if abs(x) < 6.2 else 9
            if abs(y) > 2.25:
                break
            pts.append((x, y))
        ends[n] = pts[-1]
        full = [(-x, -y) for x, y in reversed(pts)] + pts
        s.curve([(x0 + x * u, y0 - y * h) for x, y in full], ORANGE, 1.8)
    s.curve([(x0 + x * u, y0 - sin(x) * h) for x in xs], BLUE, 3.5)
    for n, (x, y) in ends.items():
        s.text(x0 + x * u + {3: 14, 7: -14}.get(n, 0), y0 - y * h + (-10 if y > 0 else 20), t['after'].format(n), ORANGE, {3: 'end', 7: 'start'}.get(n, 'middle'), 14, True)
    s.text(x0 - 4.7 * u, y0 - h - 12, t['wave'], BLUE, size=15, bold=True)
    return s


def slide(t, num):
    s = Sheet(700, 340)
    x0, y0, u, h = 80, 290, 165, 58
    for v in range(5):
        s.line(x0, y0 - v * h, 680, y0 - v * h, INK if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(x0 - 12, y0 - v * h + 5, v, at='end', size=14)
    for x in (0, 1, 2, 3):
        s.line(x0 + x * u, y0 - 5, x0 + x * u, y0 + 5, INK, 1.5)
        s.text(x0 + x * u, y0 + 24, x, size=15)
    s.rect(x0, y0 - 5, 2 * u, 10, ORANGE, opacity=.35)
    s.line(x0 + 2 * u, y0, x0 + 2 * u, 60, GREY, 1.5, '6 5')
    s.curve([(x0 + k / 100 * u, y0 - 100 / k * h) for k in range(24, 361)], BLUE, 3.5)

    def part(x, k):
        return sum((1 - x) ** n for n in range(k))
    s.text(x0 + 2 * u + 10, y0 - 9, t['after'].format(7), ORANGE, 'start', 14, True)
    s.text(x0 + 2.29 * u, y0 - 3.7 * h, t['after'].format(8), ORANGE, 'start', 14, True)
    for k in (8, 9):
        pts = [(j / 200, part(j / 200, k)) for j in range(0, 470)]
        s.curve([(x0 + x * u, y0 - y * h) for x, y in pts if 0 <= y <= 4.3], ORANGE, 1.8)
    s.dot(x0 + u, y0 - h, INK, 6)
    s.text(x0 + u, y0 - h - 34, t['hang'], at='start', size=15, bold=True)
    s.line(x0 + u, y0 - h - 26, x0 + u, y0 - h - 9, INK, 1.5)
    s.text(x0 + 3 * u, y0 - .33 * h - 14, t['slide'], BLUE, size=16, bold=True)
    s.text(x0 + 2.5 * u, y0 - 2.2 * h, t['dark'], ORANGE, size=16, bold=True)
    s.text(20, 24, t['spans'], at='start', size=15)
    return s


def powers(t, num):
    s = Sheet(700, 320)
    x0, y0, u, h = 80, 270, 1080, 2500
    for v in (0, .02, .04, .06, .08):
        s.line(x0, y0 - v * h, 640, y0 - v * h, INK if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(x0 - 12, y0 - v * h + 5, num(v), at='end', size=14)
    for k in range(6):
        s.line(x0 + k / 10 * u, y0 - 5, x0 + k / 10 * u, y0 + 5, INK, 1.5)
        s.text(x0 + k / 10 * u, y0 + 24, num(k / 10), size=15)
    for p, x, dx in ((2, .283, 0), (4, .5, 28), (6, .5, 28)):
        s.curve([(x0 + k / 1000 * u, y0 - (k / 1000) ** p * h) for k in range(int(x * 1000) + 1)], ORANGE, 2.2)
        s.text(x0 + x * u + dx, y0 - x ** p * h + (-8 if p == 2 else 7 if p == 6 else 5), 'x' + '²⁴⁶'[p // 2 - 1], ORANGE, size=18, bold=True)
    s.curve([(x0 + k / 1000 * u, y0 - valley(k / 1000) * h) for k in range(501)], BLUE, 3.5)
    s.text(x0 + .455 * u, y0 - .021 * h, t['valley'], BLUE, size=15, bold=True)
    s.text(20, 24, t['spans'], at='start', size=15)
    return s


def flat(t, num):
    s = Sheet(700, 300)
    x0, y0, u, h = 350, 235, 105, 190
    for v in (.5, 1):
        s.line(40, y0 - v * h, 660, y0 - v * h, PALE, 1)
        s.text(36, y0 - v * h + 5, num(v), at='end', size=14)
    s.line(40, y0, 660, y0, ORANGE, 4)
    s.curve([(x0 + k / 50 * u, y0 - valley(k / 50) * h) for k in range(-147, 148)], BLUE, 3.5)
    for x in (-2, -1, 0, 1, 2):
        s.line(x0 + x * u, y0 - 5, x0 + x * u, y0 + 5, INK, 1.5)
        s.text(x0 + x * u, y0 + 24, num(x), size=15)
    s.dot(x0, y0, INK, 6)
    s.text(x0 + 1.5 * u - 26, y0 - .66 * h - 14, t['valley'], BLUE, 'end', 16, True)
    s.text(x0 + 2.45 * u, y0 - 10, t['lamp'], ORANGE, size=16, bold=True)
    s.text(20, 24, t['spans'], at='start', size=15)
    return s


def two(t, num):
    s = Sheet(700, 330)
    x0, y0, u, h = 350, 200, 100, 85
    for v in (-1, 0, 1):
        s.line(40, y0 - v * h, 660, y0 - v * h, INK if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(34, y0 - v * h + 5, num(v), at='end', size=14)
    xs = [k / 50 for k in range(-150, 151)]
    s.curve([(x0 + x * u, y0 - (sin(x) + valley(x)) * h) for x in xs], ORANGE, 3)
    s.curve([(x0 + x * u, y0 - sin(x) * h) for x in xs], BLUE, 3.5)
    for x in (-2, -1, 0, 1, 2):
        s.line(x0 + x * u, y0 - 4, x0 + x * u, y0 + 4, INK, 1.5)
        s.text(x0 + x * u + (10 if x == -2 else 0), y0 + (-12 if x == -2 else 22), num(x), size=14)
    s.dot(x0, y0, INK, 6)
    s.text(x0 + 2.45 * u, y0 - .45 * h, t['wave'], BLUE, 'end', 16, True)
    s.text(x0 + 1.3 * u, y0 - 1.72 * h, t['both'], ORANGE, 'end', 16, True)
    s.text(20, 24, t['spans'], at='start', size=15)
    return s


def fork(s, boxes, links, w=208, h=68, down=118, y=14):
    """Boxes at (column, row) and arrows between them. A box with several arrows below it is a question, and each arrow is one answer."""
    at = [(350 + c * 234, y + r * down) for c, r, *_ in boxes]
    for (x, top), (_, _, title, line, *fill) in zip(at, boxes, strict=True):
        s.rect(x - w / 2, top, w, h, fill[0] if fill else SAND, INK, r=9, opacity=.18 if fill else 1)
        s.text(x, top + 29, title, bold=True, size=15)
        s.text(x, top + 51, line, size=14)
    for a, ends in links:
        x, top = at[a]
        for b in ends:
            bx, below = at[b]
            if below == top:
                side = 1 if bx > x else -1
                s.arrow(x + side * (w / 2 + 3), top + h / 2, bx - side * (w / 2 + 3), top + h / 2, INK, 2)
                continue
            s.line(x, top + h + 3, x, top + h + 22, INK, 2)
            s.line(x, top + h + 22, bx, top + h + 22, INK, 2)
            s.arrow(bx, top + h + 22, bx, below - 3, INK, 2)
    return s


def road(t, num):
    a, b, c, d, e = t['road']
    return fork(Sheet(700, 214), [(-1, 0, *a), (0, 0, *b), (-1, 1, *c, BLUE), (0, 1, *d, BLUE), (1, 1, *e, ORANGE)], [(0, [1]), (1, [2, 3, 4])])


def draw(lang, t, num):
    for i, picture in enumerate((waves, slide, powers, flat, two, road), 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
