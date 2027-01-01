"""The pictures of the workshop of D11 6: six posts, an egg cup in a queue, a plate with thirteen numbers, seven cards, cups on saucers."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import KINDS, POSTS, RING, SEVEN, cards, elbows, heads

NEAR = (2, 3, 1)  # the queue of Figure 2 without the egg cup: mug, milk carton and cereal box are 1, 2 and 3
TEXT = {
    'en': dict(
        front='front', seen='{} seen', fourth='the fourth?', stay='one cup for each saucer', cup='the egg cup', ways='{} plans',
        kind=['ring of six', 'F at the common post', 'F at another post', 'no common post'],
        titles=['Six posts with the ropes AB, BC, CD, AD and EF, and fifteen boxes. The boxes AC and BD have two strokes',
                'The queue milk carton, cereal box, mug, and the same queue with the egg cup at each of four places. It is seen only at the front',
                'A plate with the numbers 1 to 13 round its rim. Beans lie on 1, 2 and 4',
                'Seven cards with three numbers each. The number 4 is marked on three of them',
                'Six posts four times with seven ropes: a ring of six and AC, two rings of three at A and the rope AF, the same rings and BF, two separate rings and CD',
                'A shelf with cups, each cup on its own saucer']),
    'vi': dict(
        front='đầu hàng', seen='thấy {}', fourth='hạt thứ tư?', stay='mỗi chiếc đĩa một cái tách', cup='cái chén', ways='{} cách',
        kind=['vòng sáu cọc', 'F buộc vào cọc chung', 'F buộc vào cọc khác', 'không có cọc chung'],
        titles=['Sáu cọc với các dây AB, BC, CD, AD và EF, và mười lăm ô. Ô AC và ô BD có hai nét gạch',
                'Hàng gồm hộp sữa, hộp bánh, cái ca, và chính hàng ấy khi thêm cái chén ở từng chỗ trong bốn chỗ. Chén chỉ được thấy khi đứng đầu',
                'Chiếc đĩa có các số từ 1 đến 13 quanh vành. Ba hạt đậu nằm ở số 1, 2 và 4',
                'Bảy lá bài, mỗi lá ba số. Số 4 được đánh dấu trên ba lá',
                'Bốn lần sáu cọc với bảy sợi dây: vòng sáu cọc và AC, hai vòng ba cọc ở A và dây AF, cũng hai vòng ấy và BF, hai vòng rời nhau và CD',
                'Một cái kệ có các tách, tách nào cũng đặt trên đĩa của mình']),
}


def posts(t):
    s, seen = Sheet(700, 300), elbows(RING)
    at = {p: (160 + 112 * sin(pi / 3 * i), 150 - 112 * cos(pi / 3 * i)) for i, p in enumerate(POSTS)}
    for r in RING:
        ring = r != 'EF'
        s.line(*at[r[0]], *at[r[1]], ORANGE if ring else BLUE, 6 if ring else 3)
    for p, (x, y) in at.items():
        s.dot(x, y, INK, 15, p)
    for i, (pair, mid) in enumerate(seen.items()):
        x, y, two = 356 + 62 * (i % 5), 34 + 88 * (i // 5), len(mid) > 1
        s.text(x + 27, y - 8, pair)
        s.rect(x, y, 54, 46, '#fbe3cc' if two else '#fff', ORANGE if two else PALE, 3.5 if two else 2, r=5)
        for k in range(len(mid)):
            c = x + 27 + 11 * (k - (len(mid) - 1) / 2)
            s.line(c - 3, y + 36, c + 3, y + 10, INK, 3.5)
    return s


def thing(s, x, y, size, seen):
    """A thing of the kitchen, standing on the line y: egg cup 0, mug 1, milk carton 2, cereal box 3."""
    wide, high = ((18, 24), (26, 42), (24, 76), (30, 104))[size]
    fill, edge = ('#245f9f', INK) if seen else ('#eceae2', GREY)
    if size == 0:
        s.poly([(x - 9, y - high), (x + 9, y - high), (x + 3, y - 8), (x + 8, y), (x - 8, y), (x - 3, y - 8)], ORANGE if seen else '#f6dcc2', INK, 1.5)
    elif size == 2:
        s.poly([(x - 12, y), (x - 12, y - 60), (x - 6, y - high), (x + 6, y - high), (x + 12, y - 60), (x + 12, y)], fill, edge, 1.5)
    else:
        s.rect(x - wide / 2, y - high, wide, high, fill, edge, 1.5, r=3 if size == 1 else 0)
        if size == 1:
            s.path(f'M{x + 13} {y - 32} q5 0 5 9 q0 9 -5 9', 'none', edge, 2.5)


def queues(t):
    s, y = Sheet(700, 216), 140
    for k in range(5):
        queue = NEAR if k == 0 else NEAR[:k - 1] + (0,) + NEAR[k - 1:]
        x = 20 + 136 * k + (0 if k == 0 else 4)
        s.line(x - 6, y, x + 122, y, GREY, 2)
        for j, size in enumerate(queue):
            thing(s, x + 12 + 33 * j, y, size, size == max(queue[:j + 1]))
        s.text(x + 58, 170, t['seen'].format(heads(queue)), bold=True)
    s.text(20, 204, t['front'], GREY, at='start', size=15)
    s.arrow(32, 183, 32, 146, GREY, 2)
    s.line(148, 24, 148, 176, PALE, 2)
    thing(s, 560, 208, 0, True)
    s.text(578, 204, t['cup'], at='start', size=15)
    return s


def plate(t):
    s, x0, y0, r = Sheet(700, 310), 350, 155, 104
    s.ring(x0, y0, 142, colour=INK, width=2, dash='')
    s.ring(x0, y0, 76, colour=PALE, width=2, dash='')
    for k in range(13):
        a = 2 * pi * k / 13
        x, y = x0 + r * sin(a), y0 - r * cos(a)
        s.text(x0 + 126 * sin(a), y0 - 126 * cos(a) + 5, k + 1, size=16, bold=k + 1 in SEVEN)
        if k + 1 in SEVEN:
            s.dot(x, y, ORANGE, 11)
        else:
            s.ring(x, y, 5, colour=GREY, width=1.5, dash='')
    s.text(x0, y0 + 6, t['fourth'], size=16)
    return s


def deck(t):
    s = Sheet(700, 150)
    for k, card in enumerate(cards(SEVEN, 7)):
        x = 16 + 97 * k
        s.rect(x, 14, 84, 120, '#fff', INK, 2, r=9)
        for j, n in enumerate(card):
            cx, cy = x + (24, 60, 42)[j], (44, 62, 104)[j]
            if n == 4:
                s.ring(cx, cy, 16, colour=ORANGE, width=3, dash='')
            s.text(cx, cy + 7, n, size=21, bold=True)
    return s


def kinds(t):
    s = Sheet(700, 236)
    for k, (ropes, ways) in enumerate(KINDS):
        cx = 92 + 172 * k
        at = {p: (cx + 66 * sin(pi / 3 * i), 92 - 66 * cos(pi / 3 * i)) for i, p in enumerate(POSTS)}
        for i, r in enumerate(ropes):
            last = i == len(ropes) - 1
            s.line(*at[r[0]], *at[r[1]], ORANGE if last else BLUE, 5 if last else 3)
        for p, (x, y) in at.items():
            s.dot(x, y, INK, 13, p)
        s.text(cx, 200, t['kind'][k], bold=True, size=15)
        s.text(cx, 222, t['ways'].format(ways), size=15)
    return s


def shelf(t):
    s, y = Sheet(700, 150), 104
    for k in range(7):
        x = 76 + 92 * k
        s.path(f'M{x - 24} {y - 50} L{x + 24} {y - 50} Q{x + 22} {y - 10} {x + 8} {y - 8} L{x - 8} {y - 8} Q{x - 22} {y - 10} {x - 24} {y - 50} Z', SAND if k % 2 else '#dbe7f4', INK, 2)
        s.path(f'M{x + 23} {y - 42} q15 0 12 12 q-3 11 -17 10', 'none', INK, 2.5)
        s.path(f'M{x - 36} {y - 8} L{x + 36} {y - 8} L{x + 20} {y} L{x - 20} {y} Z', '#fff', INK, 2)
    s.rect(18, y, 664, 10, '#c8b48f', INK, 1.5)
    s.text(350, 138, t['stay'], size=16)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((posts, queues, plate, deck, kinds, shelf)):
        picture(t).save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
