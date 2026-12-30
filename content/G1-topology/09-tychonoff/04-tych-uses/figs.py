"""The eight pictures of G1 9.4: three mornings, a dead end, the ballroom, closed sets that meet, the rule book, Cantor's string, Hilbert's corridor."""
from itertools import product
from random import Random

from sheet import BLUE, INK, ORANGE, SAND, Sheet, both
from sums import DOORS, NIGHTS, STATE, WORD, colour, piece

WOOD = '#c9a57a'
FILL = {'o': ORANGE, 'b': BLUE, 'w': '#ffffff', 'k': '#4a4a4a'}
PEN = {'o': '#ffffff', 'b': '#ffffff', 'w': INK, 'k': '#ffffff'}
TEXT = {
    'en': dict(
        days=['Monday', 'Tuesday', 'Wednesday'], to='to door', door='door', orange='orange', blue='blue', left='only white is left', both='for both tiles',
        k4='four pieces, each touches', k5='the three others',
        palace='the palace of all floors', cf='right on F', cg='right on G', cfg='right on F and G together', all='one floor in all sets',
        rule=['not alike', 'alike', 'at least one'], dark='dark', burn='burning', first='door 1', string='the string', gone='thrown away',
        road=[('Three mornings', 'right, and never the same'), ('Dead end', 'right, but no way on'), ('A palace of floors', 'each piece has a door'),
              ('One floor in all', 'from finite parts to all'), ('Rule book', 'every quarrel is finite'), ('On the string', 'Cantor and Hilbert')],
        titles=['The first tiles of three floors in two rows. Each floor begins with another colour, and arrows show how far it goes',
                'Four tiles. Tile 1 is orange and tile 4 is blue. Tiles 2 and 3 carry question marks',
                'A floor of broken pieces in four colours that goes on over the edge. A small round piece touches three others',
                'A frame for the palace of all floors. Two closed sets overlap, and in the common part lies a smaller set with a point',
                'Twelve doors with lamps. Arcs join doors 1 and 2, doors 3 and 7, and doors 5, 8 and 12',
                'A tree of zeros and ones with four steps. The path 0, 1, 1, 0 leads to one of sixteen pieces of a string',
                'Ten doors with strings that get shorter: 1, a half, a third and so on',
                'Six steps from the three mornings to the string']),
    'vi': dict(
        days=['Thứ Hai', 'Thứ Ba', 'Thứ Tư'], to='tới cửa', door='cửa', orange='cam', blue='xanh', left='chỉ còn màu trắng', both='cho cả hai viên',
        k4='bốn mảnh, mảnh nào cũng', k5='chạm ba mảnh kia',
        palace='cung điện của mọi sàn nhà', cf='đúng trên F', cg='đúng trên G', cfg='đúng trên cả F và G', all='một sàn thuộc mọi tập',
        rule=['khác nhau', 'giống nhau', 'ít nhất một đèn sáng'], dark='tắt', burn='sáng', first='cửa 1', string='sợi dây', gone='bỏ đi',
        road=[('Ba buổi sáng', 'đều đúng, mỗi hôm mỗi khác'), ('Ngõ cụt', 'đúng mà không lát tiếp được'), ('Cung điện sàn nhà', 'mỗi mảnh một cửa'),
              ('Một sàn cho tất cả', 'từ hữu hạn đến toàn bộ'), ('Cuốn sổ luật', 'cãi nhau luôn hữu hạn'), ('Trên sợi dây', 'Cantor và Hilbert')],
        titles=['Những viên gạch đầu tiên của ba sàn nhà, mỗi sàn hai hàng. Mỗi sàn bắt đầu bằng một màu khác, mũi tên cho biết sàn dài tới đâu',
                'Bốn viên gạch. Viên 1 màu cam, viên 4 màu xanh. Viên 2 và viên 3 có dấu hỏi',
                'Một sàn ghép bằng mảnh vỡ có bốn màu, trải ra ngoài khung. Một mảnh tròn nhỏ chạm ba mảnh khác',
                'Khung là cung điện của mọi sàn nhà. Hai tập đóng có phần chung, trong phần chung có một tập nhỏ hơn và một điểm',
                'Mười hai cửa có đèn. Các cung nối cửa 1 với 2, cửa 3 với 7, và các cửa 5, 8, 12',
                'Một cây gồm các số 0 và 1, có bốn bước. Đường 0, 1, 1, 0 dẫn đến một trong mười sáu mẩu dây',
                'Mười cửa với những sợi dây ngắn dần: 1, một nửa, một phần ba, cứ thế',
                'Sáu bước từ ba buổi sáng đến sợi dây']),
}


def tile(s, n, x0, y0, w, h, c, words=None):
    """Tile n of the corridor: the odd ones above, the even ones below and half a tile further."""
    x, y = x0 + (n - 1) * w / 2, y0 + (0 if n % 2 else h)
    s.rect(x, y, w, h, FILL[c], INK, 2)
    s.text(x + w / 2, y + h / 2 + 6, words or n, PEN[c], bold=True)
    return x + w / 2, y + h / 2


def mornings(t):
    s, w, h = Sheet(700, 312), 84, 34
    for i, (day, (shift, _)) in enumerate(NIGHTS.items()):
        y = 34 + 96 * i
        s.text(12, y + 40, t['days'][i], at='start', bold=True)
        for n in range(1, 11):
            tile(s, n, 124, y, w, h, colour(n, shift))
        s.arrow(600, y + h, 642, y + h, INK, 2.5)
        s.text(620, y + h - 14, t['to'], size=15)
        s.text(666, y + h + 6, DOORS[day], bold=True)
    return s


def dead(t):
    s, w, h = Sheet(700, 210), 150, 66
    at = [tile(s, n, 40, 34, w, h, c, q) for n, c, q in ((1, 'o', '1'), (2, 'w', '2 ?'), (3, 'w', '3 ?'), (4, 'b', '4'))]
    s.text(at[0][0], 24, t['orange'], size=15)
    s.text(at[3][0], 188, t['blue'], size=15)
    s.arrow(508, 68, at[2][0] + 60, at[2][1] + 2, INK, 2)
    s.text(518, 66, t['left'], at='start', bold=True)
    s.text(518, 90, t['both'], at='start', bold=True)
    return s


def ballroom(t):
    """Bricks with moved corners. The corner where three of them meet gets a round piece, so four colours are needed there."""
    s, rnd, w, h = Sheet(700, 330), Random(7), 92, 72
    corner = {}

    def at(i, j):
        """The corners of the brick pattern: i counts halves of a brick, j counts rows."""
        if (i, j) not in corner:
            corner[i, j] = (i * w / 2 - 70 + rnd.uniform(-15, 15), j * h - 30 + rnd.uniform(-15, 15))
        return corner[i, j]
    cells = [(k, j) for j in range(6) for k in range(9)]

    def ring(k, j):
        a = 2 * k + j % 2
        return [at(a, j), at(a + 1, j), at(a + 2, j), at(a + 2, j + 1), at(a + 1, j + 1), at(a, j + 1)]
    touches = {c: [d for d in cells if d != c and len(set(ring(*c)) & set(ring(*d))) >= 2] for c in cells}
    three = ((4, 2), (5, 2), (4, 3))                    # these three meet in one corner
    assert all(b in touches[a] for a in three for b in three if a != b)
    paint = dict(zip(three, 'obw', strict=True))

    def go(left):
        if not left:
            return True
        c = left[0]
        for q in rnd.sample('obwk', 4):
            if all(paint.get(d) != q for d in touches[c]):
                paint[c] = q
                if go(left[1:]):
                    return True
                del paint[c]
        return False
    assert go([c for c in cells if c not in paint])
    assert all(paint[c] != paint[d] for c in cells for d in touches[c]) and set(paint.values()) == set('obwk')
    s.add('<clipPath id="room"><rect x="0" y="0" width="700" height="330"/></clipPath><g clip-path="url(#room)">')
    for c in cells:
        s.poly(ring(*c), FILL[paint[c]], INK, 2.5, .92)
    x, y = (set(ring(*three[0])) & set(ring(*three[1])) & set(ring(*three[2]))).pop()
    s.dot(x, y, INK, 21)
    s.dot(x, y, FILL['k'], 18.5)
    s.add('</g>')
    s.rect(14, 266, 268, 52, '#fff', INK, 1.5, r=8)
    s.text(148, 288, t['k4'], size=15)
    s.text(148, 308, t['k5'], size=15)
    s.path(f'M282 280C340 270 {x - 60:.0f} {y + 60:.0f} {x - 18:.0f} {y + 16:.0f}', stroke='#fff', width=7)
    s.path(f'M282 280C340 270 {x - 60:.0f} {y + 60:.0f} {x - 18:.0f} {y + 16:.0f}', stroke=INK, width=2.5)
    return s


def sets(t):
    s = Sheet(700, 320)
    s.rect(12, 34, 676, 274, '#fff', INK, 2, r=10)
    s.text(350, 24, t['palace'], bold=True)
    for x, c in ((250, ORANGE), (450, BLUE)):
        s.add(f'<ellipse cx="{x}" cy="168" rx="205" ry="98" fill="{c}" fill-opacity=".16" stroke="{c}" stroke-width="3"/>')
    s.add('<ellipse cx="350" cy="172" rx="80" ry="50" fill="#fff" fill-opacity=".7" stroke="' + INK + '" stroke-width="2.5"/>')
    s.text(140, 172, t['cf'], bold=True)
    s.text(560, 172, t['cg'], bold=True)
    s.dot(350, 184, INK, 8)
    s.text(350, 296, t['all'], bold=True)
    s.arrow(350, 280, 350, 198, INK, 2)
    s.text(350, 56, t['cfg'], size=15)
    s.arrow(350, 64, 350, 122, INK, 2)
    return s


def book(t):
    s = Sheet(700, 268)
    xs = {i: 44 + 55.6 * (i - 1) for i in range(1, 13)}
    for i, x in xs.items():
        s.rect(x - 21, 118, 42, 66, SAND, WOOD, 3, r=4)
        on = STATE[i - 1]
        s.dot(x, 144, INK, 13)
        s.dot(x, 144, '#ffd45e' if on else '#5c5c5c', 11)
        s.text(x, 176, on, size=15, bold=True)
        s.text(x, 206, i, size=15)
    mid = lambda a, b: (xs[a] + xs[b]) / 2
    s.path(f'M{xs[1]} 112Q{mid(1, 2)} 74 {xs[2]} 112', stroke=ORANGE, width=3)
    s.text(mid(1, 2), 78, t['rule'][0], size=15, bold=True)
    s.path(f'M{xs[3]} 112Q{mid(3, 7)} 26 {xs[7]} 112', stroke=BLUE, width=3)
    s.text(mid(3, 7), 58, t['rule'][1], size=15, bold=True)
    for x in (5, 8, 12):
        s.line(xs[x], 214, xs[x], 230, INK, 2.5)
    s.line(xs[5], 230, xs[12], 230, INK, 2.5)
    s.text(mid(5, 12), 254, t['rule'][2], size=15, bold=True)
    return s


def cantor(t):
    s = Sheet(700, 372)
    x0, a = 30, 640
    at = lambda v: x0 + a * float(v)
    row = lambda n: 34 + 58 * n
    middle = lambda w: at(sum(piece(w)) / 2)
    for n in range(4):
        for w in product((0, 1), repeat=n):
            for d in (0, 1):
                hit = (*w, d) == WORD[:n + 1]
                s.line(middle(w), row(n), middle((*w, d)), row(n + 1), ORANGE if hit else INK, 4.5 if hit else 1.6)
    s.dot(middle(()), row(0), ORANGE, 8)
    for n in range(1, 5):
        for w in product((0, 1), repeat=n):
            hit = w == WORD[:n]
            if n == 4:
                s.rect(middle(w) - 7, row(n) - 9, 14, 18, '#fff')
                s.text(middle(w), row(n) + 6, w[-1], size=17 if hit else 14, bold=True)
                continue
            s.dot(middle(w), row(n), ORANGE if hit else '#fff', 11)
            if not hit:
                s.ring(middle(w), row(n), 11, colour=INK, width=1.6, dash='')
            s.text(middle(w), row(n) + 5, w[-1], '#fff' if hit else INK, size=14, bold=True)
    s.line(x0, 312, x0 + a, 312, WOOD, 3)
    for w in product((0, 1), repeat=4):
        low, high = piece(w)
        hit = w == WORD
        s.rect(at(low), 302, at(high) - at(low), 20, ORANGE if hit else '#6e5a41', INK, 1.2)
    for v, words in ((0, '0'), (1, '1')):
        s.text(at(v), 344, words, size=15)
    s.text(middle(WORD), 344, '24/81', at='end', size=15)
    s.text(middle(WORD) + 10, 344, '25/81', at='start', size=15)
    s.text(350, 364, t['string'], size=15, bold=True)
    return s


def hilbert(t):
    s = Sheet(700, 266)
    for n in range(1, 11):
        x, h = 48 + 62 * (n - 1), 180 / n
        s.rect(x - 24, 22, 48, 196, SAND, WOOD, 2.5, r=4)
        s.line(x, 210, x, 210 - h, BLUE, 5)
        s.dot(x, 210, BLUE, 5)
        s.dot(x, 210 - h, BLUE, 5)
        s.text(x, 240, n, size=15)
        if n > 1:
            s.text(x, 210 - h - 12, f'1/{n}', size=14, bold=True)
        else:
            s.text(x + 13, 60, '1', size=14, bold=True)
    s.text(350, 260, t['door'], size=15, bold=True)
    for k in range(3):
        s.dot(656 + 12 * k, 120, INK, 3.5)
    return s


def draw(lang, t, num):
    road = Sheet(700, 214)
    road.road(t['road'], w=204)
    for i, s in enumerate([mornings(t), dead(t), ballroom(t), sets(t), book(t), cantor(t), hilbert(t), road], 1):
        s.save(f'{i:02}', lang, t['titles'][i - 1])


both(draw, TEXT)
