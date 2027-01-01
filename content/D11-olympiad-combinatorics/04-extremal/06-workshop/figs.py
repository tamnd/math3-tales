"""The pictures of the workshop of D11 Chapter 4: three coins that throw at one, the net of ten places, the eight hooks, and the coats."""
from math import hypot

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BLUE as HOOKS
from sums import LINES, PLACES, RED, STAR, START, crossings

CLAY = '#c0392b'
COATS = [[1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1], [1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]
TEXT = {
    'en': dict(strip='a strip of paper for measuring', free='?',
               titles=['A coin in the middle and three coins round it. A match at each of the three points at the middle', 'A net with ten places K to T and fifteen lines, three at each place',
                       'Four red hooks 1 to 4 and four blue hooks A to D. Strings go from 1 to C, 2 to D, 3 to B and 4 to A, and two of them cross', 'Two rows of twelve hooks with coats. In the first row hook 7 has two coats, in the second row hook 2']),
    'vi': dict(strip='dải giấy để đo', free='?',
               titles=['Một đồng xu ở giữa và ba đồng xu xung quanh. Mỗi đồng xu xung quanh có một que diêm chỉ vào giữa', 'Một mạng có mười điểm từ K đến T và mười lăm đường nối, mỗi điểm ba đường',
                       'Bốn móc đỏ từ 1 đến 4 và bốn móc xanh từ A đến D. Dây nối 1 với C, 2 với D, 3 với B và 4 với A, hai dây cắt nhau', 'Hai hàng, mỗi hàng mười hai cái móc treo áo. Ở hàng đầu móc 7 có hai áo, ở hàng dưới móc 2 có hai áo']),
}


def coins(t, num):
    s, unit = Sheet(700, 330), 23
    at = [(270 + unit * x, 180 - unit * y) for x, y in STAR]
    for k, (x, y) in enumerate(at):
        if k in (0, 1, 2, 5):
            s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="24" fill="{"#e8c46a" if k else "#f0bd8a"}" stroke="{INK}" stroke-width="2"/>')
        else:
            s.ring(x, y, 24, 24, GREY, width=1.5)
            s.text(x, y + 7, t['free'], GREY, size=20)
    mx, my = at[0]
    for k in (1, 2, 5):
        x, y = at[k]
        d = hypot(mx - x, my - y)
        c, e = (mx - x) / d, (my - y) / d
        s.line(x + 28 * c, y + 28 * e, mx - 32 * c, my - 32 * e, '#b98a4a', 6)
        s.dot(mx - 32 * c, my - 32 * e, CLAY, 6)
    s.rect(490, 150, 180, 22, SAND, INK, 1.5)
    for k in range(1, 9):
        s.line(490 + 20 * k, 150, 490 + 20 * k, 160, INK, 1)
    s.text(580, 196, t['strip'], size=14)
    return s


def net(t, num):
    s = Sheet(700, 330)

    def at(p):
        return 48 + 50 * p[0], 290 - 50 * p[1]
    for a, b in LINES:
        s.line(*at(PLACES[a]), *at(PLACES[b]), GREY, 3)
    for name, p in PLACES.items():
        x, y = at(p)
        s.dot(x, y, INK, 14)
        s.text(x, y + 6, name, '#ffffff', bold=True)
    return s


def hooks(t, num):
    s = Sheet(700, 370)

    def at(p):
        return 50 + 50 * (p[0] - 1), 335 - 42 * p[1]
    for x in range(1, 14):
        s.line(*at((x, -.4)), *at((x, 7.6)), '#eae4d4', 1.2)
    for y in range(8):
        s.line(*at((.6, y)), *at((13.4, y)), '#eae4d4', 1.2)
    for r, b in zip(RED, START, strict=True):
        s.line(*at(RED[r]), *at(HOOKS[b]), GREY, 4)
    for r, q in crossings(START):
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = (at(p) for p in (RED[r], HOOKS[START[r - 1]], RED[q], HOOKS[START[q - 1]]))
        k = ((x3 - x1) * (y4 - y3) - (y3 - y1) * (x4 - x3)) / ((x2 - x1) * (y4 - y3) - (y2 - y1) * (x4 - x3))
        s.ring(x1 + k * (x2 - x1), y1 + k * (y2 - y1), 12, 12, INK, width=2, dash='')
    for group, colour in ((RED, CLAY), (HOOKS, BLUE)):
        for name, p in group.items():
            x, y = at(p)
            s.dot(x, y, colour, 14)
            s.text(x, y + 6, name, '#ffffff', bold=True)
    return s


def coats(t, num):
    s = Sheet(700, 250)
    for j, row in enumerate(COATS):
        y = 34 + 116 * j
        s.line(20, y, 680, y, INK, 4)
        for k, many in enumerate(row):
            x = 48 + 55 * k
            s.text(x, y - 10, str(k + 1), size=14, colour=GREY)
            s.line(x, y, x, y + 14, INK, 3)
            for c in range(many):
                u, v = x + 9 * c, y + 14 + 7 * c
                s.poly([(u - 8, v), (u + 8, v), (u + 17, v + 42), (u + 10, v + 44), (u + 10, v + 62), (u - 10, v + 62), (u - 10, v + 44), (u - 17, v + 42)], fill=ORANGE if many == 2 else '#a9cbe8', stroke=INK, width=1.5)
    return s


def draw(lang, t, num):
    for k, make in enumerate((coins, net, hooks, coats)):
        make(t, num).save(f'{k + 1:02}', lang, t['titles'][k])


both(draw, TEXT)
