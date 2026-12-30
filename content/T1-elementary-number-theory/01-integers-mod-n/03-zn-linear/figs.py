"""The pictures of T1 1.3."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LEFT, RIGHT, SEEN


def place(cx, cy, r, k, n):
    """Place k of n on a circle: 0 at the top, then clockwise."""
    a = 2 * pi * k / n
    return cx + r * sin(a), cy - r * cos(a)


def disc(s, x, y, r, fill, stroke=INK, width=1.8):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')


def field(s, cx, cy, r1, r2, a, b, n, fill, op=1):
    """The part of a ring from place a to place b of n."""
    out = [place(cx, cy, r2, a + (b - a) * i / 12, n) for i in range(13)]
    s.poly(out + [place(cx, cy, r1, b - (b - a) * i / 12, n) for i in range(13)], fill, INK, 1.4, op)


TEXT = {
    'en': dict(t1='The drum and the window', window='window', pull='one pull: 14 notches', come=['Order in the window:', '0, 14, 28, 7, 21, then 0 again'], never='20 never comes',
               t2='A night at the rope', x='pulls x', y='notch in the window', none='20: no dot', seven='21: seven dots',
               t3='Seven notches make one field', big=['35 notches', 'a pull: 14', 'wanted: 21'], small=['5 fields', 'a pull: 2', 'wanted: 3'], by=': 7',
               t45='The cheese, the coins and the note', pay='you pay', get='you get', note='a note of 35', cheese='a cheese for 21', sevens='56 = 35 + 21, and each part is a multiple of 7',
               t4='Two drums, one pair', first='x + 2y ≡ 5', second='3x + 4y ≡ 1', both='x = 2, y = 7', mod='modulo 11',
               t5='The road of this tale', road=[('One pull', 'a step of a notches'), ('Common divisor d', 'only multiples come'), ('d divides b?', 'if not, no answer'),
                                                 ('Divide all three', 'the step is a unit'), ('d answers', 'n/d apart'), ('Two unknowns', 'multiply by units only')]),
    'vi': dict(t1='Cái trống và ô cửa', window='ô cửa', pull='một lần kéo: 14 nấc', come=['Thứ tự ở ô cửa:', '0, 14, 28, 7, 21, rồi lại 0'], never='không bao giờ gặp 20',
               t2='Một đêm bên sợi dây', x='số lần kéo x', y='nấc ở ô cửa', none='20: không có chấm', seven='21: bảy chấm',
               t3='Bảy nấc gộp thành một ô', big=['35 nấc', 'mỗi lần kéo: 14', 'cần tìm: 21'], small=['5 ô', 'mỗi lần kéo: 2', 'cần tìm: 3'], by=': 7',
               t45='Miếng phô mai, đồng xu và tờ tiền', pay='bạn trả', get='bạn nhận', note='tờ tiền 35', cheese='phô mai giá 21', sevens='56 = 35 + 21, phần nào cũng là bội của 7',
               t4='Hai cái trống, một cặp số', first='x + 2y ≡ 5', second='3x + 4y ≡ 1', both='x = 2, y = 7', mod='modulo 11',
               t5='Con đường của truyện này', road=[('Một lần kéo', 'một bước dài a nấc'), ('Ước chung d', 'chỉ gặp bội của d'), ('d chia hết b?', 'nếu không thì vô nghiệm'),
                                                    ('Chia cả ba số', 'bước đi khả nghịch'), ('d nghiệm', 'cách nhau n/d'), ('Hai ẩn', 'chỉ nhân số khả nghịch')]),
}


def draw(lang, t, num):
    s = Sheet(700, 372)
    cx, cy, r = 210, 200, 128
    disc(s, cx, cy, r, SAND)
    disc(s, cx, cy, 12, '#fff')
    s.rect(cx - 20, cy - r - 46, 40, 44, 'none', INK, 3, 4)
    s.text(cx + 32, cy - r - 24, t['window'], at='start', size=15)
    for k in range(35):
        x, y = place(cx, cy, r, k, 35)
        seen = k in SEEN
        x1, y1 = place(cx, cy, r - (20 if seen else 12), k, 35)
        s.line(x1, y1, x, y, BLUE if seen else ORANGE if k == 20 else GREY, 5 if seen else 4 if k == 20 else 2)
        if seen or k == 20:
            x, y = place(cx, cy, r + 20, k, 35)
            s.text(x, y + 6, k, BLUE if seen else ORANGE, bold=True)
    pts = [place(cx, cy, 92, 14 - 14 * i / 40, 35) for i in range(41)]
    s.curve(pts[:-2], INK, 2)
    s.arrow(*pts[-4], *pts[-1], INK, 2, head=11)
    s.text(cx - 30, cy + 44, t['pull'], size=14)
    s.text(420, 150, t['come'][0], at='start', size=16)
    s.text(420, 178, t['come'][1], BLUE, at='start', bold=True)
    s.text(420, 226, t['never'], ORANGE, at='start', bold=True)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 350)
    x0, y0, u, v = 70, 300, 13, 7.6
    s.line(x0, y0, x0 + 34.6 * u, y0, INK, 1.8)
    s.line(x0, y0, x0, y0 - 35 * v, INK, 1.8)
    for k in range(0, 35, 5):
        s.text(x0 + k * u, y0 + 22, k, size=14)
    for k in (0, 7, 14, 28):
        s.text(x0 - 10, y0 - k * v + 5, k, at='end', size=14)
        s.line(x0, y0 - k * v, x0 + 34.6 * u, y0 - k * v, PALE, 1)
    s.text(x0 + 17 * u, y0 + 42, t['x'], size=15)
    s.text(x0 - 30, 18, t['y'], at='start', size=15)
    s.line(x0, y0 - 20 * v, x0 + 34.6 * u, y0 - 20 * v, ORANGE, 2, '6 5')
    s.line(x0, y0 - 21 * v, x0 + 34.6 * u, y0 - 21 * v, BLUE, 1.6)
    s.text(x0 + 35 * u + 6, y0 - 21 * v - 3, t['seven'], BLUE, at='start', size=15, bold=True)
    s.text(x0 + 35 * u + 6, y0 - 20 * v + 15, t['none'], ORANGE, at='start', size=15, bold=True)
    for x, y in enumerate(SEEN):
        s.dot(x0 + x * u, y0 - y * v, BLUE if y == 21 else GREY, 5.5 if y == 21 else 4)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 300)
    for cx, n, words in ((170, 35, t['big']), (530, 5, t['small'])):
        cy = 146
        for f in range(5):
            field(s, cx, cy, 86, 122, f * n / 5, (f + 1) * n / 5, n, ORANGE if f == 3 else SAND, .45 if f == 3 else 1)
        for k in range(n):
            p, q = place(cx, cy, 86 if k % (n // 5) == 0 else 108, k, n), place(cx, cy, 122, k, n)
            front = k % (n // 5) == 0
            s.line(*p, *q, ORANGE if k * 35 // n == 21 else INK, 6 if k * 35 // n == 21 else 3 if front else 1.2)
        for f in range(5):
            x, y = place(cx, cy, 98 if n == 35 else 104, (f + (.0 if n == 35 else .5)) * n / 5, n)
            if n == 35:
                x, y = place(cx, cy, 136, f * 7, 35)
            s.text(x, y + 6, f * n // 5, bold=True, size=16)
        for i, w in enumerate(words):
            s.text(cx, cy - 18 + 24 * i, w, bold=i == 0, size=15)
    s.arrow(316, 146, 392, 146, INK, 2.4)
    s.text(352, 134, t['by'], bold=True)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 190)
    x0, u = 130, 9
    s.text(x0 - 14, 62, t['pay'], at='end', size=15)
    s.text(x0 - 14, 132, t['get'], at='end', size=15)
    for k in range(4):
        s.rect(x0 + 14 * u * k, 36, 14 * u, 42, SAND, INK, 1.4, 6)
        s.text(x0 + 14 * u * k + 7 * u, 63, 14, bold=True)
    s.cell(x0, 106, 35 * u, 42, t['note'], BLUE, .2, bold=True)
    s.cell(x0 + 35 * u, 106, 21 * u, 42, t['cheese'], ORANGE, .3, bold=True)
    for k in range(9):
        s.line(x0 + 7 * u * k, 82, x0 + 7 * u * k, 102, GREY, 1.4)
    s.text(x0 + 28 * u, 176, t['sevens'], size=15)
    s.save('04', lang, t['t45'])

    s = Sheet(700, 372)
    x0, y0, u = 70, 326, 27
    for k in range(11):
        s.line(x0 + k * u, y0, x0 + k * u, y0 - 10 * u, PALE, 1)
        s.line(x0, y0 - k * u, x0 + 10 * u, y0 - k * u, PALE, 1)
        s.text(x0 + k * u, y0 + 26, k, size=14)
        s.text(x0 - 18, y0 - k * u + 5, k, size=14)
    s.text(x0 + 10 * u + 24, y0 + 27, 'x', italic=True)
    s.text(x0 - 18, y0 - 10 * u - 20, 'y', italic=True)
    for x, y in LEFT:
        s.ring(x0 + x * u, y0 - y * u, 9, 9, BLUE, 2.6, dash=None)
    for x, y in RIGHT:
        s.rect(x0 + x * u - 5, y0 - y * u - 5, 10, 10, ORANGE, None)
    s.ring(x0 + 2 * u, y0 - 7 * u, 16, 16, INK, 2, dash=None)
    s.ring(420, 120, 9, 9, BLUE, 2.6, dash=None)
    s.text(442, 126, t['first'], at='start')
    s.rect(415, 157, 10, 10, ORANGE, None)
    s.text(442, 168, t['second'], at='start')
    s.ring(420, 204, 16, 16, INK, 2, dash=None)
    s.text(446, 210, t['both'], at='start', bold=True)
    s.text(442, 246, t['mod'], GREY, at='start', size=15)
    s.save('05', lang, t['t4'])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('06', lang, t['t5'])


both(draw, TEXT)
