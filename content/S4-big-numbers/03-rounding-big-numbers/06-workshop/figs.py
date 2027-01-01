"""The pictures of the workshop of S4 Chapter 3."""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from lighthouse import CREAM, DARK, GOLD, INK, bubble, road, stairs, strip, tag, wall, zita
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from rounding import near, panes, paper_goat, whistle  # noqa: E402

HERE, RULER, GOATS, DOOR, LEFT = 3449, 18, (2340, 2660, 3460), 700, range(672, 732)
assert all(near(n, 100) == DOOR for n in LEFT)

TEXT = {
    'en': dict(play='Three lines for step 3449. The first goes from window 3440 to window 3450, the second from door 3400 to door 3500, the third from stone 3000 to stone 4000. On each one a goat stands at 3449, and a long line marks the middle',
               game='A table with a cup that stands upside down on a card, and twelve buttons. Oliver says: About 600! Alice is on the other side and thinks', says=('About 600!',),
               make='A paper ruler from 0 to 20. At 5 and at 15 there is a red line. A paper goat stands with its front hoof at 18, and its back hooves are glued to a narrow belt around the ruler',
               road='The coast road from stone 2000 to stone 4000. Three goats stand at 2340, at 2660 and at 3460',
               torn='A paper strip with the digits 1, 8, a hole, 5 and 2, and a card: about 19 000', hole='about 19 000',
               cat='The stairs from door 600 to door 800. Only the steps from 672 to 731 still have chalk. A cat, white with chalk, sits in a dark corner below',
               pair='Two goats stand on two neighbouring steps, and both look up the stairs'),
    'vi': dict(play='Ba đoạn tia số cho bậc 3449. Đoạn thứ nhất từ cửa sổ 3440 đến cửa sổ 3450, đoạn thứ hai từ cửa 3400 đến cửa 3500, đoạn thứ ba từ hòn đá 3000 đến hòn đá 4000. Trên mỗi đoạn có một cô dê đứng ở 3449, và một vạch dài ở chính giữa',
               game='Một cái bàn, trên bàn có chiếc cốc úp lên một tấm thẻ và mười hai chiếc cúc. Oliver nói: Khoảng 600! Alice ở bên kia và đang nghĩ', says=('Khoảng 600!',),
               make='Một chiếc thước giấy từ 0 đến 20. Ở 5 và ở 15 có một vạch đỏ. Một cô dê giấy đặt móng trước đúng vào số 18, móng sau dán vào chiếc đai hẹp quấn quanh thước',
               road='Con đường ven biển từ hòn đá 2000 đến hòn đá 4000. Ba cô dê đứng ở 2340, ở 2660 và ở 3460',
               torn='Một băng giấy có các chữ số 1, 8, một lỗ thủng, 5 và 2, cùng một tấm thẻ: khoảng 19 000', hole='khoảng 19 000',
               cat='Cầu thang từ cửa 600 đến cửa 800. Chỉ còn các bậc từ 672 đến 731 có vệt phấn. Một con mèo lấm phấn trắng ngồi trong góc tối phía dưới',
               pair='Hai cô dê đứng trên hai bậc liền nhau, cùng nhìn lên phía trên'),
}


def sign(s, kind, x, y):
    """A window, a door or a white stone that stands on y."""
    if kind == 'window':
        s.rect(x - 17, y - 62, 34, 42, '#bfe3ee', DARK, 3, r=3)
        s.path(f'M{x} {y - 62} V{y - 20} M{x - 17} {y - 41} H{x + 17}', stroke=DARK, width=2)
    elif kind == 'door':
        s.path(f'M{x - 19} {y} V{y - 48} Q{x - 19} {y - 68} {x} {y - 68} Q{x + 19} {y - 68} {x + 19} {y - 48} V{y} Z', fill='#3f78b5', stroke=DARK, width=3)
        s.dot(x + 11, y - 26, GOLD, 3)
    else:
        s.path(f'M{x - 23} {y} Q{x - 24} {y - 40} {x} {y - 42} Q{x + 24} {y - 40} {x + 23} {y} Z', fill='#ffffff', stroke=DARK, width=2.6)


def draw(lang, t, num):
    # 1: one step, three whistles
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, CREAM)
    for i, (kind, low, high) in enumerate((('window', 3440, 3450), ('door', 3400, 3500), ('stone', 3000, 4000))):
        y = 92 + 136 * i
        place = lambda n, low=low, high=high: round(190 + 440 * (n - low) / (high - low), 1)                # noqa: E731
        for b in range(i + 1):
            s.add(whistle(52, y - 36 + 34 * b - 17 * i, 1.25))
        sign(s, kind, 190, y)
        sign(s, kind, 630, y)
        s.line(160, y, 660, y, INK, 3.4)
        for j in range(11):
            s.line(190 + 44 * j, y, 190 + 44 * j, y + (14 if j % 10 == 0 else 8), INK, 3 if j % 10 == 0 else 1.8)
        for n in (low, high):
            s.text(place(n), y + 38, str(n), size=23, bold=True)
        s.add(paper_goat(place(HERE), y, .9))
        s.line(410, y, 410, y + 30, INK, 2.6)
        s.line(place(HERE), y, place(HERE), y + 16, '#c2410c', 3.4)
    s.save('01', lang, t['play'])

    # 2: the number under the cup
    s = Sheet(700, 430)
    wall(s)
    s.add(kit.person('oliver', 130, 420, 2.2, 1, -8), kit.person('alice', 580, 420, 2.2, -1, -4))
    bubble(s, 210, 40, 190, 58, (172, 200), t['says'], 26)
    s.path('M0 330 H700 V430 H0 Z', fill='#c99a62', stroke=DARK, width=2.6)
    s.path('M288 352 L412 346 L418 384 L292 390 Z', fill='#fffdf7', stroke=INK, width=2)
    s.path('M316 276 H384 L398 372 Q350 384 302 372 Z', fill='#7db4c9', stroke=INK, width=2.6)
    s.path('M390 302 Q424 300 420 328 Q416 350 396 346', stroke=INK, width=12)
    s.path('M390 302 Q424 300 420 328 Q416 350 396 346', stroke='#7db4c9', width=7)
    for i in range(12):
        x, y = 478 + i % 6 * 34, 366 + i // 6 * 34
        s.dot(x, y, INK, 13)
        s.dot(x, y, ('#d2453a', '#edc03e', '#5f9e57')[i % 3], 11)
        s.dot(x - 4, y, INK, 1.8)
        s.dot(x + 4, y, INK, 1.8)
    s.save('02', lang, t['game'])

    # 3: the ruler with the goat
    s = Sheet(700, 260)
    s.rect(0, 0, 700, 260, '#eadcc4')
    s.rect(20, 138, 660, 84, '#fffdf7', DARK, 2.4, r=3)
    place = lambda n: 50 + 30 * n                                                  # noqa: E731
    for n in range(21):
        long = n % 10 == 0
        s.line(place(n), 138, place(n), 172 if long else 158 if n % 5 else 138, INK, 3 if long else 1.8)
        if long:
            s.text(place(n), 204, str(n), size=27, bold=True)
    for n in (5, 15):
        s.line(place(n), 138, place(n), 222, '#c2410c', 4)
    s.add(paper_goat(place(RULER), 138, 1.25))
    s.rect(place(RULER) - 83, 129, 25, 100, '#edd9a8', DARK, 2, r=3)
    s.save('03', lang, t['make'])

    # 4: three goats on the road
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 130, '#dff0f4')
    s.rect(0, 130, 700, 120, '#cfe0b4')
    at = road(s, 50, 650, 160, 2000, 4000, size=21, text=num)
    for n in GOATS:
        x, y = at(n)
        s.add(zita(x, y, .7))
        tag(s, x, y + 2, num(n), 0, 46, 21)
    s.save('04', lang, t['road'])

    # 5: the strip with a hole
    s = Sheet(700, 210)
    s.rect(0, 0, 700, 210, '#eadcc4')
    at = strip(s, 372, 52, ('18', ' 52'), size=66)
    x, y = at(2)
    edge = [(-25, -38), (-6, -44), (12, -40), (26, -37), (23, 4), (27, 30), (6, 43), (-18, 39), (-27, 14), (-22, -10)]
    s.poly([(x + u, y + v) for u, v in edge], fill='#eadcc4', stroke=DARK, width=2.4)
    s.arrow(386, 104, 434, 104, INK, 4, head=14)
    s.rect(446, 72, 242, 64, '#fffdf7', DARK, 2.4, r=6)
    s.text(567, 114, t['hole'], size=28, bold=True)
    s.save('05', lang, t['torn'])

    # 6: Euclid has slept on the chalk
    s = Sheet(700, 470)
    at = stairs(s, 30, 410, 600, 800, 3.2, 1.32, labels=(600, 700, 800), chalk=LEFT, size=22)
    panes(s, at, 600, 700, 800)
    for n, side in ((LEFT[0], -1), (LEFT[-1], 1)):
        x, y = at(n)
        s.line(x, y + 8, x + 24 * side if side < 0 else x + 16, y + (46 if side < 0 else 56), DARK, 2)
        s.rect(x - 27 + (-40 if side < 0 else 30), y + (40 if side < 0 else 54), 54, 32, '#ffffff', DARK, 1.8, r=5)
        s.text(x + (-40 if side < 0 else 30), y + (64 if side < 0 else 78), str(n), size=22, bold=True)
    s.path('M488 455 V380 Q488 326 556 326 Q624 326 624 380 V455 Z', fill='#4d3d30', stroke=DARK, width=2.6)
    s.add(kit.cat(560, 452, 1.5, '#ffffff'))
    s.save('06', lang, t['cat'])

    # 7: two neighbours
    s = Sheet(700, 360)
    wall(s)
    for i in range(4):
        s.rect(i * 175, 292 - 34 * i, 176, 102 + 34 * i, '#b98a55', DARK, 2.6)
        s.rect(i * 175, 292 - 34 * i, 176, 12, '#d6b384', DARK, 2)
    s.add(zita(262, 258, 1.5, 1), zita(438, 224, 1.5, 1))
    s.save('07', lang, t['pair'])


assert [near(n, 1000) for n in GOATS] == [2000, 3000, 3000]
both(draw, TEXT)
