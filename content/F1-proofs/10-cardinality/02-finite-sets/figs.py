"""The six pictures of F1 10.2, drawn from the numbers of the tale."""
import runpy
from math import cos, radians, sin
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import HOLES, MUFFINS, TRAY, UMBRELLAS

H = runpy.run_path(str(Path(__file__).parent.with_name('01-same-size') / 'hotel.py'))
box, door, sheets, DARK = H['box'], H['door'], H['sheets'], H['DARK']

TEXT = {
    'en': dict(
        claim='what he says', swap='umbrella B and umbrella E change places', close='take E out, close hole 4', hole='hole', others='?: the other umbrellas',
        top='13 umbrellas, 12 holes', bottom='2 umbrellas, 1 hole: impossible', step='one umbrella less, one hole less', wall='10 cm', corner='14.1 cm',
        ways=['all in one hole', 'one hole with two', 'some crowded, some empty'], stand='stand: 12 holes', hall='corridor: no last door', back='back to hole 1',
        a=('2 things do not fit into 1 place', 'one can see it'), b=('Closing one hole', 'one thing less, one place less'), c=('n + 1 things never fit into n places', 'two of them share a place'),
        d=('The count', 'one heap, one number'), e=('Pigeonholes', 'socks and remainders'), f=('Full means full', 'a part is smaller'), g=('The rooms', 'are infinite'),
        titles=['Three steps with four holes: umbrella B is in the last hole, it changes places with umbrella E, and the last hole is closed',
                'A staircase that goes down from 13 umbrellas and 12 holes to 2 umbrellas and 1 hole',
                'A square tray cut into four squares, with five muffins. Two of them are in the same square',
                'Three rows of twelve holes with the number of umbrellas in each hole',
                'Left a ring of twelve holes, where the last arrow comes back to hole 1. Right a corridor whose arrows go on',
                'Boxes: two facts at the bottom carry the claim, and the claim carries four results']),
    'vi': dict(
        claim='điều ông ấy nói', swap='ô B và ô E đổi chỗ', close='rút ô E ra, đậy lỗ 4', hole='lỗ', others='?: những chiếc ô khác',
        top='13 chiếc ô, 12 lỗ', bottom='2 chiếc ô, 1 lỗ: không thể', step='bớt một chiếc ô, bớt một lỗ', wall='10 cm', corner='14,1 cm',
        ways=['tất cả trong một lỗ', 'một lỗ có hai chiếc', 'lỗ thì chen, lỗ thì trống'], stand='giá ô: 12 lỗ', hall='hành lang: không có cửa cuối', back='quay về lỗ 1',
        a=('2 vật không vừa 1 chỗ', 'nhìn là thấy'), b=('Đậy một lỗ', 'bớt một vật và bớt một chỗ'), c=('n + 1 vật không bao giờ vừa n chỗ', 'có hai vật phải chung chỗ'),
        d=('Phép đếm', 'một nhóm, một số'), e=('Nguyên lý Dirichlet', 'tất, số dư, bánh'), f=('Kín là kín', 'phần thì nhỏ hơn'), g=('Các phòng', 'là vô hạn'),
        titles=['Ba bước với bốn lỗ: ô B ở lỗ cuối, nó đổi chỗ với ô E, rồi lỗ cuối bị đậy lại',
                'Cầu thang đi xuống từ 13 chiếc ô và 12 lỗ đến 2 chiếc ô và 1 lỗ',
                'Khay vuông chia thành bốn mảnh vuông, trên khay có năm chiếc bánh. Hai chiếc nằm trong cùng một mảnh',
                'Ba hàng mười hai lỗ, trong mỗi lỗ ghi số ô',
                'Bên trái là vòng tròn mười hai lỗ, mũi tên cuối quay về lỗ 1. Bên phải là hành lang có các mũi tên đi tiếp mãi',
                'Các ô: dưới cùng là hai điều đỡ mệnh đề chính, và mệnh đề ấy đỡ bốn kết quả']),
}


def umbrella(s, x, y, words, colour=BLUE):
    """A closed umbrella that stands in a hole at (x, y), with its number on it."""
    s.path(f'M{x} {y}L{x - 13} {y - 62}h26z', colour, INK, 1.5)
    s.line(x, y - 62, x, y - 78, INK, 3)
    s.path(f'M{x} {y - 78}c0 -10 14 -10 14 0', stroke=INK, width=3)
    s.text(x, y - 42, words, '#fff', size=15, bold=True)


def closing(t, num):
    s = Sheet(700, 250)
    states = [('?', 'E', '?', 'B'), ('?', 'B', '?', 'E'), ('?', 'B', '?', None)]
    for k, (state, title) in enumerate(zip(states, (t['claim'], t['swap'], t['close']), strict=True)):
        x0 = 16 + k * 236
        words = title.split(' ')
        half = title if len(title) < 27 else None
        if half:
            s.text(x0 + 98, 40, title, size=15, bold=True)
        else:
            cut = len(words) // 2 + 1
            s.text(x0 + 98, 26, ' '.join(words[:cut]), size=15, bold=True)
            s.text(x0 + 98, 45, ' '.join(words[cut:]), size=15, bold=True)
        for i, u in enumerate(state):
            x = x0 + 24 + i * 50
            if u is None:
                s.path(f'M{x - 22} 153h44c-6 9 -38 9 -44 0z', '#fff', INK, 1.6)
            else:
                umbrella(s, x, 172, u, ORANGE if u == 'E' else BLUE if u == 'B' else GREY)
        s.rect(x0, 162, 198, 30, '#cbb08a', DARK, 1.6, r=5)
        for i in range(4):
            s.text(x0 + 24 + i * 50, 183, i + 1, size=15, bold=True)
        if k:
            s.arrow(x0 - 30, 126, x0 - 8, 126, GREY, 2.5)
    s.text(350, 232, t['others'], size=15)
    return s


def stairs(t, num):
    s = Sheet(700, 330)
    steps = [(UMBRELLAS, HOLES), (12, 11), (11, 10), ('. . .', ''), (3, 2), (2, 1)]
    for i, (a, b) in enumerate(steps):
        x, y = 18 + i * 112, 58 + i * 42
        s.rect(x, y, 112, 300 - y, '#fdeedd' if i == 5 else SAND, INK, 1.6)
        if b:
            s.text(x + 56, y + 28, f'{a} | {b}', bold=True, size=18)
        else:
            s.text(x + 56, y + 26, a, bold=True)
        if i < 5:
            s.arrow(x + 90, y - 8, x + 146, y + 28, BLUE, 2.5)
    s.text(18, 26, t['top'], at='start', bold=True)
    s.text(320, 92, t['step'], at='start', size=15)
    s.text(682, 322, t['bottom'], at='end', bold=True)
    return s


def tray(t, num):
    s = Sheet(700, 330)
    k, x0, y0 = 14, 210, 24
    side = TRAY * k
    s.rect(x0 - 10, y0 - 10, side + 20, side + 20, '#cbb08a', DARK, 2, r=8)
    s.rect(x0, y0, side, side, SAND, DARK, 1.2)
    s.rect(x0 + side / 2, y0 + side / 2, side / 2, side / 2, '#fdeedd')
    s.line(x0 + side / 2, y0, x0 + side / 2, y0 + side, INK, 1.5, '6 5')
    s.line(x0, y0 + side / 2, x0 + side, y0 + side / 2, INK, 1.5, '6 5')
    s.line(x0 + side / 2, y0 + side, x0 + side, y0 + side / 2, ORANGE, 2)
    for i, (x, y) in enumerate(MUFFINS):
        s.dot(x0 + x * k, y0 + side - y * k, '#a9713a', 21)
        s.ring(x0 + x * k, y0 + side - y * k, 21, colour=INK, width=1.4, dash='')
        s.dot(x0 + x * k, y0 + side - y * k, ORANGE if i in (1, 2) else INK, 4.5)
    s.size(x0 + side + 28, y0 + side / 2, x0 + side + 28, y0 + side, t['wall'])
    s.line(x0 + side * .97, y0 + side * .53, x0 + side + 60, y0 + side * .36, GREY, 1.2)
    s.text(x0 + side + 66, y0 + side * .36 + 4, t['corner'], at='start', size=15)
    return s


def crowded(t, num):
    s = Sheet(700, 250)
    rows = [[13] + [0] * 11, [1] * 7 + [2] + [1] * 4, [3, 0, 4, 1, 0, 0, 2, 0, 1, 0, 2, 0]]
    for r, (row, name) in enumerate(zip(rows, t['ways'], strict=True)):
        if sum(row) != UMBRELLAS or len(row) != HOLES:
            raise ValueError(row)
        y = 52 + r * 76
        s.text(20, y - 26, name, at='start', size=15, bold=True)
        for i, n in enumerate(row):
            x = 46 + i * 55
            s.dot(x, y + 4, ORANGE if n > 1 else BLUE if n else '#fff', 19)
            s.ring(x, y + 4, 19, colour=INK, width=1.4, dash='')
            s.text(x, y + 10, n, '#fff' if n else GREY, bold=True)
    return s


def there_and_back(t, num):
    s = Sheet(700, 330)
    cx, cy, r = 165, 178, 112
    s.text(cx, 26, t['stand'], bold=True)
    for i in range(12):
        a = radians(90 - 30 * i)
        x, y = cx + r * cos(a), cy - r * sin(a)
        s.dot(x, y, '#cbb08a', 17)
        s.ring(x, y, 17, colour=DARK, width=1.6, dash='')
        s.text(x, y + 5, i + 1, size=15, bold=True)
        m, q = radians(90 - 30 * i - 9), radians(90 - 30 * i - 20)
        k = r + 6
        s.arrow(cx + k * cos(m), cy - k * sin(m), cx + k * cos(q), cy - k * sin(q), ORANGE if i == 11 else BLUE, 2.5, head=9)
    s.text(cx, cy + 5, t['back'], size=15)
    s.arrow(cx - 12, cy - 12, cx - 28, cy - 92, ORANGE, 1.5, '4 4', head=8)
    s.line(330, 20, 330, 310, PALE, 1.5)
    s.text(514, 26, t['hall'], bold=True)
    for n in range(4):
        x = 356 + n * 84
        door(s, x, 150, n, w=46, h=76)
        s.arrow(x + 27, 132, x + 27 + (74 if n < 3 else 52), 132, BLUE, 2.5)
    s.text(684, 200, '. . .', bold=True)
    s.add(kit.cat(520, 288, .7))
    s.line(350, 288, 684, 288, DARK, 2)
    return s


def rests(t, num):
    s = Sheet(700, 330)
    for x, k in zip((10, 184, 358, 532), 'defg', strict=True):
        s.arrow(350, 122, x + 80, 82, GREY, 2)
        box(s, x, 14, 160, 66, *t[k], fill='#fff')
    box(s, 150, 124, 400, 66, *t['c'], fill='#dfeaf6', stroke=BLUE)
    s.arrow(186, 246, 260, 194, GREY, 2)
    s.arrow(514, 246, 440, 194, GREY, 2)
    box(s, 30, 248, 304, 66, *t['a'], fill='#fdeedd', stroke=ORANGE)
    box(s, 366, 248, 304, 66, *t['b'], fill='#fdeedd', stroke=ORANGE)
    return s


both(lambda lang, t, num: sheets((closing, stairs, tray, crowded, there_and_back, rests), t, num, lang), TEXT)
