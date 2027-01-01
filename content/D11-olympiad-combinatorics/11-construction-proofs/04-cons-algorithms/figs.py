"""The pictures of tale 11.4."""
from kit import person
from sheet import BLUE, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PUSH, START, WAY, large_crank, one, play, small_crank, two, worth

NOLBREN = ('bernard', dict(coat='#7c8a4a', hair='#a8713c'))
BRASS = '#d9a92e'
TEXT = {
    'en': dict(
        titles=['Four boxes and what two buttons do', 'Fifteen coins with round buttons only', 'Three boxes with and without a swap', 'The way to 28 coins', 'The Small Crank for 3 coins', 'The Large Crank for 4 coins', 'From moves to a machine in a machine', 'The road of this tale'],
        name='Nolbren', round='round', square='square', worth='worth', total='worth in all: {}', rounds='round buttons only', swap='with one swap', lift='swap', small='Small Crank', large='Large Crank', inside='inside', outside='from outside', turn='crank', moves='single moves',
        road=[('Round buttons', 'the worth stays: 15'), ('Square button', 'a loss that can pay'), ('First breed, then lift', '28 coins'), ('Is 28 the best?', 'yes, by a list of 275'), ('Small Crank', 'a coins give 2ᵃ'), ('Large Crank', 'the small one inside')]),
    'vi': dict(
        titles=['Bốn chiếc hộp và tác dụng của hai loại nút', 'Mười lăm đồng khi chỉ dùng nút tròn', 'Ba hộp, có và không có đổi ruột', 'Đường tới 28 đồng', 'Tay quay nhỏ với 3 đồng', 'Tay quay lớn với 4 đồng', 'Từ các nước đi đến máy trong máy', 'Con đường của truyện này'],
        name='bác Nolbren', round='tròn', square='vuông', worth='giá trị', total='tổng giá trị: {}', rounds='chỉ dùng nút tròn', swap='đổi ruột một lần', lift='đổi ruột', small='tay quay nhỏ', large='tay quay lớn', inside='bên trong', outside='nhìn từ ngoài', turn='quay', moves='từng nước đi',
        road=[('Nút tròn', 'giá trị giữ nguyên: 15'), ('Nút vuông', 'mất mà có khi được lời'), ('Cho đẻ rồi dời', '28 đồng'), ('28 là nhiều nhất?', 'phải, nhờ 275 thế'), ('Tay quay nhỏ', 'a đồng cho 2ᵃ đồng'), ('Tay quay lớn', 'máy nhỏ nằm trong')]),
}


def boxes(s, x, y, pos, num, w=62, h=46, hot=(), gap=6):
    """Boxes in a row with numbers. The hot ones have a thick orange edge."""
    for i, n in enumerate(pos):
        a = x + i * (w + gap)
        s.rect(a, y, w, h, SAND if n else '#fff', ORANGE if i in hot else INK, 3.5 if i in hot else 2, 5)
        s.text(a + w / 2, y + h / 2 + 7, num(n), bold=True, size=18 if n < 1000 else 16)


def button(s, x, y, kind, colour=INK):
    if kind == 1:
        s.dot(x, y, colour, 8)
    else:
        s.rect(x - 7.5, y - 7.5, 15, 15, colour, r=1)


def crank(s, x, y):
    """The handle at the right side of a case."""
    s.line(x, y, x + 22, y, INK, 5)
    s.line(x + 22, y, x + 22, y - 30, INK, 5)
    s.dot(x + 22, y - 36, ORANGE, 8)


def draw(lang, t, num):
    names = iter(t['titles'])

    s = Sheet(700, 360)
    for i, (letter, kinds) in enumerate((('A', (1, 2)), ('B', (1, 2)), ('C', (1,)), ('D', ()))):
        x = 190 + i * 118
        s.rect(x, 74, 108, 84, '#8b98a3', INK, 2.5, 6)
        s.rect(x - 2, 58, 112, 18, '#6f7c87', INK, 2, 4)
        for k, kind in enumerate(kinds):
            button(s, x + 54 + (k - (len(kinds) - 1) / 2) * 44, 47, kind, ORANGE)
        s.dot(x + 54, 110, BRASS, 15)
        s.text(x + 54, 149, letter, '#fff', bold=True, size=18)
    s.add(person(NOLBREN, 90, 166, 1.1, 1, 10))
    s.text(90, 190, t['name'], bold=True, size=15)
    for k, (pos, rule, j) in enumerate(((START, 1, 0), ((0, 2, 1, 5), 2, 1))):
        y = 214 + k * 72
        button(s, 30, y + 23, rule, ORANGE)
        s.text(48, y + 29, 'AB'[j] + ', ' + t[('round', 'square')[rule - 1]], at='start', bold=True)
        after = (one, two)[rule - 1](pos, j)
        boxes(s, 152, y, pos, num, 50, 42, (j,))
        s.arrow(388, y + 21, 436, y + 21, INK, 2.5)
        boxes(s, 450, y, after, num, 50, 42, (j + 1,) if rule == 1 else (j + 1, j + 2))
    s.save('01', lang, next(names))

    s = Sheet(700, 330)
    for i, (letter, w) in enumerate(zip('ABCD', (8, 4, 2, 1), strict=True)):
        x = 60 + i * 76
        s.text(x + 34, 28, letter, bold=True)
        s.rect(x + 20, 36, 28, w * 6, BLUE, r=2, opacity=.5)
        s.text(x + 34, 36 + w * 6 + 18, str(w), size=15)
    s.text(380, 62, t['worth'] + ': 8, 4, 2, 1', at='start', bold=True)
    for k, pos in enumerate(play(START, PUSH)):
        y = 116 + k * 53
        boxes(s, 60, y, pos, num, 68, 40, gap=8)
        words = ' + '.join(f'{n}·{w}' for n, w in zip(pos, (8, 4, 2, 1), strict=True) if n)
        s.text(380, y + 26, f'{words} = {worth(pos)}', at='start')
    s.save('02', lang, next(names))

    s = Sheet(700, 250)
    for k, (label, rows) in enumerate(((t['rounds'], [(1, 3, 0), (0, 5, 0), (0, 0, 10)]), (t['swap'], [(1, 3, 0), (1, 0, 6), (0, 6, 0), (0, 0, 12)]))):
        y = 42 + k * 112
        s.text(20, y - 12, label, at='start', bold=True)
        for i, pos in enumerate(rows):
            x = 20 + i * 174
            boxes(s, x, y, pos, num, 42, 40, (1, 2) if k and i == 2 else (), 4)
            s.text(x + 67, y + 62, t['total'].format(worth(pos)), size=14)
            if i:
                s.arrow(x - 32, y + 20, x - 5, y + 20, ORANGE if k and i == 2 else INK, 2.5)
    s.save('03', lang, next(names))

    s = Sheet(700, 400)
    way = play(START, WAY)
    for k, pos in enumerate(way):
        y = 14 + k * 47
        swap = k and WAY[k - 1][0] == 2
        boxes(s, 150, y, pos, num, 48, 36, (2, 3) if swap else ())
        if k:
            rule, j, times = WAY[k - 1]
            button(s, 24, y + 18, rule, ORANGE if swap else INK)
            s.text(42, y + 24, 'ABC'[j] + (f'  × {times}' if times > 1 else ''), at='start', bold=True)
        s.bar(392, y + 7, worth(pos) * 8.5, 22, ORANGE if worth(pos) > 15 else BLUE, .65)
        s.text(400 + worth(pos) * 8.5, y + 24, str(worth(pos)), at='start', bold=True)
    s.save('04', lang, next(names))

    s = Sheet(700, 380)
    s.text(150, 28, t['inside'], bold=True)
    steps = [(3, 0, 0), *(p for p in small_crank((3, 0, 0), 0) if 0 in p[1:])]
    for k, pos in enumerate(steps):
        y = 44 + k * 54
        boxes(s, 60, y, pos, num, 56, 38, (1,) if k in (1, 3, 5) else (2,) if k else ())
        if k:
            rule = 1 if k in (1, 2, 4) else 2
            button(s, 30, y + 19, rule, ORANGE if rule == 2 else INK)
            if k in (2, 4):
                s.text(254, y + 25, '× 2', at='start', bold=True)
    s.text(500, 28, t['outside'], bold=True)
    s.rect(390, 120, 230, 120, PALE, INK, 3.5, 12)
    s.text(505, 188, t['small'], bold=True, size=20)
    crank(s, 622, 180)
    boxes(s, 405, 60, (3, 0, 0), num, 60, 42)
    boxes(s, 405, 262, (0, 8, 0), num, 60, 42, (1,))
    s.arrow(505, 104, 505, 118, INK, 2.5)
    s.arrow(505, 242, 505, 260, INK, 2.5)
    s.save('05', lang, next(names))

    s = Sheet(700, 420)
    table, _ = large_crank((4, 0, 0, 0), 0)

    def big(n):
        return f'{n:,}'.replace(',', ',' if lang == 'en' else '\u2009')

    for k, pos in enumerate(table):
        y = 14 + k * 50
        small = k and k % 2 == 0
        if small:
            s.rect(258, y - 5, 274, 46, PALE, INK, 2.5, 8)
            crank(s, 533, y + 24)
        boxes(s, 180, y, pos, big, 76, 36, (2,) if small else (1,) if k else (), 14)
        if k:
            if small:
                s.text(162, y + 24, t['small'], at='end', bold=True, size=15)
            else:
                button(s, 124, y + 18, 1 if k == 1 else 2, INK if k == 1 else ORANGE)
                s.text(162, y + 24, 'A', at='end', bold=True)
    s.save('06', lang, next(names))

    s = Sheet(700, 230)
    s.text(90, 34, t['moves'], bold=True)
    for i in range(4):
        boxes(s, 40, 52 + i * 40, [(3, 0, 0), (2, 2, 0), (2, 0, 4), (1, 4, 0)][i], num, 30, 30, gap=4)
    s.text(89, 220, '...', bold=True)
    s.arrow(152, 126, 186, 126, INK, 2.5)
    s.rect(196, 56, 168, 140, PALE, INK, 3, 10)
    s.text(280, 84, t['small'], bold=True, size=15)
    for i in range(4):
        boxes(s, 246, 98 + i * 22, [(3, 0, 0), (2, 2, 0), (2, 0, 4), (1, 4, 0)][i], str_of_nothing, 20, 16, gap=3)
    crank(s, 365, 130)
    s.arrow(402, 126, 432, 126, INK, 2.5)
    s.rect(442, 24, 214, 190, SAND, INK, 3, 10)
    s.text(549, 52, t['large'], bold=True, size=15)
    for i in range(3):
        s.rect(470, 68 + i * 46, 120, 36, PALE, INK, 2, 6)
        s.text(530, 92 + i * 46, t['small'], size=14)
        s.line(591, 92 + i * 46, 604, 92 + i * 46, INK, 3)
        s.line(604, 92 + i * 46, 604, 76 + i * 46, INK, 3)
        s.dot(604, 74 + i * 46, ORANGE, 4.5)
    crank(s, 657, 126)
    s.save('07', lang, next(names))

    s = Sheet(700, 205)
    s.road(t['road'])
    s.save('08', lang, next(names))


def str_of_nothing(_):
    """The tiny boxes in the case have no numbers."""
    return ''


if __name__ == '__main__':
    both(draw, TEXT)
