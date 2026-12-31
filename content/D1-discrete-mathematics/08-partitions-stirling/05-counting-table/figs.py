"""Pictures of D1 8.5. All numbers come from sums.py."""
from itertools import permutations

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CHEST, HEAPS, rule

WOOD, LIGHT = '#c9a878', '#f3e3c6'
WOMAN = ('clara', dict(coat='#446', hair='#222'))
TEXT = {
    'en': dict(
        names='names on', rows=['balls and boxes', 'boxes only', 'balls only', 'neither'], cols=['any number', 'at most one', 'at least one'],
        one='One full bag', two='Two full bags', copies=['3 copies', '6 copies'], ways=['3 ways', '6 ways', '3 ways', '3 ways'],
        asks=['Have the balls names?', 'Have the boxes names?', 'How many in one box?'], yes='yes', no='no', sizes=['any', '≤ 1', '≥ 1'], given='6 balls, 3 boxes',
        steps=[('Boats', '15 crossings of four'), ('Songs', 'which lines rhyme?'), ('Round dances', '24 dances of four'), ('Heaps', '22 with eight crates'), ('The half way', '14 and not 13.5'), ('The chest', '12 full drawers')],
        titles=['The chest with twelve drawers, four of them with a question mark', 'Copies of a way with one full bag and with two full bags', 'Four heaps of buns and fifteen ways with names on the bags',
                'The full chest for four balls and three boxes', 'A tree of three questions with twelve drawers at the bottom', 'The road of the chapter']),
    'vi': dict(
        names='có tên', rows=['bi và hộp', 'chỉ hộp', 'chỉ bi', 'không gì cả'], cols=['bao nhiêu cũng được', 'nhiều nhất một', 'ít nhất một'],
        one='Một túi có bánh', two='Hai túi có bánh', copies=['3 bản chép', '6 bản chép'], ways=['3 cách', '6 cách', '3 cách', '3 cách'],
        asks=['Bi có tên không?', 'Hộp có tên không?', 'Một hộp mấy viên?'], yes='có', no='không', sizes=['tùy ý', '≤ 1', '≥ 1'], given='6 viên bi, 3 hộp',
        steps=[('Thuyền', '15 chuyến của bốn người'), ('Bài hát', 'câu nào vần với câu nào?'), ('Vòng múa', '24 điệu của bốn người'), ('Đống thùng', '22 đống có tám thùng'), ('Nửa cách', '14 chứ không phải 13,5'), ('Cái tủ', '12 ngăn đều đầy')],
        titles=['Cái tủ mười hai ngăn kéo, bốn ngăn có dấu hỏi', 'Các bản chép của một cách có một túi đựng bánh và có hai túi đựng bánh', 'Bốn đống bánh và mười lăm cách khi các túi có tên',
                'Cái tủ đã đầy, với bốn viên bi và ba cái hộp', 'Cây ba câu hỏi với mười hai ngăn kéo ở dưới cùng', 'Con đường của cả chương']),
}


def chest(t, full, who):
    s = Sheet(700, 300)
    x, y, w, h = 150, 44, 148, 52
    s.rect(x - 10, y - 8, 3 * w + 20, 4 * h + 16, WOOD, INK, 1.5, 4)
    for foot in (x, x + 3 * w - 16):
        s.rect(foot, y + 4 * h + 8, 16, 12, WOOD, INK, 1.2)
    for c, words in enumerate(t['cols']):
        s.text(x + (c + .5) * w, 26, words, INK, size=15)
    for r, words in enumerate(t['rows']):
        s.text(x - 20, y + (r + .5) * h + 5, words, INK, 'end', 15)
        for c in range(3):
            new = r > 1 and c != 1
            s.rect(x + c * w + 4, y + r * h + 4, w - 8, h - 8, '#f0a35e' if new and full else '#fff' if new else LIGHT, INK, 1.2, 2)
            s.text(x + (c + .5) * w, y + (r + .5) * h + 4, str(CHEST[r][c]) if full or not new else '?', INK, size=20, bold=True)
            s.line(x + (c + .5) * w - 12, y + (r + 1) * h - 10, x + (c + .5) * w + 12, y + (r + 1) * h - 10, INK, 2.5)
    s.line(20, 272, 690, 272, GREY, 1.5)
    s.add(kit.person(who, 652, 272, 1.05, -1, 25))
    return s


def asked(t, num):
    return chest(t, False, 'oliver')


def filled(t, num):
    return chest(t, True, WOMAN)


def bag(s, x, y, words, name='', w=44, h=36):
    """A paper bag, open at the top, with the numbers of its buns."""
    z = w / 8
    top = ' '.join(f'L{x + i * z:.1f} {y + (5 if i % 2 else 0)}' for i in range(1, 9))
    s.path(f'M{x} {y} {top} L{x + w} {y + h} L{x} {y + h} Z', SAND if words else '#fff', INK, 1.2)
    if words:
        s.text(x + w / 2, y + h / 2 + 8, words, ORANGE, size=15, bold=True)
    if name:
        s.text(x + w / 2, y + h + 17, name, BLUE, size=15)


def copies(t, num):
    s = Sheet(700, 360)
    s.line(240, 14, 240, 346, PALE, 2)
    for x, cols, title, way, note in ((44, 1, t['one'], ('1234', '', ''), t['copies'][0]), (286, 2, t['two'], ('12', '34', ''), t['copies'][1])):
        wide = 152 if cols == 1 else 368
        mid = x + wide / 2
        s.text(mid, 28, title, INK, bold=True)
        for i, words in enumerate(way):
            bag(s, mid - 76 + 54 * i, 42, words)
        s.arrow(mid, 86, mid, 110, INK, 2.5)
        for n, one in enumerate(sorted(set(permutations(way)), reverse=True)):
            for i, words in enumerate(one):
                bag(s, x + (n % cols) * 216 + 54 * i, 120 + n // cols * 66, words, 'ABC'[i])
        s.text(mid, 342, note, BLUE, size=17, bold=True)
    return s


def unfold(t, num):
    s = Sheet(700, 262)
    for r, (heap, many) in enumerate(HEAPS.items()):
        y = 64 * r + 56
        for i, row in enumerate(heap):
            for j in range(row):
                s.dot(24 + 16 * j, y - 7 - 16 * i, ORANGE, 7)
        s.arrow(96, y - 16, 122, y - 16, INK, 2.5)
        ways = sorted(set(permutations(heap + (0,) * (3 - len(heap)))), reverse=True)
        assert len(ways) == many
        for n, way in enumerate(ways):
            for i, words in enumerate(way):
                x = 136 + 80 * n + 22 * i
                s.rect(x, y - 30, 22, 26, SAND if words else '#fff', INK, 1.2)
                if words:
                    s.text(x + 11, y - 11, str(words), INK, size=16)
        s.text(686, y - 11, t['ways'][r], BLUE, 'end', 16, True)
    for n in range(6):
        for i in range(3):
            s.text(136 + 80 * n + 22 * i + 11, 18, 'ABC'[i], GREY, size=14)
    return s


def tree(t, num):
    s = Sheet(700, 330)
    s.text(14, 24, t['given'], BLUE, 'start', 16, True)
    x3 = [132 + 46 * i + 6 * (i // 3) for i in range(12)]
    x2 = [x3[3 * i + 1] for i in range(4)]
    x1 = [(x2[0] + x2[1]) / 2, (x2[2] + x2[3]) / 2]
    root = (x1[0] + x1[1]) / 2
    for y, words in zip((76, 156, 236), t['asks'], strict=True):
        parts = words.rsplit(' ', 2)
        s.text(14, y - 4, parts[0], INK, 'start', 15)
        s.text(14, y + 15, ' '.join(parts[1:]), INK, 'start', 15)
    hot = (0, 1, 3)
    lines = []
    for i, x in enumerate(x1):
        lines.append((root, 40, x, 104, i == hot[0], t['yes'] if i == 0 else t['no']))
    for i, x in enumerate(x2):
        lines.append((x1[i // 2], 120, x, 184, i == hot[1], t['yes'] if i % 2 == 0 else t['no']))
    for i, x in enumerate(x3):
        lines.append((x2[i // 3], 200, x, 264, i == hot[2], t['sizes'][i % 3]))
    for x, y, u, v, on, _ in sorted(lines, key=lambda q: q[4]):
        s.line(x, y, u, v, ORANGE if on else GREY, 4 if on else 1.5)
    for x, y, u, v, on, words in lines:
        last = y == 200
        px, py = (u, 256) if last else ((x + u) / 2, (y + v) / 2)
        wide = 40 if last else 44
        s.rect(px - wide / 2, py - 12, wide, 22, '#fff', None, 0)
        s.text(px, py + 4, words, ORANGE if on else INK, size=14, bold=on)
    for x, y in [(root, 40)] + [(x, 112) for x in x1] + [(x, 192) for x in x2]:
        s.dot(x, y, INK, 5)
    order = [0, 2, 1, 3]  # rows of the chest: both names, balls only, boxes only, neither
    for i, x in enumerate(x3):
        row = order[i // 3]
        s.rect(x - 20, 276, 40, 34, '#f0a35e' if i == hot[2] else LIGHT, INK, 1.2, 2)
        s.text(x, 299, str(rule(row, i % 3, 6, 3)), INK, size=16, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['steps'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((asked, copies, unfold, filled, tree, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
