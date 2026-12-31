"""Pictures of D1 8.4. All numbers come from sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import HEAP, MIRRORS, THREES, heaps, turn

WOMAN = ('clara', dict(coat='#446', hair='#222'))
CRATE = '#e6cfa6'
HULL, WATER = '#c9a878', '#7fb0cc'
TEXT = {
    'en': dict(
        her='The ferrywoman: rows', his='Oliver: stacks', one='The top row has one crate', more='The top row has more', to=['7 crates, 2 rows', '5 crates, 3 rows'], frm='8 crates, 3 rows',
        rows=['1 row: 1', '2 rows: 4', '3 rows: 5', '4 rows: 5', '5 rows: 3', '6 rows: 2', '7 rows: 1', '8 rows: 1'], three='three rows', long='longest row 3', hook='hooks',
        steps=[('Two notes', 'one heap, 12 crates'), ('Sizes only', '12|34 becomes 2 + 2'), ('The top row', '3 + 2 = 5'), ('The table', '8 crates, 22 heaps'), ('Turned over', '10 ways to pay 8'), ('Hooks', '7 + 1 and 5 + 3')],
        titles=['One heap with four rows and five stacks, and a slanting line', 'Two ways to make a heap smaller', 'All 22 heaps of eight crates', 'Five heaps and their partners on the side', 'Two heaps with a mirror and their hooks', 'The road of the tale']),
    'vi': dict(
        her='Bà lái đò: các hàng', his='Oliver: các chồng', one='Hàng trên cùng có một thùng', more='Hàng trên cùng có nhiều hơn', to=['7 thùng, 2 hàng', '5 thùng, 3 hàng'], frm='8 thùng, 3 hàng',
        rows=['1 hàng: 1', '2 hàng: 4', '3 hàng: 5', '4 hàng: 5', '5 hàng: 3', '6 hàng: 2', '7 hàng: 1', '8 hàng: 1'], three='ba hàng', long='hàng dài nhất 3', hook='các móc',
        steps=[('Hai tờ ghi', 'một đống, 12 thùng'), ('Chỉ kể cỡ', '12|34 thành 2 + 2'), ('Hàng trên cùng', '3 + 2 = 5'), ('Cái bảng', '8 thùng, 22 đống'), ('Lật nghiêng', '10 cách trả 8 đồng'), ('Cái móc', '7 + 1 và 5 + 3')],
        titles=['Một đống có bốn hàng và năm chồng, và một đường chéo', 'Hai cách làm cho đống thùng nhỏ đi', 'Cả 22 đống có tám thùng', 'Năm đống và bạn của chúng khi lật nghiêng', 'Hai đống soi gương và những cái móc', 'Con đường của câu chuyện']),
}


def heap(s, x, y, rows, a, hot=lambda i, j: None, fill=CRATE):
    """A heap against a wall. The left lower corner is at (x, y), the longest row is at the bottom, a is the side of a crate."""
    for i, row in enumerate(rows):
        for j in range(row):
            s.rect(x + j * a, y - (i + 1) * a, a, a, hot(i, j) or fill, INK, 1.2 if a > 12 else .8)


def wall(s, x, y, h, w):
    s.line(x, y, x, y - h, INK, 3)
    s.line(x, y, x + w, y, INK, 3)


def mirror(s, x, y, length):
    """The slanting line through the corner, over which a heap is flipped."""
    s.line(x, y, x + length, y - length, INK, 2, '7 6')


def notes(t, num):
    s = Sheet(700, 280)
    a, x, y = 38, 270, 220
    wall(s, x, y, 180, 230)
    heap(s, x + 2, y - 2, HEAP, a)
    for i, row in enumerate(HEAP):
        s.text(x - 16, y - 2 - (i + .5) * a + 6, str(row), BLUE, 'end', 20, True)
    for j, stack in enumerate(turn(HEAP)):
        s.text(x + 2 + (j + .5) * a, y + 26, str(stack), ORANGE, size=20, bold=True)
    mirror(s, x + 2, y - 2, 176)
    s.line(20, y, x, y, GREY, 2)
    s.add(kit.person(WOMAN, 80, 220, 1.1, 1, 10))
    # Oliver sits in his boat: the hull hides his legs
    s.add(kit.person('oliver', 606, 252, 1.05, -1, 0))
    s.path('M530 208 L682 208 Q672 252 640 252 L570 252 Q540 252 530 208 Z', HULL, INK, 1.5)
    s.path('M516 250 ' + ' '.join('q11 -9 22 0 q11 9 22 0' for _ in range(4)), None, WATER, 3)
    s.text(14, 30, t['her'], BLUE, 'start', bold=True)
    s.text(14, 54, '5 + 3 + 3 + 1', BLUE, 'start', 19)
    s.text(686, 30, t['his'], ORANGE, 'end', bold=True)
    s.text(686, 54, '4 + 3 + 3 + 1 + 1', ORANGE, 'end', 19)
    return s


def smaller(t, num):
    s = Sheet(700, 230)
    s.line(350, 14, 350, 216, PALE, 2)
    a, y = 28, 160
    for x, title, big, small, hot, after in ((26, t['one'], [4, 3, 1], [4, 3], lambda i, j: '#f0a35e' if i == 2 else None, t['to'][0]),
                                             (376, t['more'], [4, 2, 2], [3, 1, 1], lambda i, j: '#f0a35e' if j == 0 else None, t['to'][1])):
        s.text(x + 146, 32, title, INK, bold=True)
        wall(s, x, y, 100, 124)
        heap(s, x + 2, y - 2, big, a, hot)
        s.arrow(x + 134, y - 42, x + 172, y - 42, INK, 2.5)
        wall(s, x + 186, y, 100, 118)
        heap(s, x + 188, y - 2, small, a)
        s.text(x + 60, y + 28, t['frm'], INK, size=15)
        s.text(x + 244, y + 28, after, INK, size=15)
    return s


def all_heaps(t, num):
    s = Sheet(700, 312)
    a = 13
    for y, ks in ((56, (1, 2)), (146, (3, 4)), (294, (5, 6, 7, 8))):
        x = 14
        for k in ks:
            group = [h for h in heaps(8) if len(h) == k]
            s.text(x, y - max(ks[0], 4 if k == 4 else k) * a - 10 if y < 290 else y - k * a - 10, t['rows'][k - 1], BLUE, 'start', 15)
            for h in group:
                heap(s, x, y, h, a)
                x += h[0] * a + 14
            x += 14 if y < 290 else 60
    return s


def partners(t, num):
    s = Sheet(700, 270)
    a = 16
    s.text(14, 26, t['three'], BLUE, 'start', bold=True)
    s.text(14, 130, t['long'], ORANGE, 'start', bold=True)
    for i, h in enumerate(THREES):
        x = 150 + 114 * i
        s.line(x, 14, x, 84, INK, 2)
        heap(s, x + 1, 84, h, a, lambda i, j: '#a9c5e6' if j == 0 else None)
        mirror(s, x + 1, 84, 66)
        mirror(s, x + 1, 240, 84)
        s.arrow(x + 24, 94, x + 24, 124, GREY, 2)
        s.line(x, 140, x, 240, INK, 2)
        heap(s, x + 1, 240, turn(h), a, lambda i, j: '#a9c5e6' if i == 0 else None)
    return s


def mirrors(t, num):
    s = Sheet(700, 210)
    a = 34
    for x, h, note in zip((90, 420), MIRRORS, ('7 + 1', '5 + 3'), strict=True):
        wall(s, x, 160, 145, 160)
        heap(s, x + 2, 158, h, a, lambda i, j: '#a9c5e6' if min(i, j) == 0 else '#f0a35e')
        for i, row in enumerate(h):
            for j in range(row):
                s.text(x + 2 + (j + .5) * a, 158 - (i + .5) * a + 6, '1' if min(i, j) == 0 else '2', INK, size=15)
        mirror(s, x + 2 + 2 * a, 158 - 2 * a, 70)
        s.text(x + 80, 192, ' + '.join(map(str, h)), INK)
        s.text(x + 170, 70, note, BLUE, 'start', 20, True)
    s.text(350, 26, t['hook'], GREY)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['steps'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((notes, smaller, all_heaps, partners, mirrors, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
