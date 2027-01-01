"""The six pictures of the workshop of D11 Chapter 3, drawn from the data in sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CARDS, HOPS, RING, RUN, WAYS, blocks, inside, swaps, turn

GOLD, RIM, TIN, RED = '#e8b64c', '#8f6a17', '#cfd3d6', '#c2410c'
EIGHT = 'GSGGSSSG'
TEXT = {
    'en': dict(G='G', S='S', start='start', end='end', first='4 and 1', second='5 and 2', move='one move', hops='hop by hop', ways='all 128 ways', pairs='pairs in the same bowl', here='the four smallest', before='before the move', after='after the move',
               titles=['The cards 4 1 5 2 3, below them the rows 1 4 5 2 3 and 4 1 2 5 3, and at the end 1 2 3 4 5', 'A ring of five slips before and after one move: −3 becomes 3, 2 becomes −1, 4 becomes 1',
                       'Five rings in a row, from 2, −3, 4, −1, 1 to 0, 2, 0, 0, 1', 'Eight coins in five blocks with the finger at the seventh place',
                       'A ring with y at the top and then clockwise z, w, u and x; after the move it has −y, z + y, w, u and x + y',
                       'On the left six points that go down from 8 to 2. On the right 128 dots in rows, four of them in the lowest row, 2']),
    'vi': dict(G='V', S='B', start='lúc đầu', end='hết ván', first='4 và 1', second='5 và 2', move='một nước đi', hops='từng cú nhảy', ways='cả 128 cách chia', pairs='số cặp cùng bát', here='bốn cách cho số nhỏ nhất', before='trước nước đi', after='sau nước đi',
               titles=['Các lá bài 4 1 5 2 3, bên dưới là hai hàng 1 4 5 2 3 và 4 1 2 5 3, cuối cùng là 1 2 3 4 5', 'Vòng năm tấm vé trước và sau một nước đi: −3 thành 3, 2 thành −1, 4 thành 1',
                       'Năm vòng số nối tiếp nhau, từ 2, −3, 4, −1, 1 đến 0, 2, 0, 0, 1', 'Tám đồng xu gồm năm khối, ngón tay ở vị trí thứ bảy',
                       'Vòng có y ở trên cùng, rồi theo chiều kim đồng hồ là z, w, u và x; sau nước đi là −y, z + y, w, u và x + y',
                       'Bên trái có sáu điểm đi xuống từ 8 đến 2. Bên phải có 128 chấm xếp thành hàng, bốn chấm ở hàng thấp nhất, hàng 2']),
}


def deck(s, x, y, row, mark=()):
    """(x, y) is the left upper corner of the first card."""
    for i, c in enumerate(row):
        s.rect(x + i * 42, y, 36, 50, SAND if c in mark else '#fff', ORANGE if c in mark else GREY, 2.4 if c in mark else 1.6, r=5)
        s.text(x + i * 42 + 18, y + 32, c, size=20, bold=True)


def cards(t, num):
    s = Sheet(700, 330)
    one, two = swaps(CARDS)
    deck(s, 246, 14, CARDS)
    deck(s, 60, 136, one, (1, 4))
    deck(s, 432, 136, two, (2, 5))
    s.arrow(276, 72, 190, 128, BLUE, 2.5)
    s.arrow(422, 72, 508, 128, BLUE, 2.5)
    s.text(214, 92, t['first'], at='end', bold=True)
    s.text(486, 92, t['second'], at='start', bold=True)
    s.arrow(190, 196, 272, 256, GREY, 2.2, '5 5')
    s.arrow(508, 196, 426, 256, GREY, 2.2, '5 5')
    deck(s, 246, 264, sorted(CARDS))
    s.text(236, 44, t['start'], at='end')
    s.text(236, 296, t['end'], at='end')
    return s


def spot(x, y, r, i):
    a = -pi / 2 + i * 2 * pi / 5
    return x + r * cos(a), y + r * sin(a)


def ring(s, x, y, r, row, mark=None, near=(), h=17, size=18):
    s.ring(x, y, r, colour=GREY, width=1.6, dash='')
    for i, v in enumerate(row):
        px, py = spot(x, y, r, i)
        s.rect(px - h * 1.25, py - h, 2.5 * h, 2 * h, SAND if i == mark else '#fff', ORANGE if i == mark else BLUE if i in near else GREY, 3 if i == mark or i in near else 1.6, r=4)
        s.text(px, py + size * .35, f'{v}'.replace('-', '−'), RED if f'{v}'.startswith('-') else INK, size=size, bold=True)


def move(t, num):
    s = Sheet(700, 270)
    ring(s, 170, 146, 92, RING, 1, (), 21, 21)
    ring(s, 530, 146, 92, turn(RING, 1), None, (0, 1, 2), 21, 21)
    s.arrow(304, 142, 396, 142, INK, 3)
    s.text(350, 124, t['move'], bold=True)
    return s


def run(t, num):
    s = Sheet(700, 170)
    for n, r in enumerate(RUN):
        x = 70 + n * 140
        ring(s, x, 84, 46, r, r.index(min(r)) if min(r) < 0 else None, (), 13, 15)
        if n < 4:
            s.arrow(x + 63, 98, x + 80, 98, INK, 2.4, head=8)
        s.text(x, 160, n, size=15)
    return s


def machine(t, num):
    s = Sheet(700, 170)
    assert len(blocks(EIGHT)) == 5 and EIGHT.count('G') == 4
    s.rect(90, 12, 520, 146, PALE, GREY, 2, r=14)
    s.rect(106, 28, 488, 114, '#fff', GREY, 1.5, r=8)
    for i, c in enumerate(EIGHT):
        x = 146 + i * 58
        s.add(f'<circle cx="{x}" cy="94" r="23" fill="{GOLD if c == "G" else TIN}" stroke="{RIM if c == "G" else GREY}" stroke-width="2"/>')
        s.text(x, 101, t[c], size=20, bold=c == 'G')
    s.rect(114, 124, 472, 8, RIM, None, r=3, opacity=.7)
    x = 146 + 6 * 58
    s.poly([(x - 11, 40), (x + 11, 40), (x, 63)], fill=BLUE)
    return s


def letters(t, num):
    s = Sheet(700, 290)
    for x, row, word in ((170, 'yzwux', 'before'), (530, ['-y', 'z + y', 'w', 'u', 'x + y'], 'after')):
        ring(s, x, 160, 92, row, 0, (1, 4), 21, 19)
        s.text(x, 26, t[word], bold=True)
    s.arrow(304, 156, 396, 156, INK, 3)
    return s


def door(t, num):
    s, u = Sheet(700, 320), 23

    def y(v):
        return 296 - (v - 2) * u
    for v in range(2, 12):
        s.line(40, y(v), 690, y(v), PALE, 1)
        s.text(30, y(v) + 5, v, at='end', size=15)
    s.text(12, 32, t['pairs'], at='start', size=15)
    pts = [(62 + i * 42, y(inside(h))) for i, h in enumerate(HOPS)]
    s.curve(pts, colour=BLUE, width=2.5)
    for p in pts:
        s.dot(*p, BLUE, 6)
    s.text(150, 62, t['hops'], bold=True)
    for v in range(2, 12):
        for i in range(WAYS.count(v)):
            s.dot(330 + i * 8, y(v), ORANGE if v == 2 else GREY, 3.2)
    s.text(500, 62, t['ways'], bold=True)
    s.arrow(446, y(2), 366, y(2), ORANGE, 2.6)
    s.rect(450, y(2) - 12, 205, 24, '#fff')
    s.text(458, y(2) + 5, t['here'], at='start', bold=True)
    return s


def draw(lang, t, num):
    for n, f in enumerate([cards, move, run, machine, letters, door]):
        f(t, num).save(f'{n + 1:02}', lang, t['titles'][n])


assert sum(WAYS.count(v) for v in range(2, 12)) == 128
both(draw, TEXT)
