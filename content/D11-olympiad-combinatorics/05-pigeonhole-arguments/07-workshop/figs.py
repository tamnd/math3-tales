"""The eight pictures of the workshop of D11 Chapter 5, drawn from the numbers of sums.py."""
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOOK, DOTS, FIFTH, MARKED, OPEN, POINT_P, POINT_Q, ROWS, STEP, WET, mat, moment, stops

RED, SKY, PEACH = '#c0392b', '#cfe0f2', '#f8dcc0'
TEXT = {
    'en': dict(row='your row of numbers', walk='the button walks clockwise', seven='the seventh number', taken='every place is taken', hidden='the fifth card', short='six steps', long='seven steps', now='k = 4: each column has a ticket',
               later='what comes to lie there', big='the mat', small='half as long, half as wide', corner='a second corner', centre='the centre, point 0', four='after four dots', five='after the fifth dot', dent='a dent each time', free='no dent',
               kinds=['coat', 'hat', 'umbrella', 'scarf'], guest='guest', total='sum',
               titles=['A plate with seven places numbered from 0 to 6 and a button on 0. Beside it an empty row for seven numbers',
                       'Four open cards, jack of hearts, king of diamonds, nine of clubs and two of spades, and one card face down',
                       'The floor with the tickets 1 to 4, and the same floor with the four marked tiles 9, 11, 6 and 7',
                       'A long oval mat round a corner of tiles and the same mat half as large. Halfway between two points lies a second corner',
                       'The way of the button for 1, 2, 6, 4, 5, 1 through all seven places, and a seventh step back to the place 1',
                       'The thirteen hearts in a ring. Six steps lead from the jack to the four, seven from the four to the jack',
                       'Four dots with one inside the triangle of the others, and the same dots with a fifth one and a frame without a dent',
                       'A table with five guests and four kinds of things. The sums of the rows and of the columns are both 12']),
    'vi': dict(row='dãy số của bạn', walk='cúc đi theo chiều kim đồng hồ', seven='số thứ bảy', taken='cúc đã đứng đủ bảy chỗ', hidden='lá bài thứ năm', short='sáu bước', long='bảy bước', now='k = 4: cột nào cũng có phiếu',
               later='số đến sau', big='tấm thảm', small='dài một nửa, rộng một nửa', corner='góc gạch thứ hai', centre='tâm, điểm 0', four='sau bốn chấm', five='sau chấm thứ năm', dent='lần nào cũng lõm', free='không lõm',
               kinds=['áo', 'mũ', 'ô', 'khăn'], guest='khách', total='tổng',
               titles=['Một cái đĩa có bảy chỗ đánh số từ 0 đến 6, cúc áo ở chỗ 0. Bên cạnh là một dãy trống cho bảy số',
                       'Bốn lá bài ngửa, bồi cơ, già rô, chín chuồn, hai bích, và một lá bài úp',
                       'Sàn gạch với các phiếu từ 1 đến 4, và cũng sàn ấy với bốn viên được đánh dấu 9, 11, 6 và 7',
                       'Một tấm thảm bầu dục dài quanh một góc gạch và tấm thảm ấy thu nhỏ một nửa. Chính giữa hai điểm là góc gạch thứ hai',
                       'Đường đi của cúc áo với 1, 2, 6, 4, 5, 1 qua cả bảy chỗ, và bước thứ bảy quay về chỗ 1',
                       'Mười ba lá cơ xếp thành vòng. Sáu bước từ bồi đến 4, bảy bước từ 4 đến bồi',
                       'Bốn chấm, một chấm nằm trong tam giác của ba chấm kia, và các chấm ấy cùng chấm thứ năm với một khung không lõm',
                       'Bảng có năm người khách và bốn loại đồ. Tổng các hàng và tổng các cột đều là 12']),
}


def ring(k, n, x, y, r):
    return x + r * sin(2 * pi * k / n), y - r * cos(2 * pi * k / n)


def disc(s, x, y, r, fill, stroke=INK, width=1.5):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')


def plate(s, x, y, r, been=(), here=0, edge=BLUE):
    for k in range(7):
        a, b = ring(k, 7, x, y, r)
        disc(s, a, b, 22, SKY if k in been else '#ffffff', edge if k == here else INK, 5 if k == here else 1.5)
        s.text(a, b + 7, str(k), size=20, bold=k == here)


def between(s, a, b, colour, width, gap=27, dash='', head=11):
    n = hypot(b[0] - a[0], b[1] - a[1])
    u, v = (b[0] - a[0]) / n * gap, (b[1] - a[1]) / n * gap
    s.arrow(a[0] + u, a[1] + v, b[0] - u, b[1] - v, colour, width, dash, head)


def first(s, t):
    s.add(f'<circle cx="170" cy="160" r="118" fill="none" stroke="{PALE}" stroke-width="10"/>')
    plate(s, 170, 160, 118, {0})
    s.path('M 190 76 A 86 86 0 0 1 249 126', 'none', GREY, 2.5)
    s.arrow(247, 121, 251, 132, GREY, 2.5)
    s.text(500, 90, t['row'], bold=True)
    for k in range(7):
        s.rect(352 + 43 * k, 112, 38, 46, '#ffffff', INK, 1.5, 4)
    s.text(500, 208, t['walk'])


SUITS = [  # clubs, diamonds, hearts, spades, drawn round the point 0 0
    '<circle cx="0" cy="-9" r="9"/><circle cx="-10" cy="5" r="9"/><circle cx="10" cy="5" r="9"/><circle cx="0" cy="0" r="6"/><path d="M 0 -4 L 3 4 L 6 20 L -6 20 L -3 4 Z"/>',
    '<path d="M 0 -21 L 15 0 L 0 21 L -15 0 Z"/>',
    '<path d="M 0 20 C -30 -2 -20 -20 -9 -19 C -3 -18 0 -13 0 -10 C 0 -13 3 -18 9 -19 C 20 -20 30 -2 0 20 Z"/>',
    '<path d="M 0 -21 C 30 0 20 15 9 13 C 5 12 3 10 2 8 L 6 21 L -6 21 L -2 8 C -3 10 -5 12 -9 13 C -20 15 -30 0 0 -21 Z"/>']
NAMES = {1: 'A', 11: 'J', 12: 'Q', 13: 'K'}


def suit(s, x, y, kind, size=1.0):
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({size})" fill="{RED if kind in (1, 2) else INK}">{SUITS[kind]}</g>')


def second(s, t):
    for k, (value, kind) in enumerate(OPEN):
        x = 30 + 122 * k
        s.rect(x, 20, 104, 150, '#ffffff', INK, 2, 9)
        s.text(x + 20, 50, NAMES.get(value, str(value)), size=24, bold=True)
        suit(s, x + 52, 100, kind, 1.5)
    x = 560
    s.rect(x, 20, 104, 150, SKY, INK, 2, 9)
    s.rect(x + 9, 29, 86, 132, 'none', BLUE, 2, 5)
    s.text(x + 52, 108, '?', size=36, bold=True)
    s.text(x + 52, 196, t['hidden'])


def third(s, t):
    k, _ = moment(WET)
    for x0, show, words in ((50, False, t['now']), (400, True, t['later'])):
        for r in range(4):
            for c in range(4):
                v, x, y = WET[r][c], x0 + 62 * c, 14 + 62 * r
                s.rect(x, y, 62, 62, SKY if v <= k else '#ffffff', GREY, 1.5)
                if v <= k or (show and (r, c) in MARKED):
                    s.text(x + 31, y + 39, str(v), size=22, bold=True)
        for r, c in MARKED:
            s.rect(x0 + 62 * c + 4, 18 + 62 * r, 54, 54, 'none', ORANGE, 4, 4)
        s.text(x0 + 124, 292, words)


def fourth(s, t):
    u, x0, y0 = 84, 215, 195

    def at(p):
        return x0 + u * p[0], y0 + u * p[1]
    for k in range(-2, 3):
        s.line(x0 + u * k, 10, x0 + u * k, 380, PALE, 2)
        s.line(25, y0 + u * k, 405, y0 + u * k, PALE, 2)
    s.poly([at(mat(k)) for k in range(120)], SKY, BLUE, 2.5, .6)
    s.poly([at(mat(k, .5)) for k in range(120)], PEACH, ORANGE, 2.5, .8)
    p, q = POINT_P, POINT_Q
    a, b = (2 * p[0], 2 * p[1]), (-2 * q[0], -2 * q[1])
    s.line(*at(a), *at(b), INK, 2, '5 5')
    for place, name, dx, dy in ((p, 'p', 14, -4), (q, 'q', -6, -21), (a, '2p', 20, 0), (b, '−2q', -24, 20)):
        x, y = at(place)
        disc(s, x, y, 5, INK)
        s.text(x + dx, y + dy, name, size=18, bold=True)
    for place in ((0, 0), STEP):
        x, y = at(place)
        s.rect(x - 7, y - 7, 14, 14, '#ffffff', INK, 2.5)
    x, y = at((0, 0))
    s.line(x + 12, y, 425, y, GREY, 1.5)
    s.text(432, y + 5, t['centre'], at='start')
    s.line(430, 60, 470, 60, BLUE, 4)
    s.text(480, 65, t['big'], at='start')
    s.line(430, 95, 470, 95, ORANGE, 4)
    s.text(480, 100, t['small'], at='start')
    x, y = at(STEP)
    s.line(x + 12, y, 425, y, GREY, 1.5)
    s.text(432, y + 5, t['corner'], at='start', bold=True)


def fifth(s, t):
    row = ROWS[2]
    way = stops(row)
    for k in range(1, 8):
        a, b = ring(way[k - 1], 7, 170, 165, 126), ring(way[k], 7, 170, 165, 126)
        between(s, a, b, ORANGE if k == 7 else BLUE, 5 if k == 7 else 2.5, dash='9 6' if k == 7 else '', head=15 if k == 7 else 11)
    plate(s, 170, 165, 126, range(7), way[-1], ORANGE)
    for k, x in enumerate(row):
        s.rect(352 + 43 * k, 112, 38, 46, PEACH if k == 6 else SKY, ORANGE if k == 6 else INK, 3 if k == 6 else 1.5, 4)
        s.text(371 + 43 * k, 143, str(x), size=22, bold=True)
    s.text(648, 96, t['seven'], at='end', size=15)
    s.text(500, 205, t['taken'])


def sixth(s, t):
    x0, y0, r = 350, 180, 132
    for k in range(13):
        a, b = ring(k, 13, x0, y0, r), ring(k + 1, 13, x0, y0, r)
        value, short = k + 1, k + 1 >= 11 or k + 1 < 4
        between(s, a, b, ORANGE if short else GREY, 4.5 if short else 2, 24, '' if short else '4 4', 11 if short else 8)
        ends = value in (4, 11)
        disc(s, *a, 20, PEACH if ends else '#ffffff', ORANGE if ends else INK, 4 if ends else 1.5)
        s.text(a[0], a[1] + 7, NAMES.get(value, str(value)), size=19, bold=True)
    suit(s, x0, y0, 2, 1.6)
    s.text(510, 60, t['short'], at='start', bold=True)
    s.text(188, 306, t['long'], at='end')


def seventh(s, t):
    for x0, extra, words in ((30, False, t['four']), (380, True, t['five'])):
        def at(p, x0=x0):
            return x0 + 30 * p[0], 14 + 36 * p[1]
        s.rect(x0, 10, 290, 222, '#ffffff', GREY, 1.5, 4)
        if extra:
            s.poly([at(p) for p in (DOTS[1], FIFTH, DOTS[2], DOTS[3])], SKY, BLUE, 3)
        else:
            s.poly([at(p) for p in DOTS[:3]], 'none', GREY, 2)
            for p in DOTS[:3]:
                s.line(*at(DOTS[3]), *at(p), PALE, 2)
        for p in DOTS:
            s.dot(*at(p), INK, 7)
        if extra:
            s.dot(*at(FIFTH), ORANGE, 9)
        s.text(x0 + 145, 260, words, bold=True)
        s.text(x0 + 145, 284, t['free' if extra else 'dent'])


def eighth(s, t):
    x0, y0, w, h = 160, 46, 92, 38
    for c, kind in enumerate(t['kinds']):
        s.text(x0 + w * c + w / 2, 34, kind, bold=True)
    s.text(x0 + 4 * w + 46, 34, t['total'], bold=True)
    for r, line in enumerate(BOOK):
        y = y0 + h * r
        s.text(x0 - 14, y + 25, f"{t['guest']} {r + 1}", at='end')
        for c, v in enumerate(line):
            x = x0 + w * c
            s.rect(x, y, w, h, SAND if v else '#ffffff', GREY, 1.5)
            if v:
                for sign in (-1, 1):
                    s.line(x + w / 2 - 8, y + h / 2 - 8 * sign, x + w / 2 + 8, y + h / 2 + 8 * sign, BLUE, 3.5)
        s.text(x0 + 4 * w + 46, y + 26, str(sum(line)), size=19, bold=True)
    y = y0 + 5 * h + 30
    s.text(x0 - 14, y, t['total'], at='end', bold=True)
    for c, column in enumerate(zip(*BOOK, strict=True)):
        s.text(x0 + w * c + w / 2, y, str(sum(column)), size=19, bold=True)
    disc(s, x0 + 4 * w + 46, y - 7, 19, PEACH, ORANGE, 2.5)
    s.text(x0 + 4 * w + 46, y, '12', size=19, bold=True)


def draw(lang, t, num):
    for k, (paint, high) in enumerate(((first, 310), (second, 210), (third, 304), (fourth, 390), (fifth, 320), (sixth, 350), (seventh, 300), (eighth, 290))):
        s = Sheet(700, high)
        paint(s, t)
        s.save(f'0{k + 1}', lang, t['titles'][k])


both(draw, TEXT)
