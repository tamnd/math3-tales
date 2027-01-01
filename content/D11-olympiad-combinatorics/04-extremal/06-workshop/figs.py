"""The pictures of the workshop of D11 Chapter 4: three coins that throw at one, the net of ten places, the eight hooks, the hats, the even ring, and the coats."""
from math import hypot

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BLUE as HOOKS
from sums import HEIGHTS, LINES, PLACES, RED, STAR, START, crossings, hats

CLAY = '#c0392b'
COATS = [[1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1], [1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]
TEXT = {
    'en': dict(strip='a strip of paper for measuring', free='?', red='red hat', blue='blue hat', last='last place', back=['2 steps back', '4 steps back'],
               titles=['A coin in the middle and three coins round it. A match at each of the three points at the middle', 'A net with ten places K to T and fifteen lines, three at each place',
                       'Four red hooks 1 to 4 and four blue hooks A to D. Strings go from 1 to C, 2 to D, 3 to B and 4 to A, and two of them cross',
                       'Three rows of four people with their heights. The red hat is on 159, the blue hat on 152, and a ring is round 154', 'A way of eight places. Two bent lines go from the last one back by 2 and by 4 steps, and a ring of four places is drawn thick',
                       'Two rows of twelve hooks with coats. In the first row hook 7 has two coats, in the second row hook 2']),
    'vi': dict(strip='dải giấy để đo', free='?', red='mũ đỏ', blue='mũ xanh', last='điểm cuối', back=['lùi 2 bước', 'lùi 4 bước'],
               titles=['Một đồng xu ở giữa và ba đồng xu xung quanh. Mỗi đồng xu xung quanh có một que diêm chỉ vào giữa', 'Một mạng có mười điểm từ K đến T và mười lăm đường nối, mỗi điểm ba đường',
                       'Bốn móc đỏ từ 1 đến 4 và bốn móc xanh từ A đến D. Dây nối 1 với C, 2 với D, 3 với B và 4 với A, hai dây cắt nhau',
                       'Ba hàng, mỗi hàng bốn người, có ghi chiều cao. Mũ đỏ ở người cao 159, mũ xanh ở người cao 152, vòng tròn quanh người cao 154', 'Một đường đi tám điểm. Hai đường cong nối điểm cuối với điểm lùi 2 bước và 4 bước, chu trình bốn điểm vẽ nét đậm',
                       'Hai hàng, mỗi hàng mười hai cái móc treo áo. Ở hàng đầu móc 7 có hai áo, ở hàng dưới móc 2 có hai áo']),
}


def coins(t, num):
    s, unit = Sheet(700, 330), 23
    at = [(270 + unit * x, 180 - unit * y) for x, y in STAR]
    for k, (x, y) in enumerate(at):
        if k in (0, 1, 2, 5):
            s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="24" fill="{"#e8c46a" if k else "#f0bd8a"}" stroke="{INK}" stroke-width="2"/>')
    s.text((at[3][0] + at[4][0]) / 2, (at[3][1] + at[4][1]) / 2, t['free'], GREY, size=40)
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


def people(t, num):
    s, red, blue = Sheet(700, 300), *hats(HEIGHTS)

    def at(i, j):
        return 190 + 95 * j, 62 + 84 * i
    s.rect(at(0, 0)[0] - 50, at(red[0], 0)[1] - 34, 385, 74, '#f6dcd8', r=8)
    s.rect(at(0, blue[1])[0] - 38, 14, 76, 268, '#a9cbe8', r=8, opacity=.5)
    for i, row in enumerate(HEIGHTS):
        for j, v in enumerate(row):
            x, y = at(i, j)
            hat = CLAY if (i, j) == red else BLUE if (i, j) == blue else None
            s.dot(x, y, SAND if not hat else '#ffffff', 22)
            s.ring(x, y, 22, 22, hat or GREY, width=3 if hat else 1.5, dash='')
            if hat:
                s.poly([(x - 21, y - 17), (x + 21, y - 17), (x, y - 40)], fill=hat, stroke=INK, width=1.5)
            s.text(x, y + 6, str(v), bold=bool(hat))
    x, y = at(red[0], blue[1])
    s.ring(x, y, 29, 29, ORANGE, width=3.5, dash='')
    for name, colour, y in ((t['red'], CLAY, at(red[0], 0)[1]), (t['blue'], BLUE, at(blue[0], 0)[1])):
        s.poly([(570, y + 6), (600, y + 6), (585, y - 12)], fill=colour, stroke=INK, width=1.5)
        s.text(612, y + 4, name, at='start')
    return s


def even(t, num):
    s, y = Sheet(700, 210), 150
    x = [60 + 82 * k for k in range(8)]
    s.line(x[0], y, x[7], y, GREY, 3)
    s.line(x[3], y, x[5], y, ORANGE, 7)
    for back, high in ((2, 62), (4, 118)):
        a = x[7 - back]
        s.path(f'M {a} {y} C {a + 20} {y - high * 1.25}, {x[7] - 20} {y - high * 1.25}, {x[7]} {y}', 'none', ORANGE, 7)
    for k, u in enumerate(x):
        s.dot(u, y, ORANGE if k in (3, 4, 5, 7) else INK, 12)
    s.text(x[7], y + 38, t['last'])
    s.text(x[6], y - 27, t['back'][0], size=15)
    s.text(x[5], y - 122, t['back'][1], size=15)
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
    for k, make in enumerate((coins, net, hooks, people, even, coats)):
        make(t, num).save(f'{k + 1:02}', lang, t['titles'][k])


both(draw, TEXT)
