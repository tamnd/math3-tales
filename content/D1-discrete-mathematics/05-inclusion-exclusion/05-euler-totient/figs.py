"""The pictures of 5.5: the ink bottle, twelve labels, strokes that say nothing new, shares of the rest, column seven, 361."""
from fractions import Fraction

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import phi, stays

SORTER = ('edmund', dict(coat='#3c4f63', hair='#8f8a82'))
SKY = '#cfe0f2'

TEXT = {
    'en': dict(
        titles=['Oliver writes labels', 'Twelve labels, before and after', 'The strokes of five divisors', 'Each prime takes its share of the rest', 'The cat in column seven', '361 labels and one narrow column', 'The road from twelve to 361'],
        of='of', by='multiples of', strokes='strokes', rest='left', takes=('2 takes one half', '3 takes one third', '5 takes one fifth'), full='must be written in full', short='can be shortened', seven='column seven',
        letters='letters', ink='ink for 100', road=[('Twelve labels', '1, 5, 7, 11'), ('Too many strokes', '16 out of 12'), ('Only the primes', '12 − 6 − 4 + 2 = 4'), ('The rule of 5.2', '360 − 372 + 120 − 12 = 96'), ('A product', '360 · 1/2 · 2/3 · 4/5'), ('One letter more', '361 · 18/19 = 342')]),
    'vi': dict(
        titles=['Oliver viết nhãn', 'Mười hai nhãn, trước và sau', 'Những nét gạch của năm ước', 'Mỗi số nguyên tố lấy phần của mình', 'Chú mèo ở cột số bảy', '361 nhãn và một cột hẹp', 'Con đường từ 12 đến 361'],
        of='trong', by='bội của', strokes='số nét gạch', rest='còn lại', takes=('2 lấy một nửa', '3 lấy một phần ba', '5 lấy một phần năm'), full='phải viết đủ', short='rút gọn được', seven='cột số bảy',
        letters='lá thư', ink='mực cho 100 nhãn', road=[('Mười hai nhãn', '1, 5, 7, 11'), ('Gạch quá tay', '12 nhãn, 16 nét gạch'), ('Chỉ ước nguyên tố', '12 − 6 − 4 + 2 = 4'), ('Quy tắc mục 5.2', '360 − 372 + 120 − 12 = 96'), ('Một tích', '360 · 1/2 · 2/3 · 4/5'), ('Thêm một lá nữa', '361 · 18/19 = 342')]),
}


def tag(s, x, y, words, fill='#fff', colour=INK, w=100, h=32, bold=False):
    s.poly([(x, y), (x + w - 9, y), (x + w, y + h / 2), (x + w - 9, y + h), (x, y + h)], fill, INK, 1.3)
    s.text(x + w / 2 - 3, y + h / 2 + 6, words, colour, bold=bold, size=15)


def bottle(s, x, y):
    s.path(f'M{x - 9} {y - 46} h18 v10 q14 4 14 14 v22 h-46 v-22 q0 -10 14 -14 z', '#eef4f8', INK, 1.8)
    s.path(f'M{x - 21} {y - 11} h42 v10 h-42 z', BLUE)


def room(t, num):
    s = Sheet(700, 306)
    s.rect(0, 256, 700, 50, '#e9dfcb')
    s.line(560, 0, 560, 26, INK, 2)
    s.poly([(534, 52), (586, 52), (572, 26), (548, 26)], '#d9a441', INK, 1.5)
    s.dot(560, 57, '#fff3c4', 9)
    s.poly([(540, 62), (580, 62), (640, 256), (470, 256)], '#f4dfa3', opacity=.35)
    s.add(kit.person('oliver', 250, 270, 1.05, 1, -20))
    s.rect(280, 184, 200, 12, '#b98a5a', INK)
    for x in (292, 458):
        s.rect(x, 196, 11, 86, '#8c6238', INK, 1.2)
    s.line(293, 172, 312, 144, '#e8e4da', 5)
    s.line(293, 172, 312, 144, INK, 1.5)
    for i in range(7):
        tag(s, 306 + (i % 2) * 4, 176 - i * 7, '', w=78, h=9)
    s.add(kit.cat(436, 184, .85, look=1))
    for i in range(5):
        tag(s, 22 + (i * 47) % 120, 250 + i * 9, '', w=66, h=14)
    s.add(kit.person('alice', 120, 262, 1, 1, 15))
    s.add(kit.person(SORTER, 610, 282, 1.05, -1, 36))
    bottle(s, 560, 160)
    tag(s, 34, 22, f"7 {t['of']} 360", SKY, w=130, h=36, bold=True)
    tag(s, 186, 22, f"90 {t['of']} 360", w=130, h=36, bold=True)
    s.arrow(324, 40, 350, 40, INK, 2)
    tag(s, 358, 22, f"1 {t['of']} 4", SAND, w=106, h=36, bold=True)
    return s


def dozen(t, num):
    s = Sheet(700, 236)
    for k in range(1, 13):
        x, y = 16 + ((k - 1) % 6) * 114, 12 + ((k - 1) // 6) * 114
        q, long = Fraction(k, 12), k in stays(12)
        tag(s, x, y, f"{k} {t['of']} 12", BLUE if long else '#fff', '#fff' if long else INK, bold=long)
        if not long:
            s.arrow(x + 47, y + 35, x + 47, y + 58, GREY, 2, head=9)
            tag(s, x, y + 62, f"{q.numerator} {t['of']} {q.denominator}", SAND)
    return s


def strokes(t, num):
    s = Sheet(700, 276)
    for k in range(1, 13):
        s.text(170 + (k - 1) * 44, 26, k, BLUE if k in stays(12) else INK, bold=True)
    for i, d in enumerate((2, 3, 4, 6, 12)):
        y, prime = 38 + i * 36, d in (2, 3)
        s.text(136, y + 22, f"{t['by']} {d}", INK if prime else GREY, 'end', 15, bold=prime)
        for k in range(1, 13):
            x = 150 + (k - 1) * 44
            s.rect(x, y, 40, 32, '#fff', PALE, 1.2)
            if k % d == 0:
                s.line(x + 8, y + 26, x + 32, y + 6, ORANGE if prime else GREY, 4 if prime else 2.5, '' if prime else '5 4')
    s.line(20, 224, 680, 224, INK, 1.2)
    s.text(136, 250, t['strokes'], at='end', size=15, bold=True)
    for k in range(1, 13):
        n = sum(k % d == 0 for d in (2, 3, 4, 6, 12))
        s.text(170 + (k - 1) * 44, 250, n, BLUE if not n else INK, bold=True)
    return s


def shares(t, num):
    s, u, row = Sheet(700, 268), 640 / 360, ((360, 180), (180, 120), (120, 96))
    s.rect(24, 12, 360 * u, 34, SKY, INK, 1.4)
    s.text(24 + 180 * u, 35, '360', bold=True)
    for i, ((before, after), words) in enumerate(zip(row, t['takes'], strict=True)):
        y = 74 + i * 66
        s.rect(24, y, after * u, 34, BLUE if i == 2 else SKY, INK, 1.4)
        s.text(24 + after * u / 2, y + 23, after, '#fff' if i == 2 else INK, bold=True, size=20 if i == 2 else 16)
        s.rect(24 + after * u, y, (before - after) * u, 34, '#f6dcc0', ORANGE, 1.4)
        s.text(24 + (before + after) * u / 2, y + 23, f'− {before - after}', bold=True, size=15)
        s.text(24 + before * u + 12 if i else 24 + after * u, y + 23 if i else y - 10, words, at='start', size=15)
        s.line(24 + before * u, y - 28 if i == 0 else y - 32, 24 + before * u, y, GREY, 1.2, '4 4')
    return s


def cat_walk(t, num):
    s, w, h = Sheet(700, 326), 21.4, 22
    for c in range(30):
        s.text(50 + c * w + w / 2, 18, c + 1, BLUE if c + 1 in stays(30) else GREY, bold=c + 1 in stays(30), size=14)
    for r in range(12):
        s.text(42, 26 + r * h + 16, 30 * r + 1, GREY, 'end', 14)
        for c in range(30):
            s.rect(50 + c * w, 26 + r * h, w - 1.5, h - 1.5, BLUE if c + 1 in stays(30) else '#f1ede3', opacity=.45 if c == 6 else 1)
        s.add(kit.paw(50 + 6 * w + w / 2 - .7 + (-3 if r % 2 else 3), 26 + r * h + h / 2, .95))
    s.rect(50, 302, 16, 16, BLUE)
    s.text(74, 315, t['full'] + ': 96', at='start', size=15)
    s.rect(296, 302, 16, 16, '#f1ede3', GREY, 1)
    s.text(320, 315, t['short'] + ': 264', at='start', size=15)
    s.rect(530, 299, 21, 21, BLUE, opacity=.45)
    s.add(kit.paw(540.5, 309.5, .95))
    s.text(560, 315, t['seven'], at='start', size=15)
    return s


def square(t, num):
    s = Sheet(700, 306)
    for i in range(361):
        r, c = divmod(i, 19)
        s.rect(14 + c * 14.6, 14 + r * 14.6, 13, 13, ORANGE if c == 18 else BLUE)
    for y, colour, words in ((34, BLUE, f"{t['full']}: 342"), (64, ORANGE, f"{t['short']}: 19")):
        s.rect(320, y - 14, 16, 16, colour)
        s.text(346, y, words, at='start', size=15)
    x0, u = 320, .98
    for y, n in ((130, 360), (200, 361)):
        s.text(x0, y - 8, f"{n} {t['letters']}", at='start', size=15)
        s.bar(x0, y, phi(n) * u, 28, BLUE)
        s.text(x0 + phi(n) * u - 8, y + 20, phi(n), '#fff', 'end', bold=True)
    s.line(x0 + 100 * u, 112, x0 + 100 * u, 246, INK, 2, '6 4')
    s.text(x0 + 100 * u, 266, t['ink'], size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((room, dozen, strokes, shares, cat_walk, square, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


assert phi(360) == 96 and phi(361) == 342
both(draw, TEXT)
