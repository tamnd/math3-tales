"""The seven pictures of D1 4.3: crumbs and tongs, three cuts, one square, ten chains, running totals, the scale, and the road."""
from math import dist, floor

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import CHAINS, CRUMBS, DAYS, LEFT, ONE, TONGS, TOTALS, TWO, share

WOOD, STRAW, FEATHER, BREAD = '#ead9b5', '#d9b65a', '#8fa3b5', '#a8702a'
GURRISK = ('edmund', dict(h=108, coat='#8a6a4a', hair='#b9b4aa'))
CUTS = [lambda c: (floor(c[0] / .6), floor(c[1] / 1.5)), lambda c: floor(c[1] * 3), lambda c: (floor(c[0]), floor(c[1]))]
TEXT = {
    'en': dict(
        cm='{} cm', most='at most 1.42 cm', cuts=['ten pieces', 'nine strips', 'nine squares'], verdict=['nobody has to share', 'one strip, and too far', 'near each other'],
        start='start', day='day {}', left='remainder', bundles='10 letters, two bundles',
        both_='both 58 grams', without='without the 20',
        road=[('The question', 'what do we want to know?'), ('Choose the things', 'crumbs, totals, groups'), ('Choose the holes', 'squares, chains, remainders'),
              ('Fewer holes?', 'if not, choose again'), ('Does sharing help?', 'if not, choose again'), ('Two share a hole', 'and that is the answer')],
        titles=['A square stamp of 3 cm with ten crumbs on it. Gurrisk stands beside it, and a pair of tongs opens 1.5 cm',
                'The stamp with the same ten crumbs, cut in three ways. In ten pieces each crumb is alone. In nine strips crumbs share a strip, but a line joins two of them that are 2.3 cm apart. In nine squares two crumbs in one square are near each other',
                'A square with sides of 1 cm. Its diagonal is a little less than 1.42 cm, and two crumbs in the square are nearer than that',
                'Ten chains of numbers: 1, 2, 4, 8, 16; 3, 6, 12; 5, 10, 20; 7, 14; 9, 18; and 11, 13, 15, 17, 19 alone',
                'Days with 3, 4, 3, 1 and 2 letters. The totals are 0, 3, 7, 10, 11 and 13. The totals 3 and 13 both leave 3, the totals 0 and 10 both leave 0, and ten letters lie between the two of each pair',
                'Two scales. On the first, 7, 20 and 31 balance 20 and 38. On the second the two weights of 20 are gone, and 7 and 31 balance 38',
                'Six boxes: the question, choose the things, choose the holes, are there fewer holes, does sharing help, two share a hole. Broken arrows go back to the choice of the holes']),
    'vi': dict(
        cm='{} cm', most='nhiều nhất 1,42 cm', cuts=['mười mảnh', 'chín dải', 'chín hình vuông'], verdict=['không phải ở chung', 'chung dải mà quá xa', 'ở gần nhau'],
        start='lúc đầu', day='ngày {}', left='số dư', bundles='10 lá thư, vừa đúng hai bó',
        both_='đều là 58 gam', without='bỏ gói 20 ở hai bên',
        road=[('Câu hỏi', 'ta muốn biết điều gì?'), ('Chọn vật', 'mẩu vụn, tổng dồn, nhóm'), ('Chọn ô', 'hình vuông, dây, số dư'),
              ('Ô ít hơn vật?', 'chưa thì chọn lại'), ('Ở chung đã đủ chưa?', 'chưa thì chọn lại'), ('Hai vật chung một ô', 'và đó là câu trả lời')],
        titles=['Con tem vuông cạnh 3 cm có mười mẩu vụn bánh. Ông Gurrisk đứng bên cạnh, và cái kẹp mở được 1,5 cm',
                'Con tem với cùng mười mẩu vụn, cắt theo ba cách. Với mười mảnh thì mỗi mẩu ở một mình. Với chín dải thì có mẩu ở chung một dải, nhưng một đoạn thẳng nối hai mẩu cách nhau 2,3 cm. Với chín hình vuông thì hai mẩu chung một hình vuông ở gần nhau',
                'Một hình vuông cạnh 1 cm. Đường chéo chưa đến 1,42 cm, và hai mẩu vụn trong hình vuông còn gần nhau hơn thế',
                'Mười dây xích số: 1, 2, 4, 8, 16; 3, 6, 12; 5, 10, 20; 7, 14; 9, 18; còn 11, 13, 15, 17, 19 đứng một mình',
                'Các ngày có 3, 4, 3, 1 và 2 lá thư. Các tổng dồn là 0, 3, 7, 10, 11 và 13. Hai tổng 3 và 13 cùng dư 3, hai tổng 0 và 10 cùng dư 0, và giữa mỗi đôi có mười lá thư',
                'Hai cái cân. Ở cân thứ nhất, 7, 20 và 31 cân bằng với 20 và 38. Ở cân thứ hai không còn hai gói 20, và 7 cùng 31 cân bằng với 38',
                'Sáu khung: câu hỏi, chọn vật, chọn ô, ô có ít hơn vật không, ở chung đã đủ chưa, hai vật chung một ô. Các mũi tên nét đứt quay lại chỗ chọn ô']),
}


def bird(s, x, y, k, colour):
    """The pigeon on the stamp. It looks to the left."""
    s.add(f'<g transform="translate({x} {y}) scale({-k} {k})" opacity=".3"><path d="M-15 -14 L-31 -9 L-28 -18 Z" fill="{colour}"/><ellipse cx="0" cy="-15" rx="17" ry="11" fill="{colour}"/>'
          f'<path d="M21 -31 l9 3 l-9 3 Z" fill="{STRAW}"/><circle cx="15" cy="-28" r="8" fill="{colour}"/></g>')


def stamp(s, x, y, u, cut=None, r=5):
    """The stamp with the corner (x, y) and u for one centimetre. cut is the number of the cut: 0, 1, 2 or None."""
    if cut is None:
        for k in range(17):
            for dx, dy in ((k / 16 * 3, 0), (k / 16 * 3, 3), (0, k / 16 * 3), (3, k / 16 * 3)):
                s.dot(x + dx * u, y + dy * u, '#fff', 5)
                s.ring(x + dx * u, y + dy * u, 5, colour=GREY, width=1, dash='')
    s.rect(x, y, 3 * u, 3 * u, '#f7efe0', INK, 1.4)
    bird(s, x + 1.5 * u, y + 2.35 * u, u / 24, '#6d8aa8')
    if cut is not None:
        a, b = ((5, 2), (1, 9), (3, 3))[cut]
        for k in range(1, a):
            s.line(x + 3 * u * k / a, y - 5, x + 3 * u * k / a, y + 3 * u + 5, INK, 1.4)
        for k in range(1, b):
            s.line(x - 5, y + 3 * u * k / b, x + 3 * u + 5, y + 3 * u * k / b, INK, 1.4)
    shared = [c for v in share(CUTS[cut]) for c in v] if cut is not None else []
    for c in CRUMBS:
        s.dot(x + c[0] * u, y + c[1] * u, ORANGE if c in shared else BREAD, r + 1.5 * (c in shared))
        if c in shared:
            s.ring(x + c[0] * u, y + c[1] * u, r + 1.5, colour=INK, width=1.3, dash='')


def table(t, num):
    s = Sheet(700, 300)
    s.add(kit.person(GURRISK, 110, 288, 1.7, 1, 12))
    u = 72
    stamp(s, 246, 40, u, r=6)
    s.size(246, 22, 246 + 3 * u, 22)
    s.rect(330, 8, 48, 24, '#fff')
    s.text(354, 28, t['cm'].format(3))
    x, y, w = 596, 150, TONGS * u
    for side in (-1, 1):
        s.path(f'M{x} {y - 74}C{x + side * 58} {y - 62} {x + side * 66} {y + 10} {x + side * w / 2} {y + 52}', stroke='#6c6c74', width=5)
    s.dot(x, y - 74, '#6c6c74', 7)
    s.size(x - w / 2, y + 68, x + w / 2, y + 68, t['cm'].format(num(TONGS)))
    return s


def three(t, num):
    s = Sheet(700, 270)
    for k in range(3):
        x = 20 + k * 230
        s.text(x + 99, 24, t['cuts'][k], bold=True)
        stamp(s, x, 42, 66, k)
        if k == 1:
            a, b = max(share(CUTS[1]), key=lambda v: dist(*v))
            (x1, y1), (x2, y2) = [(x + c[0] * 66, 42 + c[1] * 66) for c in (a, b)]
            s.line(x1 + 7, y1 + .4, x2 - 7, y2 - .4, '#a34f00', 4)
        s.text(x + 99, 264, t['verdict'][k])
    return s


def square(t, num):
    s = Sheet(700, 230)
    x, y, u = 250, 14, 170
    s.rect(x, y, u, u, '#f7efe0', INK, 1.6)
    s.line(x, y + u, x + u, y, BLUE, 2.5, '7 5')
    a, b = share(CUTS[2])[1] if len(share(CUTS[2])) > 1 else share(CUTS[2])[0]
    fx, fy = floor(max(a[0], b[0]) - .001), floor(a[1])
    p, q = [(x + (c[0] - fx) * u, y + (c[1] - fy) * u) for c in (a, b)]
    s.line(*p, *q, ORANGE, 2.5)
    for c in (p, q):
        s.dot(*c, ORANGE, 8)
        s.ring(*c, 8, colour=INK, width=1.3, dash='')
    s.size(x, y + u + 14, x + u, y + u + 14, t['cm'].format(1))
    s.text(x + u + 16, y + 30, t['most'], BLUE, at='start', bold=True, size=18)
    return s


def chains(t, num):
    s = Sheet(700, 354)
    for k, chain in enumerate(CHAINS):
        x = 24 + k * 66
        s.rect(x, 320 - 60 * len(chain), 58, 60 * len(chain) + 26, WOOD, INK, 1.4, r=22)
        for j, n in enumerate(chain):
            y = 314 - j * 60
            s.dot(x + 29, y, BLUE if j else ORANGE, 19)
            s.text(x + 29, y + 6, n, '#fff', bold=True)
            if j:
                s.arrow(x + 29, y + 40, x + 29, y + 21, INK, 1.8, head=8)
    return s


def totals(t, num):
    s = Sheet(700, 230)
    x = [36 + n * 48 for n in TOTALS]
    y = 130
    s.line(x[0], y, x[-1], y, INK, 3)
    for n in range(TOTALS[-1] + 1):
        s.line(36 + n * 48, y - 5, 36 + n * 48, y + 5, INK, 1.2)
    for k, n in enumerate(DAYS):
        m = (x[k] + x[k + 1]) / 2
        s.text(m, y - 34, t['day'].format(k + 1), size=15)
        s.text(m, y - 14, f'+{n}', size=15)
    for k, n in enumerate(TOTALS):
        pair = {3: ORANGE, 0: BLUE}.get(LEFT[k])
        s.dot(x[k], y, pair or '#85858d', 15)
        s.text(x[k], y + 6, n, '#fff', bold=True)
        s.text(x[k], y + 38, LEFT[k], pair and {ORANGE: '#a34f00'}.get(pair, pair) or INK, bold=bool(pair), size=18 if pair else 16)
    s.text((x[1] + x[2]) / 2, y + 38, t['left'], size=15)
    s.path(f'M{x[0]} {y + 48}V{y + 62}H{x[3]}V{y + 48}', stroke=BLUE, width=2.5)
    s.text((x[0] + x[3]) / 2, y + 82, t['bundles'], bold=True)
    s.path(f'M{x[1]} {y - 60}V{y - 78}H{x[5]}V{y - 60}', stroke=ORANGE, width=2.5)
    s.text((x[1] + x[5]) / 2, y - 88, t['bundles'], bold=True)
    s.text(x[0], y - 24, t['start'], size=15)
    return s


def scale(s, x, y, left, right, faded=()):
    s.line(x, y, x, y + 146, '#6c5a3a', 6)
    s.line(x - 44, y + 148, x + 44, y + 148, '#6c5a3a', 7)
    s.line(x - 92, y, x + 92, y, '#6c5a3a', 5)
    s.dot(x, y, STRAW, 8)
    for side, load in ((-1, left), (1, right)):
        cx = x + side * 92
        s.line(cx, y, cx - 62, y + 96, GREY, 1.4)
        s.line(cx, y, cx + 62, y + 96, GREY, 1.4)
        s.path(f'M{cx - 66} {y + 96}H{cx + 66}Q{cx} {y + 122} {cx - 66} {y + 96}Z', STRAW, INK, 1.3)
        w = 36
        for j, n in enumerate(load):
            h = 20 + n * .55
            px = cx + (j - (len(load) - 1) / 2) * (w + 3) - w / 2
            s.rect(px, y + 96 - h, w, h, '#f3b98a' if n in faded else '#e8dcc4', INK, 1.4, r=2)
            s.text(px + w / 2, y + 96 - h / 2 + 6, n, bold=True)


def parcels(t, num):
    s = Sheet(700, 230)
    common = set(ONE) & set(TWO)
    scale(s, 172, 30, ONE, TWO, common)
    scale(s, 528, 30, [n for n in ONE if n not in common], [n for n in TWO if n not in common])
    s.arrow(334, 90, 372, 90, INK, 3)
    s.text(172, 212, t['both_'], bold=True)
    s.text(528, 212, t['without'], bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    for x1, x2 in ((670, 670), (390, 520)):      # back to the choice of the holes
        s.arrow(x1, 130, x2, 85, ORANGE, 2, '5 4')
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((table, three, square, chains, totals, parcels, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
