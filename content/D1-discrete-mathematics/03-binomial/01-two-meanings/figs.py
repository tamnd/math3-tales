"""The pictures of tale 3.1: the stair, the ten ways, a crew as a way, two heaps of crews, a stone under water, the slanting line."""
from itertools import pairwise

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CREWS, STAIR, WAYS, way

TEXT = {
    'en': dict(
        titles=['The first six steps of the harbour stair with one bare stone', 'The ten ways down to the bare stone', 'The crew BD as a way down',
                'The ten crews in two heaps, with E and without E', 'Steps 0 to 5 above the water and step 10 below it', 'The stones 1, 3, 6, 10 and 15 on a slanting line, and the 35 one hop below its end'],
        step='step', place='place 2', left='last hop to the left: 6 ways', right='last hop to the right: 4 ways', L='L', R='R', no='no', yes='yes', boat='the boat: B and D',
        withe='with E: 4 crews', without='without E: 6 crews', water='water', ten='step 10', sea='place 4'),
    'vi': dict(
        titles=['Sáu bậc đầu của bậc thang bến cảng, có một viên đá trống', 'Mười đường xuống viên đá trống', 'Đội BD vẽ thành một đường xuống',
                'Mười đội chèo chia hai nhóm, có E và không có E', 'Các bậc từ 0 đến 5 trên mặt nước và bậc 10 dưới nước', 'Các viên đá 1, 3, 6, 10, 15 trên một đường chéo, và số 35 cách một cú nhảy'],
        step='bậc', place='vị trí 2', left='cú nhảy cuối sang trái: 6 đường', right='cú nhảy cuối sang phải: 4 đường', L='T', R='P', no='không', yes='có', boat='trên thuyền: B và D',
        withe='có E: 4 đội', without='không có E: 6 đội', water='mặt nước', ten='bậc 10', sea='vị trí 4'),
}


def stone(s, x, y, words, w=62, h=36, fill=SAND, stroke=GREY, bold=False):
    s.rect(x - w / 2, y - h / 2, w, h, fill, stroke, r=6)
    s.text(x, y + 6, words, bold=bold)


def place(n, k, x0=370, y0=34, dx=74, dy=46):
    return x0 + (k - n / 2) * dx, y0 + n * dy


def stair(t, num):
    s = Sheet(700, 312)
    for n, row in enumerate(STAIR[:6]):
        s.text(14, place(n, 0)[1] + 6, f"{t['step']} {n}", at='start')
        for k in (-1, n + 1):
            s.text(place(n, k)[0], place(n, k)[1] + 6, 0, GREY)
        for k, v in enumerate(row):
            bare = (n, k) == (5, 2)
            stone(s, *place(n, k), '?' if bare else v, fill='#f8d9bd' if bare else SAND, stroke=ORANGE if bare else GREY, bold=bare)
    s.arrow(place(4, 1)[0] + 6, place(4, 1)[1] + 19, place(5, 2)[0] - 9, place(5, 2)[1] - 19, ORANGE, 2.5, head=9)
    s.arrow(place(4, 2)[0] - 6, place(4, 2)[1] + 19, place(5, 2)[0] + 9, place(5, 2)[1] - 19, ORANGE, 2.5, head=9)
    s.text(place(5, 2)[0], 301, t['place'], size=15)
    return s


def ways(t, num):
    s = Sheet(700, 350)
    left, right = [w for w in WAYS if w[-1] == 'L'], [w for w in WAYS if w[-1] == 'R']
    for group, top, name in ((left, 40, 'left'), (right, 215, 'right')):
        s.text(20, top - 16, t[name], at='start', bold=True)
        for i, w in enumerate(group):
            x0 = 66 + 113 * i
            for n in range(6):
                for k in range(n + 1):
                    s.dot(*place(n, k, x0, top, 18, 18), '#cfcabd', 3.5)
            k, points = 0, [place(0, 0, x0, top, 18, 18)]
            for n, hop in enumerate(w, 1):
                k += hop == 'R'
                points.append(place(n, k, x0, top, 18, 18))
            s.curve(points, BLUE, 3)
            s.dot(*points[-1], ORANGE, 6)
            s.text(x0, top + 117, ' '.join(t[h] for h in w), size=15)
    return s


def crew(t, num):
    s = Sheet(700, 290)
    hops, k = way('BD'), 0
    for n in range(6):
        for j in range(n + 1):
            s.dot(*place(n, j, 490, 26, 48, 46), '#cfcabd', 7)
    points = [place(0, 0, 490, 26, 48, 46)]
    for n, hop in enumerate(hops, 1):
        k += hop == 'R'
        points.append(place(n, k, 490, 26, 48, 46))
    for i, (a, b) in enumerate(pairwise(points)):
        s.arrow(*a, *b, ORANGE if hops[i] == 'R' else BLUE, 3.5)
    s.dot(*points[-1], INK, 8)
    for i, (r, hop) in enumerate(zip('ABCDE', hops, strict=True)):
        y = 49 + 46 * i
        s.dot(60, y, ORANGE if hop == 'R' else BLUE, 16, r)
        s.text(100, y + 6, t['yes'] if hop == 'R' else t['no'], at='start', bold=hop == 'R')
        s.arrow(182, y - 9, 200 if hop == 'R' else 164, y + 9, ORANGE if hop == 'R' else BLUE, 3)
        s.text(222, y + 6, t[hop], at='start')
        s.line(250, y, 350, y, PALE, 1.5, '4 5')
    s.text(40, 284, t['boat'], at='start', bold=True)
    return s


def heaps(t, num):
    s = Sheet(700, 180)
    a, b = [c for c in CREWS if 'E' in c], [c for c in CREWS if 'E' not in c]
    for group, x0, name, colour in ((a, 30, 'withe', ORANGE), (b, 350, 'without', BLUE)):
        s.text(x0, 30, t[name], at='start', bold=True)
        for i, c in enumerate(group):
            s.cell(x0 + (i % 3) * 95, 48 + (i // 3) * 58, 84, 46, c, colour, .22)
    s.line(325, 20, 325, 160, GREY, 1.5, '6 5')
    return s


def deep(t, num):
    s = Sheet(700, 330)
    s.rect(0, 178, 700, 152, BLUE, opacity=.13)
    s.line(0, 178, 700, 178, BLUE, 2)
    s.text(690, 170, t['water'], at='end', size=15)
    for n in range(11):
        for k in range(n + 1):
            x, y = place(n, k, 385, 20, 54, 28)
            deep_one = (n, k) == (10, 4)
            if n <= 5 or deep_one:
                stone(s, x, y, STAIR[n][k], 48, 24, '#f8d9bd' if deep_one else SAND, ORANGE if deep_one else GREY, deep_one)
            else:
                s.rect(x - 24, y - 12, 48, 24, '#fff', '#b9c6d3', r=6, opacity=.6)
    for n in range(5, 11):
        s.text(12, place(n, 0, 385, 20, 54, 28)[1] + 6, f"{t['step']} {n}", at='start', size=14, bold=n == 10)
    s.text(place(10, 4, 385, 20, 54, 28)[0], 326, t['sea'], size=14)
    return s


def line(t, num):
    s = Sheet(700, 326)
    s.rect(0, 238, 700, 88, BLUE, opacity=.13)
    s.line(0, 238, 700, 238, BLUE, 2)
    s.text(690, 230, t['water'], at='end', size=15)
    s.line(*place(2, 2, 370, 24, 74, 40), *place(6, 2, 370, 24, 74, 40), ORANGE, 40)
    for n in range(8):
        s.text(14, place(n, 0, 370, 24, 74, 40)[1] + 6, f"{t['step']} {n}", at='start', size=15)
        for k in range(n + 1):
            on, end = k == 2 and 2 <= n <= 6, (n, k) == (7, 3)
            if n < 6 or on or end:
                stone(s, *place(n, k, 370, 24, 74, 40), STAIR[n][k], 58, 28, '#f8d9bd' if on else SAND, ORANGE if on or end else GREY, on or end)
            else:
                x, y = place(n, k, 370, 24, 74, 40)
                s.rect(x - 29, y - 14, 58, 28, '#fff', '#b9c6d3', r=6, opacity=.6)
    (a, b), (c, d) = place(6, 2, 370, 24, 74, 40), place(7, 3, 370, 24, 74, 40)
    s.arrow(a + 6, b + 15, c - 8, d - 15, INK, 2.5, head=9)
    return s


def draw(lang, t, num):
    for n, picture in enumerate((stair, ways, crew, heaps, deep, line), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
