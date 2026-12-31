"""The five pictures of the workshop of P1 Chapter 7, drawn from the lid, the strips and the cards in sums.py."""
from math import cos, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LOW, SIDE, STRIPS

TEXT = {
    'en': dict(
        ruler='ruler', lentil='lentil', length='how long?', first='first die', second='second die, turned round', total='sum 5:', cases='cases',
        columns=['left', 'middle', 'right'], rows=['high', 'low'], one='one swap',
        titles=['A loft in the evening with a stove, three logs, a round table with spaghetti, paper strips and cards, the kite maker, two children and a cat',
                'A round lid with a ruler from the centre to the edge, a lentil and a piece of spaghetti whose length between the edges is marked with a question',
                'Two strips of paper one above the other. The first has 1, 2, 2, 1 and zeros, the second runs backwards, and four pairs of cells stand one above the other',
                'Six fields with small cards. High: 10, 8, 6. Low: 2, 4, 6. Two arrows between the left and the middle column show one swap',
                'An orchard in the evening. The gardener stands on a ladder at a tree with buds, baskets stand below, and two children look on']),
    'vi': dict(
        ruler='thước', lentil='hạt đậu', length='dài bao nhiêu?', first='con thứ nhất', second='con thứ hai, quay ngược', total='tổng 5:', cases='trường hợp',
        columns=['trái', 'giữa', 'phải'], rows=['cao', 'thấp'], one='một lần đổi',
        titles=['Gác diều buổi tối với bếp lò, ba khúc củi, bàn tròn có mì sợi, dải giấy và thẻ, bác thợ diều, hai bạn nhỏ và con mèo',
                'Một cái nắp tròn với cây thước từ tâm ra mép, một hạt đậu lăng và một sợi mì, đoạn nối hai mép được đánh dấu hỏi',
                'Hai dải giấy nằm trên dưới nhau. Dải trên có 1, 2, 2, 1 rồi các số 0, dải dưới chạy ngược, và bốn cặp ô nằm trên dưới nhau',
                'Sáu ô với những tấm thẻ nhỏ. Cao: 10, 8, 6. Thấp: 2, 4, 6. Hai mũi tên giữa cột trái và cột giữa chỉ một lần đổi',
                'Vườn cây buổi tối. Người làm vườn đứng trên thang bên một cây có nụ, bên dưới là những chiếc giỏ, hai bạn nhỏ đứng nhìn']),
}
MAKER = ('clara', dict(coat='#2f7a78', hair='#4a3528'))
GARDENER = ('nell', dict(coat='#7a5a34', hair='#8a8a86'))


def loft(t, num):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 285, '#efe0c4')
    s.rect(0, 285, 700, 45, '#c09a6b')
    s.line(0, 30, 700, 30, '#8a6a45', 7)
    for x, c in ((210, ORANGE), (470, BLUE)):
        s.line(x, 30, x, 56, GREY, 1.5)
        s.poly([(x, 56), (x + 19, 78), (x, 112), (x - 19, 78)], c, INK, 1.5, .9)
    # the stove with its pipe, and three logs
    s.rect(62, 0, 22, 150, '#4a4a4f', INK, 1.5)
    s.rect(28, 150, 92, 130, '#4a4a4f', INK, 2, 6)
    s.rect(42, 196, 64, 48, '#e98a2b', INK, 2, 4)
    s.path('M54 242C50 222 64 224 64 206C76 218 70 226 80 220C94 230 88 240 90 242Z', '#f7d24a')
    s.path('M48 150C48 128 100 128 100 150Z', '#8f9aa3', INK, 1.5)
    for x, y in ((140, 292), (166, 292), (153, 271)):
        s.add(f'<circle cx="{x}" cy="{y}" r="12.5" fill="#d9b480" stroke="#7a5330" stroke-width="4"/><circle cx="{x}" cy="{y}" r="4" fill="none" stroke="#a87b4a" stroke-width="1.5"/>')
    s.add(kit.person(MAKER, 262, 292, 1.2, 1, -35), kit.person('alice', 566, 294, 1.15, -1, -20), kit.person('oliver', 640, 294, 1.1, -1))
    s.poly([(402, 218), (438, 218), (450, 302), (390, 302)], '#8a6a45', INK, 1.5)
    s.add(f'<ellipse cx="420" cy="210" rx="112" ry="25" fill="#b98d5c" stroke="{INK}" stroke-width="2"/>')
    for k in range(5):
        s.line(326 + 5 * k, 204 + 3 * k, 384 + 5 * k, 194 + 3 * k, '#f1d36b', 2.5)
    for k in range(2):
        s.poly([(392 + 6 * k, 215 + 9 * k), (442 + 6 * k, 208 + 9 * k), (445 + 6 * k, 213 + 9 * k), (395 + 6 * k, 220 + 9 * k)], '#fff', INK, 1)
    for k in range(4):
        s.poly([(462, 208 - 3 * k), (488, 204 - 3 * k), (498, 212 - 3 * k), (472, 217 - 3 * k)], '#fff', INK, 1)
    s.add(kit.cat(204, 304, .85, INK, -1))
    return s


def lid(t, num):
    s = Sheet(700, 320)
    x, y, r = 300, 160, 118
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dfe5e8" stroke="#7d868c" stroke-width="4"/>')
    turn, d = 0, .45
    c, q = cos(turn), sin(turn)
    p = lambda a, b: (x + r * (a * c - b * q), y - r * (a * q + b * c))  # noqa: E731
    s.poly([p(0, -.05), p(1, -.05), p(1, .05), p(0, .05)], '#fff', INK, 1.2)
    for k in range(1, 10):
        s.line(*p(k / 10, -.05), *p(k / 10, 0), INK, 1)
    h = sqrt(1 - d * d)
    s.line(*p(d, -h - .22), *p(d, h + .22), '#c99b1d', 6)
    for v in (-h, h):
        s.dot(*p(d, v), ORANGE, 7)
    s.dot(x, y, INK, 5)
    s.dot(x - 58, y + 48, '#7a5330', 7)
    s.text(x - 58, y + 76, t['lentil'], size=15)
    s.text(p(1, 0)[0] + 10, p(1, 0)[1] + 2, t['ruler'], at='start', size=15)
    (a, b), (e, f) = p(d, h), p(d, -h)
    ox, oy = 150, 0
    s.line(a + 14, b, a + ox, b, GREY, 1.2, '4 4')
    s.line(e + 14, f, a + ox, f, GREY, 1.2, '4 4')
    s.text(a + ox + 12, (b + f) / 2 + 5 + oy, t['length'], at='start', size=17, bold=True)
    s.arrow(a + ox - 4, (b + f) / 2, a + ox - 4, b + 3, INK, 2)
    s.arrow(a + ox - 4, (b + f) / 2, a + ox - 4, f - 3, INK, 2)
    return s


def strips(t, num):
    s = Sheet(700, 230)
    w, x0 = 43, 312
    for k, v in enumerate(STRIPS[0], 1):
        on = k <= 4
        s.rect(x0 + (k - 1) * w, 56, w, 42, BLUE if on else SAND, INK, 1.2, 0, .25 if on else 1)
        s.text(x0 + (k - .5) * w, 83, v, size=18, bold=True)
        s.text(x0 + (k - .5) * w, 47, k, GREY, size=14)
    for k, v in enumerate(STRIPS[1], 1):
        at = 5 - k                          # the cell k stands under the cell 5 - k
        on = 1 <= at <= 4
        s.rect(x0 + (at - 1) * w, 106, w, 42, ORANGE if on else SAND, INK, 1.2, 0, .3 if on else 1)
        s.text(x0 + (at - .5) * w, 133, v, size=18, bold=True)
        s.text(x0 + (at - .5) * w, 167, k, GREY, size=14)
    s.text(x0 - 14, 83, t['first'], at='end', size=15)
    s.text(x0 + 4 * w + 14, 133, t['second'], at='start', size=15)
    s.text(350, 208, f"{t['total']}  1 · 1 + 2 · 1 + 2 · 0 + 1 · 1 = 4 {t['cases']}", size=18, bold=True)
    return s


def cards(t, num):
    s = Sheet(700, 356)
    x0, y0, w, h = 110, 44, 168, 122
    for j in range(3):
        s.text(x0 + (j + .5) * (w + 14) - 7, 30, t['columns'][j], size=16, bold=True)
        for i, n in enumerate((SIDE - LOW[j], LOW[j])):
            x, y = x0 + j * (w + 14), y0 + i * (h + 12)
            s.rect(x, y, w, h, SAND, INK, 1.2, 6)
            for k in range(n):
                s.rect(x + 12 + 26 * (k % 5), y + 14 + 36 * (k // 5), 20, 29, (BLUE, ORANGE)[i], INK, 1, 3, .8)
            s.text(x + w - 10, y + h - 9, n, at='end', size=18, bold=True)
    for i in range(2):
        s.text(x0 - 14, y0 + i * (h + 12) + h / 2 + 5, t['rows'][i], at='end', size=16, bold=True)
    y = y0 + 2 * h + 12
    a, b = x0 + w / 2, x0 + w + 14 + w / 2
    s.arrow(a, y + 18, b, y + 18, ORANGE, 3)
    s.arrow(b, y + 34, a, y + 34, BLUE, 3)
    s.text(b + 14, y + 31, t['one'], at='start', size=15)
    return s


def orchard(t, num):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#33425f')
    s.add('<circle cx="86" cy="56" r="20" fill="#f3e6b8"/>')
    s.path('M0 236C160 206 420 214 700 246V330H0Z', '#3f5a43')
    for x, y, z in ((120, 232, .6), (640, 246, .7)):
        s.line(x, y, x, y - 70 * z, '#5b4330', 8 * z)
        for k in range(3):                  # two firs, green in winter too
            s.poly([(x, y - (150 - 34 * k) * z), (x + (24 + 12 * k) * z, y - (86 - 34 * k) * z), (x - (24 + 12 * k) * z, y - (86 - 34 * k) * z)], '#2f5138')
    s.path('M322 296C330 230 320 190 330 120L352 120C350 190 354 230 366 296Z', '#6b4d34', INK, 1.2)
    limbs = ((338, 150, 236, 92), (342, 140, 300, 52), (342, 140, 404, 48), (344, 160, 470, 108))
    for a, b, c, d in limbs:
        s.line(a, b, c, d, '#6b4d34', 8)
        for k in range(1, 7):
            x, y = a + (c - a) * (k + 1) / 7, b + (d - b) * (k + 1) / 7
            for side in (-1, 1):
                s.line(x, y, x + 6, y + 13 * side, '#6b4d34', 2)
                s.dot(x + 6, y + 15 * side, '#f2b8c0', 5)
    for x in (426, 462):
        s.line(x, 298, x - 32, 128, '#c9a25f', 5)
    for k in range(7):
        y = 286 - 23 * k
        x = 426 - 32 * (298 - y) / 170
        s.line(x, y, x + 36, y, '#c9a25f', 4)
    s.add(kit.person(GARDENER, 430, 218, .98, -1, 40))
    s.add('<circle cx="506" cy="150" r="34" fill="#f7d97a" opacity=".28"/>')
    s.line(470, 108, 506, 130, INK, 1.5)
    s.rect(498, 130, 16, 28, '#f7d97a', INK, 1.5, 3)
    for x, y in ((250, 302), (292, 306), (270, 284)):
        s.path(f'M{x - 20} {y - 18}H{x + 20}L{x + 14} {y + 6}H{x - 14}Z', '#c99b5a', INK, 1.3)
        s.path(f'M{x - 15} {y - 18}C{x - 12} {y - 38} {x + 12} {y - 38} {x + 15} {y - 18}', stroke='#8a6330', width=2.5)
        s.line(x - 17, y - 8, x + 17, y - 8, '#8a6330', 1.2)
    s.add(kit.person('alice', 176, 304, 1.05, 1, 35), kit.person('oliver', 110, 308, 1.05, 1))
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((loft, lid, strips, cards, orchard), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
