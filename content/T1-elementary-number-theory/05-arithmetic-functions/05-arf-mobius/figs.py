"""The eight pictures of T1 5.5: the paw on page 6, the dishonest strings, the bags of 30 in pairs, the lamps, a ring cut open, nine rings, a hundred stamps, the road."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import HONEST, RINGS, SAMPLE, STAMPS, mu, primes_in

GREEN = '#2f8462'
PURPLE = '#7b3fa0'
PRIME = {2: BLUE, 3: ORANGE, 5: GREEN}
BEAD = (BLUE, ORANGE)
TEXT = {
    'en': dict(
        page='page', eight='a string of 3, twice: 8', four='a string of 2, three times: 4', both='in both: 2', sum='8 + 4 − 2 = 10 dishonest strings',
        without='without the 2', withit='with the 2', by2='multiples of 2', by3='multiples of 3',
        plus='plus', minus='minus', none='nothing',
        road=[('A paw on page 6', '64 strings, some honest'), ('Taken away twice', '64 − 8 − 4 + 2'), ('Bags in pairs', 'the stamps cancel'), ('Möbius inversion', 'from sums to the book'), ('Strangers', '12 − 6 − 4 + 2 = 4'), ('Rings', '54 ÷ 6 = 9')],
        titles=['An open book with purple paws on page 6, and the cat beside the ink pad', 'The dishonest strings with six beads in two overlapping rings', 'The eight bags of 30 in four pairs with opposite stamps', 'Twelve lamps, with the multiples of 2 and of 3 switched off',
                'A ring of six beads and the six strings that one can cut from it', 'The nine primitive rings with six beads in two colours', 'The stamps of the numbers 1 to 100 in ten rows', 'The steps of the tale']),
    'vi': dict(
        page='trang', eight='chuỗi 3 hạt, hai lần: 8', four='chuỗi 2 hạt, ba lần: 4', both='ở cả hai: 2', sum='8 + 4 − 2 = 10 chuỗi không thật',
        without='không có khối 2', withit='có khối 2', by2='bội của 2', by3='bội của 3',
        plus='cộng', minus='trừ', none='không gì cả',
        road=[('Dấu chân ở trang 6', '64 chuỗi, mấy chuỗi thật?'), ('Bớt hai lần', '64 − 8 − 4 + 2'), ('Túi đứng thành cặp', 'các con dấu khử nhau'), ('Nghịch đảo Möbius', 'từ tổng về quyển sổ cũ'), ('Các số lạ', '12 − 6 − 4 + 2 = 4'), ('Những chiếc vòng', '54 : 6 = 9')],
        titles=['Quyển sổ mở có dấu chân tím ở trang 6, con mèo ngồi cạnh hộp mực dấu', 'Các chuỗi sáu hạt không thật nằm trong hai vòng giao nhau', 'Tám túi của 30 xếp thành bốn cặp mang con dấu trái nhau', 'Mười hai ngọn đèn, các bội của 2 và của 3 đã tắt',
                'Một chiếc vòng sáu hạt và sáu chuỗi cắt ra từ vòng ấy', 'Chín vòng nguyên thủy sáu hạt với hai màu', 'Con dấu của các số từ 1 đến 100 trong mười hàng', 'Các chặng của câu chuyện']),
}


def bead(s, x, y, c, r=9):
    """Blue beads are round and orange ones are square, so that one can tell them apart without the colour."""
    if c:
        s.rect(x - r + 1, y - r + 1, 2 * r - 2, 2 * r - 2, BEAD[c], INK, 1.2, r=2)
    else:
        s.dot(x, y, INK, r + .6)
        s.dot(x, y, BEAD[c], r - .6)


def thread(s, x, y, beads, r=9, gap=22):
    s.line(x - 14, y, x + gap * (len(beads) - 1) + 14, y, GREY, 1.6)
    for i, c in enumerate(beads):
        bead(s, x + gap * i, y, c, r)


def stamp(s, x, y, v, r=15):
    colour = {1: BLUE, -1: ORANGE, 0: '#a8a8a8'}[v]
    s.dot(x, y, colour, r)
    if v:
        s.line(x - r * .5, y, x + r * .5, y, '#fff', r / 5)
    if v == 1:
        s.line(x, y - r * .5, x, y + r * .5, '#fff', r / 5)


def book(t, num):
    s = Sheet(700, 290)
    s.rect(0, 238, 700, 52, '#c99a68')
    s.path('M40 40q110 -26 215 0v196q-105 -24 -215 0z', '#fffaf0', INK, 2)
    s.path('M255 40q105 -26 215 0v196q-110 -24 -215 0z', '#fffaf0', INK, 2)
    for i, n in enumerate((1, 2, 3, 4, 5)):
        y = 70 + 32 * i
        s.text(78, y, f"{t['page']} {n}", GREY, 'start', 15)
        s.text(206, y, HONEST[n], bold=True, size=18)
    s.text(290, 70, f"{t['page']} 6", GREY, 'start', 15)
    for x, y, k in ((362, 132, 3.6), (424, 92, 1.7), (300, 196, 1.7), (446, 178, 1.7), (52, 214, 1.5)):
        s.add(kit.paw(x, y, k, PURPLE))
    s.rect(500, 216, 82, 26, '#4a4a4a', INK, 1.5, r=4)
    s.rect(506, 211, 70, 9, PURPLE, INK, 1, r=3)
    s.add(kit.paw(484, 254, 1.5, PURPLE) + kit.paw(604, 258, 1.5, PURPLE))
    s.add(kit.cat(642, 262, 1.7, look=-1))
    return s


def venn(t, num):
    s = Sheet(700, 326)
    s.add(f'<ellipse cx="246" cy="172" rx="230" ry="124" fill="{BLUE}" fill-opacity=".1" stroke="{BLUE}" stroke-width="2.5"/>')
    s.add(f'<ellipse cx="478" cy="172" rx="206" ry="124" fill="{ORANGE}" fill-opacity=".1" stroke="{ORANGE}" stroke-width="2.5" stroke-dasharray="9 5"/>')
    three = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1) if len({a, b, c}) > 1]
    for i, w in enumerate(three):
        thread(s, 92, 102 + 28 * i, w * 2, 8, 20)
    for i, w in enumerate(((0, 1), (1, 0))):
        thread(s, 524, 152 + 40 * i, w * 3, 8, 20)
    for i in (0, 1):
        thread(s, 316, 152 + 40 * i, (i,) * 6, 8, 20)
    s.text(200, 32, t['eight'], '#1f4f8f', bold=True)
    s.text(530, 32, t['four'], '#a85a00', bold=True)
    s.text(366, 232, t['both'], bold=True, size=15)
    s.text(350, 318, t['sum'], bold=True)
    return s


def pairs(t, num):
    s = Sheet(700, 290)
    s.text(150, 84, t['without'], at='end', bold=True)
    s.text(150, 208, t['withit'], at='end', bold=True)
    for i, d in enumerate((1, 3, 5, 15)):
        x = 180 + 130 * i
        for y, n in ((24, d), (148, 2 * d)):
            s.path(f'M{x + 8} {y + 22}q46 -22 92 0l8 62q-54 14 -108 0z', '#efe0c4', '#7a4a2b', 2)
            blocks = primes_in(n)
            for k, p in enumerate(blocks):
                bx = x + 54 - 13 * len(blocks) + 26 * k
                s.rect(bx + 1, y + 32, 24, 24, PRIME[p], INK, 1, r=4)
                s.text(bx + 13, y + 50, p, '#fff', size=15, bold=True)
            s.text(x + 34, y + 79, n, bold=True)
            stamp(s, x + 86, y + 74, mu(n), 14)
        s.arrow(x + 54, 116, x + 54, 150, GREY, 2)
        s.text(x + 72, 138, '· 2', GREY, 'start', 15)
    for i, (v, name) in enumerate(((1, 'plus'), (-1, 'minus'))):
        stamp(s, 270 + 130 * i, 268, v, 12)
        s.text(290 + 130 * i, 273, t[name], at='start', size=15)
    return s


def lamps(t, num):
    s = Sheet(700, 206)
    for n in range(1, 13):
        x = 160 + 44 * (n - 1)
        lit = n % 2 and n % 3
        if lit:
            s.dot(x, 40, '#ffe39a', 21)
        s.dot(x, 40, '#c25a00' if lit else '#cfcfcf', 15)
        s.text(x, 45, n, '#fff' if lit else INK, size=14, bold=True)
        for y, p, c in ((96, 2, BLUE), (136, 3, ORANGE)):
            if n % p:
                s.dot(x, y, PALE, 3)
            else:
                s.rect(x - 15, y - 13, 30, 26, c, None, opacity=.25, r=4)
                s.line(x - 8, y - 7, x + 8, y + 7, c, 3)
                s.line(x - 8, y + 7, x + 8, y - 7, c, 3)
    s.text(130, 101, t['by2'], '#1f4f8f', 'end', 15, True)
    s.text(130, 141, t['by3'], '#a85a00', 'end', 15, True)
    for x in (160 + 44 * 5, 160 + 44 * 11):
        s.rect(x - 20, 77, 40, 78, 'none', INK, 2, r=6)
    s.text(402, 190, '12 − 6 − 4 + 2 = 4', bold=True, size=18)
    return s


def ring(s, x, y, beads, R, r=9):
    s.ring(x, y, R, colour=GREY, width=1.6, dash='')
    n = len(beads)
    for i, c in enumerate(beads):
        a = -pi / 2 + 2 * pi * i / n
        bead(s, x + R * cos(a), y + R * sin(a), c, r)


def cut(t, num):
    s = Sheet(700, 290)
    x, y, R = 170, 146, 78
    ring(s, x, y, SAMPLE, R, 14)
    for k in range(6):
        a = -pi / 2 + 2 * pi * (k - .5) / 6
        s.line(x + (R - 15) * cos(a), y + (R - 15) * sin(a), x + (R + 17) * cos(a), y + (R + 17) * sin(a), INK, 2, '4 4')
        s.text(x + (R + 32) * cos(a), y + (R + 32) * sin(a) + 5, k + 1, bold=True, size=15)
        yy = 48 + 41 * k
        s.text(400, yy + 6, k + 1, bold=True, size=15)
        s.arrow(414, yy, 440, yy, GREY, 2)
        thread(s, 466, yy, SAMPLE[k:] + SAMPLE[:k], 12, 34)
    return s


def nine(t, num):
    s = Sheet(700, 250)
    for i, w in enumerate(RINGS):
        ring(s, 82 + 134 * (i % 5) + (67 if i > 4 else 0), 66 + 118 * (i // 5), w, 40, 10)
    return s


def hundred(t, num):
    s = Sheet(700, 366)
    for i, v in enumerate(STAMPS):
        x, y = 196 + 34 * (i % 10), 40 + 33 * (i // 10)
        stamp(s, x, y, v, 13)
    for k in range(10):
        s.text(166, 45 + 33 * k, 10 * k + 1, GREY, 'end', 14)
        s.text(196 + 34 * k, 18, f'+{k}' if k else '+0', GREY, size=14)
    for i, (v, name) in enumerate(((1, 'plus'), (-1, 'minus'), (0, 'none'))):
        stamp(s, 566, 130 + 40 * i, v, 13)
        s.text(590, 135 + 40 * i, f'{t[name]}: {STAMPS.count(v)}', at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((book, venn, pairs, lamps, cut, nine, hundred, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
