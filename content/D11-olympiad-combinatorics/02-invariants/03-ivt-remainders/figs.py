"""The eight pictures of D11 2.3, drawn from the boxes of sums.py."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import MORE, NAMES, OLIVER, START, meet, rest, walk

RED, YELLOW = '#d11f2b', '#f5c400'  # only for the three colours of the story; a letter always stands beside them
FILL = {'R': (RED, .62), 'Y': (YELLOW, .7), 'B': (BLUE, .45)}

TEXT = {
    'en': dict(
        letters='RYB', colours=['red', 'yellow', 'blue'], meetings=['start', 'after 1 meeting', 'after 2 meetings', 'after 3 meetings'],
        need='what the painter needs', gets='what he gets', later='16 meetings', one='1 meeting', rest='remainder', pieces='pieces', torn='tear',
        road=[('Gaps', 'they jump by 3'), ('Even and odd', 'no objection'), ('Three chairs', 'all go one back'),
              ('13, 15, 17', 'never alike'), ('14, 15, 17', 'yellow can win'), ('Which divisor?', 'look at the changes')],
        titles=['Three rows of lizards: 13 red, 15 yellow, 17 blue',
                'Three meetings: red and yellow become two blue ones, red and blue two yellow ones, yellow and blue two red ones',
                'Two rings of three chairs. Red goes from 1 to 0, blue from 2 to 1, yellow from 0 by two chairs to 2',
                'Four rings of three chairs: the colours move one chair back each time and never share a chair',
                'Left: all three colours on chair 0. Right: the three colours on three different chairs',
                'Bars for 14, 15, 17, then 16, 14, 16, then 0, 46, 0',
                'Numbers from 1 to 12 in three rows by remainder. 1, 4, 7 and 10 stand in the row of remainder 1 and arrows join them',
                'Six steps: gaps, even and odd, three chairs, never alike, yellow can win, which divisor']),
    'vi': dict(
        letters='ĐVX', colours=['đỏ', 'vàng', 'xanh lam'], meetings=['lúc đầu', 'sau 1 cuộc gặp', 'sau 2 cuộc gặp', 'sau 3 cuộc gặp'],
        need='điều họa sĩ cần', gets='điều ông nhận được', later='16 cuộc gặp', one='1 cuộc gặp', rest='số dư', pieces='mảnh', torn='xé',
        road=[('Các hiệu', 'mỗi lần nhảy 3'), ('Chẵn và lẻ', 'không phản đối'), ('Ba chiếc ghế', 'cùng lùi một ghế'),
              ('13, 15, 17', 'không thể một màu'), ('14, 15, 17', 'vàng thắng được'), ('Chia cho mấy?', 'nhìn vào thay đổi')],
        titles=['Ba hàng thằn lằn: 13 đỏ, 15 vàng, 17 xanh lam',
                'Ba cuộc gặp: đỏ và vàng thành hai con xanh lam, đỏ và xanh lam thành hai con vàng, vàng và xanh lam thành hai con đỏ',
                'Hai vòng ba chiếc ghế. Đỏ đi từ 1 đến 0, xanh lam từ 2 đến 1, vàng từ 0 tiến hai ghế đến 2',
                'Bốn vòng ba chiếc ghế: mỗi lần các màu lùi một ghế và không bao giờ chung ghế',
                'Bên trái: cả ba màu trên ghế 0. Bên phải: ba màu trên ba chiếc ghế khác nhau',
                'Các cột cho 14, 15, 17, rồi 16, 14, 16, rồi 0, 46, 0',
                'Các số từ 1 đến 12 xếp thành ba hàng theo số dư. Các số 1, 4, 7 và 10 nằm trên hàng số dư 1 và được nối bằng mũi tên',
                'Sáu bước: các hiệu, chẵn và lẻ, ba chiếc ghế, không thể một màu, vàng thắng được, chia cho mấy']),
}


def lizard(s, x, y, c, k=1.0, flip=1):
    """A lizard seen from above, head to the right (flip=1)."""
    fill, opacity = FILL[c]

    def p(dx, dy):
        return x + flip * dx * k, y + dy * k
    a, b, d = p(-9, 0), p(-20, -7), p(-24, 3)
    s.path(f'M{a[0]:.1f} {a[1]:.1f}Q{b[0]:.1f} {b[1]:.1f} {d[0]:.1f} {d[1]:.1f}', stroke=INK, width=2.2 * k ** .5)
    for dx, dy, ex, ey in ((-5, 4, -9, 10), (5, 4, 9, 10), (-5, -4, -9, -10), (5, -4, 9, -10)):
        s.line(*p(dx, dy), *p(ex, ey), INK, 1.6)
    for rx, ry, cx in ((11, 5.5, 0), (5.5, 4.6, 13)):
        q = p(cx, 0)
        for paint, o in (('#fff', 1), (fill, opacity)):
            s.add(f'<ellipse cx="{q[0]:.1f}" cy="{q[1]:.1f}" rx="{rx * k:.1f}" ry="{ry * k:.1f}" fill="{paint}" fill-opacity="{o}" stroke="{INK}" stroke-width="1.2"/>')
    for dy in (-2, 2):
        s.dot(*p(15, dy), INK, 1.1 * k)


def chip(s, x, y, c, t, r=15):
    """A round stone with the letter of a colour."""
    fill, opacity = FILL[c]
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" fill-opacity="{opacity}"/>')
    s.text(x, y + 5.5, t['letters'][NAMES.index(c)], bold=True, size=15)


def box(t, num):
    s = Sheet(700, 190)
    s.rect(8, 8, 684, 174, '#fff', INK, 2, 10)
    for i, (c, n) in enumerate(zip(NAMES, START, strict=True)):
        y = 42 + 54 * i
        chip(s, 34, y, c, t)
        s.text(72, y + 6, n, bold=True, size=18)
        for k in range(n):
            lizard(s, 122 + 34 * k, y, c, .72)
    return s


def meeting(t, num):
    s = Sheet(700, 215)
    for i, pair in enumerate(('RY', 'RB', 'YB')):
        x = 120 + 230 * i
        third = next(c for c in NAMES if c not in pair)
        for dx, flip, c in ((-34, 1, pair[0]), (34, -1, pair[1])):
            lizard(s, x + dx, 30, c, 1.3, flip)
            chip(s, x + dx * 2.7, 30, c, t, 13)
            lizard(s, x + dx, 118, third, 1.3, flip)
            chip(s, x + dx * 2.7, 118, third, t, 13)
        s.arrow(x, 54, x, 92, ORANGE, 3)
        after = meet(START, pair)
        for k in range(len(NAMES)):
            s.text(x - 60 + 60 * k, 170, START[k], GREY, size=15)
            s.text(x - 60 + 60 * k, 198, after[k], bold=True)
    return s


def seat(cx, cy, n, r):
    a = radians(-90 + 120 * n)
    return cx + r * cos(a), cy + r * sin(a)


def chairs(s, cx, cy, left, t, r=58, k=1.0):
    """Three chairs in a ring, each colour on the chair of its remainder."""
    s.ring(cx, cy, r, r, GREY, 1.5, '4 5')
    for n in range(3):
        x, y = seat(cx, cy, n, r)
        s.rect(x - 23 * k, y - 23 * k, 46 * k, 46 * k, '#fff', INK, 1.5, 7)
        here = [c for c, v in zip(NAMES, left, strict=True) if v == n]
        for j, c in enumerate(here):
            chip(s, x + (j - (len(here) - 1) / 2) * 36, y, c, t, 15 * k)
        a = radians(-90 + 120 * n)
        s.text(cx + (r - 38 * k) * cos(a), cy + (r - 38 * k) * sin(a) + 6, n, GREY, bold=True)


def one_meeting(t, num):
    s = Sheet(700, 300)
    first, then = rest(START), rest(meet(START, 'RB'))
    for cx, left, name in ((150, first, t['meetings'][0]), (550, then, t['meetings'][1])):
        chairs(s, cx, 140, left, t, 84, 1.15)
        s.text(cx, 282, name, bold=True)
    for i, c in enumerate(NAMES):
        y = 70 + 62 * i
        chip(s, 288, y, c, t)
        s.text(316, y + 6, f'{first[i]}', at='start', size=17)
        change = meet(START, 'RB')[i] - START[i]
        s.arrow(334, y, 388, y, ORANGE, 2.5)
        s.text(361, y - 9, f'+{change}' if change > 0 else f'\u2212{-change}', size=15, bold=True)
        s.text(402, y + 6, then[i], at='start', size=17)
    return s


def rounds(t, num):
    s = Sheet(700, 210)
    for i, now in enumerate(walk(START, OLIVER)):
        cx = 92 + 172 * i
        chairs(s, cx, 92, rest(now), t, 54, .9)
        s.text(cx, 176, ', '.join(map(str, now)), bold=True)
        s.text(cx, 200, t['meetings'][i], size=15)
        if i < 3:
            s.arrow(cx + 74, 52, cx + 100, 52, ORANGE, 2.5)
    return s


def wish(t, num):
    s = Sheet(700, 250)
    s.line(350, 15, 350, 235, GREY, 1.5, '5 6')
    for cx, left, name in ((180, (0, 0, 0), t['need']), (520, rest(START), t['gets'])):
        for n in range(3):
            x = cx - 105 + 105 * n
            s.line(x - 34, 130, x + 34, 130, INK, 4)
            s.line(x - 28, 130, x - 28, 172, INK, 3)
            s.line(x + 28, 130, x + 28, 172, INK, 3)
            s.line(x - 33, 130, x - 38, 62, INK, 4)
            s.text(x, 162, n, bold=True, size=18)
            here = [c for c, v in zip(NAMES, left, strict=True) if v == n]
            for j, c in enumerate(here):
                chip(s, x, 112 - 32 * j, c, t)
        s.text(cx, 222, name, bold=True)
    return s


def family(t, num):
    s = Sheet(700, 300)
    boxes = [MORE, meet(MORE, 'YB')]
    boxes.append(walk(boxes[1], ['RB'] * 16)[-1])
    s.line(20, 240, 680, 240, INK, 2)
    for i, now in enumerate(boxes):
        cx = 110 + 240 * i
        for k, (c, n) in enumerate(zip(NAMES, now, strict=True)):
            x, h = cx - 52 + 52 * k, 4 * n
            fill, opacity = FILL[c]
            if n:
                s.rect(x - 18, 240 - h, 36, h, fill, INK, 1.2, 0, opacity)
            s.text(x, 232 - h, n, bold=True)
            chip(s, x, 264, c, t, 14)
        if i < 2:
            s.arrow(cx + 90, 120, cx + 150, 120, ORANGE, 3)
            s.text(cx + 120, 104, (t['one'], t['later'])[i], size=15)
    return s


def paper(t, num):
    s = Sheet(700, 210)
    s.text(14, 24, t['rest'], at='start', size=15)
    for r in range(3):
        y = 60 + 54 * r
        s.text(40, y + 6, r, bold=True, size=18)
        s.line(66, y, 690, y, GREY, 1, '3 5')
    for n in range(1, 13):
        x, y = 66 + 50 * n, 60 + 54 * (n % 3)
        on = n % 3 == 1
        s.rect(x - 17, y - 16, 34, 32, '#fff', INK if on else GREY, 2 if on else 1, 3)
        if on:
            s.rect(x - 17, y - 16, 34, 32, ORANGE, None, 1, 3, .3)
            if n < 10:
                s.arrow(x + 20, y, x + 129, y, ORANGE, 3)
                s.text(x + 75, y - 8, '+3', size=15, bold=True)
        s.text(x, y + 6, n, INK if on else GREY, bold=on)
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


PICTURES = (box, meeting, one_meeting, rounds, wish, family, paper, road)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
