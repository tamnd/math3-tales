"""The 3 pictures of the workshop: the 55 messages after one turn, the necklaces of beans, the three sums of the trick."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from math import cos, pi, sin

from postoffice import BLUE, BRASS, INK, ORANGE, SAND, SOFT
from sheet import Sheet, both
from sums import TRICK, back, groups

RED = '#b4432e'
TEXT = {
    'en': dict(
        titles=['The 55 messages after one turn', 'Necklaces of five beans and a row of four', 'Three sums and three numbers'],
        by5='remainder by 5', by11='remainder by 11', yes='comes back', no='does not', four='four beans: back after two moves', five='five beans: back after five moves', says='he says', take='105'),
    'vi': dict(
        titles=['55 lời nhắn sau một vòng quay', 'Các chuỗi năm hạt và một hàng bốn hạt', 'Ba tổng và ba số'],
        by5='dư khi chia cho 5', by11='dư khi chia cho 11', yes='trở lại', no='không trở lại', four='bốn hạt: trở lại sau hai lần chuyển', five='năm hạt: trở lại sau năm lần chuyển', says='bạn ấy nói', take='105'),
}


def boxes(t, num):
    s, w, h, x0, y0 = Sheet(700, 312), 54, 40, 86, 60
    good = set(back(1))
    s.text(x0 + 11 * w / 2, 22, t['by11'], size=16, bold=True)
    s.text(8, 22, t['by5'], at='start', size=16, bold=True)
    for c in range(11):
        s.text(x0 + w * (c + .5), 48, c, SOFT, size=16)
    for r in range(5):
        s.text(x0 - 22, y0 + h * (r + .5) + 6, r, SOFT, size=16)
    for m in range(55):
        x, y, yes = x0 + w * (m % 11), y0 + h * (m % 5), m in good
        s.rect(x + 2, y + 2, w - 4, h - 4, BLUE if yes else SAND, INK if yes else BRASS, 3 if yes else 1, 4)
        s.text(x + w / 2, y + h / 2 + 6, m, '#fff' if yes else INK, size=17, bold=yes)
    for x, yes, word in ((200, True, t['yes']), (400, False, t['no'])):
        s.rect(x, 276, 30, 24, BLUE if yes else SAND, INK if yes else BRASS, 3 if yes else 1, 4)
        s.text(x + 40, 294, word, at='start', size=16)
    return s


def bean(s, x, y, red):
    s.ring(x, y, 11, 11, INK, 2, None)
    s.dot(x, y, RED if red else '#fff', 10)
    if red:
        s.dot(x, y, '#fff', 3)


def necklace(s, cx, cy, row, r=34):
    s.ring(cx, cy, r, r, BRASS, 2.5, None)
    for k, one in enumerate(row):
        a = 2 * pi * k / len(row)
        bean(s, cx + r * sin(a), cy - r * cos(a), one == 'r')


def necklaces(t, num):
    s = Sheet(700, 300)
    rows = ('rwwww', 'rrwww', 'rwrww', 'rrrww', 'rrwrw', 'rrrrw')
    assert len(rows) == groups(5).count(5)
    s.text(350, 26, t['five'], size=17, bold=True)
    for k, row in enumerate(rows):
        necklace(s, 75 + 110 * k, 92, row)
    s.line(60, 160, 640, 160, BRASS, 1.5)
    s.text(350, 190, t['four'], size=17, bold=True)
    for k in range(3):
        row = 'rwrw'[k % 2:] + 'rwrw'[:k % 2]
        for j, one in enumerate(row):
            bean(s, 80 + 230 * k + 27 * j, 246, one == 'r')
        if k < 2:
            s.arrow(188 + 230 * k, 246, 284 + 230 * k, 246, ORANGE, 2.5)
    return s


def trick(t, num):
    s, x0, k = Sheet(700, 290), 130, 2.42
    s.text(62, 30, t['says'], size=16, bold=True)
    for n, (m, (a, b, c)) in enumerate(TRICK.items()):
        y, x, total = 46 + 82 * n, x0, 70 * a + 21 * b + 15 * c
        s.text(62, y + 24, f'{a}, {b}, {c}', size=18, bold=True)
        for part, colour in ((70 * a, BLUE), (21 * b, ORANGE), (15 * c, BRASS)):
            if part:
                s.rect(x, y, part * k, 32, colour, INK, 1.5, 3, .35)
                s.text(x + part * k / 2, y + 22, part, size=17, bold=True)
                x += part * k
        for q in range(total // 105):
            s.line(x0 + 105 * k * q + 3, y + 42, x0 + 105 * k * (q + 1) - 3, y + 42, INK, 2)
            s.text(x0 + 105 * k * (q + .5), y + 59, t['take'], size=15)
        s.line(x0 + 105 * k * (total // 105) + 2, y + 42, x, y + 42, RED, 5)
        s.text((x0 + 105 * k * (total // 105) + x) / 2, y + 62, m, RED, size=18, bold=True)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((boxes, necklaces, trick), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
