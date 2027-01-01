"""The seven pictures of N2 6.5: the drawers, the lists and their labels, the cards, the grid of labels, beads and sticks, and boards that go wrong."""
from itertools import permutations

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LISTS, drawer, label_factorial, labels

WOOD, GREEN = '#b9a27e', '#4d7d5b'
TEXT = {
    'en': dict(
        e='E', n='N', lists='lists', labels='labels', times='east how often, north how often', orders='six orders', three='three lists', order='order', east='how often east', north='how often north', factor='factor', first='east', second='north', third='up', function='the function', degree='degree', s='s = x + y',
        road=[('1,024 drawers', 'one for each list'), ('Order is free', 'lists fall together'), ('Label', 'how often E and N'), ('Three cards', 'm! / (a! b!) lists'), ('One line', 'for all degrees'), ('Near only', '15 in place of −1')],
        titles=['Eight drawers with the lists of three letters E and N. They hold 12, 6, 6, 0, 6, 0, 0 and 0',
                'Arrows lead from the eight lists to the four labels (3,0), (2,1), (1,2) and (0,3)',
                'Six orders of the cards E, E and N. Two of them in each case make the same list',
                'A grid of the labels up to order 4, each with its factor one over alpha factorial',
                'Four arrangements of three beads and two sticks with their labels (3,0,0), (1,1,1), (0,2,1) and (1,0,2)',
                'The curve of 1 over 1 minus s and the boards of degree 1, 2 and 3. Outside the lines s = -1 and s = 1 they run away from it',
                'Six steps: the chest, the free order, the label, three cards, one line, near only']),
    'vi': dict(
        e='Đ', n='B', lists='dãy', labels='nhãn', times='mấy lần về đông, mấy lần về bắc', orders='sáu thứ tự', three='ba dãy', order='cấp', east='mấy lần về đông', north='mấy lần về bắc', factor='hệ số', first='đông', second='bắc', third='lên', function='hàm số', degree='bậc', s='s = x + y',
        road=[('1024 ngăn kéo', 'mỗi dãy một ngăn'), ('Thứ tự tùy ý', 'nhiều dãy về một chỗ'), ('Cái nhãn', 'mấy chữ Đ, mấy chữ B'), ('Ba tấm thẻ', 'm! / (a! b!) dãy'), ('Một dòng', 'cho mọi bậc'), ('Chỉ ở gần', '15 thay cho −1')],
        titles=['Tám ngăn kéo mang các dãy ba chữ Đ và B. Trong ngăn là 12, 6, 6, 0, 6, 0, 0 và 0',
                'Mũi tên nối tám dãy với bốn nhãn (3;0), (2;1), (1;2) và (0;3)',
                'Sáu thứ tự của ba tấm thẻ Đ, Đ và B. Cứ hai thứ tự cho cùng một dãy',
                'Lưới các nhãn đến cấp 4, mỗi nhãn kèm hệ số một chia cho alpha giai thừa',
                'Bốn cách xếp ba hạt và hai que với các nhãn (3;0;0), (1;1;1), (0;2;1) và (1;0;2)',
                'Đường cong 1 chia cho 1 trừ s và các tấm ván bậc 1, 2, 3. Ngoài hai đường s = -1 và s = 1 chúng chạy xa khỏi hàm số',
                'Sáu bước: cái tủ, thứ tự tùy ý, cái nhãn, ba tấm thẻ, một dòng, chỉ ở gần']),
}


def say(t, word):
    return word.replace('N', t['n']).replace('E', t['e'])


def name(t, label):
    return '(' + (', ' if t['e'] == 'E' else '; ').join(str(a) for a in label) + ')'


def chest(t, num):
    s = Sheet(700, 300)
    s.rect(30, 16, 640, 262, WOOD, INK, 2, r=6, opacity=.55)
    for k, word in enumerate(LISTS):
        x, y = 48 + 153 * (k % 4), 32 + 120 * (k // 4)
        v = drawer(word)
        s.rect(x, y, 145, 110, '#efe4cc', INK, 1.5, r=4)
        s.rect(x + 37, y + 12, 71, 28, '#fff', '#a8842c', 2.5)
        s.text(x + 72, y + 32, say(t, word), bold=True)
        s.text(x + 72, y + 84, num(v), GREY if v == 0 else INK, bold=True, size=26)
        if v == 6:
            s.rect(x + 42, y + 56, 60, 38, ORANGE, r=6, opacity=.25)
    return s


def falling(t, num):
    s = Sheet(700, 330)
    s.text(20, 24, t['lists'], at='start', bold=True)
    s.text(20, 312, f"{t['labels']}: {t['times']}", at='start', size=15)
    order = ['EEE', 'EEN', 'ENE', 'NEE', 'ENN', 'NEN', 'NNE', 'NNN']
    place = {(3, 0): 50, (2, 1): 222, (1, 2): 478, (0, 3): 650}
    for k, word in enumerate(order):
        x = 50 + 600 / 7 * k
        label = (word.count('E'), word.count('N'))
        colour = ORANGE if label == (2, 1) else BLUE
        s.cell(x - 33, 42, 66, 38, say(t, word), SAND, 1, bold=True)
        s.arrow(x, 88, place[label] + (x - place[label]) * .22, 222, colour, 2.5)
    for label, x in place.items():
        s.rect(x - 42, 230, 84, 44, ORANGE if label == (2, 1) else BLUE, INK, 1.2, r=8, opacity=.2)
        s.text(x, 258, name(t, label), bold=True, size=17)
    return s


def cards(t, num):
    s = Sheet(700, 290)
    s.text(195, 28, t['orders'], bold=True)
    s.text(600, 28, t['three'], bold=True)
    found = {}
    for p in permutations((('E', ORANGE), ('E', BLUE), ('N', None))):
        found.setdefault(''.join(c for c, _ in p), []).append(p)
    for row, (word, both_) in enumerate(found.items()):
        y = 48 + 78 * row
        for c, p in enumerate(both_):
            for i, (letter, colour) in enumerate(p):
                x = 30 + 185 * c + 48 * i
                s.rect(x, y, 40, 54, colour or '#fff', INK, 1.5, r=5, opacity=.35 if colour else 1)
                s.text(x + 20, y + 35, say(t, letter), bold=True, size=20)
        s.arrow(405, y + 27, 505, y + 27, INK, 2)
        s.cell(540, y + 6, 120, 42, say(t, word), SAND, 1, bold=True)
    return s


def grid(t, num):
    s = Sheet(700, 480)
    x0, y0, u, v = 90, 390, 108, 76
    s.arrow(x0 - 52, y0 + 38, 685, y0 + 38, GREY, 1.5)
    s.arrow(x0 - 52, y0 + 38, x0 - 52, 24, GREY, 1.5)
    s.text(688, y0 + 28, t['east'], at='end', size=15)
    s.text(x0 - 40, 42, t['north'], at='start', size=15)
    for m in range(5):
        s.line(x0 + (m + .72) * u, y0 + .72 * v, x0, y0 - m * v, '#c9d8ea', 3)
        s.text(x0 + (m + .72) * u + 2, y0 + .72 * v + 18, f"{t['order']} {m}", size=15)
    for m in range(5):
        for a, b in labels(m):
            x, y = x0 + a * u, y0 - b * v
            s.rect(x - 42, y - 25, 84, 50, '#fff', BLUE if m != 2 else ORANGE, 2, r=9)
            s.text(x, y - 4, name(t, (a, b)), bold=True, size=15)
            d = label_factorial((a, b))
            s.text(x, y + 17, '1' if d == 1 else f'1/{d}', size=15)
    return s


def beads(t, num):
    s = Sheet(700, 310)
    for w, x in ((t['first'], 118), (t['second'], 262), (t['third'], 406)):
        s.text(x, 28, w, size=15)
    for row, label in enumerate(((3, 0, 0), (1, 1, 1), (0, 2, 1), (1, 0, 2))):
        y = 62 + 66 * row
        s.line(44, y, 480, y, PALE, 3)
        for i, n in enumerate(label):
            mid = 118 + 144 * i
            for k in range(n):
                s.dot(mid + 34 * (k - (n - 1) / 2), y, BLUE, 13)
        for x in (190, 334):
            s.line(x, y - 24, x, y + 24, '#8a6d3b', 8)
        s.arrow(500, y, 548, y, INK, 2)
        s.text(562, y + 6, name(t, label), at='start', bold=True, size=18)
    return s


def astray(t, num):
    s = Sheet(700, 480)
    x0, y0, u, v = 330, 290, 138, 17

    def at(a, z):
        return x0 + a * u, y0 - z * v
    for z in (-5, 0, 5, 10, 15):
        s.line(*at(-2.1, z), *at(2.15, z), GREY if z == 0 else PALE, 1.3)
        s.text(at(-2.1, z)[0] - 7, at(0, z)[1] + 5, num(z), GREY, at='end', size=14)
    for a in (-2, -1, 0, 1, 2):
        s.line(*at(a, -7.4), *at(a, -7.8), GREY, 1.5)
        s.text(at(a, 0)[0], at(0, -9)[1], num(a), GREY, size=14)
    for a in (-1, 1):
        s.line(*at(a, -7.2), *at(a, 16.2), GREY, 1.5, '6 5')
    left = [-2.1 + k * .01 for k in range(304)]
    s.curve([at(a, 1 / (1 - a)) for a in left], INK, 3.5)
    s.curve([at(a, 1 / (1 - a)) for a in (1.145 + k * .01 for k in range(101))], INK, 3.5)
    for m, colour in ((1, GREEN), (2, BLUE), (3, ORANGE)):
        s.curve([at(a, sum(a**k for k in range(m + 1))) for a in (-2.1 + k * .02 for k in range(206))], colour, 2.5)
        for a in (-2, 2):
            s.dot(*at(a, sum(a**k for k in range(m + 1))), colour, 5)
        s.text(at(2.07, 0)[0], at(0, 2**(m + 1) - 1)[1] + (18 if m > 1 else 22), f"{t['degree']} {m}", at='start', size=15, bold=True)
    s.dot(*at(2, -1), INK, 5)
    s.dot(*at(-2, 1 / 3), INK, 5)
    s.text(at(1.74, 0)[0], at(0, -5)[1], t['function'], size=15, bold=True)
    s.text(at(.4, 0)[0], at(0, 11)[1], t['function'], size=15, bold=True)
    s.text(at(0, 0)[0], at(0, -10.4)[1], t['s'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((chest, falling, cards, grid, beads, astray, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
