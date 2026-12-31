"""The seven pictures of D1 10.6. The islands, the ways and the marks come from sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BRIDGES, HUTS, INN, MID, OUT, RING, ROPE, SIX, SMALL, SPIRAL, TRIP, marks

TEXT = {
    'en': dict(names=dict(ring='ring', bow='bow', square='square with cross', star='star'), all_='each bridge once: yes', not_='each bridge once: no', yes='each island once: yes', no='each island once: no',
               one='no bridge home', two='home again', ways='ways to try, at most', axis='islands', L='landing', hut='hut', before='two landings, three huts', gone='three pieces', cut='two pieces', left='left end: before the island', right='right end: behind the island',
               road=[('The odd numbers', 'say nothing here'), ('To say yes', 'show the round trip'), ('The search', 'no fast method is known'), ('To say no', 'too many pieces left'), ('The long rope', 'six marks, five gaps'), ('Many bridges', 'then always a round trip')],
               titles=['The twenty islands in three rings: A to E outside, F to O between, P to T inside', 'Four small maps: a square, two triangles with one common corner, a square with both diagonals, a star with three rays',
                       'Left: a way over all islands from A to T. Right: a closed way over all islands', 'Bars for 20, 30 and 40 islands on a scale on which each step means a thousand times more',
                       'The map with two landings and three huts, the three huts alone, and a ring with two places taken out', 'The rope 1 to 6 with three marks from each end, and the ring 1, 2, 3, 6, 5, 4', 'Six steps from the odd numbers to the promise']),
    'vi': dict(names=dict(ring='chiếc vòng', bow='chiếc nơ', square='vuông có hai đường chéo', star='ngôi sao'), all_='mỗi cầu một lần: có', not_='mỗi cầu một lần: không', yes='mỗi đảo một lần: có', no='mỗi đảo một lần: không',
               one='không có cầu về nhà', two='về đến nhà', ways='số lối phải thử, nhiều nhất là', axis='đảo', L='cầu tàu', hut='lều', before='hai cầu tàu, ba lều', gone='ba mảnh', cut='hai mảnh', left='đầu trái: ngay trước đảo', right='đầu phải: ngay sau đảo',
               road=[('Các số lẻ', 'ở đây không cho biết gì'), ('Nói "có"', 'đưa ra một vòng'), ('Đi tìm', 'chưa ai biết cách nhanh'), ('Nói "không"', 'còn lại quá nhiều mảnh'), ('Sợi dây dài nhất', 'sáu dấu, năm khoảng'), ('Có nhiều cầu', 'thì luôn có một vòng')],
               titles=['Hai mươi hòn đảo xếp thành ba vòng: A đến E ở ngoài, F đến O ở giữa, P đến T ở trong', 'Bốn bản đồ nhỏ: hình vuông, hai tam giác chung một góc, hình vuông có hai đường chéo, ngôi sao ba cánh',
                       'Bên trái: một lối qua mọi đảo từ A đến T. Bên phải: một lối khép kín qua mọi đảo', 'Các cột cho 20, 30 và 40 đảo trên một thang mà mỗi nấc là gấp nghìn lần',
                       'Bản đồ có hai cầu tàu và ba túp lều, ba túp lều còn lại, và một vòng bỏ đi hai nơi', 'Sợi dây 1 đến 6 với ba dấu từ mỗi đầu, và vòng 1, 2, 3, 6, 5, 4', 'Sáu bước từ các số lẻ đến lời hứa']),
}
PLAIN = '#b9b2a2'


def spots(cx, cy, k=1.0):
    at = {}
    for i, n in enumerate(OUT):
        a = pi / 2 - 2 * pi * i / 5
        at[n] = (cx + 158 * k * cos(a), cy - 158 * k * sin(a))
    for i, n in enumerate(MID):
        a = pi / 2 - 2 * pi * i / 10
        r = 112 if i % 2 == 0 else 90
        at[n] = (cx + r * k * cos(a), cy - r * k * sin(a))
    for i, n in enumerate(INN):
        a = pi / 2 - 2 * pi * (2 * i + 1) / 10
        at[n] = (cx + 46 * k * cos(a), cy - 46 * k * sin(a))
    return at


def island(s, x, y, word, r=14, stroke=INK, fill=SAND):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
    if word:
        s.text(x, y + 5, word, size=14, bold=True)


def supper(s, cx, cy, way=None, home=False, k=1.0):
    at = spots(cx, cy, k)
    for a, b in BRIDGES:
        s.line(*at[a], *at[b], PLAIN, 3 if way else 4)
    if way:
        for a, b in zip(way, way[1:] + (way[0] if home else ''), strict=False):
            s.line(*at[a], *at[b], BLUE, 6)
    for n, (x, y) in at.items():
        ends = way and n in (way[0], way[-1])
        island(s, x, y, n, 13, ORANGE if ends and not home else INK)


def draw(lang, t, num):
    s = Sheet(700, 350)
    supper(s, 350, 186, k=1.06)
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 250)
    shape = dict(ring=[(-45, 125), (45, 125), (45, 45), (-45, 45)], bow=[(-60, 45), (-60, 125), (0, 85), (60, 45), (60, 125)], square=[(-45, 125), (45, 125), (45, 45), (-45, 45)], star=[(-50, 125), (50, 125), (0, 38), (0, 92)])
    for i, (key, (points, lines)) in enumerate(SMALL.items()):
        cx = 90 + 173 * i
        at = {p: (cx + x, y) for p, (x, y) in zip(points, shape[key], strict=False)}
        for a, b in lines:
            s.line(*at[a], *at[b], BLUE, 5)
        for p in points:
            s.dot(*at[p], INK, 14, sum(p in e for e in lines))
        s.text(cx, 176, t['names'][key], bold=True, size=15 if lang == 'en' else 14)
        s.text(cx, 204, t['all_' if key in ('ring', 'bow') else 'not_'], size=14)
        s.text(cx, 228, t['yes' if key in ('ring', 'square') else 'no'], size=14)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 380)
    supper(s, 175, 184, SPIRAL)
    supper(s, 525, 184, TRIP, True)
    s.text(175, 362, t['one'], bold=True)
    s.text(525, 362, t['two'], bold=True)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 200)
    s.text(150, 28, t['ways'], at='start', bold=True)
    for i, n in enumerate((20, 30, 40)):
        y = 48 + 50 * i
        s.text(132, y + 23, f"{n} {t['axis']}", at='end')
        s.bar(150, y, 100 * (i + 2) - 20, 34, BLUE, .75)
        s.text(150 + 100 * (i + 2) - 8, y + 23, f'{3 * 2 ** (n - 2):,}'.replace(',', '\u2009'), at='start', bold=True)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 270)
    where = dict(L=(110, 50), R=(110, 190), a=(35, 120), b=(110, 120), c=(185, 120))
    for a, b in HUTS[1]:
        s.line(*where[a], *where[b], PLAIN, 5)
    for n, (x, y) in where.items():
        if n in 'LR':
            s.rect(x - 38, y - 17, 76, 34, '#f3cfae', INK, 1.4, 6)
            s.text(x, y + 5, t['L'], size=14)
        else:
            island(s, x, y, '', 24)
            s.text(x, y + 5, t['hut'], size=14)
    for i in range(3):
        x = 285 + 72 * i
        island(s, x, 120, '', 24)
        s.text(x, 125, t['hut'], size=14)
    cx, cy, r = 580, 120, 72
    pts = [(cx + r * cos(pi / 2 + 2 * pi * i / 7), cy - r * sin(pi / 2 + 2 * pi * i / 7)) for i in range(7)]
    out = (1, 5)
    for i in range(7):
        j = (i + 1) % 7
        if i not in out and j not in out:
            s.line(*pts[i], *pts[j], BLUE, 6)
        else:
            s.line(*pts[i], *pts[j], PLAIN, 2.5, '5 6')
    for i, (x, y) in enumerate(pts):
        if i in out:
            s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="#fff" stroke="{GREY}" stroke-width="1.5" stroke-dasharray="4 4"/>')
        else:
            island(s, x, y, '', 13)
    for x, word in ((110, t['before']), (357, t['gone']), (580, t['cut'])):
        s.text(x, 250, word, bold=True)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 390)
    xs = {n: 75 + 110 * i for i, n in enumerate(ROPE)}
    y = 125
    lead, tail = marks(ROPE, SIX[1])
    for g in range(1, 6):
        hot = g in lead and g in tail
        if hot:
            s.rect(75 + 110 * (g - 1) + 24, y - 24, 62, 48, ORANGE, None, 1, 8, .22)
        s.line(75 + 110 * (g - 1), y, 75 + 110 * g, y, INK, 5)
    for p in '45':
        s.path(f'M{xs["1"]} {y - 16} Q{(xs["1"] + xs[p]) / 2} {y - 40 - 38 * int(p) / 2.6:.0f} {xs[p]} {y - 16}', stroke=BLUE, width=2.5)
    for p in '32':
        s.path(f'M{xs["6"]} {y + 16} Q{(xs["6"] + xs[p]) / 2} {y + 40 + 38 * (7 - int(p)) / 2.6:.0f} {xs[p]} {y + 16}', stroke=ORANGE, width=2.5)
    for g in range(1, 6):
        x = 75 + 110 * (g - 1) + 55
        if g in lead:
            s.dot(x + (0 if g not in tail else -11), y, BLUE, 8)
        if g in tail:
            s.dot(x + (0 if g not in lead else 11), y, ORANGE, 8)
    for n, x in xs.items():
        island(s, x, y, n, 16)
    s.dot(24, 218, BLUE, 8)
    s.text(40, 223, t['left'], at='start', size=15)
    s.dot(24, 244, ORANGE, 8)
    s.text(40, 249, t['right'], at='start', size=15)
    s.arrow(560, 214, 560, 252, INK, 2.5)
    y = 320
    for a, b in zip(RING, RING[1:] + RING[0], strict=False):
        if abs(int(a) - int(b)) == 1:
            s.line(xs[a], y, xs[b], y, INK, 5)
    s.path(f'M{xs["1"]} {y - 16} Q{(xs["1"] + xs["4"]) / 2} {y - 88} {xs["4"]} {y - 16}', stroke=BLUE, width=5)
    s.path(f'M{xs["3"]} {y + 16} Q{(xs["3"] + xs["6"]) / 2} {y + 84} {xs["6"]} {y + 16}', stroke=ORANGE, width=5)
    for n, x in xs.items():
        island(s, x, y, n, 16)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 214)
    s.road(t['road'], w=206)
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
