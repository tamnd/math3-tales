"""Pictures of A1 8.6: a cat from above, a quarter turn of numbers, two arrows that change places, spirals and a swing."""
from math import atan2, cos, degrees, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import GATE, IN, LEAN, OUT, ROUND, go, path, roots

TEXT = {
    'en': dict(sep=',', dec='.', milk='milk', wall='wall', before='before', passes='{} passes', one='1 pass', turn='times i', half='times −1',
               pre='before', post='after one pass', old='old q', r='r = {}', real='the line of the numbers', grow='grows', shrink='shrinks',
               names=['growing gate', 'carousel', 'shrinking gate'], seconds='seconds', far='distance from the middle', swing='one whole swing',
               road=[('No real solution', 'the machine turns'), ('The pair a ± bi', 'from trace and determinant'), ('Modulus r', 'grows or dies away'),
                     ('Angle θ', 'how fast it turns'), ('p and q', 'the plane that is kept')],
               titles=['A cat seen from above, turned by a quarter turn in each of four passes', 'The numbers 1, i, −1 and −i on a circle round nought',
                       'Two real arrows before and after the gate', 'Three paths: outwards, round and inwards', 'Three pairs of eigenvalues and the circle of modulus 1',
                       'Four arrows on a slanted circle', 'A swing that slowly comes to rest', 'The road from the equation to the turning']),
    'vi': dict(sep=';', dec=',', milk='sữa', wall='tường', before='trước', passes='{} lần', one='1 lần', turn='nhân i', half='nhân −1',
               pre='trước', post='sau một lần', old='q lúc trước', r='r = {}', real='trục số', grow='to ra', shrink='nhỏ đi',
               names=['cổng làm to', 'đu quay', 'cổng làm nhỏ'], seconds='giây', far='độ lệch', swing='một lượt đu',
               road=[('Không có nghiệm thực', 'cỗ máy biết quay'), ('Cặp a ± bi', 'từ vết và định thức'), ('Môđun r', 'to ra hay tắt dần'),
                     ('Góc θ', 'quay nhanh hay chậm'), ('p và q', 'mặt phẳng giữ nguyên')],
               titles=['Con mèo nhìn từ trên xuống, mỗi lần qua cổng quay một phần tư vòng', 'Các số 1, i, −1 và −i trên đường tròn quanh số 0',
                       'Hai mũi tên thực trước và sau khi qua cổng', 'Ba đường đi: ra ngoài, đi vòng và vào trong', 'Ba cặp trị riêng và đường tròn môđun 1',
                       'Bốn mũi tên trên một đường tròn bị kéo xiên', 'Chiếc xích đu dừng dần', 'Con đường từ phương trình đến phép quay']),
}


def above(s, x, y, v):
    """The cat from above, with its nose in the direction v."""
    turn = 90 - degrees(atan2(v[1], v[0]))
    s.add(f'<g transform="translate({x} {y}) rotate({turn:.0f})"><path d="M0 24 C2 44 18 40 14 54" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
          f'<ellipse cx="0" cy="8" rx="14" ry="21" fill="{INK}"/><circle cx="0" cy="-18" r="11" fill="{INK}"/>'
          f'<path d="M-10 -20 L-12 -31 L-2 -27 Z M10 -20 L12 -31 L2 -27 Z" fill="{INK}"/><circle cx="0" cy="-29" r="2.2" fill="#e8a0a0"/></g>')


def gate(t, num):
    s = Sheet(700, 260)
    for k, v in enumerate(path(GATE, (0, 1), 4)):
        x = 80 + 138 * k
        s.rect(x - 74, 88, 10, 100, '#c9876a', INK, 1)
        s.ring(x, 50, 19, 12, INK, 1.5, dash='')
        s.ring(x, 50, 13, 7, GREY, 1, dash='')
        above(s, x, 138, v)
        s.text(x, 235, t['before'] if k == 0 else t['one'] if k == 1 else t['passes'].format(k), bold=True)
    s.text(108, 45, t['milk'], at='start', size=14)
    s.text(6, 78, t['wall'], at='start', size=14)
    return s


def circle(t, num):
    s, x, y, r = Sheet(700, 370), 350, 190, 120
    s.line(110, y, 590, y, GREY, 1.5)
    s.text(596, y + 24, t['real'], GREY, size=14)
    s.line(x, y - 160, x, y + 160, '#d8d8d8', 1.5)
    for k in range(-1, 2):
        s.line(x + k * r, y - 5, x + k * r, y + 5, GREY, 1.5)
    for k in range(4):
        a, b = k * pi / 2 + .13, (k + 1) * pi / 2 - .13
        pts = [(x + r * cos(a + (b - a) * j / 30), y - r * sin(a + (b - a) * j / 30)) for j in range(31)]
        s.curve(pts[:-3], ORANGE, 3)
        s.arrow(*pts[-5], *pts[-1], ORANGE, 3)
    for (px, py), name, dx, dy, at in (((r, 0), '1', 14, -12, 'start'), ((0, -r), 'i', 14, -10, 'start'), ((-r, 0), '−1', -14, -12, 'end'), ((0, r), '−i', 14, 22, 'start')):
        s.dot(x + px, y + py, BLUE, 7)
        s.text(x + px + dx, y + py + dy, name, bold=True, size=19, at=at)
    s.text(x + 9, y + 20, '0', GREY, at='start')
    for sx, sy, at in ((95, -95, 'start'), (-95, -95, 'end'), (-95, 105, 'end'), (95, 105, 'start')):
        s.text(x + sx, y + sy, t['turn'], ORANGE, at=at)
    return s


def pair(t, num):
    s, u = Sheet(700, 310), 100
    for x0, after in ((175, False), (525, True)):
        y0 = 145
        s.line(x0 - 125, y0, x0 + 125, y0, GREY, 1.2)
        s.line(x0, y0 - 115, x0, y0 + 115, GREY, 1.2)
        for v, colour, name in (((1, 0), BLUE, 'p'), ((0, -1), ORANGE, 'q')):
            w = go(GATE, v) if after else v
            if after and name == 'p':
                s.arrow(x0, y0, x0, y0 + u, GREY, 1.8, '5 4')
                s.text(x0 + 12, y0 + u - 2, t['old'], GREY, at='start', size=14)
            s.arrow(x0, y0, x0 + u * w[0], y0 - u * w[1], colour, 5, head=14)
            dx, dy = (u * w[0] - 12, -14) if w[0] else (14, -u * w[1] + (14 if w[1] > 0 else 0))
            s.text(x0 + dx, y0 + dy, name, colour, bold=True, italic=True, size=20, at='middle' if w[0] else 'start')
        s.text(x0, 292, t['post'] if after else t['pre'], bold=True)
    s.arrow(320, 145, 380, 145, INK, 2.5)
    return s


def spirals(t, num):
    s = Sheet(700, 320)
    for i, (m, k, u) in enumerate(((OUT, 7, 9), (ROUND, 10, 78), (IN, 8, 78))):
        x0, y0 = 120 + 230 * i, 150
        s.line(x0 - 106, y0, x0 + 106, y0, '#d8d8d8', 1.2)
        s.line(x0, y0 - 118, x0, y0 + 112, '#d8d8d8', 1.2)
        s.ring(x0, y0, u, None, GREY, 1.5)
        pts = [(x0 + u * x, y0 - u * y) for x, y in path(m, (1, 0), k)]
        for a, b in zip(pts, pts[1:], strict=False):
            s.arrow(*a, *b, ORANGE, 2, head=9)
        s.dot(*pts[0], BLUE, 5)
        s.text(x0, 285, t['names'][i], bold=True)
        s.text(x0, 308, 'r = ' + num(round(abs(roots(m)[0]), 3)))
    return s


def twins(t, num):
    s, x, y, u = Sheet(700, 370), 350, 185, 120
    s.line(100, y, 680, y, GREY, 1.5)
    s.text(680, y + 22, t['real'], GREY, at='end', size=14)
    s.line(x, 20, x, 350, '#d8d8d8', 1.5)
    s.ring(x, y, u, None, GREY, 1.8)
    s.text(x - 60, y - 40, t['shrink'], GREY)
    s.text(x - 160, y - 110, t['grow'], GREY)
    for m, words in ((OUT, '1 {} i'), (ROUND, '0.8 {} 0.6i'), (IN, '0.6 {} 0.6i')):
        z = roots(m)[0]
        px, py = x + u * z.real, u * z.imag
        s.line(px, y - py, px, y + py, BLUE, 1.2, '4 4')
        for sign, word in ((-1, '+'), (1, '−')):
            s.dot(px, y + sign * py, BLUE, 6)
            label = words.format(word).replace('.', t['dec'])
            if m is IN:
                s.text(px - 12, y + sign * py + (5 if sign > 0 else 5), label, at='end', size=15)
            else:
                if m is ROUND:
                    s.line(px + 8, y + sign * py, x + u + 10, y + sign * py, GREY, 1.2)
                s.text(x + u + 14, y + sign * py + 5, label, at='start', size=15)
    s.text(x + u + 8, y + 20, '1', at='start', bold=True)
    s.text(x - 8, y + 20, '0', at='end', bold=True)
    return s


def slanted(t, num):
    s, x0, y0, u = Sheet(700, 330), 350, 165, 105
    s.line(x0 - 190, y0, x0 + 190, y0, GREY, 1.2)
    s.line(x0, y0 - 140, x0, y0 + 140, GREY, 1.2)
    root = 2 ** .5
    # x^2 - 2xy + 2y^2 = 1 is x = cos s + sin s, y = sin s
    s.poly([(x0 + u * (cos(k * pi / 40) + sin(k * pi / 40)), y0 - u * sin(k * pi / 40)) for k in range(80)], fill=SAND, stroke=GREY, width=1.5, opacity=1)
    s.line(x0 - root * u, y0, x0 + root * u, y0, GREY, 1.2)
    s.line(x0, y0 - u, x0, y0 + u, GREY, 1.2)
    pts = path(LEAN, (1, 0), 4)
    for k, (x, y) in enumerate(pts[:-1]):
        s.arrow(x0, y0, x0 + u * x, y0 - u * y, BLUE if k == 0 else ORANGE, 3.5)
        far = 26 if y else 0
        s.text(x0 + u * x + (far if x > 0 else -far) + (0 if y else 34 * x), y0 - u * y + (28 if (x, y) == (1, 0) else -16 if y >= 0 else 26), f'{k}: ({num(x)}{t["sep"]} {num(y)})', bold=True)
    return s


def rest(t, num):
    s = Sheet(700, 310)
    q = s.plane(50, 160, 33, xs=(0, 17), ys=(0, 1), unit_y=115, names=(t['seconds'], ''), numbers=False, grid=False)
    s.line(*q(0, 0), *q(0, -1.05), GREY, 1.5)
    s.text(62, 26, t['far'], at='start')
    s.curve([q(k / 20, .95 ** (k / 20) * cos(k * pi / 40)) for k in range(16 * 20 + 1)], ORANGE, 3)
    for sign in (1, -1):
        s.line(*q(0, sign), *q(.01, sign), GREY, 1)
        pts = [q(k / 4, sign * .95 ** (k / 4)) for k in range(65)]
        for a, b in list(zip(pts, pts[1:], strict=False))[::2]:
            s.line(*a, *b, GREY, 1.3)
    for k in range(17):
        s.dot(*q(k, .95 ** k * round(cos(k * pi / 2))), BLUE, 4.5)
    for k in (4, 8, 12, 16):
        s.text(q(k, 0)[0], q(k, 0)[1] + 22, num(k), size=14)
    s.arrow(*q(2, -1.12), *q(4, -1.12), INK, 1.5, head=8)
    s.arrow(*q(2, -1.12), *q(0, -1.12), INK, 1.5, head=8)
    s.text(q(4.2, -1.12)[0], q(0, -1.12)[1] + 5, t['swing'], at='start')
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = gate, circle, pair, spirals, twins, slanted, rest, road
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


assert hypot(*path(OUT, (1, 0), 7)[-1]) < 12  # the growing path stays on the sheet
both(draw, TEXT)
