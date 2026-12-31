"""The pictures of 5.4: the three trays, one way counted twice, the 81 ways, the 2187 ways, the climbing share, the grey parcels."""
from itertools import permutations

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import WAYS, full, onto, parts

SORTER = ('edmund', dict(coat='#3c4f63', hair='#8f8a82'))
PLUM = '#8a4b8f'  # the professor; his sign is always a triangle
COLOURS = (ORANGE, BLUE, PLUM)

TEXT = {
    'en': dict(
        titles=['Three trays, seven letters and a cat', 'Two stories, the same trays', '81 ways to give out four letters', 'The 2187 ways for seven letters', 'The share climbs', 'Six divisions, and six names for one of them', 'The road to the parcels'],
        names=('Alice', 'Oliver', 'Professor'), first='letter 1 first, letter 2 last', last='letter 2 first, letter 1 last', count=('nobody left out', 'one tray empty', 'two trays empty'),
        letters='letters for three people', share='share of the ways in which nobody is left out', plain='without names: 6 divisions', named='the first one with names: 6 ways',
        road=[('All the ways', '3 · 3 · 3 · 3 · 3 · 3 · 3'), ('One each first', '72 is too many'), ('Empty tray, a fault', '81 − 48 + 3 = 36'), ('Seven letters', '2187 − 384 + 3 = 1806'), ('Bad evenings', '17 of a hundred'), ('Parcels', '1806 : 6 = 301')]),
    'vi': dict(
        titles=['Ba cái khay, bảy lá thư và một chú mèo', 'Hai câu chuyện, các khay y như nhau', '81 cách chia bốn lá thư', '2187 cách chia bảy lá thư', 'Tỉ lệ tăng dần', 'Sáu cách gói, và sáu cách đề tên cho một cách gói', 'Con đường đến ba bưu kiện'],
        names=('Alice', 'Oliver', 'Giáo sư'), first='lá 1 đến trước, lá 2 sau cùng', last='lá 2 đến trước, lá 1 sau cùng', count=('không ai tay không', 'một khay trống', 'hai khay trống'),
        letters='số lá thư cho ba người', share='tỉ lệ những cách mà không ai tay không', plain='không đề tên: 6 cách gói', named='cách gói đầu tiên, đã đề tên: 6 cách chia',
        road=[('Tất cả các cách', '3 · 3 · 3 · 3 · 3 · 3 · 3'), ('Mỗi người một lá đã', '72 là quá nhiều'), ('Khay trống là lỗi', '81 − 48 + 3 = 36'), ('Bảy lá thư', '2187 − 384 + 3 = 1806'), ('Buổi tối kém vui', '17 trong một trăm'), ('Ba bưu kiện', '1806 : 6 = 301')]),
}


def sign(s, who, x, y, r=6):
    """The sign of a person: a disc for Alice, a square for Oliver, a triangle for the professor."""
    if who == 0:
        s.dot(x, y, ORANGE, r)
    elif who == 1:
        s.rect(x - r + .5, y - r + .5, 2 * r - 1, 2 * r - 1, BLUE)
    else:
        s.poly([(x, y - r - 1), (x + r + 1, y + r - .5), (x - r - 1, y + r - .5)], PLUM)


def letter(s, x, y, label='', w=46, h=30, dash=False):
    s.add(f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="1.5"{' stroke-dasharray="5 3"' if dash else ''}/>')
    if label:
        s.text(x, y + 6, label, bold=True)
    else:
        s.poly([(x - w / 2, y - h / 2), (x, y + 2), (x + w / 2, y - h / 2)], stroke=GREY, width=1.2, closed=False)


def asleep(s, x, y):
    """Euclid, rolled up."""
    s.path(f'M{x - 40} {y} C{x - 44} {y - 34} {x + 18} {y - 40} {x + 36} {y - 14} C{x + 42} {y - 2} {x + 34} {y} {x + 26} {y} Z', INK)
    s.dot(x + 26, y - 13, INK, 12)
    s.poly([(x + 16, y - 20), (x + 17, y - 33), (x + 26, y - 24)], INK)
    s.poly([(x + 27, y - 24), (x + 36, y - 32), (x + 37, y - 18)], INK)
    s.curve([(x - 40, y - 3), (x - 20, y - 1), (x + 6, y - 3), (x + 14, y - 8)], '#55565c', 3)
    s.curve([(x + 27, y - 13), (x + 30, y - 11), (x + 33, y - 13)], '#fff', 1.5)


def room(t, num):
    s = Sheet(700, 300)
    s.add('<g transform="translate(0 -44)">')
    s.rect(0, 292, 700, 52, '#e9dfcb')
    s.add(kit.person(SORTER, 60, 316, .95, 1, 12))
    for who, x, arm in (('alice', 172, -30), ('oliver', 350, -35), ('abel', 646, -62)):
        s.add(kit.person(who, x, 262, .98, -1 if who == 'abel' else 1, arm))
    s.rect(104, 214, 586, 14, '#b98a5a', INK)
    s.rect(136, 228, 522, 42, '#a9794b', INK, 1.2)
    for x in (124, 658):
        s.rect(x, 228, 12, 96, '#8c6238', INK, 1.2)
    for i, x in enumerate((210, 390, 570)):
        s.rect(x - 66, 200, 132, 14, '#dfe8ef', INK, 1.5, r=3)
        s.rect(x - 52, 235, 104, 28, '#fff', INK, 1.2, r=3)
        s.text(x, 254, t['names'][i], bold=True, size=15)
        for k in range((4, 3, 0)[i]):
            letter(s, x + 14 + (k % 2) * 6, 187 - k * 13, w=52, h=26)
    asleep(s, 556, 201)
    s.add('<g transform="rotate(12 122 200)">')
    s.rect(112, 192, 20, 20, '#fff', INK, 1.5, r=4)
    for x, y in ((117, 197), (127, 197), (122, 202), (117, 207), (127, 207)):
        s.dot(x, y, INK, 2)
    s.add('</g>', '</g>')
    return s


def twice(t, num):
    s = Sheet(700, 178)
    for i, (words, a, b) in enumerate(((t['first'], '1', '2'), (t['last'], '2', '1'))):
        x0 = 14 + i * 356
        s.text(x0 + 158, 26, words, bold=True, size=15)
        for k, held in enumerate((('3',), ('4',), (a, b))):
            x = x0 + 48 + k * 106
            for j, v in enumerate(held):
                letter(s, x, 122 - 36 * j, v, 54, 30, dash=v == '2' and i == 0 or v == '1' and i == 1)
            s.poly([(x - 46, 122), (x - 40, 142), (x + 40, 142), (x + 46, 122)], stroke=INK, width=2.5, closed=False)
            s.text(x, 166, t['names'][k], size=15)
    s.text(350, 116, '=', bold=True, size=26)
    return s


def grid(t, num):
    s = Sheet(700, 306)
    for i, way in enumerate(WAYS):
        x, y = 12 + (i % 9) * 75.6, 10 + (i // 9) * 28
        s.rect(x, y, 71, 24, '#cfe0f2' if full(way) else '#fff', BLUE if full(way) else PALE, 2 if full(way) else 1, r=3)
        for k, who in enumerate(way):
            sign(s, who, x + 11 + k * 16.3, y + 12, 5.5)
    for i, name in enumerate(t['names']):
        sign(s, i, 160 + i * 150, 286, 7)
        s.text(176 + i * 150, 292, name, at='start', size=15)
    return s


def all_ways(t, num):
    """2187 = 27 rows of 81 little squares."""
    s, counts = Sheet(700, 282), (1806, 378, 3)
    side, at = 8.3, 0
    for n, colour in zip(counts, (BLUE, ORANGE, INK), strict=True):
        while n:
            row, col = divmod(at, 81)
            k = min(n, 81 - col)
            s.rect(14 + col * side, 10 + row * side, k * side, side, colour)
            at, n = at + k, n - k
    for i in range(82):
        s.line(14 + i * side, 10, 14 + i * side, 10 + 27 * side, '#fff', 1.6)
    for i in range(28):
        s.line(14, 10 + i * side, 14 + 81 * side, 10 + i * side, '#fff', 1.6)
    for i, (n, colour) in enumerate(zip(counts, (BLUE, ORANGE, INK), strict=True)):
        x = 12 + i * 236
        s.rect(x, 250, 18, 18, colour)
        s.text(x + 26, 265, f"{t['count'][i]}: {n}", at='start', size=15)
    return s


def climb(t, num):
    s = Sheet(700, 292)
    s.line(52, 40, 690, 40, GREY, 1.5, '6 5')
    s.text(44, 45, '1', GREY, 'end', 15)
    s.text(44, 145, num(.5, 1), GREY, 'end', 15)
    s.line(52, 140, 690, 140, PALE, 1)
    for n in range(1, 13):
        x, v = 60 + (n - 1) * 52.5, onto(n, 3) / 3 ** n
        s.rect(x, 240 - 200 * v, 40, 200 * v, BLUE, opacity=1 if n == 7 else .6)
        s.text(x + 20, 260 - 200 * v if v else 232, num(v, 2) if v else '0', '#fff' if n == 7 else INK, bold=True, size=14)
        s.text(x + 20, 260, n, size=15)
    s.line(52, 240, 690, 240, INK, 1.5)
    s.text(690, 284, t['letters'], at='end', size=15)
    s.text(52, 22, t['share'], at='start', size=15)
    return s


def parcel(s, x, y, held, who=None):
    s.rect(x, y, 32, 34, '#c4c7cb', INK, 1.4, r=2)
    s.text(x + 16, y + 23, ' '.join(str(v) for v in held), bold=True, size=15)
    if who is not None:
        sign(s, who, x + 16, y - 10, 6)


def parcels(t, num):
    s = Sheet(700, 232)
    six = parts(4)
    s.text(14, 24, t['plain'], at='start', bold=True, size=15)
    for i, d in enumerate(six):
        for k, held in enumerate(d):
            parcel(s, 14 + i * 116 + k * 34, 38, held)
    s.arrow(65, 78, 65, 108, INK, 2)
    s.text(84, 102, t['named'], at='start', bold=True, size=15)
    for i, names in enumerate(permutations(range(3))):
        for k, held in enumerate(six[0]):
            parcel(s, 14 + i * 116 + k * 34, 142, held, names[k])
    for i, name in enumerate(t['names']):
        sign(s, i, 160 + i * 150, 210, 7)
        s.text(176 + i * 150, 216, name, at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((room, twice, grid, all_ways, climb, parcels, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


assert sum(full(w) for w in WAYS) == 36 and len(parts(4)) == 6
both(draw, TEXT)
