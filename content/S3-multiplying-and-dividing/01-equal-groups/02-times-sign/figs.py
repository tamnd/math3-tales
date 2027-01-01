"""The pictures of S3 1.2: seven hens, a wall with a corner, and a plus that tips over. The numbers come from sums.py."""
import sys
from pathlib import Path

import kit
from landing import cloud
from market import CREAM, DARK, cloth, guest, hand, hen
from sheet import Sheet, both
from sums import ALL, FRONT, HENS, PLUS, SCOOPS, SEEN, heaps

sys.path.append(str(Path(__file__).parents[1]))
from henhouse import CHALK, barrel, corn, cup, scoop, spoon

CAT, WALL, SIDE, SAND = '#26241f', '#8f5f43', '#754a33', '#e6d2a5'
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
    'en': dict(a=HENS, b=SCOOPS, wait='Seven hens stand in front of a barrel of corn, and Pim holds a scoop', line='Oliver writes 2 + 2 + 2 + 2 + 2 + on a wall, and the wall ends there',
               corner='Alice stands before the front wall and sees five twos. Oliver writes two more twos round the corner', ten='Five hens have two heaps of corn each. Two hens have nothing',
               twos='Seven twos in chalk, and a hen below each of them', tip='Pim has written 7 × 2. A small plus beside it tips over', nine='Four hens have two heaps of corn, one hen has one heap, and two hens have nothing',
               cat='On the wall stand 7, an empty place, 2 = 14. A black cat beside it has a white cross on his side', home='Seven cups with two spoons in each'),
    'vi': dict(a=SCOOPS, b=HENS, wait='Bảy cô gà đứng trước thùng ngô, ông Pim cầm chiếc xúc', line='Oliver viết 2 + 2 + 2 + 2 + 2 + lên tường, đến đó thì hết tường',
               corner='Alice đứng trước bức tường dài, nhìn thấy năm số 2. Oliver viết thêm hai số 2 nữa ở bên kia góc tường', ten='Năm cô gà có mỗi cô hai đống ngô. Hai cô chẳng có gì',
               twos='Bảy số 2 viết bằng phấn, dưới mỗi số có một cô gà', tip='Ông Pim đã viết 2 × 7. Bên cạnh có một dấu cộng nhỏ đang nghiêng đi', nine='Bốn cô gà có hai đống ngô, một cô có một đống, hai cô chẳng có gì',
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

    # 2: the end of the wall
    s = Sheet(700, 360)
    outside(s, 250)
    wall(s, 560, 290)
    chalk(s, 30, 142, ' + '.join([str(SCOOPS)] * FRONT) + ' +', 60)
    s.add(kit.person('oliver', 500, 334, 1.35, 1, 62))
    s.save('02', lang, t['line'])

    # 3: round the corner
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
    s.save('03', lang, t['corner'])

    # 4: ten scoops
    s = Sheet(700, 220)
    s.rect(0, 0, 700, 220, SAND)
    flock(s, 136, food=heaps(SEEN))
    s.save('04', lang, t['ten'])

    # 5: count the twos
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
    s.save('05', lang, t['twos'])

    # 6: the plus tips over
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
    s.save('06', lang, t['tip'])

    # 7: nine scoops
    s = Sheet(700, 220)
    s.rect(0, 0, 700, 220, SAND)
    flock(s, 136, food=heaps(PLUS))
    s.save('07', lang, t['nine'])

    # 8: Euclid has the sign
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 270, WALL)
    for y in range(44, 270, 44):
        s.line(0, y, 700, y, '#7b4f37', 2)
    s.rect(0, 270, 700, 80, SAND)
    chalk(s, 70, 150, t['a'], 100, 'middle')
    s.add('<ellipse cx="160" cy="116" rx="48" ry="34" fill="#a67a5f"/><path d="M124 128 Q160 92 198 110 M130 104 Q166 132 190 124" fill="none" stroke="#b9917a" stroke-width="7" stroke-linecap="round"/>')
    chalk(s, 250, 150, f'{t["b"]} = {ALL}', 100)
    s.add(f'<g transform="translate(330 318)" fill="{CAT}"><path d="M-74 0 V-52 C-80 -96 -40 -104 10 -98 C50 -96 74 -84 74 -52 V0 H56 V-38 H-52 V0 Z"/><circle cx="86" cy="-96" r="27"/><path d="M62 -108 L66 -142 L88 -120 Z M90 -120 L110 -138 L108 -104 Z"/><path d="M-70 -72 C-104 -84 -96 -130 -112 -146" fill="none" stroke="{CAT}" stroke-width="12" stroke-linecap="round"/>'
          f'<circle cx="96" cy="-98" r="3.8" fill="{CREAM}"/><path d="M-26 -88 L20 -42 M20 -88 L-26 -42" stroke="{CHALK}" stroke-width="10" stroke-linecap="round"/></g>')
    s.add(kit.person('oliver', 612, 336, 1.45, -1, 10))
    s.save('08', lang, t['cat'])

    # 9: now you
    s = Sheet(700, 210)
    cloth(s)
    for i, x in enumerate(AT):
        for turn in (70, 112):
            s.add(spoon(x - 4 + (14 if turn > 90 else -14), 84, .92, turn))
        s.add(cup(x - 4, 166, .94, '#3f78b5' if i % 2 else '#cf4a3c'))
    s.save('09', lang, t['home'])


both(draw, TEXT)
