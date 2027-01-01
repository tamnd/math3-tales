"""The six pictures of the workshop of P1 6, drawn from the experiments in sums.py."""
from math import exp, pi, sqrt
from random import Random
from statistics import fmean, median

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CUBES, EVENING, LINES, MIDDLE, SPREAD, STEEP, bill, candle, lamp, row

GREEN, WALL, TEA, WAX = '#398d76', '#eef2ea', '#e8c493', '#f3dfa8'
TEXT = {
    'en': dict(
        rounds=['at the start: {} lamps', 'after 4 rounds: {}', 'after 8 rounds: {}'],
        hours='hours', early='changed in time', late='went out by itself', coins='coins for 100 {}',
        things=['candle, changed at the age of ... hours', 'lamp, changed at the age of ... months'], units=['hours', 'months'],
        wish='what she wanted', mm='millimetres', lines='lines', spins='spins', two=['average', 'median'],
        bets=['errors forwards', 'steepness of the line'], drops='drops', won='bets won, of 100', steep='steepness', height='height', pull='pull',
        titles=['Three trays with places for sixty cubes of sugar. The first is full, on the second 29 cubes are left, on the third 15',
                'A row of candles over 100 hours, some of them went out by themselves. Below are two empty charts, one for the candle and one for the lamp, with one point each',
                'Five bars between 80 and 105 millimetres and a hill with its top at 95. A dashed line stands at 100',
                'Two lines over 20 spins. The median stays near 0.3. The average jumps from about 0 to about 4 at the sixteenth spin',
                'Two charts with four empty frames each, for 1, 10, 100 and 1000 drops',
                'Alice and Oliver stand on the bank of a river and look at a kite above the roofs. One arrow shows its height, another the pull on the string']),
    'vi': dict(
        rounds=['lúc đầu: {} ngọn đèn', 'sau 4 lượt: {}', 'sau 8 lượt: {}'],
        hours='giờ', early='thay kịp', late='tự tắt', coins='xu cho 100 {}',
        things=['nến, thay lúc cháy được ... giờ', 'đèn, thay lúc cháy được ... tháng'], units=['giờ', 'tháng'],
        wish='điều cô muốn', mm='milimét', lines='số đường đã vẽ', spins='lần quay', two=['trung bình', 'trung vị'],
        bets=['sai số dọc', 'độ dốc của đường thẳng'], drops='số giọt', won='số ván thắng trong 100', steep='độ dốc', height='độ cao', pull='sức kéo',
        titles=['Ba chiếc khay, mỗi khay có chỗ cho sáu mươi viên đường. Khay đầu đầy, khay thứ hai còn 29 viên, khay thứ ba còn 15',
                'Một dãy nến nối nhau trong 100 giờ, có cây tự tắt. Phía dưới là hai biểu đồ còn trống, một cho nến và một cho đèn, mỗi biểu đồ có một điểm',
                'Năm cột từ 80 đến 105 milimét và một ngọn đồi có đỉnh ở 95. Đường nét đứt đứng ở 100',
                'Hai đường qua 20 lần quay. Trung vị ở gần 0,3. Trung bình nhảy từ gần 0 lên gần 4 ở lần quay thứ mười sáu',
                'Hai biểu đồ, mỗi biểu đồ có bốn khung trống cho 1, 10, 100 và 1000 giọt',
                'Alice và Oliver đứng bên bờ sông nhìn con diều trên những mái nhà. Một mũi tên chỉ độ cao, một mũi tên chỉ sức kéo trên dây']),
}


def trays(t, num):
    s = Sheet(700, 210)
    order = list(range(CUBES))
    Random(3).shuffle(order)
    for n, (k, words) in enumerate(zip((0, 4, 8), t['rounds'], strict=True)):
        left, here = 22 + 226 * n, set(order[:EVENING[k]])
        s.text(left + 102, 30, words.format(EVENING[k]), size=16, bold=True)
        s.rect(left, 46, 204, 144, '#b98d5f', INK, 2, 10)
        s.rect(left + 7, 53, 190, 130, SAND, None, 0, 6)
        for c in range(CUBES):
            x, y = left + 13 + 18 * (c % 10), 59 + 20 * (c // 10)
            if c in here:
                s.rect(x, y, 15, 15, '#ffffff', INK, 1.4, 2)
            else:
                s.dot(x + 7.5, y + 7.5, '#cdb48f', 2)
    return s


def bills(t, num):
    s = Sheet(700, 460)
    x = lambda v: 40 + 6.2 * v
    start = 0
    for end, dark in row(10):
        s.rect(x(start) + 1, 58, x(end) - x(start) - 2, 30, ORANGE if dark else WAX, INK, 1.2, 3)
        start = end
    for v in range(0, 101, 20):
        s.line(x(v), 92, x(v), 98, GREY, 1.5)
        s.text(x(v), 116, v, size=14)
    s.text(x(100), 138, t['hours'], at='end', size=14)
    s.rect(40, 24, 18, 18, WAX, INK, 1.2, 3)
    s.text(66, 38, t['early'], at='start', size=15)
    s.rect(270, 24, 18, 18, ORANGE, INK, 1.2, 3)
    s.text(296, 38, t['late'], at='start', size=15)
    for left, top, step, thing, colour, name, unit in ((66, 12, 2, candle, ORANGE, *[t[w][0] for w in ('things', 'units')]), (406, 30, 5, lamp, BLUE, *[t[w][1] for w in ('things', 'units')])):
        px, py = lambda a, left=left, top=top: left + 264 * a / top, lambda c: 398 - 2 * c
        for c in range(0, 101, 20):
            s.line(left, py(c), left + 264, py(c), PALE, 1.2)
            s.text(left - 8, py(c) + 5, c, at='end', size=14)
        for a in range(0, top + 1, step):
            s.line(px(a), py(0), px(a), py(0) + 5, GREY, 1.5)
            s.text(px(a), py(0) + 21, a, size=14)
        s.line(left, py(0), left + 264, py(0), GREY, 2)
        s.line(left, py(0), left, py(106), GREY, 2)
        s.text(left - 26, 176, t['coins'].format(unit), at='start', size=15, bold=True)
        s.text(left + 132, 442, name, colour, size=15, bold=True)
        s.dot(px(10), py(bill(thing, 10)), colour, 6)
        s.text(px(10) + 10, py(bill(thing, 10)) + 20, num(bill(thing, 10), 1), colour, 'start', 15, True)
    return s


def lines(t, num):
    s = Sheet(700, 330)
    x, y, h = lambda v: 110 + 15 * (v - 75), 272, 21
    for c in range(0, 11, 2):
        s.line(x(75), y - h * c, x(110), y - h * c, PALE, 1.2)
        s.text(x(75) - 8, y - h * c + 5, c, at='end', size=14)
    for a in range(80, 105, 5):
        n = sum(a < v <= a + 5 for v in LINES)
        s.rect(x(a) + 1, y - h * n, 73, h * n, TEA, INK, 1.2)
    hill = lambda v: 30 * 5 * exp(-((v - MIDDLE) / SPREAD)**2 / 2) / (SPREAD * sqrt(2 * pi))
    s.curve([(x(75 + .25 * k), y - h * hill(75 + .25 * k)) for k in range(141)], BLUE, 3.5)
    s.line(x(75), y, x(110), y, GREY, 2)
    for v in range(75, 111, 5):
        s.line(x(v), y, x(v), y + 5, GREY, 1.5)
        s.text(x(v), y + 22, v, size=14)
    s.line(x(100), y, x(100), 34, INK, 2, '6 5')
    s.text(x(100) + 8, 42, t['wish'], at='start', size=16, bold=True)
    s.text(x(75) - 26, 36, t['lines'], at='start', size=15, bold=True)
    s.text(x(110), y + 46, t['mm'], at='end', size=14)
    return s


def spins(t, num):
    s = Sheet(700, 330)
    x, y = lambda k: 60 + 28 * k, lambda v: 268 - 27 * v
    for v in range(0, 9, 2):
        s.line(x(0), y(v), x(20), y(v), GREY if v == 0 else PALE, 2 if v == 0 else 1.2)
        s.text(x(0) - 8, y(v) + 5, v, at='end', size=14)
    for k in range(1, 21):
        if k == 1 or k % 5 == 0:
            s.text(x(k), y(0) + 34, k, size=14)
    s.text(x(20), y(0) + 56, t['spins'], at='end', size=14)
    for f, colour in ((median, GREEN), (fmean, ORANGE)):
        points = [(x(k), y(f(STEEP[:k]))) for k in range(1, 21)]
        s.curve(points, colour, 6 if f is median else 2.5)
        for p in points:
            s.dot(*p, colour, 6.5 if f is median else 3.5)
    s.text(x(0) - 26, 26, t['steep'], at='start', size=15, bold=True)
    s.text(x(16) - 14, y(3.9), t['two'][0], ORANGE, 'end', 16, True)
    s.text(x(17.4), y(.9), t['two'][1], GREEN, 'start', 16, True)
    return s


def bets(t, num):
    s = Sheet(700, 290)
    for left, name, colour in ((62, t['bets'][0], BLUE), (396, t['bets'][1], ORANGE)):
        y = lambda v: 236 - 1.6 * v
        s.text(left + 136, 26, name, colour, size=16, bold=True)
        for v in (0, 50, 90, 100):
            s.line(left, y(v), left + 272, y(v), INK if v == 90 else PALE, 1.5, '6 5' if v == 90 else '')
            s.text(left - 8, y(v) + (9 if v == 90 else 3), v, at='end', size=14)
        for k, n in enumerate((1, 10, 100, 1000)):
            s.rect(left + 14 + 64 * k, y(100), 50, 160, 'none', GREY, 1.5, 2)
            s.text(left + 39 + 64 * k, y(100) + 100, '?', colour, size=24, bold=True)
            s.text(left + 39 + 64 * k, y(0) + 20, n, size=14)
        s.line(left, y(0), left + 272, y(0), GREY, 2)
        s.text(left + 272, y(0) + 42, t['drops'], at='end', size=14)
    s.text(30, 52, t['won'], at='start', size=14)
    return s


def kite(t, num):
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, WALL)
    for left, w, h, colour in ((330, 74, 96, '#c9a27e'), (404, 60, 124, '#b9c2b0'), (464, 88, 84, '#d6b58e'), (552, 66, 112, '#a9b6bd'), (618, 82, 90, '#c9a27e')):
        s.rect(left, 330 - h, w, h, colour, INK, 1.5)
        s.poly([(left - 5, 330 - h), (left + w / 2, 330 - h - 34), (left + w + 5, 330 - h)], '#8a5a44', INK, 1.5)
        for k in (0, 1):
            s.rect(left + w * (.22 + .36 * k), 330 - h + 22, 13, 18, '#fff3c4', INK, 1)
    s.rect(0, 330, 700, 70, '#b7d3dc')
    for k in range(9):
        s.line(330 + 42 * k, 352 + 14 * (k % 3), 354 + 42 * k, 352 + 14 * (k % 3), '#ffffff', 2)
    s.rect(0, 330, 300, 70, SAND)
    cx, cy = 280, 74
    s.curve([(cx + 200 * k / 40 + 3, cy + 36 + 112 * (k / 40)**1.35) for k in range(41)], INK, 1.8)
    s.poly([(cx, cy - 46), (cx + 34, cy), (cx, cy + 46), (cx - 34, cy)], ORANGE, INK, 2)
    s.line(cx, cy - 46, cx, cy + 46, INK, 1.5)
    s.line(cx - 34, cy, cx + 34, cy, INK, 1.5)
    s.curve([(cx - 34 - 6 * k, cy + 8 + 5 * k + (7 if k % 2 else -7)) for k in range(9)], BLUE, 2.5)
    s.arrow(176, 326, 176, cy, INK, 2)
    s.line(166, cy, 236, cy, GREY, 1.5, '5 5')
    s.text(166, 206, t['height'], at='end', size=17, bold=True)
    s.arrow(cx + 74, cy + 54, cx + 42, cy + 30, '#b3261e', 4)
    s.text(cx + 62, cy + 26, t['pull'], '#b3261e', 'start', 17, True)
    s.add(kit.person('alice', 50, 372, .9, 1), kit.person('oliver', 112, 372, .9, 1))
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((trays, bills, lines, spins, bets, kite), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
