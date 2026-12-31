"""The pictures of D1 14.2, drawn from the plans in sums.py."""
from itertools import combinations
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, PALE, SAND, Sheet, both
from sums import RED8, RED17, RING, bounds

RED = '#c2362b'
TEXT = {
    'en': dict(
        rooms=['red room', 'blue room'], who=['he knows them all', 'he knows nobody here'], admiral='the admiral', ninth='the ninth guest', need=['a red pair or', 'four strangers: sure', 'with 4 guests'],
        need2=['a red or a', 'blue trio: sure', 'with 6 guests'], more='friends', side='strangers', nine='nine guests, 3 red ends each', eight='a plan for eight',
        ends='27 ends: one is left over', chair='the red lines of chair 0', allred='all red lines', ring='chairs 1, 2, 4, 8, 9, 13, 15, 16',
        road=[('Split at one guest', 'a red and a blue room'), ('Add two numbers', 'R(4,4) is at most 20'), ('Count line ends', 'now at most 18'),
              ('Draw one plan', '17 chairs in a circle'), ('No four alike', 'so more than 17'), ('Both halves', 'R(4,4) = 18')],
        titles=['A guest between two rooms: red lines to the red room, dashed blue lines to the blue room', 'A table of sums: 2 3 4 5, 3 6 10 15, 4 10 20 35, 5 15 35 70',
                'Nine guests with three red ends each, and a plan for eight guests in a circle',
                'Seventeen chairs in a circle: the eight red lines of chair 0, and all 68 red lines',
                'Eight chairs in a ring with four cross lines', 'Six steps to the number 18']),
    'vi': dict(
        rooms=['phòng đỏ', 'phòng xanh'], who=['ông quen tất cả', 'ông không quen ai'], admiral='ông đô đốc', ninth='vị khách thứ chín', need=['một cặp quen nhau hoặc', 'bốn người lạ: chắc chắn', 'khi có 4 khách'],
        need2=['bộ ba đỏ hoặc', 'bộ ba xanh: chắc chắn', 'khi có 6 khách'], more='người quen', side='người lạ', nine='chín người, mỗi người 3 đầu nét đỏ', eight='sơ đồ cho tám người',
        ends='27 đầu nét: lẻ ra một', chair='các nét đỏ của ghế 0', allred='tất cả các nét đỏ', ring='ghế 1, 2, 4, 8, 9, 13, 15, 16',
        road=[('Chia theo một người', 'phòng đỏ, phòng xanh'), ('Cộng hai số', 'R(4,4) không quá 20'), ('Đếm đầu nét', 'giờ không quá 18'),
              ('Vẽ một sơ đồ', '17 ghế quanh bàn'), ('Không có nhóm bốn', 'nên phải hơn 17'), ('Đủ hai nửa', 'R(4,4) = 18')],
        titles=['Một vị khách đứng giữa hai căn phòng: nét đỏ sang phòng đỏ, nét xanh đứt sang phòng xanh', 'Bảng cộng dồn: 2 3 4 5, 3 6 10 15, 4 10 20 35, 5 15 35 70',
                'Chín vị khách, mỗi người có ba đầu nét đỏ, và một sơ đồ cho tám vị khách ngồi vòng tròn',
                'Mười bảy chiếc ghế xếp vòng tròn: tám nét đỏ của ghế 0, và tất cả 68 nét đỏ',
                'Tám chiếc ghế trong một vòng, có bốn nét bắc ngang', 'Sáu bước đến con số 18']),
}


def circle(n, cx, cy, r):
    return [(cx + r * sin(2 * pi * i / n), cy - r * cos(2 * pi * i / n)) for i in range(n)]


def rooms(t):
    s = Sheet(700, 330)
    for x, colour, room, who, need in ((14, RED, t['rooms'][0], t['who'][0], t['need']), (456, BLUE, t['rooms'][1], t['who'][1], t['need2'])):
        s.rect(x, 14, 230, 302, colour, colour, 2, 8, .07)
        s.text(x + 115, 42, room, bold=True)
        s.text(x + 115, 64, who, size=15)
        for i, words in enumerate(need):
            s.text(x + 115, 246 + 22 * i, words, size=15, bold=i == 2)
    a = (350, 150)
    for x, y in ((206, 96), (150, 150), (206, 204)):
        s.line(*a, x, y, RED, 3)
        s.dot(x, y, GREY, 9)
    for x, y in ((494, 90), (560, 120), (620, 150), (560, 180), (494, 210)):
        s.line(*a, x, y, BLUE, 3, '7 6')
        s.dot(x, y, GREY, 9)
    s.dot(*a, INK, 15, 'A')
    s.text(350, 192, t['admiral'], bold=True)
    s.dot(350, 250, GREY, 12, '9')
    s.text(350, 284, t['ninth'], size=15)
    return s


def table(t):
    s, b = Sheet(700, 300), bounds(5)
    x0, y0, w, h = 210, 60, 92, 50
    s.text(x0 + 2 * w, 24, t['side'], bold=True)
    s.text(110, y0 + 2 * h + 5, t['more'], bold=True)
    for i in range(4):
        s.text(x0 + i * w + w / 2 - 4, 48, i + 2, GREY)
        s.text(x0 - 20, y0 + i * h + 30, i + 2, GREY)
        for j in range(4):
            edge = i == 0 or j == 0
            four = i == j == 2
            s.cell(x0 + j * w, y0 + i * h, w - 8, h - 8, b[i + 2, j + 2], SAND if edge else RED if four else BLUE, 1 if edge else .28 if four else .13, bold=four)
    s.arrow(x0 + 2.45 * w, y0 + 1.72 * h, x0 + 2.45 * w, y0 + 2.12 * h, INK, 2, head=8)
    s.arrow(x0 + 1.76 * w, y0 + 2.42 * h, x0 + 2.12 * w, y0 + 2.42 * h, INK, 2, head=8)
    s.text(350, 286, '10 + 10 = 20', bold=True)
    return s


def nine(t):
    s = Sheet(700, 310)
    for i, (x, y) in enumerate(circle(9, 180, 135, 92)):
        for turn in (-.45, 0, .45):
            a = 2 * pi * i / 9 + pi + turn
            s.line(x, y, x + 34 * sin(a), y - 34 * cos(a), RED, 3)
        s.dot(x, y, INK, 11)
    s.text(180, 140, '9 · 3 = 27', bold=True, size=18)
    s.text(180, 272, t['nine'], bold=True)
    s.text(180, 296, t['ends'], size=15)
    at = circle(8, 520, 135, 92)
    for a, b in combinations(range(8), 2):
        if b - a in RED8:
            s.line(*at[a], *at[b], RED, 3)
        else:
            s.line(*at[a], *at[b], BLUE, 1.3, '5 6')
    for i, p in enumerate(at):
        s.dot(*p, INK, 14, i)
    s.text(520, 272, t['eight'], bold=True)
    return s


def seventeen(t):
    s = Sheet(700, 370)
    for cx, first, word in ((178, True, t['chair']), (522, False, t['allred'])):
        at = circle(17, cx, 172, 145)
        for a, b in combinations(range(17), 2):
            if (b - a) in RED17 and (a == 0 or not first):
                s.line(*at[a], *at[b], RED, 2.6 if first else 1.2)
        for i, p in enumerate(at):
            s.dot(*p, INK if not first or i == 0 or i in RED17 else GREY, 13, i)
        s.text(cx, 354, word, bold=True)
    return s


def friends(t):
    s, at = Sheet(700, 290), circle(8, 350, 130, 104)
    s.ring(350, 130, 104, colour=PALE, dash='')
    for i, j in combinations(range(8), 2):
        if (RING[j] - RING[i]) % 17 in RED17:
            s.line(*at[i], *at[j], RED, 3)
    for c, p in zip(RING, at, strict=True):
        s.dot(*p, INK, 15, c)
    s.text(350, 278, t['ring'], size=15)
    return s


def draw(lang, t, num):
    road = Sheet(700, 206)
    road.road(t['road'])
    for i, s in enumerate((rooms(t), table(t), nine(t), seventeen(t), friends(t), road)):
        s.save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
