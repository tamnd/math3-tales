"""The seven pictures of D1 16.4, drawn from the slips of sums.py."""
from random import Random

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import EAST, SLIPS, WEST, insertion, levels, merge

TEXT = {
    'en': dict(
        looks='looks', moves='moves', fell='as it fell', order='in order', wrong='14 crossings', east='east pile', west='west pile', down='laid down', compare='one look',
        split='split', merging='merge', ready='999 looks, if they lie in order', mean='about 250 700 looks on average', worst='499 500 looks at worst', less='fewer than 10 000 looks at worst',
        insertion='insertion sort', mergesort='merge sort',
        road=[('Insertion', '19 looks, 14 moves'), ('Inversions', 'pairs that are wrong'), ('Two piles', 'only the tops count'),
              ('A thousand piles', 'all of them in order'), ('Ten rounds', 'under 1000 looks each'), ('One pile', 'under 10 000 looks')],
        titles=['Eight rows of slips. The shaded part on the left grows by one slip in each row, and an arrow takes the next slip to its place',
                'Two rows of eight numbers, joined by lines, with 14 crossings', 'Two piles with the tops 33 and 29, and a row with 7 and 12',
                'A floor full of single slips, with Oliver and the cat', 'Eight slips are split into halves down to single slips and merged again in three rounds',
                'Four bars: 999, about 250 700, 499 500 and 10 000 looks', 'Six steps: insertion, inversions, two piles, a thousand piles, ten rounds, one pile']),
    'vi': dict(
        looks='lần nhìn', moves='đổi chỗ', fell='lúc rơi xuống', order='đúng thứ tự', wrong='14 chỗ cắt', east='chồng bến đông', west='chồng bến tây', down='đã đặt xuống', compare='một lần nhìn',
        split='chia', merging='trộn', ready='999 lần nhìn, nếu đã đúng thứ tự', mean='trung bình khoảng 250 700 lần nhìn', worst='xấu nhất: 499 500 lần', less='xấu nhất cũng chưa đến 10 000 lần nhìn',
        insertion='sắp xếp chèn', mergesort='sắp xếp trộn',
        road=[('Chèn từng tờ', '19 lần nhìn, 14 lần đổi'), ('Nghịch thế', 'cặp đứng ngược'), ('Hai chồng', 'chỉ nhìn tờ trên cùng'),
              ('Một nghìn chồng', 'đều đúng thứ tự'), ('Mười vòng', 'mỗi vòng dưới 1000'), ('Một chồng', 'chưa đến 10 000 lần')],
        titles=['Tám hàng phiếu. Phần tô màu bên trái mỗi hàng dài thêm một tờ, và một mũi tên đưa tờ tiếp theo đến chỗ',
                'Hai dãy tám số nối với nhau bằng những đường thẳng, có 14 chỗ cắt', 'Hai chồng có tờ trên cùng là 33 và 29, và một dãy có 7 và 12',
                'Sàn nhà đầy những tờ phiếu riêng lẻ, có Oliver và con mèo', 'Tám tờ được chia đôi đến khi còn từng tờ, rồi trộn lại trong ba vòng',
                'Bốn thanh: 999, khoảng 250 700, 499 500 và 10 000 lần nhìn', 'Sáu bước: chèn, nghịch thế, hai chồng, một nghìn chồng, mười vòng, một chồng']),
}


def slip(s, x, y, v, colour=BLUE, opacity=.15, w=46, h=30):
    s.rect(x - w / 2, y - h / 2, w, h, '#fff', INK, 1, r=2)
    s.rect(x - w / 2, y - h / 2, w, h, colour, None, 0, r=2, opacity=opacity)
    s.text(x, y + 6, v, bold=True)


def rows(t, num):
    s = Sheet(700, 452)
    states, counts = insertion(SLIPS)
    s.text(530, 26, t['looks'], size=15)
    s.text(630, 26, t['moves'], size=15)
    for r, row in enumerate(states):
        y = 58 + r * 53
        for i, v in enumerate(row):
            slip(s, 50 + i * 56, y, v, BLUE if i <= r else GREY, .3 if i <= r else .05)
        if r < 7:
            looks, moves = counts[r]
            s.text(530, y + 6, looks)
            s.text(630, y + 6, moves)
            a, b = 50 + (r + 1) * 56, 50 + (r + 1 - moves) * 56 - (28 if moves else 0)
            if moves:
                s.path(f'M{a} {y + 17} C{a} {y + 28} {b} {y + 28} {b} {y + 21}', None, ORANGE, 2.5)
                s.poly([(b, y + 15), (b - 5, y + 23), (b + 5, y + 23)], ORANGE)
            else:
                s.rect(a - 24, y - 16, 48, 32, 'none', ORANGE, 2.5, r=3)
    s.line(490, 402, 670, 402, INK, 1.5)
    s.text(530, 435, sum(c for c, _ in counts), bold=True)
    s.text(630, 435, sum(m for _, m in counts), bold=True)
    return s


def crossings(t, num):
    s, low = Sheet(700, 330), sorted(SLIPS)
    x = lambda i: 160 + i * 68
    y1, y2, ends, points = 66, 262, [(x(i), x(low.index(v))) for i, v in enumerate(SLIPS)], []
    for a, b in ends:
        s.line(a, y1, b, y2, BLUE, 2)
    for i in range(8):
        for j in range(i + 1, 8):
            (a, b), (c, d) = ends[i], ends[j]
            if b > d:
                u = (c - a) / ((c - a) + (b - d))
                points.append((a + u * (b - a), y1 + u * (y2 - y1)))
    assert len(points) == 14 and min(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p in points for q in points if p != q) > 3, sorted(points)
    for p in points:
        s.dot(*p, ORANGE, 5.5)
    for i in range(8):
        slip(s, x(i), y1 - 16, SLIPS[i], GREY, .1)
        slip(s, x(i), y2 + 16, low[i], BLUE, .3)
    s.text(118, y1 - 10, t['fell'], at='end', size=15)
    s.text(118, y2 + 22, t['order'], at='end', size=15)
    s.text(118, 170, t['wrong'], ORANGE, at='end', bold=True)
    return s


def tops(t, num):
    s = Sheet(700, 300)
    for x, rest, word in ((170, EAST[1:], t['east']), (370, WEST[1:], t['west'])):
        s.text(x, 40, word, bold=True)
        for i, v in enumerate(rest):
            slip(s, x, 90 + i * 40, v, ORANGE if i == 0 else BLUE, .45 if i == 0 else .15, 62, 34)
    s.line(206, 90, 334, 90, ORANGE, 2.5)
    s.text(270, 80, t['compare'], size=15)
    out, _ = merge(EAST, WEST)
    s.text(130, 248, t['down'], at='end', bold=True)
    for i in range(8):
        if i < 2:
            slip(s, 176 + i * 62, 242, out[i], BLUE, .3, 54, 34)
        else:
            s.rect(149 + i * 62, 225, 54, 34, 'none', GREY, 1.2, r=2)
    s.path('M405 90 C500 100 470 205 330 211 C315 212 306 212 303 217', None, ORANGE, 2.5)
    s.poly([(302, 225), (297, 213), (309, 214)], ORANGE)
    return s


def floor(t, num):
    s, rand = Sheet(700, 290), Random(4)
    s.rect(0, 0, 700, 290, SAND, None, 0, opacity=.5)
    d = []
    for i in range(50):
        for j in range(20):
            x, y = 12 + i * 13.6 + rand.uniform(-1.5, 1.5), 28 + j * 12.2 + rand.uniform(-1.2, 1.2)
            d.append(f'M{x:.0f} {y:.0f}l8 {rand.randint(-1, 1)}v6h-8z')
    s.path(''.join(d), '#fff', INK, .7)
    s.add(kit.person('oliver', 330, 206, 1.15, arm=-20))
    s.add(kit.cat(520, 180, 1.1))
    for x, y, v in ((90, 74, 37), (190, 174, 80), (430, 74, 14), (610, 84, 58), (80, 234, 3), (440, 240, 94), (610, 234, 25)):
        slip(s, x, y, v, ORANGE, .25)
    return s


def tree(t, num):
    s, piles = Sheet(700, 446), levels(SLIPS)
    down = [[SLIPS[i:i + 8 // 2**k] for i in range(0, 8, 8 // 2**k)] for k in range(3)]
    looks = [None, None, None, None] + piles[1]
    def middle(k, i):
        return 60 + 460 * (i + .5) / 2**k
    order = [(k, down[k], GREY) for k in range(3)] + [(3 - k, p, BLUE) for k, p in enumerate(piles[0])]
    for r, (k, row, colour) in enumerate(order):
        y = 50 + r * 60
        for i, pile in enumerate(row):
            w = 26 + 25 * len(pile) if len(pile) < 8 else 250
            if r < 6:
                nk = order[r + 1][0]
                for j in ([2 * i, 2 * i + 1] if nk > k else [i // 2]):
                    s.line(middle(k, i), y + 17, middle(nk, j), y + 43, GREY, 1.5)
            s.rect(middle(k, i) - w / 2, y - 17, w, 34, '#fff', INK, 1, r=3)
            s.rect(middle(k, i) - w / 2, y - 17, w, 34, colour, None, 0, r=3, opacity=.12 if colour == GREY else .3)
            s.text(middle(k, i), y + 6, ' '.join(map(str, pile)), size=16 if len(pile) != 4 else 15, bold=True)
        if looks[r]:
            s.text(690, y + 6, f"{looks[r]} {t['looks']}", at='end', bold=True)
    s.arrow(24, 60, 24, 215, GREY, 2)
    s.arrow(24, 245, 24, 400, BLUE, 2)
    s.text(12, 34, t['split'], at='start', size=15)
    s.text(12, 428, t['merging'], at='start', size=15)
    return s


def bars(t, num):
    s = Sheet(700, 272)
    s.text(20, 30, t['insertion'], at='start', bold=True)
    s.text(20, 206, t['mergesort'], at='start', bold=True)
    for y, v, word, colour in ((44, 999, t['ready'], ORANGE), (90, 250743, t['mean'], ORANGE), (136, 499500, t['worst'], ORANGE), (222, 10000, t['less'], BLUE)):
        w = v / 499500 * 400
        s.bar(20, y, max(w, 1.5), 32, colour, .8)
        s.text(30 + w, y + 22, word, at='start', size=15)
    s.line(20, 40, 20, 172, INK, 1.5)
    s.line(20, 218, 20, 258, INK, 1.5)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((rows, crossings, tops, floor, tree, bars, road)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
