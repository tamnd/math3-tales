"""The pictures of D1 14.6, drawn from the rows and the list in sums.py."""
from itertools import combinations
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, SAND, Sheet, both
from sums import CHAIN, EIGHT, OTHER, club, walk

RED = '#c2362b'
LOOK = {'r': (RED, ''), 'b': (BLUE, '7 6')}
TEXT = {
    'en': dict(
        r='R', b='B', step='3 places', good='no even trio', red9='place 9 red: 1, 5, 9', blue9='place 9 blue: 7, 8, 9', same='4 and 6 have the same colour', diff='4 and 6 have different colours',
        clubs=['club 1', 'club 2', 'club 3', 'club 4'], more='and so on', friends='all know each other', strangers='1, 2, 4, 7 and so on: all strangers', start='the list', pick='guest {}: {}', later='all later ones',
        road=[('Eight candles', 'no even trio'), ('Nine candles', 'always an even trio'), ('A list without an end', 'any size is not endless'),
              ('One guest at a time', 'keep an endless side'), ('A letter for each', 'it speaks for the later ones'), ('One letter is endless', 'so the group is, too')],
        titles=['Eight candles on a shelf, with equal distances between the blue candles 2, 5 and 8', 'The row red, red, blue, blue, red, red, blue, blue, and the two choices for place 9',
                'Two rows of nine candles with the order in which the colours are forced', 'Four clubs with 1, 2, 3 and 4 guests, and dashed lines between their first guests',
                'Four rows with the numbers 1 to 24, in which more and more numbers are crossed out', 'The guests 1, 2, 3, 5, 7 and 11 with lines to all later ones', 'Six steps from the candles to the endless list']),
    'vi': dict(
        r='Đ', b='X', step='3 chỗ', good='không có bộ ba cách đều', red9='chỗ 9 đỏ: 1, 5, 9', blue9='chỗ 9 xanh: 7, 8, 9', same='4 và 6 cùng màu', diff='4 và 6 khác màu',
        clubs=['câu lạc bộ 1', 'câu lạc bộ 2', 'câu lạc bộ 3', 'câu lạc bộ 4'], more='và cứ thế mãi', friends='đôi một quen nhau', strangers='1, 2, 4, 7, v.v.: đôi một lạ nhau', start='danh sách', pick='khách {}: {}', later='mọi người sau',
        road=[('Tám cây nến', 'không bộ ba cách đều'), ('Chín cây nến', 'luôn có bộ ba cách đều'), ('Danh sách vô tận', 'đông chưa phải là vô tận'),
              ('Mỗi lần một vị khách', 'giữ một bên vô tận'), ('Mỗi người một chữ cái', 'nói thay cho người sau'), ('Một chữ xuất hiện mãi', 'nên nhóm ấy vô tận')],
        titles=['Tám cây nến trên kệ, ba cây nến xanh 2, 5 và 8 cách đều nhau', 'Hàng đỏ, đỏ, xanh, xanh, đỏ, đỏ, xanh, xanh, và hai lựa chọn cho chỗ 9',
                'Hai hàng chín cây nến và thứ tự mà màu bị ép buộc', 'Bốn hội có 1, 2, 3 và 4 người, và các nét đứt nối những người đứng đầu',
                'Bốn hàng số từ 1 đến 24, mỗi hàng gạch thêm một số người', 'Các vị khách 1, 2, 3, 5, 7 và 11 với các nét nối đến mọi người sau', 'Sáu bước từ những cây nến đến danh sách vô tận']),
}


def candle(s, x, y, c, n):
    """A candle with its foot at (x, y). c is 'r', 'b' or '' for a grey one without a colour."""
    h, w = 58, 20
    s.rect(x - w / 2, y - h, w, h, '#fff' if c != 'r' else RED, LOOK[c][0] if c else GREY, 2, 3)
    if c == 'b':
        for k in range(5):
            s.path(f'M{x - w / 2} {y - 4 - 11 * k} l{w} -7', stroke=BLUE, width=4)
    if c:
        s.path(f'M{x} {y - h - 3} c-7 -7 -2 -11 0 -17 c2 6 7 10 0 17', fill='#e9a23b')
    s.rect(x - 15, y, 30, 6, SAND, INK, 1.2, 2)
    s.text(x, y + 24, n, bold=True)


def bow(s, a, b, y, high, colour, words='', dash=''):
    s.path(f'M{a} {y} Q{(a + b) / 2} {y - 2 * high} {b} {y}', stroke=colour, width=2.6, extra=f' stroke-dasharray="{dash}"' if dash else '')
    if words:
        s.text((a + b) / 2, y - high - 8, words, size=15)


def trio(t):
    s = Sheet(700, 200)
    for n in range(1, 9):
        candle(s, 70 + 80 * (n - 1), 150, 'b' if n in (2, 5, 8) else '', n)
    for a in (2, 5):
        bow(s, 70 + 80 * (a - 1), 70 + 80 * (a + 2), 66, 24, BLUE, t['step'], '7 6')
    return s


def nine(t):
    s = Sheet(700, 416)
    for k, (c, word) in enumerate((('r', t['red9']), ('b', t['blue9']))):
        y = 172 + 206 * k
        for n, letter in enumerate(EIGHT + c, 1):
            candle(s, 50 + 64 * (n - 1), y, letter, n)
        for a, b in ((1, 5), (5, 9)) if c == 'r' else ((7, 8), (8, 9)):
            bow(s, 50 + 64 * (a - 1), 50 + 64 * (b - 1), y - 84, 26 if c == 'r' else 13, LOOK[c][0], dash=LOOK[c][1])
        s.text(20, y - 142, word, at='start', bold=True)
        s.path(f'M{50 + 64 * 7.5} {y - 80} v112', stroke=GREY, width=1.6, extra=' stroke-dasharray="3 5"')
        s.text(612, y - 24, t['r'] if c == 'r' else t['b'], LOOK[c][0], bold=True, size=26)
    return s


def cases(t):
    s = Sheet(700, 424)
    first = {4: ('r', 0), 6: ('r', 0), 5: ('b', 1), 2: ('b', 2), 8: ('b', 3)}
    second = {4: ('r', 0), 5: ('r', 0), 6: ('b', 0)} | {n: (OTHER[c], i) for i, (_, _, c, n) in enumerate(CHAIN, 1)}
    for k, (row, frame, word) in enumerate(((first, (2, 5, 8), t['same']), (second, (1, 5, 9), t['diff']))):
        y = 160 + 212 * k
        s.text(20, y - 130, word, at='start', bold=True)
        for n in range(1, 10):
            x = 60 + 72 * (n - 1)
            c, step = row.get(n, ('', None))
            if n in frame:
                s.rect(x - 25, y - 86, 50, 118, 'none', INK, 2, 6)
            candle(s, x, y, c, n)
            if step is not None:
                s.text(x, y - 98, step, size=15)
    return s


def clubs(t):
    s, at = Sheet(700, 330), {}

    for k, (cx, r) in enumerate(((70, 0), (200, 26), (355, 36), (535, 44)), 1):
        some = [g for g in range(1, 11) if club(g) == k]
        for i, g in enumerate(some):
            turn = pi * (1 + 2 * i / k)
            at[g] = (cx + r * sin(turn) * -1, 160 + r * cos(turn)) if k > 1 else (cx, 160)
            if k == 2:
                at[g] = (cx, 134 + 52 * i)
        s.ring(cx, 160, 52 if k < 4 else 66, colour=GREY, dash='')
        s.text(cx, 256, t['clubs'][k - 1], bold=True)
        for a, b in combinations(some, 2):
            s.line(*at[a], *at[b], RED, 2.6)
    heads = [1, 2, 4, 7]
    for a, b in combinations(heads, 2):
        (x1, y1), (x2, y2) = at[a], at[b]
        if b != heads[heads.index(a) + 1]:
            s.path(f'M{x1} {y1} Q{(x1 + x2) / 2} {-40 if (a, b) == (1, 7) else 34} {x2} {y2}', stroke=BLUE, width=2.4, extra=' stroke-dasharray="7 6"')
        else:
            s.line(x1, y1, x2, y2, BLUE, 2.4, '7 6')
    for g, p in at.items():
        s.dot(*p, INK, 13, g)
    s.text(655, 166, '. . .', bold=True, size=22)
    s.line(60, 288, 104, 288, RED, 3)
    s.text(114, 293, t['friends'], at='start', size=15)
    s.line(60, 314, 104, 314, BLUE, 3, '7 6')
    s.text(114, 319, t['strangers'], at='start', size=15)
    return s


def steps(t):
    s, left = Sheet(700, 262), set(range(1, 25))
    for k, (g, c, rest) in enumerate(walk(24, lambda g: 'r' if g == 1 else 'b')[:4]):
        y = 44 + 58 * k
        s.text(14, y + 5, t['pick'].format(g, t[c]), LOOK[c][0], at='start', bold=True, size=15)
        for n in range(1, 25):
            x = 122 + 24.4 * (n - 1)
            if n not in left:
                continue
            gone = n != g and n not in rest
            s.text(x, y + 5, n, GREY if gone else INK, bold=not gone, size=14)
            if gone:
                s.line(x - 9, y + 9, x + 9, y - 9, INK, 1.6)
            if n == g:
                s.ring(x, y, 12.5, colour=INK, width=2, dash='')
        left = set(rest)
    return s


def letters(t):
    s = Sheet(700, 316)
    some = [(g, c) for g, c, _ in walk(24, lambda g: 'r' if g == 1 else 'b')[:6]]
    at = {g: 60 + 108 * i for i, (g, _) in enumerate(some)}
    for g, c in some:
        for h in at:
            if h > g:
                a, b = at[g], at[h]
                high = 24 + .33 * (b - a - 108)
                s.path(f'M{a} 200 Q{(a + b) / 2} {200 - 2 * high} {b} 200', stroke=LOOK[c][0], width=2.4, extra=f' stroke-dasharray="{LOOK[c][1]}"' if LOOK[c][1] else '')
    for g, c in some:
        s.dot(at[g], 200, INK, 17, g)
        s.text(at[g], 256, t[c], LOOK[c][0], bold=True, size=24)
        s.line(at[g] - 16, 266, at[g] + 16, 266, LOOK[c][0], 3, LOOK[c][1])
    s.text(660, 206, '. . .', bold=True, size=22)
    s.text(350, 300, t['more'], size=15)
    return s


def draw(lang, t, num):
    road = Sheet(700, 206)
    road.road(t['road'])
    for i, s in enumerate((trio(t), nine(t), cases(t), clubs(t), steps(t), letters(t), road)):
        s.save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
