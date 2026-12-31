"""The pictures of the workshop of D1 14, drawn from the plans and throws in sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, SAND, Sheet, both
from sums import RED, THROW, TOWEL, lines, trios

COLOUR = '#c2362b'
TEXT = {
    'en': dict(
        guests='{} guests, {} lines', stripes='the stripes of the towel', no='not allowed', trios='{} trios', side={'H': 'heads', 'T': 'tails'},
        titles=['Three plans that are still empty, for five, six and seven guests', 'A tea towel with nine stripes and forks on the stripes 1, 2 and 4',
                'Fifteen throws of a coin and the plan that they give', 'Plans for five, six and seven guests with 0, 2 and 4 trios']),
    'vi': dict(
        guests='{} vị khách, {} nét', stripes='các sọc của tấm khăn', no='không được', trios='{} bộ ba', side={'H': 'ngửa', 'T': 'sấp'},
        titles=['Ba sơ đồ còn trống, cho năm, sáu và bảy vị khách', 'Tấm khăn lau bát có chín sọc, dĩa nằm ở các sọc 1, 2 và 4',
                'Mười lăm lần tung đồng xu và sơ đồ thu được', 'Các sơ đồ cho năm, sáu và bảy vị khách với 0, 2 và 4 bộ ba']),
}


def plan(s, n, cx, cy, r, red=None, tint=True):
    """A plan of n guests. red is the list of the red lines; without it all lines are grey."""
    at = {c: (cx + r * sin(2 * pi * i / n), cy - r * cos(2 * pi * i / n)) for i, c in enumerate('ABCDEFG'[:n])}
    if red is not None and tint:
        for t, c in trios(red, n):
            s.poly([at[g] for g in t], fill=COLOUR if c == 'r' else BLUE, opacity=.14)
    for a, b in lines(n):
        if red is None:
            s.line(*at[a], *at[b], GREY, 1.8)
        else:
            s.line(*at[a], *at[b], *((COLOUR, 2.8, '') if a + b in red else (BLUE, 2.4, '7 6')))
    for g, p in at.items():
        s.dot(*p, INK, 13, g)


def three(t, words, done):
    s = Sheet(700, 270)
    for n, cx in ((5, 120), (6, 350), (7, 580)):
        plan(s, n, cx, 122, 88, RED[n].split() if done else None)
        s.text(cx, 254, words(n), bold=True)
    return s


def fork(s, x, y):
    s.path(f'M{x} {y + 62} v-40 M{x - 8} {y - 6} v16 q0 12 8 12 q8 0 8 -12 v-16 M{x} {y - 6} v28', stroke=INK, width=3.2, extra=' stroke-linecap="round"')


def towel(t):
    s = Sheet(700, 208)
    for n in range(1, 10):
        x = 38 + 70 * (n - 1)
        s.rect(x, 20, 64, 112, SAND if n % 2 else '#fff', GREY, 1.2)
        s.text(x + 32, 154, n, bold=True)
        if n in TOWEL['first']:
            fork(s, x + 32, 44)
    x = 38 + 70 * 2 + 32
    s.line(x - 14, 62, x + 14, 90, COLOUR, 3.5)
    s.line(x - 14, 90, x + 14, 62, COLOUR, 3.5)
    s.text(x, 178, t['no'], COLOUR, bold=True, size=15)
    s.text(490, 188, t['stripes'], size=15)
    return s


def throws(t):
    s = Sheet(700, 330)
    red = [p for p, side in zip(lines(6), THROW, strict=True) if side == 'H']
    for i, (p, side) in enumerate(zip(lines(6), THROW, strict=True)):
        x, y = 34 + 118 * (i // 5), 58 + 48 * (i % 5)
        c, dash = (COLOUR, '') if side == 'H' else (BLUE, '7 6')
        s.text(x, y, p, at='start', bold=True)
        s.text(x + 34, y, t['side'][side], c, at='start', size=15)
        s.line(x, y + 11, x + 74, y + 11, c, 3, dash)
    plan(s, 6, 530, 166, 118, red)
    s.text(530, 318, t['trios'].format(len(trios(red, 6))), bold=True)
    return s


def draw(lang, t, num):
    empty = three(t, lambda n: t['guests'].format(n, n * (n - 1) // 2), False)
    best = three(t, lambda n: t['trios'].format(len(trios(RED[n].split(), n))), True)
    for i, s in enumerate((empty, towel(t), throws(t), best)):
        s.save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
