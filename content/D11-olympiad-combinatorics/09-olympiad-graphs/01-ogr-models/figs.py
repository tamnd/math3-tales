"""The six pictures of D11 9.1, drawn from the squares, the strings and the rounds in sums.py."""
from itertools import combinations
from math import cos, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LOOP, NEXT, PLACE, START, STRINGS, TABLE, rounds

DARK, LIGHT, ROPE = '#3a3a3a', '#fffaf0', '#a8763e'
TEXT = {
    'en': dict(start='start', goal='goal', rules='two jumps from 1', floor='on the floor', pulled='pulled open', four='4 strings', after='after round', begin='start',
               circle='nine wrestlers, 4 fights each', crews='five crews, 10 people', names=['lamps', 'soup', 'ropes', 'tickets', 'bell'],
               road=[('The box', 'nine squares, four knights'), ('Posts and ropes', 'who can jump where'), ('Pull it open', 'one loop of eight'),
                     ('Nobody overtakes', 'the order stays'), ('At least 16', 'four steps for each'), ('16 is enough', 'four rounds')],
               titles=['Two boards of nine squares. At the start the white knights are on 1 and 3 and the black ones on 7 and 9. At the goal they have changed places',
                       'Left nine cards on the floor with eight crossing strings, a cat on card 5. Right the same strings as one loop 1, 6, 7, 2, 9, 4, 3, 8',
                       'The loop of eight cards with the knights A on 1, B on 7, C on 9 and D on 3. Two arrows lead from 1 to 9, each over four strings',
                       'Five small boards and five small loops: the places of A, B, C and D at the start and after each of the four rounds',
                       'Left nine points in a circle with 18 ropes. Right five points, each two joined, 10 ropes',
                       'Six steps: the box, posts and ropes, pull it open, nobody overtakes, at least 16, 16 is enough']),
    'vi': dict(start='lúc đầu', goal='lúc cuối', rules='hai nước nhảy từ ô 1', floor='trên sàn', pulled='kéo ra', four='4 sợi dây', after='sau lượt', begin='lúc đầu',
               circle='chín đô vật, mỗi người 4 trận', crews='năm đội, 10 người', names=['đèn', 'nấu súp', 'dây', 'bán vé', 'chuông'],
               road=[('Chiếc hộp', 'chín ô, bốn con mã'), ('Cọc và dây', 'từ đâu nhảy được tới đâu'), ('Kéo ra', 'một vòng tám thẻ'),
                     ('Không ai vượt ai', 'thứ tự giữ nguyên'), ('Ít nhất 16', 'mỗi con bốn bước'), ('16 là đủ', 'bốn lượt')],
               titles=['Hai bàn chín ô. Lúc đầu mã trắng ở ô 1 và 3, mã đen ở ô 7 và 9. Lúc cuối chúng đã đổi chỗ',
                       'Bên trái là chín tấm thẻ trên sàn với tám sợi dây bắt chéo, mèo nằm ở thẻ 5. Bên phải vẫn các sợi dây ấy thành một vòng 1, 6, 7, 2, 9, 4, 3, 8',
                       'Vòng tám tấm thẻ với mã A ở 1, B ở 7, C ở 9, D ở 3. Hai mũi tên đi từ 1 đến 9, mỗi mũi tên qua bốn sợi dây',
                       'Năm bàn nhỏ và năm vòng nhỏ: chỗ của A, B, C, D lúc đầu và sau mỗi lượt trong bốn lượt',
                       'Bên trái là chín điểm trên vòng tròn với 18 sợi dây. Bên phải là năm điểm, hai điểm nào cũng nối nhau, 10 sợi dây',
                       'Sáu bước: chiếc hộp, cọc và dây, kéo ra, không ai vượt ai, ít nhất 16, 16 là đủ']),
}
HORSE = 'M-13 17L-11 9C-8 3 -2 0 -3 -4C-7 -1 -11 1 -14 -2L-16 -6C-13 -10 -10 -12 -7 -16L-6 -22L-1 -17C9 -15 13 -5 13 17Z'


def knight(s, x, y, white, k=1.0, name=''):
    fill, edge = (LIGHT, INK) if white else (DARK, INK)
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="{HORSE}" fill="{fill}" stroke="{edge}" stroke-width="2" stroke-linejoin="round"/>'
          f'<circle cx="-5" cy="-10" r="1.8" fill="{INK if white else "#fff"}"/></g>')
    if name:
        s.text(x + 3 * k, y + 13 * k, name, INK if white else '#fff', size=max(14, 14 * k), bold=True)


def board(s, x0, y0, a, at, names=False, k=1.0, numbers=True):
    for n, (c, r) in PLACE.items():
        s.rect(x0 + c * a, y0 + r * a, a, a, SAND if (c + r) % 2 == 0 else '#dfe7ee', INK, 1.2)
        if numbers:
            s.text(x0 + c * a + 11, y0 + r * a + 17, n, GREY, size=14)
    for name, n in at.items():
        c, r = PLACE[n]
        knight(s, x0 + (c + .55) * a, y0 + (r + .55) * a, name in 'ad', k, name.upper() if names else '')


def middle(x0, y0, a, n):
    c, r = PLACE[n]
    return x0 + (c + .5) * a, y0 + (r + .5) * a


def on_loop(x, y, r):
    return {n: (x + r * sin(radians(45 * i)), y - r * cos(radians(45 * i))) for i, n in enumerate(LOOP)}


def card(s, x, y, n, r=15):
    s.rect(x - r, y - r, 2 * r, 2 * r, '#fff', INK, 1.5, 4)
    s.text(x, y + 6, n, size=16, bold=True)


def box(t, num):
    s, a = Sheet(700, 290), 72
    board(s, 30, 50, a, START)
    board(s, 454, 50, a, dict(a=9, b=3, c=1, d=7))
    s.text(138, 34, t['start'], size=16, bold=True)
    s.text(562, 34, t['goal'], size=16, bold=True)
    b, x0, y0 = 44, 284, 92
    for n, (c, r) in PLACE.items():
        s.rect(x0 + c * b, y0 + r * b, b, b, '#fff', GREY, 1)
    for n in NEXT[1]:
        s.arrow(*middle(x0, y0, b, 1), *middle(x0, y0, b, n), ORANGE, 3)
        x, y = middle(x0, y0, b, n)
        s.text(x + (14 if n == 6 else 0), y + (5 if n == 6 else 17), n, size=14, bold=True)
    s.dot(*middle(x0, y0, b, 1), ORANGE, 6)
    s.text(350, 252, t['rules'], size=14)
    return s


def translation(t, num):
    s, a, x0, y0 = Sheet(700, 340), 88, 30, 46
    for n, (c, r) in PLACE.items():
        s.rect(x0 + c * a, y0 + r * a, a, a, SAND if (c + r) % 2 == 0 else '#dfe7ee', '#b9b9b9', 1)
    for p, q in STRINGS:
        s.line(*middle(x0, y0, a, p), *middle(x0, y0, a, q), ROPE, 3)
    for n in PLACE:
        if n != 5:
            card(s, *middle(x0, y0, a, n), n)
    x, y = middle(x0, y0, a, 5)
    card(s, x, y + 16, 5, 13)
    s.add(kit.cat(x - 2, y + 3, .48))
    at = on_loop(540, 178, 118)
    for p, q in STRINGS:
        s.line(*at[p], *at[q], ROPE, 3)
    for n, p in at.items():
        card(s, *p, n)
    card(s, 540, 182, 5)
    s.arrow(330, 178, 390, 178, GREY, 3)
    s.text(162, 32, t['floor'], size=16, bold=True)
    s.text(540, 32, t['pulled'], size=16, bold=True)
    return s


def order(t, num):
    s = Sheet(700, 360)
    x, y, r = 350, 180, 112
    at = on_loop(x, y, r)
    for p, q in STRINGS:
        s.line(*at[p], *at[q], ROPE, 3)
    for n, p in at.items():
        card(s, *p, n)
    for name, n in START.items():
        u, v = (at[n][0] - x) / r, (at[n][1] - y) / r
        knight(s, x + u * (r + 38), y + v * (r + (42 if v > 0 else 36)), name in 'ad', 1, name.upper())
    for side, colour in ((1, BLUE), (-1, ORANGE)):
        pts = [(x + side * 78 * sin(radians(d)), y - 78 * cos(radians(d))) for d in range(16, 158, 4)]
        s.curve(pts, colour, 3)
        s.arrow(*pts[-2], x + side * 78 * sin(radians(163)), y - 78 * cos(radians(163)), colour, 3)
        s.text(x + side * 39, y + 5, t['four'], colour, size=14, bold=True)
    s.add(kit.person('magnus', 90, 345, 1.0, 1, 15))
    s.add(kit.person('alice', 600, 345, 1.0, -1, 20))
    return s


def four(t, num):
    s = Sheet(700, 330)
    for i, at in enumerate(rounds()):
        x = 12 + i * 138
        board(s, x + 4, 44, 39, at, True, .62, False)
        s.text(x + 62, 28, t['begin'] if i == 0 else f"{t['after']} {i}", size=15, bold=True)
        p = on_loop(x + 62, 246, 41)
        for a, b in STRINGS:
            s.line(*p[a], *p[b], ROPE, 2)
        where = {n: k for k, n in at.items()}
        for n, (u, v) in p.items():
            if n in where:
                white = where[n] in 'ad'
                s.add(f'<circle cx="{u:.1f}" cy="{v:.1f}" r="12" fill="{LIGHT if white else DARK}" stroke="{INK}" stroke-width="1.8"/>')
                s.text(u, v + 5, where[n].upper(), INK if white else '#fff', size=14, bold=True)
            else:
                s.dot(u, v, GREY, 4)
            d = (41 + (21 if n in where else 15)) / 41
            s.text(x + 62 + (u - x - 62) * d, 246 + (v - 246) * d + 5, n, GREY, size=14)
    return s


def posts(t, num):
    s = Sheet(700, 330)
    c = [(180 + 112 * sin(radians(40 * i)), 176 - 112 * cos(radians(40 * i))) for i in range(9)]
    for i, j in combinations(range(9), 2):
        if j in TABLE[i]:
            s.line(*c[i], *c[j], ROPE, 2)
    for p in c:
        s.dot(*p, BLUE, 9)
    s.text(180, 28, t['circle'], size=16, bold=True)
    c = [(525 + 108 * sin(radians(72 * i)), 186 - 108 * cos(radians(72 * i))) for i in range(5)]
    for i, j in combinations(range(5), 2):
        s.line(*c[i], *c[j], ROPE, 2.5)
    for (x, y), name, (dx, dy, at) in zip(c, t['names'], ((16, -4, 'start'), (16, 6, 'start'), (14, 20, 'start'), (-14, 20, 'end'), (-16, 6, 'end')), strict=False):
        s.dot(x, y, ORANGE, 10)
        s.text(x + dx, y + dy, name, at=at, size=15)
    s.text(525, 28, t['crews'], size=16, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, f in enumerate((box, translation, order, four, posts, road)):
        f(t, num).save(f'0{i + 1}', lang, t['titles'][i])


both(draw, TEXT)
