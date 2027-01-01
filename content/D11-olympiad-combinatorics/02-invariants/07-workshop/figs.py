"""The six pictures of the workshop of D11 Chapter 2, drawn from the data of sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import COINS, GOALS, START, WISHES, N, rectangle, row

TEXT = {
    'en': dict(
        up='U', down='D', letters='RYB', rule='6 cups, 4 at a time', key='U = upright, D = upside down', start='start', wish='wish', before='before', after='after', white='white', dark='dark',
        out='out of the bag', back='into the bag',
        goals=['start', 'one move', 'goal A', 'goal B'], row='a row', column='a column', moves=['at the start', 'after 1, 2, 3, 4', 'after 1, 2, 3, 5'],
        titles=['Six cups upside down. Rings mark the cups 1, 2, 3 and 4',
                'Three draws: two white beans give a dark one, two dark beans give a dark one, a white and a dark bean give a white one',
                'Five rows of twelve lamps. Lit at the start: all but 5. Wish A: 6 and 7. Wish B: 1, 3, 5, 7, 9, 11. Wish C: 1, 2, 11, 12. Wish D: 1, 4, 7, 10',
                'Four boards with three coins. At the start they lie on the diagonal. In the move the coins at the top left and bottom right go to the two other corners. In goal A one in each row and column, in goal B two lie in the first row',
                'Nine cups in three rows. The middle one is upright. One frame marks a row, another frame marks a column',
                'Three rows of six cups: all down, then 1 to 4 upright, then only 4 and 5 upright']),
    'vi': dict(
        up='N', down='U', letters='ĐVX', rule='6 cốc, mỗi lần 4 chiếc', key='N = ngửa, U = úp', start='lúc đầu', wish='ước', before='trước', after='sau', white='trắng', dark='đen',
        out='lấy ra khỏi túi', back='bỏ vào túi',
        goals=['lúc đầu', 'một nước đi', 'đích A', 'đích B'], row='một hàng', column='một cột', moves=['lúc đầu', 'sau 1; 2; 3; 4', 'sau 1; 2; 3; 5'],
        titles=['Sáu chiếc cốc úp. Các vòng đánh dấu các cốc 1, 2, 3 và 4',
                'Ba loại nước đi: hai hạt trắng đổi lấy một hạt đen, hai hạt đen đổi lấy một hạt đen, một trắng một đen đổi lấy một hạt trắng',
                'Năm hàng, mỗi hàng mười hai ngọn đèn. Lúc đầu sáng tất cả trừ 5. Ước A: 6 và 7. Ước B: 1, 3, 5, 7, 9, 11. Ước C: 1, 2, 11, 12. Ước D: 1, 4, 7, 10',
                'Bốn bàn cờ, mỗi bàn ba đồng xu. Lúc đầu nằm trên đường chéo. Trong nước đi, đồng ở góc trên bên trái và đồng ở góc dưới bên phải sang hai góc còn lại. Ở đích A mỗi hàng mỗi cột một đồng, ở đích B có hai đồng ở hàng đầu',
                'Chín chiếc cốc thành ba hàng. Chiếc ở giữa ngửa. Một khung đánh dấu một hàng, một khung khác đánh dấu một cột',
                'Ba hàng, mỗi hàng sáu chiếc cốc: tất cả úp, rồi 1 đến 4 ngửa, rồi chỉ 4 và 5 ngửa']),
}
RED, YELLOW = '#d11f2b', '#f5c400'  # only for the three colours of the lamps; a letter always stands beside them
FILL = ((RED, .62), (YELLOW, .7), (BLUE, .45))


def cup(s, x, y, up, t, k=1.0):
    """A cup whose middle is (x, y). An upright one is wide at the top and blue, the other is wide at the bottom and pale."""
    a, b, h = (19 * k, 13 * k, 17 * k) if up else (13 * k, 19 * k, 17 * k)
    s.path(f'M{x + 16 * k:.1f} {y - 8 * k:.1f}c{13 * k:.1f} {-3 * k:.1f} {13 * k:.1f} {17 * k:.1f} 0 {14 * k:.1f}', stroke=INK, width=2)
    for fill, opacity in (('#fff', 1), (BLUE if up else SAND, .35 if up else 1)):
        s.poly([(x - a, y - h), (x + a, y - h), (x + b, y + h), (x - b, y + h)], fill, INK, 1.5, opacity=opacity)
    s.text(x, y + 6, t['up'] if up else t['down'], bold=up, size=15)


def lamp(s, x, y, lit, r=11):
    if lit:
        for k in range(8):
            a = pi * k / 4 + pi / 8
            s.line(x + (r + 3) * cos(a), y + (r + 3) * sin(a), x + (r + 7) * cos(a), y + (r + 7) * sin(a), ORANGE, 2)
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{"#fff" if lit else "#b9b9b9"}" stroke="{ORANGE if lit else INK}" stroke-width="2"/>')


def bean(s, x, y, white, t):
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="18" fill="{"#fff" if white else "#4a4a4a"}" stroke="{INK}" stroke-width="2"/>')
    if white:
        s.text(x, y + 5.5, t['white'], bold=True, size=15)
    else:
        s.add(f'<text x="{x}" y="{y + 5.5}" text-anchor="middle" font-size="15" font-weight="bold" fill="#fff">{t["dark"]}</text>')


def hands(t, num):
    s = Sheet(700, 170)
    for k in range(6):
        x = 130 + 88 * k
        s.text(x, 26, k + 1, GREY, size=15)
        cup(s, x, 72, False, t, 1.2)
        if k < 4:
            s.ring(x + 3, 72, 38, 34, ORANGE, 2.5, '')
    s.text(20, 148, t['rule'], at='start', bold=True)
    s.text(680, 148, t['key'], at='end', size=15)
    return s


def bag(t, num):
    s = Sheet(700, 184)
    s.text(16, 56, t['out'], at='start', size=15)
    s.text(16, 152, t['back'], at='start', size=15)
    for i, (a, b, c) in enumerate(((1, 1, 0), (0, 0, 0), (1, 0, 1))):
        x = 222 + 184 * i
        bean(s, x - 34, 50, a, t)
        bean(s, x + 34, 50, b, t)
        s.arrow(x, 78, x, 122, INK, 2.5)
        bean(s, x, 146, c, t)
    return s


def wishes(t, num):
    s = Sheet(700, 326)
    for k in range(1, N + 1):
        x = 156 + 45 * (k - 1)
        s.text(x, 24, k, GREY, size=15)
        c = (k - 1) % 3
        s.rect(x - 13, 36, 26, 24, '#fff', INK, 1.5, 4)
        s.rect(x - 13, 36, 26, 24, FILL[c][0], None, 1, 4, FILL[c][1])
        s.text(x, 54, t['letters'][c], bold=True, size=15)
    rows = [(t['start'], START)] + [(f"{t['wish']} {n}", row(w)) for n, w in zip('ABCD', WISHES, strict=True)]
    for i, (name, lit) in enumerate(rows):
        y = 90 + 52 * i
        if i == 0:
            s.rect(8, y - 23, 684, 46, SAND, None, 1, 8)
        s.text(18, y + 6, name, at='start', bold=True)
        for k, v in enumerate(lit):
            lamp(s, 156 + 45 * k, y, v)
    return s


def boards(t, num):
    s = Sheet(700, 200)
    moved = [(1, 3), (2, 2), (3, 1)]
    assert moved in [list(new) for new in rectangle(tuple(COINS))]
    for i, coins in enumerate([COINS, moved] + GOALS):
        x0, y0, u = 20 + 172 * i, 12, 48
        for a in range(3):
            for b in range(3):
                s.rect(x0 + u * b, y0 + u * a, u, u, SAND if (a + b) % 2 else '#fff', INK, 1.5)
        for a, b in coins:
            x, y = x0 + u * (b - .5), y0 + u * (a - .5)
            s.dot(x, y, ORANGE, 16)
            s.ring(x, y, 11, 11, '#fff', 1.5, '')
        if i == 1:
            for a, way in ((1, 1), (3, -1)):
                x, y = x0 + u * (a - .5), y0 + u * (a - .5)
                s.ring(x, y, 15, 15, GREY, 1.5, '4 3')
                s.arrow(x + 17 * way, y, x + (2 * u - 19) * way, y, INK, 2.5)
        s.text(x0 + 1.5 * u, 184, t['goals'][i], bold=True)
    return s


def square(t, num):
    s = Sheet(700, 262)
    s.rect(262, 28, 196, 56, 'none', ORANGE, 2.5, 10)
    s.rect(394, 20, 60, 222, 'none', BLUE, 2.5, 10)
    for i in range(9):
        cup(s, 290 + 66 * (i % 3), 56 + 72 * (i // 3), i == 4, t)
    s.text(250, 62, t['row'], at='end', bold=True)
    s.text(470, 236, t['column'], at='start', bold=True)
    return s


def two_moves(t, num):
    s = Sheet(700, 226)
    now = [False] * 6
    for k in range(6):
        s.text(230 + 78 * k, 26, k + 1, GREY, size=15)
    for i, move in enumerate(((), (1, 2, 3, 4), (1, 2, 3, 5))):
        now = [v ^ (k in move) for k, v in enumerate(now, 1)]
        s.text(20, 66 + 62 * i, t['moves'][i], at='start', bold=True, size=15)
        for k, up in enumerate(now):
            cup(s, 230 + 78 * k, 60 + 62 * i, up, t)
            if k + 1 in move:
                s.ring(230 + 78 * k + 3, 60 + 62 * i, 32, 28, ORANGE, 2, '')
    assert now == [False, False, False, True, True, False]
    return s


PICTURES = (hands, bag, wishes, boards, square, two_moves)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
