"""The eight pictures of D1 9.1: the painted map, the dots and lines, the walk, the pairs at a dot, and other graphs."""
from collections import Counter
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import BRIDGES, CARBON, DEGREES, EXAMS, FRIENDS, HYDROGEN, OLIVER, OLIVER_BY, PARTS

TEXT = {
    'en': dict(
        upper='Upper Bank', lower='Lower Bank', market='Market Isle', garden='Garden Isle', start='start', end='end', left='not used',
        through='passed twice: four lines', first='the first dot: one line', pair='a pair', alone='no partner',
        degree='degree', over='left over', friends='friends', exams='exams', butane='butane', c='C: carbon', h='H: hydrogen',
        road=[('Painted map', 'all that one can see'), ('One question', 'does the answer change?'), ('Graph', 'dots and lines'),
              ('Pairs at a dot', 'in by one, out by one'), ('Odd degree', 'only at start or end'), ('Four are odd', 'so there is no walk')],
        titles=['A painted map. Two bridges go from the Market Isle to the Upper Bank, two to the Lower Bank, one to the Garden Isle, and one from the Garden Isle to each bank',
                'The islands shrink in three steps until four dots with seven lines are left',
                'The walk over the bridges 1, 2, 6, 5, 3, 4 with the order on the lines. Bridge 7 is dashed',
                'A dot with four lines in two pairs, and a dot with one line that goes out',
                'The line ends at the dots M, G, U and L. Two pairs and one line at M, one pair and one line at each of the others',
                'Three drawings of the same graph: one like the map, one with the dots in a row and a crossing, one with M in the middle',
                'Three graphs: four friends, four exams, and a molecule of butane',
                'Six steps from the painted map to the reason']),
    'vi': dict(
        upper='Bờ Trên', lower='Bờ Dưới', market='đảo Chợ', garden='đảo Vườn', start='bắt đầu', end='kết thúc', left='còn sót',
        through='đi qua hai lần: bốn đường', first='chấm đầu tiên: một đường', pair='một đôi', alone='không có đôi',
        degree='bậc', over='còn thừa', friends='bạn bè', exams='môn thi', butane='butan', c='C: cacbon', h='H: hiđro',
        road=[('Bản đồ vẽ màu', 'mọi thứ nhìn thấy'), ('Một câu hỏi', 'câu trả lời có đổi?'), ('Đồ thị', 'chấm và đường nối'),
              ('Từng đôi ở chấm', 'vào một, ra một'), ('Bậc lẻ', 'chỉ ở đầu hoặc cuối'), ('Bốn bậc lẻ', 'nên không có đường')],
        titles=['Bản đồ vẽ màu. Từ đảo Chợ có hai cầu sang Bờ Trên, hai cầu sang Bờ Dưới, một cầu sang đảo Vườn, và từ đảo Vườn có một cầu sang mỗi bờ',
                'Các đảo co lại qua ba bước cho tới khi còn bốn chấm và bảy đường nối',
                'Chuyến đi qua các cầu 1, 2, 6, 5, 3, 4 với thứ tự ghi trên đường nối. Cầu 7 vẽ nét đứt',
                'Một chấm có bốn đường ghép thành hai đôi, và một chấm có một đường đi ra',
                'Các đầu đường nối ở M, G, U và L. Ở M có hai đôi và một đường thừa, ở mỗi chấm kia có một đôi và một đường thừa',
                'Ba bức vẽ của cùng một đồ thị: một bức giống bản đồ, một bức xếp chấm thành hàng ngang và có chỗ cắt nhau, một bức đặt M ở giữa',
                'Ba đồ thị: bốn người bạn, bốn môn thi, và một phân tử butan',
                'Sáu bước từ bản đồ vẽ màu đến lý do']),
}
WATER, LAND, WOOD = '#cfe3ee', '#dfe8c8', '#a87b4f'


def link(s, p, q, bend=0, colour=INK, width=3, dash=''):
    """A line between two places. bend pushes its middle to one side. It returns the middle and the direction to the side."""
    (a, b), (c, d) = p, q
    n = hypot(c - a, d - b)
    u, v = (d - b) / n, -(c - a) / n
    mx, my = (a + c) / 2 + 2 * bend * u, (b + d) / 2 + 2 * bend * v
    s.path(f'M{a:.1f} {b:.1f}Q{mx:.1f} {my:.1f} {c:.1f} {d:.1f}', stroke=colour, width=width, extra='stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else ''))
    return ((a + c) / 2 + bend * u, (b + d) / 2 + bend * v), (u, v)


def graph(s, at, lines, bend=16, r=15, colour=BLUE, bends=None, width=3):
    """Dots with names and lines between them. Twin lines bend to two sides."""
    twins, seen, mid = Counter(map(frozenset, lines)), Counter(), []
    for i, e in enumerate(lines):
        k = frozenset(e)
        b = bends[i] if bends else (0 if twins[k] == 1 else bend * (1 - 2 * seen[k]))
        seen[k] += 1
        mid.append(link(s, at[e[0]], at[e[1]], b, width=width))
    for v, (x, y) in at.items():
        s.dot(x, y, colour, r, v if r >= 11 else None)
    return mid


def whale(s, x, y):
    s.path(f'M{x - 34} {y}C{x - 34} {y - 24} {x + 14} {y - 24} {x + 24} {y - 4}L{x + 42} {y - 18}L{x + 40} {y + 8}C{x + 20} {y + 18} {x - 30} {y + 18} {x - 34} {y}Z', fill='#4d7fa8')
    s.dot(x - 20, y - 4, '#fff', 2.5)
    s.path(f'M{x - 14} {y - 18}q-2 -14 -12 -14M{x - 14} {y - 18}q2 -14 12 -14', stroke='#4d7fa8', width=2)


def painted(t, num):
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 350, WATER)
    s.path('M0 0H700V84C600 70 520 96 420 82S200 70 120 88S30 80 0 86Z', fill=LAND, stroke=GREY, width=1.5)
    s.path('M0 350H700V268C600 282 520 258 420 272S200 284 120 266S30 274 0 268Z', fill=LAND, stroke=GREY, width=1.5)
    places = [(200, 76, 200, 148), (330, 76, 330, 148), (200, 202, 200, 276), (330, 202, 330, 276), (398, 175, 456, 175), (550, 80, 550, 144), (550, 206, 550, 270)]
    s.path('M130 175C130 130 200 134 262 132S400 136 404 172S330 214 262 216S130 222 130 175Z', fill=LAND, stroke=GREY, width=1.5)
    s.path('M450 176C452 134 510 134 560 134S652 142 650 178S610 214 556 214S448 218 450 176Z', fill=LAND, stroke=GREY, width=1.5)
    for n, (a, b, c, d) in enumerate(places, 1):
        s.line(a, b, c, d, INK, 17)
        s.line(a, b, c, d, WOOD, 13)
        for k in range(1, 8):
            x, y = a + (c - a) * k / 8, b + (d - b) * k / 8
            s.line(x - (6 if a == c else 0), y - (0 if a == c else 6), x + (6 if a == c else 0), y + (0 if a == c else 6), INK, 1)
        s.dot(*((a + 24, (b + d) / 2) if a == c else ((a + c) / 2, b - 24)), '#fff', 13)
        s.text(*((a + 24, (b + d) / 2 + 6) if a == c else ((a + c) / 2, b - 18)), n, bold=True)
    s.text(265, 181, t['market'], bold=True)
    s.text(550, 181, t['garden'], bold=True)
    s.text(265, 42, t['upper'], bold=True)
    s.text(265, 322, t['lower'], bold=True)
    whale(s, 62, 182)
    s.line(410, 26, 410, 62, WOOD, 3)
    s.line(500, 26, 500, 62, WOOD, 3)
    s.path('M410 30Q455 38 500 30', stroke=INK, width=1.5)
    for x, c in ((424, '#c2410c'), (444, '#fff'), (464, '#7c3aed')):
        s.rect(x, 34, 14, 17, c, INK, 1)
    for x, y in ((90, 60), (620, 66), (100, 330), (440, 330), (620, 328)):
        s.line(x, y, x, y - 28, INK, 2.5)
        s.dot(x, y - 32, '#e8b923', 6)
    return s


MAP = {'M': (0, 0), 'G': (1, 0), 'U': (.45, -.85), 'L': (.45, .85)}


def place(x, y, w, h=None):
    return {v: (x + a * w, y + b * (h or w)) for v, (a, b) in MAP.items()}


def shrink(t, num):
    s = Sheet(700, 270)
    for step, x in enumerate((44, 292, 540)):
        at, big = place(x, 135, 114, 108), (1, .5, 0)[step]
        lines = [(at[a], at[b]) for a, b in BRIDGES]
        for i, (p, q) in enumerate(lines):
            link(s, p, q, (0 if i > 3 else 13 * (1 - 2 * (i % 2))), width=3)
        for v, (cx, cy) in at.items():
            if big:
                s.add(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{(34 if v in "MG" else 62) * (.55 + big / 2.4):.0f}" ry="{26 * (.5 + big / 2):.0f}" fill="{LAND}" stroke="{GREY}" stroke-width="1.5"/>')
                s.text(cx, cy + 6, v, bold=True)
            else:
                s.dot(cx, cy, BLUE, 15, v)
        if step < 2:
            s.arrow(x + 176, 135, x + 206, 135, INK, 2.5)
    return s


def walk(t, num):
    s = Sheet(700, 330)
    at = {'U': (330, 45), 'M': (190, 165), 'G': (530, 165), 'L': (330, 285)}
    for i, (a, b) in enumerate(BRIDGES):
        used = i + 1 in OLIVER_BY
        (x, y), (u, v) = link(s, at[a], at[b], 0 if i > 3 else 22 * (1 - 2 * (i % 2)), ORANGE if used else GREY, 4 if used else 3, '' if used else '4 9')
        if used:
            s.dot(x, y, '#fff', 13)
            s.ring(x, y, 13, colour=INK, dash='')
            s.text(x, y + 6, OLIVER_BY.index(i + 1) + 1, bold=True)
        else:
            s.text(x + 14, y + 22, t['left'], at='start')
    for v, (x, y) in at.items():
        s.dot(x, y, BLUE, 16, v)
    s.text(302, 40, t['start'], at='end')
    s.text(162, 171, t['end'], at='end')
    assert OLIVER[0] == 'U' and OLIVER[-1] == 'M'
    return s


def pairs(t, num):
    s = Sheet(700, 250)
    x, y = 180, 125
    ends = [((40, 60), (320, 60), BLUE, ''), ((40, 190), (320, 190), ORANGE, '9 6')]
    for (a, b), (c, d), colour, dash in ends:
        s.arrow(a, b, x - 22, y + (b - y) * .16, colour, 4, dash)
        s.arrow(x + 22, y + (d - y) * .16, c, d, colour, 4, dash)
    s.text(x, 74, t['pair'])
    s.text(x, 188, t['pair'])
    s.dot(x, y, INK, 17)
    s.arrow(500, y, 640, y, ORANGE, 4)
    s.dot(480, y, INK, 17)
    s.text(570, y - 16, t['alone'])
    s.text(x, 232, t['through'], bold=True)
    s.text(540, 232, t['first'], bold=True)
    return s


def tied(t, num):
    s = Sheet(700, 250)
    for k, v in enumerate(PARTS):
        x, y, n = 95 + 170 * k, 105, DEGREES[v]
        for i in range(n):
            a = pi / 2 - 2 * pi * i / n
            free = i == 0
            s.line(x, y, x + 62 * cos(a), y - 62 * sin(a), ORANGE if free else INK, 4, '3 8' if free else '')
        for i in range(1, n, 2):
            a, b = pi / 2 - 2 * pi * i / n, pi / 2 - 2 * pi * (i + 1) / n
            p = [(x + 48 * cos(a + (b - a) * j / 12), y - 48 * sin(a + (b - a) * j / 12)) for j in range(13)]
            s.curve(p, BLUE, 5)
        s.dot(x, y, BLUE, 16, v)
        s.text(x, 200, f'{t["degree"]} {n}', bold=True)
        s.text(x, 224, f'{n // 2} × 2 + {n % 2}')
    s.text(105, 28, t['over'], at='start', size=15)
    return s


def three(t, num):
    s = Sheet(700, 270)
    graph(s, place(30, 135, 130, 115), BRIDGES)
    # in a row: M, G, U, L, so that one line MU and the line GL cross once
    at = dict(zip('MGUL', ((232, 135), (302, 135), (372, 135), (442, 135)), strict=True))
    graph(s, at, BRIDGES, bends=[-34, 34, 62, 92, 0, 0, -34])
    # M in the middle
    x, y = 595, 145
    at = {'M': (x, y), 'U': (x - 78, y - 60), 'L': (x + 78, y - 60), 'G': (x, y + 92)}
    graph(s, at, BRIDGES, bends=[12, -12, 12, -12, 0, 22, -22])
    return s


def others(t, num):
    s = Sheet(700, 330)
    at = {'Ann': (60, 80), 'Ben': (60, 200), 'Cem': (150, 140), 'Dot': (215, 230)}
    for a, b in FRIENDS:
        s.line(*at[a], *at[b], INK, 3)
    for n, (x, y) in at.items():
        s.dot(x, y, BLUE, 9)
        s.text(*{'Ann': (x, y - 18), 'Ben': (x, y + 30), 'Cem': (x + 18, y - 8), 'Dot': (x, y + 30)}[n], n, at='start' if n == 'Cem' else 'middle')
    at = {1: (270, 80), 2: (370, 80), 3: (370, 200), 4: (270, 200)}
    for a, b in EXAMS:
        s.line(*at[a], *at[b], INK, 3)
    for n, (x, y) in at.items():
        s.dot(x, y, BLUE, 15, n)
    x0, y0, step = 464, 140, 55
    for i in range(3):
        s.line(x0 + i * step, y0, x0 + (i + 1) * step, y0, INK, 3)
    for i, c in enumerate(('C1', 'C2', 'C3', 'C4')):
        x = x0 + i * step
        spots = [(x, y0 - 58), (x, y0 + 58)] + ([(x + (-44 if i == 0 else 44), y0)] if HYDROGEN[c] == 3 else [])
        assert len(spots) == HYDROGEN[c]
        for u, v in spots:
            s.line(x, y0, u, v, INK, 3)
            s.dot(u, v, '#fff', 13)
            s.ring(u, v, 13, colour=INK, dash='')
            s.text(u, v + 6, 'H')
        s.dot(x, y0, BLUE, 15, 'C')
    assert len(CARBON) == 3
    s.text(125, 290, t['friends'], bold=True)
    s.text(320, 290, t['exams'], bold=True)
    s.text(546, 268, t['butane'], bold=True)
    s.text(546, 292, f'{t["c"]}, {t["h"]}')
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((painted, shrink, walk, pairs, tied, three, others, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
