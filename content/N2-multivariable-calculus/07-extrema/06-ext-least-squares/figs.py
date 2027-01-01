"""The six pictures of N2 7.6: nine poles and a board."""
import runpy
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BEST, GREEDY, POLES, SPOTS, board, level, misses, total

Space = runpy.run_path(str(Path(__file__).parent.with_name('01-ext-critical') / 'land.py'))['Space']
WOOD = '#8a6d46'
TEXT = {
    'en': dict(
        map='the map', space='from the south', east='east', north='north', heights='heights in spans', best='best: 3', touch='touches two: 1', m='height m of the board', e='sum of squares', greedy='touches five', good='also touches five', sum='sum of the squares: ', above='the pole sticks out', below='there is a gap under the board',
        q='slope to the east, q', r='slope to the north, r', nine='nine poles', three='three poles in a line', flat='the level board: 34', costs='The numbers on the lines are the sums of the squares.', one='the best board: 4', all='each board on this line is a best one',
        road=[('A board', 'three numbers p, q, r'), ('The misses', 'squared and added'), ('Three slopes 0', 'the misses balance'), ('Any change costs', 'one only adds')],
        titles=['Nine poles of different heights, on the map and seen from the south', 'Three poles and a level board: the sum of the squares is smallest at the height 3', 'Two boards that both touch five poles. The squares show the squared misses',
                'The best board with the misses at the four corners', 'The sum of squares as ground: a bowl for nine poles, a gutter for three poles in a line', 'The road from a board to the best board']),
    'vi': dict(
        map='bản đồ', space='nhìn từ phía nam', east='đông', north='bắc', heights='độ cao tính bằng gang tay', best='tốt nhất: 3', touch='chạm hai cọc: 1', m='độ cao m của tấm ván', e='tổng bình phương', greedy='chạm năm cọc', good='cũng chạm năm cọc', sum='tổng bình phương: ', above='cọc nhô lên khỏi ván', below='dưới ván còn khe hở',
        q='độ dốc về phía đông, q', r='độ dốc về phía bắc, r', nine='chín cọc', three='ba cọc thẳng hàng', flat='ván nằm ngang: 34', costs='Số ghi trên các đường là tổng bình phương.', one='tấm ván tốt nhất: 4', all='tấm ván nào trên đường này cũng tốt nhất',
        road=[('Một tấm ván', 'ba số p, q, r'), ('Các độ lệch', 'bình phương rồi cộng'), ('Ba độ dốc bằng 0', 'độ lệch cân nhau'), ('Hễ đổi là tăng', 'chỉ có cộng thêm')],
        titles=['Chín cây cọc cao thấp khác nhau, trên bản đồ và nhìn từ phía nam', 'Ba cọc và một tấm ván nằm ngang: tổng bình phương nhỏ nhất ở độ cao 3', 'Hai tấm ván cùng chạm năm cọc. Các hình vuông cho thấy bình phương độ lệch',
                'Tấm ván tốt nhất và các độ lệch ở bốn góc', 'Tổng bình phương như một mặt đất: cái bát với chín cọc, cái máng với ba cọc thẳng hàng', 'Đường đi từ một tấm ván đến tấm ván tốt nhất']),
}


def grid(s, cx, cy, unit, t):
    for k in (-1, 0, 1):
        s.line(cx + k * unit, cy - 1.15 * unit, cx + k * unit, cy + 1.15 * unit, PALE, 1)
        s.line(cx - 1.15 * unit, cy + k * unit, cx + 1.15 * unit, cy + k * unit, PALE, 1)


def compass(s, x, y, t):
    s.arrow(x, y, x + 46, y, GREY, 2, head=9)
    s.arrow(x, y, x, y - 46, GREY, 2, head=9)
    s.text(x + 52, y + 5, t['east'], GREY, at='start', size=14)
    s.text(x, y - 54, t['north'], GREY, size=14)


def nine(t, num, lang):
    s = Sheet(700, 340)
    s.text(190, 26, t['map'], bold=True)
    s.text(510, 26, t['space'], bold=True)
    grid(s, 200, 170, 90, t)
    for (x, y), h in POLES.items():
        s.dot(200 + 90 * x, 170 - 90 * y, SAND, 21)
        s.ring(200 + 90 * x, 170 - 90 * y, 21, colour=WOOD, width=2.5, dash='')
        s.text(200 + 90 * x, 176 - 90 * y, str(h), bold=True, size=18)
    s.text(215, 316, t['heights'], at='start', size=15)
    compass(s, 30, 300, t)
    sp = Space(515, 245, 92, 26, -24, 30)
    s.poly([sp(a * 1.3, b * 1.3) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], SAND, GREY, 1)
    for x, y in SPOTS:
        h = POLES[x, y]
        s.line(*sp(x, y), *sp(x, y, h), WOOD, 8)
        a, b = sp(x, y, h)
        s.ring(a, b, 7, 4, INK, 1.5, '')
        s.text(a, b - 9, str(h), size=15, bold=True)
    s.save('01', lang, t['titles'][0])


def three(t, num, lang):
    s = Sheet(700, 330)

    def q(x, z):
        return 40 + 105 * x, 270 - 30 * z
    s.line(20, 270, 290, 270, GREY, 2)
    for k, h in enumerate((1, 1, 7)):
        a, b = q(k + .3, 0)
        s.rect(a - 6, 270 - 30 * h, 12, 30 * h, SAND, WOOD)
        s.text(a, 292, str(h), size=15, bold=True)
    s.line(*q(-.1, 3), *q(2.6, 3), ORANGE, 4)
    s.line(*q(-.1, 1), *q(2.6, 1), BLUE, 3, '8 6')
    s.text(40, q(0, 3)[1] - 10, t['best'], at='start', size=15)
    s.text(40, q(0, 1)[1] - 10, t['touch'], at='start', size=15)

    def p(m, e):
        return 390 + 42 * m, 270 - 4.1 * e
    for e in (0, 24, 36, 51):
        s.line(*p(0, e), *p(6.4, e), PALE if e else GREY, 1.3)
        s.text(380, p(0, e)[1] + 5, str(e), GREY, at='end', size=14)
    for m in range(7):
        s.text(p(m, 0)[0], 290, str(m), GREY, size=14)
    s.curve([p(k / 20, level(k / 20)) for k in range(121)], INK, 3)
    s.dot(*p(1, 36), BLUE, 7)
    s.dot(*p(3, 24), ORANGE, 7)
    s.text(p(3.1, 0)[0], 318, t['m'], size=15)
    s.text(345, 34, t['e'], at='start', size=15)
    s.save('02', lang, t['titles'][1])


def squares(t, num, lang):
    s = Sheet(700, 360)
    for k, (b, name) in enumerate(((GREEDY, t['greedy']), (BEST, t['good']))):
        cx, cy, u = 175 + 350 * k, 180, 92
        s.text(cx, 28, name, bold=True)
        grid(s, cx, cy, u, t)
        for (x, y), m in misses(b).items():
            a, d = cx + u * x, cy - u * y
            if m:
                w = 21 * abs(m)
                s.rect(a - w / 2, d - w / 2, w, w, ORANGE if m > 0 else BLUE, opacity=.35)
                s.text(a, d + 5, num(m, sign=True), size=14, bold=True)
            else:
                s.dot(a, d, WOOD, 7)
        s.text(cx, 342, t['sum'] + str(total(b)), size=15)
    s.save('03', lang, t['titles'][2])


def best(t, num, lang):
    s = Sheet(700, 360)
    sp = Space(240, 258, 122, 29, -24, 30)
    s.poly([sp(a * 1.2, b * 1.2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], SAND, GREY, 1)
    m = misses(BEST)
    for x, y in SPOTS:
        s.line(*sp(x, y), *sp(x, y, min(POLES[x, y], board(BEST, x, y))), WOOD, 7)
    s.poly([sp(a * 1.15, b * 1.15, board(BEST, a * 1.15, b * 1.15)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], '#f2dfc4', INK, 1.5, opacity=.72)
    for x, y in SPOTS:
        a, b = sp(x, y, POLES[x, y]), sp(x, y, board(BEST, x, y))
        if m[x, y] > 0:
            s.line(*b, *a, ORANGE, 7)
            s.text(a[0] - 14, a[1] + 6, '+1', at='end', bold=True, size=15)
        elif m[x, y] < 0:
            s.line(*a, *b, BLUE, 3, '4 4')
            s.add(f'<circle cx="{b[0]:.1f}" cy="{b[1]:.1f}" r="5" fill="#fff" stroke="{BLUE}" stroke-width="2.5"/>')
            s.text(b[0] + (14 if x > 0 else -12), b[1] + (16 if x > 0 else -6), '−1', at='start' if x > 0 else 'end', bold=True, size=15)
        else:
            s.dot(*b, INK, 4)
    s.rect(462, 130, 10, 30, ORANGE)
    s.text(484, 150, t['above'], at='start', size=15)
    s.add(f'<circle cx="467" cy="190" r="5" fill="#fff" stroke="{BLUE}" stroke-width="2.5"/>')
    s.text(484, 195, t['below'], at='start', size=15)
    s.save('04', lang, t['titles'][3])


def mark(s, x, y, value):
    """The height of a contour line, on a white ground."""
    w = 10 + 8 * len(str(value))
    s.rect(x - w / 2, y - 9, w, 18, '#fff', r=4)
    s.text(x, y + 5, str(value), size=14)


def ground(t, num, lang):
    s = Sheet(700, 462)
    for k in range(2):
        cx, cy, u = 100 + 350 * k, 300, 52

        def q(a, b, cx=cx, cy=cy, u=u):
            return cx + u * a, cy - u * b
        s.text(cx + 75, 28, t['three'] if k else t['nine'], bold=True)
        for v in range(-1, 5):
            s.line(*q(v, -1), *q(v, 4), PALE, 1)
            s.text(q(v, 0)[0], 372, num(v), GREY, size=14)
        for v in range(-1, 5):
            s.line(*q(-1, v), *q(4, v), PALE, 1)
            s.text(q(-1, 0)[0] - 8, q(0, v)[1] + 5, num(v), GREY, at='end', size=14)
        if k == 0:
            from math import cos, pi, sin
            for r in (.5, 1, 1.5, 2, 2.5):
                piece = []
                for i in range(181):
                    a, b = 2 + r * cos(i * pi / 90), 1 + r * sin(i * pi / 90)
                    if -1 <= a <= 4 and -1 <= b <= 4:
                        piece.append(q(a, b))
                    elif piece:
                        s.curve(piece, '#c9a27c', 1.8)
                        piece = []
                if piece:
                    s.curve(piece, '#c9a27c', 1.8)
            for r in (1, 2):
                mark(s, *q(2, 1 + r), total((3, 2, 1 + r)))
            s.dot(*q(0, 0), ORANGE, 6)
            s.dot(*q(2, 1), BLUE, 7)
        else:
            for d in (.5, 1, 1.5, 2, 2.5):
                for a in (2 - d, 2 + d):
                    if -1 <= a <= 4:
                        s.line(*q(a, -1), *q(a, 4), '#c9a27c', 1.8)
            s.line(*q(2, -1), *q(2, 4), BLUE, 5)
            for a in (0, 1, 2, 3, 4):
                mark(s, *q(a, 2.5), total((3, a, 1), {p: POLES[p] for p in SPOTS if p[1] == 0}))
        s.text(cx + 75, 394, t['q'], size=15)
        s.text(cx - 80, 70, t['r'], at='start', size=15)
    s.text(525, 48, t['all'], size=14)
    for x, colour, words in ((40, BLUE, t['one']), (250, ORANGE, t['flat'])):
        s.dot(x, 420, colour, 6)
        s.text(x + 14, 425, words, at='start', size=14)
    s.text(34, 449, t['costs'], at='start', size=14)
    s.save('05', lang, t['titles'][4])


def draw(lang, t, num):
    for picture in (nine, three, squares, best, ground):
        picture(t, num, lang)
    s = Sheet(700, 110)
    for k, (title, line) in enumerate(t['road']):
        x = 8 + 173 * k
        s.rect(x, 20, 156, 68, SAND, INK, r=9)
        s.text(x + 78, 49, title, bold=True, size=15)
        s.text(x + 78, 71, line, size=14)
        if k < 3:
            s.arrow(x + 157, 54, x + 172, 54, INK, 2, head=8)
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
