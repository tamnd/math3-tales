"""The seven pictures of T1 12.4: the wall, the sixth year, the rhythm of the guests, the faces of year 11, the shares, the chart and the road."""
from math import log2

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ELEVEN, GUESTS, NEW, RHYTHM, SHARE, first_year, primes_of

TEXT = {
    'en': dict(
        year='year', new='The new one', guests='guests', first='first visit', again='comes again', none='no large dot in year 6', guest='guest',
        cand='one more than a multiple of 11', prime='prime', divides='divides 2,047', no='does not divide 2,047', notprime='not a prime',
        old='share of an earlier year', own='share of the year', oldguest='an old guest again', ownold='its share, an old guest', face='a new face',
        share='share of the year', large='largest prime factor of n', scale='doublings', equal='equal',
        road=[('An empty frame', '63 brings nobody new'), ('Each has a rhythm', 'the order of 2'), ('Divide out the old', 'the share of the year'),
              ('Who can slip in', 'one old guest, once'), ('The share is larger', 'except in year 6'), ('A law with a hole', 'use it, name the hole')],
        titles=['Four portraits with the numbers 3, 7, 5 and 31 and an empty frame for year 6, with an old man holding a hammer',
                'The guests 7, 3 and 3 stand before a frame in which a cat sits',
                'Rows of dots for the guests 3, 7, 5, 31, 127 and 17 over the years 1 to 20. The first dot of each row is large',
                'The numbers 12, 23, 34, 45, 56, 67, 78 and 89. The primes are 23, 67 and 89, and 23 and 89 divide 2,047',
                'Blocks: 63 is 3 times 7 times 3, 1,023 is 3 times 31 times 11, 4,095 is 3 times 7 times 5 times 3 times 13',
                'Bars for the shares of the years 2 to 30 and dots for the largest prime factors. Bar and dot are equal only in year 6',
                'Six steps from the empty frame to the law with one hole']),
    'vi': dict(
        year='năm', new='Người mới', guests='khách', first='đến lần đầu', again='trở lại', none='năm 6 không có chấm to', guest='khách',
        cand='hơn một bội của 11 đúng 1', prime='số nguyên tố', divides='là ước của 2047', no='không là ước của 2047', notprime='không là số nguyên tố',
        old='phần của năm trước', own='phần riêng của năm', oldguest='lại là khách cũ', ownold='phần riêng, khách cũ', face='gương mặt mới',
        share='phần riêng của năm', large='ước nguyên tố lớn nhất của n', scale='số lần gấp đôi', equal='bằng nhau',
        road=[('Khung tranh trống', '63 không có ai mới'), ('Ai cũng có nhịp', 'cấp của 2'), ('Chia bỏ khách cũ', 'phần riêng của năm'),
              ('Ai lọt vào được', 'một khách cũ, một lần'), ('Phần riêng lớn hơn', 'trừ năm thứ sáu'), ('Có một ngoại lệ', 'nhớ nêu khi dùng')],
        titles=['Bốn bức chân dung mang số 3, 7, 5, 31 và một khung trống cho năm 6, cạnh ông già cầm búa',
                'Ba vị khách 7, 3 và 3 đứng trước khung tranh có con mèo ngồi bên trong',
                'Các hàng chấm của khách 3, 7, 5, 31, 127 và 17 qua các năm 1 đến 20. Chấm đầu mỗi hàng được vẽ to',
                'Các số 12, 23, 34, 45, 56, 67, 78, 89. Số nguyên tố là 23, 67, 89, trong đó 23 và 89 là ước của 2047',
                'Các khối: 63 là 3 nhân 7 nhân 3, 1023 là 3 nhân 31 nhân 11, 4095 là 3 nhân 7 nhân 5 nhân 3 nhân 13',
                'Các cột cho phần riêng của năm 2 đến năm 30 và các chấm cho ước nguyên tố lớn nhất. Chỉ ở năm 6 cột và chấm cao bằng nhau',
                'Sáu bước từ khung tranh trống đến quy luật có một ngoại lệ']),
}
COLOUR = {3: '#e7b75f', 7: '#8fb7d9', 5: '#c9a7cf', 31: '#a9c98f'}


def face(s, x, y, r, n, hat=''):
    """A round face with the number of the guest under it; a hat of another colour for a second visit."""
    s.dot(x, y, INK, r)
    s.dot(x, y, COLOUR[n], r - 1.5)
    for d in (-.35, .35):
        s.dot(x + d * r, y - .1 * r, INK, 2.4)
    s.path(f'M{x - .4 * r} {y + .35 * r}Q{x} {y + .7 * r} {x + .4 * r} {y + .35 * r}', 'none', INK, 2)
    if hat:
        s.path(f'M{x - r * 1.1} {y - .62 * r}H{x + r * 1.1}M{x - .6 * r} {y - .62 * r}V{y - 1.5 * r}H{x + .6 * r}V{y - .62 * r}Z', fill=hat, stroke=INK, width=2)


def frame(s, x, y, w=84, h=100):
    s.rect(x, y, w, h, '#c79a2b', INK, 1.5, r=3)
    s.rect(x + 7, y + 7, w - 14, h - 14, '#fff', INK, 1.2)


def wall(t, num):
    s = Sheet(700, 292)
    s.rect(0, 0, 700, 262, SAND)
    s.rect(0, 262, 700, 22, '#c9a36f')
    for i, n in enumerate((2, 3, 4, 5)):
        x = 20 + i * 100
        frame(s, x, 40)
        face(s, x + 42, 84, 24, NEW[n][0])
        s.text(x + 42, 128, NEW[n][0], bold=True, size=17)
        s.text(x + 42, 162, f"{t['year']} {n}", size=15)
    frame(s, 440, 40)
    s.line(482, 26, 482, 40, INK, 3)
    a, b = t['new'].rsplit(' ', 1)
    s.text(482, 84, a, size=15, italic=True)
    s.text(482, 104, b, size=15, italic=True)
    s.text(482, 162, f"{t['year']} 6", size=15)
    s.add(kit.person(('bernard', dict(h=132, coat='#5b7a4a', hair='#e4e0d6')), 610, 262, 1.35, -1, 38))
    s.line(548, 124, 566, 98, '#7a4a2b', 5)
    s.rect(536, 84, 34, 15, GREY, INK, 1.2, r=2)
    s.add(kit.cat(200, 262, .8))
    return s


def sixth(t, num):
    s = Sheet(700, 232)
    s.rect(0, 206, 700, 18, '#c9a36f')
    for x, n, hat in ((90, 7, ''), (210, 3, '#7a4a2b'), (330, 3, BLUE)):
        s.path(f'M{x - 30} 206L{x - 16} 124H{x + 16}L{x + 30} 206Z', fill=COLOUR[n], stroke=INK, width=1.5)
        face(s, x, 98, 30, n, hat)
        s.text(x, 180, n, bold=True, size=24)
    frame(s, 470, 24, 130, 140)
    s.add(kit.cat(535, 152, 1.6, look=-1))
    s.text(535, 188, f"{t['year']} 6", size=16)
    return s


def rhythm(t, num):
    s, x0, u, top = Sheet(700, 318), 90, 29.5, 44
    s.rect(x0 + 5 * u - 13, 12, 26, 252, SAND, INK, 1.2, r=5)
    s.text(16, 32, t['guest'], at='start', size=15)
    for n in range(1, 21):
        s.text(x0 + (n - 1) * u, 32, n, INK if n == 6 else GREY, size=14, bold=n == 6)
    for i, p in enumerate(RHYTHM):
        y, d = top + 24 + i * 34, first_year(p)
        s.text(58, y + 6, p, at='end', bold=True, size=17)
        for n in range(1, 21):
            x = x0 + (n - 1) * u
            if n % d:
                s.dot(x, y, PALE, 3)
            else:
                s.dot(x, y, ORANGE if n == d else BLUE, 10 if n == d else 5.5)
    s.dot(100, 292, ORANGE, 10)
    s.text(118, 297, t['first'], at='start', size=15)
    s.dot(270, 292, BLUE, 5.5)
    s.text(284, 297, t['again'], at='start', size=15)
    s.text(690, 297, t['none'], at='end', size=15, bold=True)
    s.text(690, 14, t['year'] + ' n', GREY, at='end', size=14)
    return s


def eleven(t, num):
    s, w = Sheet(700, 212), 80
    for i, v in enumerate(ELEVEN):
        x, prime, good = 30 + i * w, primes_of(v) == [v], v in GUESTS[11]
        s.cell(x, 42, 66, 46, v, ORANGE if good else BLUE if prime else GREY, .5 if good else .22 if prime else .08, INK if prime else GREY, bold=prime)
        s.text(x + 33, 110, f'{v // 11} · 11 + 1', GREY, size=14)
    s.text(350, 26, t['cand'], size=16)
    for x, y, colour, opacity, words in ((30, 142, ORANGE, .5, f"{t['prime']}, {t['divides']}"), (30, 174, BLUE, .22, f"{t['prime']}, {t['no']}"), (410, 142, GREY, .08, t['notprime'])):
        s.rect(x, y, 24, 20, colour, r=4, opacity=opacity)
        s.text(x + 34, y + 15, words, at='start', size=15)
    s.text(670, 189, '2047 = 23 · 89' if t['year'] == 'năm' else '2,047 = 23 · 89', at='end', bold=True)
    return s


def shares(t, num):
    s = Sheet(700, 262)

    def big(v):
        return f'{v:,}' if t['year'] == 'year' else str(v)
    for i, (n, olds) in enumerate(((6, (3, 7)), (10, (3, 31)), (12, (3, 7, 5, 3)))):
        y = 18 + i * 62
        s.text(20, y + 26, f"{t['year']} {n}:  {big(2**n - 1)}", at='start', size=17, bold=True)
        s.text(158, y + 26, '=', size=17)
        for k, v in enumerate(olds):
            s.cell(176 + k * 66, y, 58, 40, v, GREY, .28)
        x = 176 + len(olds) * 66
        s.cell(x, y, 58, 40, SHARE[n], ORANGE if NEW[n] else BLUE, .55 if NEW[n] else .3, bold=True)
        s.text(x + 72, y + 26, t['face'] if NEW[n] else t['oldguest'], at='start', size=16)
    for x, colour, op, words in ((20, GREY, .28, t['old']), (262, ORANGE, .55, t['own']), (460, BLUE, .3, t['ownold'])):
        s.rect(x, 218, 24, 20, colour, r=4, opacity=op)
        s.text(x + 34, 233, words, at='start', size=15)
    return s


def chart(t, num):
    s, x0, u, base, v = Sheet(700, 342), 56, 21.4, 286, 8.4
    for k in (0, 5, 10, 15, 20, 25):
        s.line(x0 - 6, base - k * v, x0 + 29.6 * u, base - k * v, PALE, 1)
        s.text(x0 - 12, base - k * v + 5, k, GREY, at='end', size=14)
    s.text(12, 24, t['scale'], at='start', size=15)
    for n in range(2, 31):
        x = x0 + (n - 1.5) * u
        hole = n == 6
        s.rect(x - 7, base - log2(SHARE[n]) * v, 14, log2(SHARE[n]) * v, ORANGE if hole else BLUE, r=2, opacity=.9 if hole else .45)
        s.dot(x, base - log2(max(primes_of(n))) * v, INK, 4)
        if n % 2 == 0:
            s.text(x, base + 20, n, INK if hole else GREY, size=14, bold=hole)
    s.line(x0 - 6, base, x0 + 29.6 * u, base, INK, 1.5)
    s.text(x0 + 4.5 * u, base - 11 * v, t['equal'], size=15, bold=True)
    s.arrow(x0 + 4.5 * u, base - 10.2 * v, x0 + 4.5 * u, base - 2.6 * v, INK, 2)
    s.text(690, base + 20, 'n', at='end', size=15, italic=True)
    s.rect(110, 322, 14, 14, BLUE, r=2, opacity=.45)
    s.text(132, 334, t['share'], at='start', size=15)
    s.dot(380, 329, INK, 4)
    s.text(394, 334, t['large'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (wall, sixth, rhythm, eleven, shares, chart, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
