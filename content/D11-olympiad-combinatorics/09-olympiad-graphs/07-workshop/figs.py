"""The six pictures of the workshop of D11 Chapter 9, drawn from sums.py."""
from math import cos, hypot, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BOARD, GAME, GUESTS, card, tables

CRIMSON, WOOD = '#c0392b', '#c9a574'
TEXT = {
    'en': dict(turn="It is Red's turn.", red='red', blue='blue', one='one table', two='two tables', first='first table: heads', second='second table: tails', out='B is outside', back='B is back',
               start='start', hidden='hidden', steps='6 steps', order='high, middle, low', tells='the row on the table', net='the net', wall='the wall',
               titles=['Six dots with four red and four dashed blue lines. Next to it a red and a blue pen',
                       'Six nails with all fifteen strings, seven red ones and eight blue ones',
                       'Left five guests as dots with five lines and the numbers 1, 3, 2, 3, 1. Right the same guests at two tables, A and E at one, B, C and D at the other',
                       'Twice the two tables with a number at each guest. Left B is missing and all numbers are 0. Right B sits with C and D, and these three have a 2',
                       'The thirteen clubs in a circle. Six arrows lead from the jack over queen, king, ace, 2, 3 to the 4. Next to it the cards jack, queen, 7 and 2 in a row',
                       'Left six nails with seven red strings between them, nail 6 in the middle. Right the same six nails with one string around the outside that touches five of them. Hadrisk points at the sixth']),
    'vi': dict(turn='Đến lượt Đỏ.', red='đỏ', blue='xanh', one='một bàn', two='hai bàn', first='bàn thứ nhất: ngửa', second='bàn thứ hai: sấp', out='B còn ở ngoài', back='B đã trở vào',
               start='xuất phát', hidden='bị giấu', steps='6 bước', order='lớn, vừa, nhỏ', tells='hàng bài trên bàn', net='tấm lưới', wall='bức tường',
               titles=['Sáu điểm với bốn đoạn đỏ và bốn đoạn xanh nét đứt. Bên cạnh là một bút đỏ và một bút xanh',
                       'Sáu cái đinh với đủ mười lăm sợi dây, bảy sợi đỏ và tám sợi xanh',
                       'Bên trái là năm người khách vẽ thành điểm, có năm đoạn nối và các số 1, 3, 2, 3, 1. Bên phải là năm người ấy ở hai bàn, A và E một bàn, B, C, D một bàn',
                       'Hai lần vẽ hai bàn, có con số ở mỗi người. Bên trái thiếu B, mọi số đều là 0. Bên phải B ngồi với C và D, ba người này có số 2',
                       'Mười ba lá nhép xếp thành vòng. Sáu mũi tên đi từ J qua Q, K, át, 2, 3 đến 4. Bên cạnh là các lá J, Q, 7, 2 xếp thành hàng',
                       'Bên trái là sáu cái đinh với bảy sợi dây đỏ, đinh 6 ở giữa. Bên phải là sáu cái đinh ấy với một sợi dây vòng quanh, chạm vào năm cái. Hadrisk chỉ vào cái thứ sáu']),
}


def circle(n, x, y, r):
    return {k + 1: (x + r * sin(radians(360 * k / n)), y - r * cos(radians(360 * k / n))) for k in range(n)}


def string(s, p, q, red, width=3):
    if red:
        s.line(*p, *q, CRIMSON, width)
    else:
        s.line(*p, *q, BLUE, width, '9 5')


def pen(s, x, y, colour):
    s.rect(x, y, 96, 14, colour, INK, 1.5, 3)
    s.poly([(x, y), (x - 22, y + 7), (x, y + 14)], WOOD, INK, 1.5)
    s.poly([(x - 14, y + 4.5), (x - 22, y + 7), (x - 14, y + 9.5)], colour, INK, 1)


def game(t, num):
    s = Sheet(700, 290)
    at = circle(6, 230, 145, 112)
    for lines, red in zip(GAME, (True, False), strict=True):
        for a, b in sorted(lines):
            string(s, at[a], at[b], red)
    for n, p in at.items():
        s.dot(*p, INK, 13, n)
    pen(s, 470, 96, CRIMSON)
    pen(s, 470, 166, BLUE)
    s.text(584, 109, t['red'], CRIMSON, 'start', 16, True)
    s.text(584, 179, t['blue'], BLUE, 'start', 16, True)
    s.text(450, 236, t['turn'], at='start', size=16)
    return s


def full(t, num):
    s = Sheet(700, 300)
    at = circle(6, 350, 150, 120)
    for a in range(1, 7):
        for b in range(a + 1, 7):
            string(s, at[a], at[b], (a, b) in BOARD)
    for n, p in at.items():
        s.dot(*p, INK, 14, n)
    return s


def guests(t, num):
    s = Sheet(700, 300)
    side = tables({v: set(w) for v, w in GUESTS.items()})
    left = {'A': (40, 150), 'B': (130, 150), 'D': (220, 90), 'C': (220, 210), 'E': (310, 90)}
    right = {'A': (450, 96), 'E': (450, 216), 'B': (560, 188), 'D': (644, 96), 'C': (644, 216)}
    s.ring(450, 156, 44, 104, ORANGE, 2)
    s.ring(613, 156, 76, 104, BLUE, 2)
    for at in (left, right):
        for a in sorted(GUESTS):
            for b in GUESTS[a]:
                if a < b:
                    apart = at is right and side[a] != side[b]
                    s.line(*at[a], *at[b], '#c9c5bd' if apart else INK, 1.8 if apart else 3)
        for v, p in at.items():
            s.dot(*p, (INK if at is left else BLUE if side[v] else ORANGE), 15, v)
    for v, (x, y) in left.items():
        n = len(GUESTS[v])
        s.text(x, y - 24 if v != 'C' else y + 36, n, CRIMSON if n % 2 else INK, size=18, bold=True)
    s.text(175, 28, t['one'], size=16, bold=True)
    s.text(545, 28, t['two'], size=16, bold=True)
    s.text(442, 284, t['first'], ORANGE, size=15)
    s.text(612, 284, t['second'], BLUE, size=15)
    return s


def back(t, num):
    """B comes back: the line between C and D, and his own lines."""
    s = Sheet(700, 300)
    steps = []
    side = tables({v: set(w) for v, w in GUESTS.items()}, steps)
    away, without = steps[0]
    assert away == 'B'
    for x, net, name in ((0, without, 'out'), (350, GUESTS, 'back')):
        at = {'A': (x + 80, 96), 'E': (x + 80, 216), 'B': (x + 190, 188), 'D': (x + 274, 96), 'C': (x + 274, 216)}
        s.ring(x + 80, 156, 44, 104, ORANGE, 2)
        s.ring(x + 243, 156, 76, 104, BLUE, 2)
        for a in sorted(net):
            for b in net[a]:
                if a < b:
                    same, new = side[a] == side[b], b not in without.get(a, '')
                    s.line(*at[a], *at[b], ORANGE if same and new else INK if same else '#c9c5bd', 5 if same and new else 3 if same else 1.8)
        for v in sorted(net):
            p = at[v]
            s.dot(*p, BLUE if side[v] else ORANGE, 15, v)
            s.text(p[0] + 12 * (v == 'B'), p[1] + (-22 if v in 'AD' else 34), sum(side[v] == side[w] for w in net[v]), INK, size=18, bold=True)
        if name == 'out':
            s.ring(*at['B'], 15, 15, GREY, 1.5)
            s.text(at['B'][0], at['B'][1] + 6, '?', GREY, size=16)
        s.text(x + 180, 28, t[name], size=16, bold=True)
    s.line(350, 40, 350, 272, '#e4e0d8', 2)
    s.text(180, 288, t['first'].split(':')[0], ORANGE, 'end', 15)
    s.text(190, 288, t['second'].split(':')[0], BLUE, 'start', 15)
    return s


def trim(a, b, r):
    d = hypot(b[0] - a[0], b[1] - a[1])
    u, v = (b[0] - a[0]) / d * r, (b[1] - a[1]) / d * r
    return a[0] + u, a[1] + v, b[0] - u, b[1] - v


def leaf(s, x, y, words, w=40, h=54, edge=INK, width=1.5, fill='#fff'):
    """A card with its value and its suit; (x, y) is the middle."""
    value, suit = words[:-1], words[-1]
    ink = INK if suit in '♣♠' else '#b02a30'
    s.rect(x - w / 2, y - h / 2, w, h, fill, edge, width, 5)
    s.text(x, y - 2, value, ink, size=18, bold=True)
    s.text(x, y + 20, suit, ink, size=20)


def clock(t, num):
    s = Sheet(700, 360)
    values = ('A', *map(str, range(2, 11)), 'J', 'Q', 'K')
    at = {v: p for v, p in zip(values, circle(13, 190, 180, 138).values(), strict=True)}
    way = ('J', 'Q', 'K', 'A', '2', '3', '4')
    assert (card('4♣')[0] - card('J♣')[0]) % 13 == len(way) - 1
    inner = {v: p for v, p in zip(values, circle(13, 190, 180, 94).values(), strict=True)}
    for a, b in zip(way, way[1:], strict=False):
        s.arrow(*trim(inner[a], inner[b], 3), ORANGE, 3)
    for v, p in at.items():
        mark = v in ('J', '4')
        leaf(s, *p, v + '♣', edge=ORANGE if mark else GREY, width=3 if mark else 1.2, fill='#f6d9bd' if v == '4' else '#fff')
    s.text(190, 188, t['steps'], ORANGE, size=18, bold=True)
    s.text(540, 92, t['tells'], size=16, bold=True)
    for k, w in enumerate(('J♣', 'Q♠', '7♦', '2♥')):
        leaf(s, 430 + 74 * k, 160, w, 56, 76)
    s.text(430, 222, t['start'], ORANGE, size=15)
    s.text(578, 222, t['order'], ORANGE, size=15)
    s.line(476, 206, 680, 206, ORANGE, 2)
    s.arrow(376, 238, 352, 198, ORANGE, 2)
    s.text(358, 256, t['hidden'], ORANGE, 'start', 15)
    return s


def wall(t, num):
    s = Sheet(700, 300)
    at = {1: (60, 110), 2: (160, 56), 3: (262, 120), 4: (234, 226), 5: (96, 236), 6: (168, 146)}
    s.rect(24, 36, 272, 232, '#f4ead8', GREY, 1.5, 4)
    s.rect(344, 36, 272, 232, '#d8d3c8', '#8a8478', 3, 2)
    for a, b in sorted(BOARD):
        string(s, at[a], at[b], True)
    there = {n: (x + 320, y) for n, (x, y) in at.items()}
    s.poly([there[n] for n in (1, 2, 3, 4, 5)], SAND, '#a8763e', 4, .9)
    for n in at:
        s.dot(*at[n], INK, 12, n)
        s.dot(*there[n], ORANGE if n == 6 else INK, 12, n)
    s.text(160, 26, t['net'], size=16, bold=True)
    s.text(480, 26, t['wall'], size=16, bold=True)
    s.add(kit.person(('dealer', dict(coat='#4f6257', hair='#8d8a86')), 660, 290, 1.05, -1, 25))
    return s


def draw(lang, t, num):
    for i, f in enumerate((game, full, guests, back, clock, wall)):
        f(t, num).save(f'0{i + 1}', lang, t['titles'][i])


both(draw, TEXT)
