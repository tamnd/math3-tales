"""The pictures of 5.3: the dark table, the small cases, the share that swings and comes to rest, the digits, the gap at three."""
from itertools import permutations
from math import e

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ORDERS, WRONG, none_right, right, share

SORTER = ('edmund', dict(coat='#3c4f63', hair='#8f8a82'))

TEXT = {
    'en': dict(
        titles=['Ten closed envelopes', 'Two letters and three letters', 'The 24 ways for four letters', 'The share for one to ten letters', 'The digits agree one after another', 'The gap at three', 'The road to one divided by e'],
        two='two letters', three='three letters', own='in its own envelope', other='in another envelope', letters='letters', share='share of the ways with every letter wrong',
        one='1 divided by e', ways='ways', right='right letters', none='one letter alone cannot be wrong',
        road=[('Small cases', '0, 1, 2, 9'), ('Right is a fault', '24 − 24 + 12 − 4 + 1'), ('Any number', 'share 1 − 1 + 1/2 − 1/6'), ('Small steps', '10 is like 10,000'), ('The neighbour', '1/e, never reached'), ('One right, two right', '8 and 6')]),
    'vi': dict(
        titles=['Mười phong bì đã dán', 'Hai lá thư và ba lá thư', '24 cách với bốn lá thư', 'Tỉ lệ khi có từ một đến mười lá thư', 'Các chữ số khớp dần', 'Khoảng trống ở số ba', 'Con đường đến một phần e'],
        two='hai lá thư', three='ba lá thư', own='đúng phong bì', other='sai phong bì', letters='số lá thư', share='tỉ lệ các cách mà lá nào cũng sai chỗ',
        one='1 chia cho e', ways='số cách', right='số lá đúng chỗ', none='không thể chỉ sai một lá',
        road=[('Vài lá thư', '0, 1, 2, 9'), ('Đúng chỗ là lỗi', '24 − 24 + 12 − 4 + 1'), ('Với n lá thư', 'tỉ lệ 1 − 1 + 1/2 − 1/6'), ('Bước nhỏ dần', '10 cũng như 10 000'), ('Hàng xóm sát vách', '1/e, không bao giờ tới'), ('Đúng một, đúng hai', '8 và 6')]),
}


def closed(s, x, y, w=54, h=34):
    s.rect(x - w / 2, y - h / 2, w, h, SAND, INK, 1.4)
    s.poly([(x - w / 2, y - h / 2), (x, y + 3), (x + w / 2, y - h / 2)], stroke=INK, width=1.2, closed=False)
    s.dot(x, y + 3, ORANGE, 4)


def way(s, x, y, p, w=30, h=30):
    """One way to fill the envelopes: a box for each envelope, and in it the number of its letter."""
    for i, v in enumerate(p):
        s.rect(x + i * w, y, w - 3, h, ORANGE if v == i + 1 else '#fff', INK, 1.2, r=3)
        s.text(x + i * w + (w - 3) / 2, y + h / 2 + 6, v, '#fff' if v == i + 1 else INK, bold=True, size=16)


def room(t, num):
    s = Sheet(700, 344)
    s.rect(0, 0, 700, 344, '#3d4657')
    s.rect(0, 292, 700, 52, '#59606f')
    # the light of the lamp
    s.poly([(350, 60), (30, 344), (670, 344)], '#f4dfa3', opacity=.32)
    s.line(350, 0, 350, 34, '#e8e4da', 2)
    s.poly([(326, 58), (374, 58), (360, 34), (340, 34)], '#d9a441', INK, 1.5)
    s.dot(350, 62, '#fff3c4', 8)
    s.add(kit.person(SORTER, 350, 268, .95, 1, 20))
    s.rect(170, 212, 360, 14, '#a9794b', INK)
    for x in (186, 502):
        s.rect(x, 226, 12, 92, '#8c6238', INK, 1.2)
    s.rect(170, 212, 360, 72, '#b98a5a', INK)
    for i in range(10):
        closed(s, 218 + (i % 5) * 66, 231 + (i // 5) * 36, 52, 28)
    s.add(kit.person('oliver', 100, 322, .95, 1, 35), kit.person('alice', 602, 322, .95, -1, 10))
    s.add(kit.cat(470, 330, .8, c='#14161c', look=-1))
    return s


def small(t, num):
    s = Sheet(700, 216)
    for x, n, words in ((30, 2, t['two']), (230, 3, t['three'])):
        s.text(x, 28, words, at='start', bold=True)
        for i, p in enumerate(permutations(range(1, n + 1))):
            way(s, x + (i % 3) * 150 if n == 3 else x, 46 + (i // 3 if n == 3 else i) * 60, p, 40, 38)
    s.rect(30, 178, 22, 22, ORANGE, INK, 1.2, r=3)
    s.text(60, 195, t['own'], at='start', size=15)
    s.rect(330, 178, 22, 22, '#fff', INK, 1.2, r=3)
    s.text(360, 195, t['other'], at='start', size=15)
    return s


def four(t, num):
    s = Sheet(700, 226)
    for i, p in enumerate(ORDERS):
        x, y = 16 + (i % 6) * 114, 14 + (i // 6) * 52
        if p in WRONG:
            s.rect(x - 6, y - 6, 109, 42, '#e3ecf7', BLUE, 3, r=6)
        way(s, x, y, p, 25, 30)
    return s


def swing(t, num):
    s = Sheet(700, 330)
    at = lambda n, v: (72 + (n - 1) * 66, 282 - v * 430)
    for v in (0, .1, .2, .3, .4, .5):
        x, y = at(1, v)
        s.line(56, y, 680, y, PALE, 1)
        s.text(48, y + 5, num(v, 1), GREY, 'end', 14)
    points = [at(n, float(share(n))) for n in range(1, 11)]
    for a, b in zip(points, points[1:], strict=False):
        s.line(*a, *b, BLUE if b[1] < a[1] else ORANGE, 3)
    for n, (x, y) in enumerate(points, 1):
        s.dot(x, y, INK, 6)
        s.text(x, 306, n, size=15)
        if n > 1:
            up = n % 2 == 0
            s.text(x, y - 14 if up else y + 25, num(float(share(n)), 4 if n > 2 else 1), bold=True, size=15)
    s.text(680, 326, t['letters'], at='end', size=15)
    s.text(56, 24, t['share'], at='start', size=15)
    return s


def digits(t, num):
    s = Sheet(700, 300)
    aim = f'{1 / e:.8f}'
    s.text(150, 24, t['letters'], at='end', size=15)
    for i, n in enumerate((5, 6, 7, 8, 9, 10, None)):
        y, v = 36 + i * 36 + (8 if n is None else 0), f'{float(share(n)):.8f}' if n else aim
        s.text(150, y + 21, n or t['one'], at='end', bold=n is None, size=16)
        same = True
        for k, sign in enumerate(v):
            same = same and sign == aim[k]
            x = 176 + k * 48
            if k == 1:
                s.text(x + 21, y + 22, num(.5, 1)[1], bold=True, size=20)
                continue
            s.rect(x, y, 42, 30, (ORANGE if n is None else BLUE) if same else '#fff', None if same else PALE, 1.2, r=3)
            s.text(x + 21, y + 21, sign, '#fff' if same else GREY, bold=same, size=16)
    return s


def gap(t, num):
    s = Sheet(700, 262)
    count = [sum(right(p) == k for p in ORDERS) for k in range(5)]
    for k, n in enumerate(count):
        x = 120 + k * 122
        for i in range(n):
            s.rect(x - 26, 200 - i * 18, 52, 15, BLUE if k == 0 else ORANGE, opacity=.85, r=2)
        s.text(x, 200 - n * 18 + 8, n, bold=True, size=18)
        s.text(x, 240, k, size=16)
    s.ring(120 + 3 * 122, 202, 24, 16, GREY, 1.5, '5 4')
    s.line(120 + 3 * 122, 170, 120 + 3 * 122, 184, GREY, 1.5)
    s.line(70, 220, 660, 220, INK, 1.5)
    s.text(660, 258, t['right'], at='end', size=15)
    s.text(400, 160, t['none'], GREY, 'start', 15, italic=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((room, small, four, swing, digits, gap, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


assert none_right(4) == len(WRONG) == 9
both(draw, TEXT)
