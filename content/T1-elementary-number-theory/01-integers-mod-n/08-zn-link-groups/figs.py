"""The pictures of T1 1.8."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import FIVE, SMALL, WALK, rows, units


def place(cx, cy, r, k, n):
    """Place k of n on a circle: 0 at the top, then clockwise."""
    a = 2 * pi * k / n
    return cx + r * sin(a), cy - r * cos(a)


TEXT = {
    'en': dict(t0='Who is let in', round='20 chairs', one='changes nobody', unit='can be undone', out='stays outside',
               t1='The club of five', times='times', inside='a member', outside='not invited', t2='The units of twenty in rows', club='the club', by='times {}', four='4 · 2 = 8', two='2 · 4 = 8',
               t3='Eight shuffles', shuffle='each arrow is one shuffle: times 2 at 51', t4='Two clubs of four', c12='12 chairs', c5='5 chairs', t5='The road of this tale',
               road=[('Three rules', 'eight units are let in'), ('A club of four', 'nobody comes out'), ('Rows', 'nobody is left over'), ('The salt', '48 divides 96'), ('Eight shuffles', '8 divides 32'),
                     ('Same size', 'and not the same club')]),
    'vi': dict(t0='Ai được vào', round='20 ghế', one='không làm ai thay đổi', unit='gỡ lại được', out='ở ngoài',
               t1='Hội năm người', times='nhân', inside='thành viên', outside='chưa được mời', t2='Các số khả nghịch của hai mươi xếp thành hàng', club='hội', by='nhân {}', four='4 · 2 = 8', two='2 · 4 = 8',
               t3='Tám lần tráo', shuffle='mỗi mũi tên là một lần tráo: nhân 2 modulo 51', t4='Hai hội bốn người', c12='12 ghế', c5='5 ghế', t5='Con đường của truyện này',
               road=[('Ba quy tắc', 'tám số được vào'), ('Hội bốn người', 'không ai ra ngoài'), ('Xếp hàng', 'không hở, không thừa'), ('Lọ muối', '48 là ước của 96'), ('Tám lần tráo', '8 là ước của 32'),
                     ('Cùng số người', 'mà khác hội')]),
}


def table(s, x0, y0, w, h, members, n, look, words):
    s.text(x0 + w / 2, y0 + h / 2 + 5, words, size=14)
    for i, a in enumerate(members):
        s.text(x0 + w * (i + 1) + w / 2, y0 + h / 2 + 6, a, bold=True)
        s.text(x0 + w / 2, y0 + h * (i + 1) + h / 2 + 6, a, bold=True)
        for j, b in enumerate(members):
            v = a * b % n
            fill, op, colour = look(v)
            s.rect(x0 + w * (j + 1), y0 + h * (i + 1), w, h, fill, INK, 1.2, 0, op)
            s.text(x0 + w * (j + 1) + w / 2, y0 + h * (i + 1) + h / 2 + 6, v, colour, bold=op > .5)


def draw(lang, t, num):
    s = Sheet(700, 316)
    cx, cy = 230, 158
    s.ring(cx, cy, 98, 98, INK, 2, dash=None)
    s.text(cx, cy + 6, t['round'], size=16)
    for k in range(20):
        x, y = place(cx, cy, 128, k, 20)
        unit = k in units(20)
        s.dot(x, y, ORANGE if k == 1 else BLUE if unit else '#fff', 17)
        s.ring(x, y, 17, 17, INK if unit else GREY, 2.4 if unit else 1.4, dash=None if unit else '4 3')
        s.text(x, y + 6, k, '#fff' if unit else INK, bold=unit, size=16)
    for y, fill, words in ((98, ORANGE, t['one']), (158, BLUE, t['unit']), (218, '#fff', t['out'])):
        s.dot(440, y, fill, 14)
        s.ring(440, y, 14, 14, GREY if fill == '#fff' else INK, 1.4 if fill == '#fff' else 2.4, dash='4 3' if fill == '#fff' else None)
        s.text(466, y + 5, words, at='start', size=15)
    s.save('01', lang, t['t0'])

    s = Sheet(700, 268)
    table(s, 110, 14, 58, 40, FIVE, 20, lambda v: (SAND, .5, INK) if v in FIVE else (ORANGE, 1, '#fff'), t['times'])
    s.rect(500, 96, 34, 28, SAND, INK, 1.2, opacity=.5)
    s.text(546, 116, t['inside'], at='start', size=15)
    s.rect(500, 142, 34, 28, ORANGE, INK, 1.2)
    s.text(546, 162, t['outside'], at='start', size=15)
    s.save('02', lang, t['t1'])

    s = Sheet(700, 262)
    left, right = rows(SMALL, 20), rows((1, 9), 20)
    for i, row in enumerate(left):
        y = 56 + 84 * i
        s.text(10, y + 6, t['by'].format(row[0]) if i else t['club'], at='start', size=15, bold=not i)
        for j, v in enumerate(row):
            s.dot(108 + 58 * j, y, BLUE if i == 0 else SAND, 21)
            s.ring(108 + 58 * j, y, 21, 21, INK, 2, dash=None)
            s.text(108 + 58 * j, y + 6, v, '#fff' if i == 0 else INK, bold=True)
    s.arrow(195, 82, 195, 114, INK, 2.2)
    s.text(195, 246, t['four'], bold=True)
    for i, row in enumerate(right):
        y = 36 + 52 * i
        s.text(430, y + 6, t['by'].format(row[0]) if i else t['club'], at='start', size=15, bold=not i)
        for j, v in enumerate(row):
            s.dot(536 + 58 * j, y, BLUE if i == 0 else SAND, 21)
            s.ring(536 + 58 * j, y, 21, 21, INK, 2, dash=None)
            s.text(536 + 58 * j, y + 6, v, '#fff' if i == 0 else INK, bold=True)
    s.text(565, 246, t['two'], bold=True)
    s.line(384, 20, 384, 246, GREY, 1.4, '5 5')
    s.save('03', lang, t['t2'])

    s = Sheet(700, 324)
    cx, cy, r = 350, 146, 112
    for k, v in enumerate(WALK):
        x, y = place(cx, cy, r, k, 8)
        u, w = place(cx, cy, r, k + 1, 8)
        dx, dy = (u - x) * .3, (w - y) * .3
        s.arrow(x + dx, y + dy, u - dx, w - dy, INK, 2.4)
        s.rect(x - 19, y - 26, 38, 52, ORANGE if k == 0 else '#fff', INK, 2, 6)
        s.text(x, y + 7, v, '#fff' if k == 0 else INK, bold=True, size=20)
    s.text(cx, cy + 7, '2⁸ = 5 · 51 + 1', bold=True)
    s.text(cx, 312, t['shuffle'], size=15)
    s.save('04', lang, t['t3'])

    s = Sheet(700, 266)
    looks = ((ORANGE, 1, '#fff'), (SAND, .5, INK), (BLUE, .3, INK), (BLUE, 1, '#fff'))
    for x0, members, n, words in ((30, (1, 5, 7, 11), 12, t['c12']), (380, (1, 2, 4, 3), 5, t['c5'])):
        table(s, x0, 10, 56, 42, members, n, lambda v, m=members: looks[m.index(v)], t['times'])
        s.text(x0 + 168, 250, words, bold=True)
    s.save('05', lang, t['t4'])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('06', lang, t['t5'])


both(draw, TEXT)
