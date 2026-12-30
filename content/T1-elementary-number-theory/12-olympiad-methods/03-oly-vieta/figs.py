"""The eight pictures of T1 12.3: the hall, the grid of pairs, the curve, the exchange, the stair, the way up, the tree and the road."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PAIRS, TALL, down, markov, quotient

TEXT = {
    'en': dict(
        door=['a² + b² by ab + 1:'], why=['why a square?'], scale='thumbs', a='number a', b='number b', middle='middle 16', left='the twin: 2', right='30',
        z='partner z', stays='stays', goes='leaves', comes='comes', quot='quotient', step='step', nobody='nobody', roof='roof of the hall, 200 thumbs', thumbs='height in thumbs',
        road=[('A strange pair', '30 and 8, quotient 4'), ('Keep one, ask again', 'an equation in z'), ('The twin', 'sum 32, product 60'),
              ('Always smaller', 'and never below 0'), ('The stair ends', 'at the pair m and 0'), ('Read the answer', 'the quotient is m²')],
        titles=['A tall lady, Alice and Oliver look at two dancers of 30 and 8 thumbs, in front of a door with the riddle',
                'A grid of the pairs up to 30 with seven dots. The quotient is 1 at 1 and 1, 4 at 2 and 8 and at 8 and 30, 9 at 3 and 27',
                'A parabola that crosses zero at 2 and at 30, with its middle at 16',
                'On the left 8 with 30, on the right 8 with 2. The quotient is 4 both times',
                'A stair with the pairs 30 and 8, 8 and 2, 2 and 0',
                'Bars of the heights 8, 30, 112 and 418. The last one goes through the roof line at 200',
                'A tree of triples from 1, 1, 1 to 1, 1, 2 and 1, 2, 5, and then two branches at each triple',
                'Six steps from the pair 30 and 8 to the quotient m squared']),
    'vi': dict(
        door=['a² + b² chia hết', 'cho ab + 1:'], why=['vì sao', 'chính phương?'], scale='đốt', a='số a', b='số b', middle='điểm giữa 16', left='song sinh: 2', right='30',
        z='bạn nhảy z', stays='ở lại', goes='đi ra', comes='bước vào', quot='thương', step='bậc', nobody='chỗ trống', roof='mái phòng, 200 đốt', thumbs='chiều cao (đốt ngón cái)',
        road=[('Một đôi lạ', '30 và 8, thương 4'), ('Giữ một, hỏi lại', 'phương trình ẩn z'), ('Người song sinh', 'tổng 32, tích 60'),
              ('Luôn nhỏ hơn', 'mà không xuống dưới 0'), ('Thang có chỗ hết', 'tại đôi m và 0'), ('Đọc đáp số', 'thương là m²')],
        titles=['Một bà cao, Alice và Oliver nhìn hai vũ công cao 30 và 8 đốt, trước cánh cửa ghi câu đố',
                'Lưới các đôi số đến 30 có bảy chấm. Thương là 1 ở 1 và 1, là 4 ở 2 và 8 và ở 8 và 30, là 9 ở 3 và 27',
                'Một parabol cắt mức 0 tại 2 và 30, điểm giữa là 16',
                'Bên trái là 8 với 30, bên phải là 8 với 2. Cả hai lần thương đều là 4',
                'Cầu thang có các đôi 30 và 8, 8 và 2, 2 và 0',
                'Các cột cao 8, 30, 112 và 418. Cột cuối vượt qua đường mái ở mức 200',
                'Cây các bộ ba đi từ 1, 1, 1 đến 1, 1, 2 và 1, 2, 5, rồi mỗi bộ ba tách hai nhánh',
                'Sáu bước từ đôi 30 và 8 đến thương m bình phương']),
}
RED = '#a33b4d'


def dancer(s, x, y, n, h, colour=BLUE, wide=None):
    """A dancer of the height h with the number n: a head on a body, so that a small one is still a person."""
    w = wide or max(h * .32, 7)
    r = max(h * .13, 3)
    s.path(f'M{x - w / 2} {y}L{x - w / 5} {y - h + 2 * r}L{x + w / 5} {y - h + 2 * r}L{x + w / 2} {y}Z', fill=colour, stroke=INK, width=1.2)
    s.dot(x, y - h + r, INK, r)
    s.dot(x, y - h + r, '#f0cba8', r - 1)


def hall(t, num):
    s, base = Sheet(700, 292), 262
    s.rect(0, base, 700, 22, '#c9a36f')
    s.rect(536, 66, 154, base - 66, '#e9d9bd', INK, 2, r=4)
    words = [(w, False) for w in t['door']] + [(w, True) for w in t['why']]
    for i, (line, slant) in enumerate(words):
        s.text(613, (104 if len(words) == 2 else 90) + 23 * i, line, size=14, italic=slant)
    s.dot(550, 176, INK, 4)
    u = 2.5
    s.add(kit.person(('nell', dict(h=150, coat=RED, hair='#3a2c28')), 90, base, 1.5, 1, 20))
    dancer(s, 262, base, 30, 30 * u, BLUE)
    dancer(s, 306, base, 8, 8 * u, ORANGE)
    s.text(262, base - 30 * u - 12, '30', bold=True, size=18)
    s.text(326, base - 14, '8', at='start', bold=True, size=18)
    s.add(kit.person('alice', 392, base, 1.4, -1, 10), kit.person('oliver', 486, base, 1.4, -1, -20))
    s.line(196, base, 196, base - 30 * u, GREY, 1.5)
    for k in (0, 10, 20, 30):
        s.line(191, base - k * u, 201, base - k * u, GREY, 1.5)
        s.text(186, base - k * u + 5, k, GREY, at='end', size=14)
    s.text(196, base - 30 * u - 14, t['scale'], GREY, size=14)
    return s


def grid(t, num):
    s, x0, y0, u = Sheet(700, 392), 190, 352, 11
    for k in range(1, 31):
        s.line(x0 + k * u, y0 - u, x0 + k * u, y0 - 30 * u, PALE, 1)
        s.line(x0 + u, y0 - k * u, x0 + 30 * u, y0 - k * u, PALE, 1)
    for k in (1, 10, 20, 30):
        s.text(x0 + k * u, y0 + 14, k, GREY, size=14)
        s.text(x0 - 6, y0 - k * u + 5, k, GREY, at='end', size=14)
    for (a, b), k in PAIRS.items():
        s.dot(x0 + a * u, y0 - b * u, ORANGE, 6)
        s.text(x0 + a * u + 10, y0 - b * u + (16 if b == 30 else -7), k, bold=True, size=17)
    s.text(x0 + 31 * u + 10, y0 + 14, t['a'], at='start', size=15)
    s.text(x0 - 30, y0 - 30 * u - 4, t['b'], at='end', size=15)
    return s


def curve(t, num):
    s, x0, u, y0, v = Sheet(700, 292), 70, 17.5, 90, .82

    def at(z):
        return x0 + z * u, y0 - v * (z * z - 32 * z + 60)
    s.line(x0 - 30, y0, x0 + 33 * u, y0, INK, 1.8)
    s.curve([at(k / 4) for k in range(2, 127)], BLUE, 3)
    s.line(x0 + 16 * u, y0 - 26, x0 + 16 * u, y0 + 172, GREY, 1.5, '6 5')
    s.text(x0 + 16 * u, y0 - 34, t['middle'], size=15)
    for z, words in ((2, t['left']), (30, t['right'])):
        s.dot(x0 + z * u, y0, ORANGE, 7)
        s.text(x0 + z * u + (12 if z == 2 else -12), y0 - 14, words, at='start' if z == 2 else 'end', bold=True)
    for z in (0,):
        s.line(x0 + z * u, y0 - 4, x0 + z * u, y0 + 4, INK, 1.5)
        s.text(x0 + z * u, y0 + 22, z, GREY, size=14)
    for z in (2, 30):
        s.line(x0 + z * u, y0 + 10, x0 + z * u, y0 + 48, GREY, 1.2, '4 4')
    s.arrow(x0 + 15.6 * u, y0 + 40, x0 + 2.1 * u, y0 + 40, INK, 2)
    s.arrow(x0 + 16.4 * u, y0 + 40, x0 + 29.9 * u, y0 + 40, INK, 2)
    s.text(x0 + 10 * u, y0 + 60, '14')
    s.text(x0 + 22 * u, y0 + 60, '14')
    s.text(692, y0 + 24, t['z'], at='end', size=15)
    return s


def exchange(t, num):
    s, base, u = Sheet(700, 282), 184, 4.6
    s.line(20, base + 1, 680, base + 1, INK, 1.8)
    for x, other, colour, words in ((110, 30, BLUE, t['goes']), (460, 2, RED, t['comes'])):
        dancer(s, x, base, 8, 8 * u, ORANGE)
        dancer(s, x + 100, base, other, other * u, colour)
        for dx, n, w in ((0, 8, t['stays']), (100, other, words)):
            s.text(x + dx, base + 24, n, bold=True, size=19)
            s.text(x + dx, base + 44, w, size=15)
        s.text(x + 50, base + 82, f"{t['quot']}: ({64} + {other**2}) : {8 * other + 1} = {quotient(8, other)}", size=17)
    s.arrow(300, 110, 392, 110, INK, 3)
    return s


def stair(t, num):
    s, chain, u = Sheet(700, 322), down(30, 8), 3.5
    for i in range(3):
        x, y = 30 + i * 212, 150 + i * 56
        s.path(f'M{x} {y}H{x + 212}V318H{x}Z', fill=SAND)
        s.line(x, y, x + 212, y, INK, 3)
        if i < 2:
            s.line(x + 212, y, x + 212, y + 56, INK, 3)
        big, small = chain[i], chain[i + 1]
        dancer(s, x + 60, y, big, big * u if big > 2 else 14, BLUE if i == 0 else ORANGE if i == 1 else RED)
        if small:
            dancer(s, x + 130, y, small, small * u if small > 2 else 14, ORANGE if i == 0 else RED)
        else:
            s.ring(x + 130, y - 16, 13, 13, GREY, 2)
            s.text(x + 130, y - 38, t['nobody'], GREY, size=15)
        s.text(x + 60, y + 24, big, bold=True, size=18)
        s.text(x + 130, y + 24, small, bold=True, size=18)
        s.text(x + 95, y + 48, f"({big * big} + {small * small}) : {big * small + 1} = 4", size=15)
        if i < 2:
            s.arrow(x + 158, y - 26, x + 226, y + 14, INK, 2.5)
    return s


def tall(t, num):
    s, base, u = Sheet(700, 340), 306, .62
    roof = base - 200 * u
    s.rect(60, roof, 560, 200 * u, SAND)
    s.line(60, roof, 620, roof, INK, 4)
    s.line(60, base, 620, base, INK, 2)
    for i, n in enumerate(TALL[2:6]):
        x = 140 + i * 130
        dancer(s, x, base, n, max(n * u, 8), ORANGE if n > 200 else BLUE, wide=max(8, min(n * u * .3, 62)))
        s.text(x, base + 24, n, bold=True, size=18)
        if i < 3:
            s.arrow(x + 34, base + 18, x + 96, base + 18, GREY, 2)
    s.text(70, roof - 12, t['roof'], at='start', size=15)
    s.text(70, 24, t['thumbs'], at='start', size=15)
    return s


def tree(t, num):
    s, w, h = Sheet(700, 312), 100, 30
    x = [8, 118, 228, 356, 520]

    def box(i, y, triple):
        s.cell(x[i], y - h / 2, w + 6 * (i > 2) + 24 * (i > 3), h, ', '.join(map(str, triple)), ORANGE if i == 0 else BLUE, .18)

    def join(i, y1, y2):
        s.line(x[i] + w + 6 * (i > 2), y1, x[i + 1], y2, INK, 1.8)
    known = markov(1000)
    nodes = {0: [(156, (1, 1, 1))], 1: [(156, (1, 1, 2))], 2: [(156, (1, 2, 5))], 3: [(84, (1, 5, 13)), (228, (2, 5, 29))],
             4: [(40, (1, 13, 34)), (118, (5, 13, 194)), (194, (2, 29, 169)), (272, (5, 29, 433))]}
    for i in range(4):
        for a, (y1, one) in enumerate(nodes[i]):
            for b, (y2, two) in enumerate(nodes[i + 1]):
                if i < 3 or b // 2 == a:
                    if len(set(one) & set(two)) < min(2, len(set(one))):
                        raise ValueError(one, two)
                    join(i, y1, y2)
    for i, row in nodes.items():
        for y, triple in row:
            assert triple in known
            box(i, y, triple)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (hall, grid, curve, exchange, stair, tall, tree, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
