"""The pictures of S3 1.2: seven hens, a wall with a corner, and a plus that tips over. The numbers come from sums.py."""
import sys
from math import cos, radians, sin
from pathlib import Path

import kit
from landing import cloud
from market import CREAM, DARK, cloth, guest, hand, hen
from sheet import Sheet, both
from sums import ALL, FRONT, HENS, PLUS, SCOOPS, SEEN, heaps

sys.path.append(str(Path(__file__).parents[1]))
from henhouse import CHALK, barrel, corn, cup, scoop, spoon, walking_cat

WALL, SIDE, SAND = '#8f5f43', '#754a33', '#e6d2a5'
COLOURS = ['brown', 'white', 'grey', 'brown', 'white', 'brown', 'grey']
AT = [58 + 97 * i for i in range(HENS)]


def outside(s, ground):
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.add(cloud(590, 42, .8))
    s.path(f'M0 {ground - 40} Q210 {ground - 76} 420 {ground - 44} T700 {ground - 54} V{ground} H0 Z', fill='#bcd6a0')
    s.rect(0, ground, s.w, s.h - ground, SAND)


def wall(s, right, ground, top=34):
    """The long wall of the hen house from the front, up to x = right."""
    s.rect(0, top, right, ground - top, WALL, DARK, 2)
    for y in range(top + 44, ground - 8, 44):
        s.line(0, y, right, y, '#7b4f37', 2)
    s.poly([(0, top - 26), (right + 4, top - 26), (right + 16, top + 6), (0, top + 6)], '#c9503f', '#93331f', 2)


def chalk(s, x, y, words, size=54, at='start'):
    s.text(x, y, words, CHALK, at, size, bold=True)


def flock(s, y, k=.92, food=None):
    """The seven hens, and in front of each the heaps that she has, one heap for one scoop."""
    for i, x in enumerate(AT):
        s.add(hen(x, y, k, 1, COLOURS[i]))
        for j in range(food[i] if food else 0):
            s.add(corn(x - 22 + 44 * j, y + 34, .96))


TEXT = {
    'en': dict(a=HENS, b=SCOOPS, wait='Seven hens stand in front of a barrel of corn, and Pim holds a scoop', corner='Alice stands before the front wall and sees five twos. Oliver writes two more twos round the corner', ten='Five hens have two heaps of corn each. Two hens have nothing',
               twos='Seven twos in chalk, and a hen below each of them', tip='Pim has written 7 × 2. A small plus beside it tips over', nine='Four hens have two heaps of corn, one hen has one heap, and two hens have nothing', fourteen='Each of the seven hens has two heaps of corn. Oliver stands behind them with an empty scoop, and Alice beside him',
               cat='On the wall stand 7, an empty place, 2 = 14. A black cat beside it has a white cross on his side', home='Seven cups with two spoons in each'),
    'vi': dict(a=SCOOPS, b=HENS, wait='Bảy cô gà đứng trước thùng ngô, ông Pim cầm chiếc xúc', corner='Alice đứng trước bức tường dài, nhìn thấy năm số 2. Oliver viết thêm hai số 2 nữa ở bên kia góc tường', ten='Năm cô gà có mỗi cô hai đống ngô. Hai cô chẳng có gì',
               twos='Bảy số 2 viết bằng phấn, dưới mỗi số có một cô gà', tip='Ông Pim đã viết 2 × 7. Bên cạnh có một dấu cộng nhỏ đang nghiêng đi', nine='Bốn cô gà có hai đống ngô, một cô có một đống, hai cô chẳng có gì', fourteen='Cả bảy cô gà, cô nào cũng có hai đống ngô. Oliver cầm chiếc xúc đã hết ngô đứng phía sau, cạnh Alice',
               cat='Trên tường có số 2, một chỗ trống, rồi 7 = 14. Bên cạnh là con mèo đen có dấu chéo trắng trên lưng', home='Bảy cái cốc, mỗi cốc có hai cái thìa'),
}


def draw(lang, t, num):
    # 1: seven hens wait
    s = Sheet(700, 400)
    outside(s, 150)
    s.add(barrel(560, 232, 1.15))
    x, y = hand('pim', 462, 236, 1.25, 1, 12)
    s.add(guest('pim', 462, 236, 1.25, 1, 12), scoop(x, y, .9))
    for i, (x, y) in enumerate(((70, 268), (176, 236), (286, 262), (120, 366), (236, 372), (352, 364), (474, 372))):
        s.add(hen(x, y, .98, 1, COLOURS[i]))
    s.save('01', lang, t['wait'])

    # 2: round the corner
    s = Sheet(700, 400)
    outside(s, 250)
    s.poly([(430, 34), (700, 100), (700, 236), (430, 296)], SIDE, DARK, 2)
    for a, b in ((.28, .28), (.52, .52), (.77, .77)):
        s.line(430, 34 + 262 * a, 700, 100 + 136 * b, '#5f3a27', 2)
    s.poly([(430, 8), (700, 82), (700, 108), (430, 42)], '#a83d2e', '#93331f', 2)
    wall(s, 430, 296)
    chalk(s, 18, 150, ' + '.join([str(SCOOPS)] * FRONT) + ' +', 47)
    s.add(f'<g transform="translate(446 158) skewY(4)"><text font-size="46" font-weight="600" fill="{CHALK}">{" + ".join([str(SCOOPS)] * (HENS - FRONT))}</text></g>')
    s.add(kit.person('oliver', 606, 338, 1.3, -1, 58), barrel(62, 372, .92), kit.person('alice', 190, 376, 1.4, 1, -50))
    s.save('02', lang, t['corner'])

    # 3: ten scoops
    s = Sheet(700, 220)
    s.rect(0, 0, 700, 220, SAND)
    flock(s, 136, food=heaps(SEEN))
    s.save('03', lang, t['ten'])

    # 4: count the twos
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 150, WALL)
    for y in (44, 88, 132):
        s.line(0, y, 700, y, '#7b4f37', 2)
    s.rect(0, 150, 700, 140, SAND)
    for i, x in enumerate(AT):
        chalk(s, x, 92, SCOOPS, 66, 'middle')
        if i:
            chalk(s, x - 48.5, 88, '+', 40, 'middle')
        s.line(x, 112, x, 166, CREAM, 3, '2 8')
    flock(s, 262)
    s.save('04', lang, t['twos'])

    # 5: the plus tips over
    s = Sheet(700, 380)
    s.rect(0, 0, 700, 310, WALL)
    for y in range(44, 310, 44):
        s.line(0, y, 700, y, '#7b4f37', 2)
    s.rect(0, 310, 700, 70, SAND)
    chalk(s, 290, 206, t['a'], 130, 'middle')
    chalk(s, 560, 206, t['b'], 130, 'middle')
    for x1, y1, x2, y2 in ((391, 126, 459, 194), (391, 194, 459, 126)):
        s.line(x1, y1, x2, y2, CHALK, 13)
    s.line(425, 42, 425, 90, CHALK, 7)
    s.line(401, 66, 449, 66, CHALK, 7)
    s.path('M462 52 Q486 70 470 98', stroke='#f6c84c', width=5, opacity=0, extra='stroke-linecap="round"')
    s.poly([(460, 112), (463, 92), (481, 101)], '#f6c84c')
    s.add(guest('pim', 120, 362, 1.75, 1, 38))
    x, y = hand('pim', 120, 362, 1.75, 1, 38)
    s.line(x, y, x + 15, y - 11, CHALK, 9)
    s.save('05', lang, t['tip'])

    # 6: nine scoops
    s = Sheet(700, 220)
    s.rect(0, 0, 700, 220, SAND)
    flock(s, 136, food=heaps(PLUS))
    s.save('06', lang, t['nine'])

    # 7: fourteen scoops
    s = Sheet(700, 330)
    outside(s, 130)
    s.add(kit.person('oliver', 210, 236, 1.4, 1, 10), kit.person('alice', 500, 236, 1.4, -1, -30))
    s.add(scoop(210 + 1.4 * (7 + 34 * cos(radians(10))), 236 - 1.4 * (76 + 34 * sin(radians(10))), .8, full=False))
    flock(s, 250, food=heaps(ALL))
    s.save('07', lang, t['fourteen'])

    # 8: Euclid has the sign
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 270, WALL)
    for y in range(44, 270, 44):
        s.line(0, y, 700, y, '#7b4f37', 2)
    s.rect(0, 270, 700, 80, SAND)
    chalk(s, 70, 150, t['a'], 100, 'middle')
    s.add('<ellipse cx="160" cy="116" rx="48" ry="34" fill="#a67a5f"/><path d="M124 128 Q160 92 198 110 M130 104 Q166 132 190 124" fill="none" stroke="#b9917a" stroke-width="7" stroke-linecap="round"/>')
    chalk(s, 250, 150, f'{t["b"]} = {ALL}', 100)
    s.add(walking_cat(330, 318, 1, mark=f'<path d="M-23 -23 L23 23 M23 -23 L-23 23" stroke="{CHALK}" stroke-width="10" stroke-linecap="round"/>'))
    s.add(kit.person('oliver', 612, 336, 1.45, -1, 10))
    s.save('08', lang, t['cat'])

    # 9: now you
    s = Sheet(700, 210)
    cloth(s)
    for i, x in enumerate(AT):
        two = ''.join(spoon(x - 4 + d, 88, .98, turn) for d, turn in ((-15, 76), (11, 104)))
        s.add(cup(x - 4, 172, 1.0, '#3f78b5' if i % 2 else '#cf4a3c', two))
    s.save('09', lang, t['home'])


both(draw, TEXT)
