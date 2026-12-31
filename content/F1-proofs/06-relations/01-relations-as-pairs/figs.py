"""The nine pictures of F1 6.1, drawn from the ten pairs of the Book."""
from itertools import product
from math import cos, hypot, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOOK, CAN, DIVIDES, DOCTOR, HOUSES, SUNDAY, TOOLS, WATCHMAN, inverse

MAYOR = ('magnus', dict(h=136, coat='#7a3b2e', hair='#8a8078'))
TAILOR_MAN = ('edmund', dict(coat='#5d6b8c', hair='#4a3a2a'))
TEXT = {
    'en': dict(
        who=['baker', 'doctor', 'tailor', 'watchman', 'smith'], short=['baker', 'doctor', 'tailor', 'watchman', 'smith'], left='left', right='knows, right', sign=['I open only', 'to people I know.'],
        there='is in the Book', missing='is not in the Book', row='knows', col='is known', nobody='nobody knows him', alice='Alice sees', mayor='the mayor sees',
        reads=['"the tailor knows the doctor"', '"the doctor is known by the tailor"'], line='tailor, doctor', may='may knock at', turned='the arrows turned round', tables='rows and columns changed',
        tools=['trumpet', 'drum', 'triangle'], can='who can play what', plan='the plan for Sunday', yes='a function', no='not a function', divides='14 ones', diagonal='the diagonal: "is equal to"',
        road=[('A set of pairs', '(3, 2): the 3 knows the 2'), ('Write it down', 'list, table, arrows'), ('Turn it round', '"is known by"'),
              ('Two sets', 'people and instruments'), ('Count arrows', 'one from each: function'), ('A new question', 'can one sort by it?')],
        titles=['A page with ten lines of two names, and the tailor in front of the closed door of the doctor',
                'Sixteen small drawings with two dots each: every way to choose arrows between two people',
                'A table with five rows and five columns of ones and zeros', 'Five dots with ten arrows, one of them a loop',
                'The same line of the Book as Alice sees it and, upside down, as the mayor sees it',
                'The ten arrows turned round, and the table with rows and columns exchanged',
                'Arrows from five people to three instruments, once as a list of skills and once as a plan',
                'A table of the numbers 1 to 6 with a mark where the row number divides the column number',
                'Six steps: a set of pairs, write it down, turn it round, two sets, count the arrows, a new question']),
    'vi': dict(
        who=['thợ bánh', 'bác sĩ', 'thợ may', 'bác gác đêm', 'thợ rèn'], short=['thợ bánh', 'bác sĩ', 'thợ may', 'gác đêm', 'thợ rèn'], left='bên trái', right='quen mặt, bên phải', sign=['Tôi chỉ mở cửa cho', 'người tôi quen mặt.'],
        there='có trong Sổ', missing='không có trong Sổ', row='quen mặt', col='được quen mặt', nobody='không ai quen mặt bác', alice='Alice thấy', mayor='thị trưởng thấy',
        reads=['"thợ may quen mặt bác sĩ"', '"bác sĩ được thợ may quen mặt"'], line='thợ may, bác sĩ', may='gõ được cửa', turned='mũi tên quay đầu', tables='hàng và cột đổi chỗ',
        tools=['kèn', 'trống', 'kẻng'], can='ai chơi được gì', plan='phân công Chủ nhật', yes='là hàm', no='không phải là hàm', divides='14 số 1', diagonal='đường chéo: "bằng nhau"',
        road=[('Tập hợp các cặp', '(3; 2): số 3 quen mặt số 2'), ('Ghi lại', 'danh sách, bảng, mũi tên'), ('Đảo ngược', '"được quen mặt bởi"'),
              ('Hai tập hợp', 'người và nhạc cụ'), ('Đếm mũi tên', 'mỗi người đúng một: hàm'), ('Câu hỏi mới', 'xếp loại bằng nó được không?')],
        titles=['Một trang sổ có mười dòng, mỗi dòng hai cái tên, và người thợ may đứng trước cánh cửa đóng của nhà bác sĩ',
                'Mười sáu hình nhỏ, mỗi hình hai chấm: mọi cách chọn mũi tên giữa hai người',
                'Bảng năm hàng năm cột gồm các số 1 và số 0', 'Năm chấm và mười mũi tên, trong đó có một cái vòng',
                'Cùng một dòng trong Sổ, Alice nhìn xuôi, còn ông thị trưởng nhìn ngược',
                'Mười mũi tên quay đầu, và cái bảng đã đổi chỗ hàng với cột',
                'Mũi tên đi từ năm người đến ba nhạc cụ, một bên là khả năng, một bên là bản phân công',
                'Bảng các số từ 1 đến 6, có dấu ở chỗ số ở hàng chia hết số ở cột',
                'Sáu bước: tập hợp các cặp, ghi lại, đảo ngược, hai tập hợp, đếm mũi tên, câu hỏi mới']),
}


def head(s, x, y, dx, dy, colour, size=10):
    """The tip of an arrow at (x, y) with the direction (dx, dy)."""
    n = hypot(dx, dy)
    c, d, w = dx / n, dy / n, size * .45
    s.poly([(x, y), (x - size * c - w * d, y - size * d + w * c), (x - size * c + w * d, y - size * d - w * c)], fill=colour)


def link(s, p, q, colour=INK, r=22, bend=0, width=2, size=10):
    """An arrow from the dot p to the dot q. It keeps the distance r from both, and bend makes it a curve."""
    n = hypot(q[0] - p[0], q[1] - p[1])
    cx, cy = (p[0] + q[0]) / 2 - (q[1] - p[1]) / n * bend, (p[1] + q[1]) / 2 + (q[0] - p[0]) / n * bend
    ends = []
    for x, y in (p, q):
        m = hypot(cx - x, cy - y)
        ends.append((x + (cx - x) / m * r, y + (cy - y) / m * r, (x - cx) / m, (y - cy) / m))
    (x1, y1, _, _), (x2, y2, dx, dy) = ends
    s.path(f'M{x1:.1f} {y1:.1f}Q{cx:.1f} {cy:.1f} {x2 - dx * size * .7:.1f} {y2 - dy * size * .7:.1f}', stroke=colour, width=width)
    head(s, x2, y2, dx, dy, colour, size)


def loop(s, p, angle, colour=INK, r=22, reach=52, width=2, size=10):
    """A loop at the dot p. The angle says to which side it hangs, in degrees against the clock from the right."""
    a, b = radians(angle + 32), radians(angle - 32)
    (x1, y1), (x2, y2) = ((p[0] + r * cos(t), p[1] - r * sin(t)) for t in (a, b))
    (u1, v1), (u2, v2) = ((p[0] + reach * 1.25 * cos(t), p[1] - reach * 1.25 * sin(t)) for t in (a, b))
    m = hypot(x2 - u2, y2 - v2)
    dx, dy = (x2 - u2) / m, (y2 - v2) / m
    s.path(f'M{x1:.1f} {y1:.1f}C{u1:.1f} {v1:.1f} {u2:.1f} {v2:.1f} {x2 - dx * size * .7:.1f} {y2 - dy * size * .7:.1f}', stroke=colour, width=width)
    head(s, x2, y2, dx, dy, colour, size)


def door(s, x, y, w, h, number, sign):
    """A door whose lower left corner is (x, y), with an open slot and an eye behind it."""
    s.rect(x - 8, y - h - 8, w + 16, h + 8, '#cbbf9f')
    s.rect(x, y - h, w, h, '#47705a', INK, 1.5)
    s.rect(x + w / 2 - 28, y - h + 62, 56, 20, '#20251f', INK, 1.5, r=3)
    s.ring(x + w / 2, y - h + 72, 9, 5, '#fff', 2, '')
    s.dot(x + w / 2, y - h + 72, '#fff', 3)
    s.dot(x + w - 14, y - h / 2 + 14, '#e0c068', 5)
    s.text(x + w / 2, y - h + 36, number, '#fff', size=22, bold=True)
    s.rect(x + w / 2 - 82, y - h - 62, 164, 46, '#fff', INK, 1.5, r=4)
    for i, words in enumerate(sign):
        s.text(x + w / 2, y - h - 43 + 20 * i, words, size=14)


def page_and_door(t, num):
    s = Sheet(700, 400)
    s.rect(24, 16, 330, 340, SAND, INK, r=6)
    s.line(172, 26, 172, 346, GREY, 1.2)
    s.text(98, 44, t['left'], '#666', size=15)
    s.text(262, 44, t['right'], '#666', size=15)
    for i, (a, b) in enumerate(sorted(BOOK)):
        y = 74 + i * 29
        if (a, b) == (3, 2):
            s.rect(32, y - 20, 314, 27, ORANGE, r=4, opacity=.25)
        s.text(98, y, t['who'][a - 1], bold=(a, b) == (3, 2))
        s.text(262, y, t['who'][b - 1], bold=(a, b) == (3, 2))
    s.line(400, 340, 690, 340, INK, 2)
    door(s, 520, 340, 116, 216, 2, t['sign'])
    s.add(kit.person(TAILOR_MAN, 450, 340, 1.1, 1, 25))
    s.rect(486, 214, 22, 15, '#fff', INK, 1.2)
    s.text(189, 384, f"{t['who'][2]}, {t['who'][1]}: {t['there']}", size=15)
    s.text(545, 384, f"{t['who'][1]}, {t['who'][2]}: {t['missing']}", size=15)
    return s


def sixteen(t, num):
    s = Sheet(700, 400)
    lines = [(0, 1), (1, 0), (0, 0), (1, 1)]
    books = sorted(product((0, 1), repeat=4), key=lambda b: (sum(b), [-v for v in b]))
    for k, book in enumerate(books):
        row, col = divmod(k, 4)
        x, y = 14 + col * 171, 12 + row * 96
        s.rect(x, y, 159, 86, SAND, GREY, 1, r=6)
        p = [(x + 50, y + 50), (x + 109, y + 50)]
        for on, (a, b) in zip(book, lines, strict=True):
            if on and a == b:
                loop(s, p[a], 160 if a == 0 else 20, BLUE, 9, 34, 2, 8)
            elif on:
                link(s, p[a], p[b], ORANGE, 9, 16 if a < b else 16, 2, 8)
        for q in p:
            s.dot(*q, INK, 7)
    return s


def grid(s, t, pairs, x, y, w, h, marked=None):
    for j, b in enumerate(HOUSES):
        s.text(x + j * (w + 5) + w / 2, y - 10, b, bold=True)
    for i, a in enumerate(HOUSES):
        for j, b in enumerate(HOUSES):
            on = (a, b) in pairs
            s.cell(x + j * (w + 5), y + i * (h + 5), w, h, int(on), BLUE if on else PALE, .3 if on else .5, INK if on else '#777', bold=on)
    if marked:
        i = HOUSES.index(marked)
        s.rect(x - 4, y + i * (h + 5) - 4, 5 * (w + 5) + 3, h + 8, stroke=ORANGE, width=3, r=6)
        s.rect(x + i * (w + 5) - 4, y - 4, w + 8, 5 * (h + 5) + 3, stroke=ORANGE, width=3, r=6)


def table(t, num):
    s = Sheet(700, 370)
    grid(s, t, BOOK, 230, 62, 62, 44, WATCHMAN)
    for i, words in enumerate(t['who']):
        s.text(214, 62 + i * 49 + 28, f'{i + 1}, {words}', at='end', size=15)
        s.text(230 + i * 67 + 31, 34, t['short'][i], size=14)
    s.text(580, 62 + 3 * 49 + 28, t['row'], at='start', bold=True)
    s.text(230 + 3 * 67 + 31, 336, t['col'], bold=True)
    s.text(230 + 3 * 67 + 31, 358, t['nobody'], '#555', size=15)
    return s


def spots(cx, cy, r):
    """Five places on a circle, house 4 in the middle at the top."""
    return {n: (cx + r * cos(radians(a)), cy - r * sin(radians(a)) * .86) for n, a in ((4, 90), (1, 162), (2, 234), (3, 306), (5, 18))}


def arrows(s, t, p, pairs, r=22, names=True):
    for a, b in sorted(pairs):
        colour = ORANGE if WATCHMAN in (a, b) else INK
        if a == b:
            loop(s, p[a], 160, colour, r)
        else:
            link(s, p[a], p[b], colour, r + 2, 16 if (b, a) in pairs else 0)
    for n, (x, y) in p.items():
        s.dot(x, y, BLUE, r - 3)
        s.text(x, y + 6, n, '#fff', size=17, bold=True)
        if names:
            dx, at = {1: (-26, 'end'), 2: (-28, 'end'), 3: (28, 'start'), 4: (28, 'start'), 5: (28, 'start')}[n]
            s.text(x + dx, y + (30 if n == 1 else 6), t['who'][n - 1], at=at)


def digraph(t, num):
    s = Sheet(700, 380)
    arrows(s, t, spots(350, 200, 168), BOOK)
    return s


def two_chairs(t, num):
    s = Sheet(700, 350)
    for x, name in ((30, t['alice']), (370, t['mayor'])):
        s.text(x + 150, 28, name, size=17, bold=True)
        s.rect(x, 44, 300, 84, SAND, INK, r=6)
        s.line(x + 150, 52, x + 150, 120, GREY, 1.2)
    a, b = t['who'][2], t['who'][1]
    s.text(105, 92, a, size=20)
    s.text(255, 92, b, size=20)
    s.add('<g transform="rotate(180 520 86)">')
    s.text(445, 92, a, size=20)
    s.text(595, 92, b, size=20)
    s.add('</g>')
    for x, words in ((180, t['reads'][0]), (520, t['reads'][1])):
        s.arrow(x - 110, 146, x + 110, 146, ORANGE, 2.5)
        s.text(x, 176, words, size=16, italic=True)
    s.rect(262, 262, 176, 10, '#a67c52', r=3)
    s.line(282, 272, 282, 334, '#a67c52', 7)
    s.line(418, 272, 418, 334, '#a67c52', 7)
    s.path('M300 260Q325 248 350 260Q375 248 400 260', stroke=INK, width=3)
    s.add(kit.person('alice', 222, 334, 1.15, 1, -5), kit.person(MAYOR, 482, 334, 1, -1, -20))
    s.path('M462 238Q478 262 494 238', stroke='#d9dde2', width=4)
    s.line(140, 334, 560, 334, GREY, 1.5)
    return s


def turned(t, num):
    s = Sheet(700, 380)
    s.text(180, 28, t['turned'], bold=True)
    s.text(530, 28, t['tables'], bold=True)
    arrows(s, t, spots(178, 206, 128), inverse(BOOK), 19, names=False)
    grid(s, t, inverse(BOOK), 408, 82, 48, 42, None)
    i = HOUSES.index(DOCTOR)
    s.rect(404, 82 + i * 47 - 4, 268, 50, stroke=ORANGE, width=3, r=6)
    for k in HOUSES:
        s.text(394, 82 + (k - 1) * 47 + 27, k, at='end', bold=True)
    s.text(538, 350, f"{t['who'][1]} {t['may']}: 1, 3, 4, 5", size=15)
    return s


def instruments(t, num):
    s = Sheet(700, 370)
    for x, pairs, name, verdict in ((20, CAN, t['can'], t['no']), (370, SUNDAY, t['plan'], t['yes'])):
        s.text(x + 155, 28, name, size=17, bold=True)
        ys = {n: 70 + (n - 1) * 56 for n in HOUSES}
        yt = {tool: 98 + i * 84 for i, tool in enumerate(TOOLS)}
        for a, b in sorted(pairs):
            s.arrow(x + 110, ys[a], x + 226, yt[b] + (ys[a] - yt[b]) * .06, ORANGE, 2.2)
        for n in HOUSES:
            s.dot(x + 102, ys[n], BLUE, 7)
            s.text(x + 88, ys[n] + 5, t['who'][n - 1], at='end', size=15)
        for i, tool in enumerate(TOOLS):
            s.dot(x + 234, yt[tool], INK, 7)
            s.text(x + 248, yt[tool] + 5, t['tools'][i], at='start', size=15)
        s.text(x + 155, 350, verdict, bold=True)
    s.line(350, 50, 350, 330, PALE, 2)
    return s


def divides(t, num):
    s, x, y, w, h = Sheet(700, 350), 130, 50, 48, 40
    for a in range(1, 7):
        s.text(x + (a - 1) * (w + 5) + w / 2, y - 12, a, bold=True)
        s.text(x - 16, y + (a - 1) * (h + 5) + 26, a, at='end', bold=True)
        for b in range(1, 7):
            on = (a, b) in DIVIDES
            left, top = x + (b - 1) * (w + 5), y + (a - 1) * (h + 5)
            s.cell(left, top, w, h, int(on), BLUE if on else PALE, .3 if on else .5, INK if on else '#777', bold=on)
            if a == b:
                s.rect(left - 1, top - 1, w + 2, h + 2, stroke=ORANGE, width=3, r=6)
    s.text(476, 100, t['divides'], at='start', bold=True, size=18)
    s.rect(476, 232, 26, 24, stroke=ORANGE, width=3, r=5)
    s.text(512, 250, t['diagonal'].split(': ')[0] + ':', at='start', size=15)
    s.text(512, 272, t['diagonal'].split(': ')[1], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=212)
    return s


PICTURES = (page_and_door, sixteen, table, digraph, two_chairs, turned, instruments, divides, road)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
