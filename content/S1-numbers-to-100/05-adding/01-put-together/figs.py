"""The pictures of S1 5.1: a raft with sheep and a raft with goats are tied together, and nobody comes and nobody goes.

The animals are data, and the asserts compare them with the words of the tale.
"""
import runpy
from pathlib import Path

import kit
from landing import CREAM, guest, harbour, waves
from sheet import Sheet, both

A = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'adding.py'))
raft, aboard, cabbage, oar, rope_plus, slate, goat = (A[n] for n in 'raft aboard cabbage oar rope_plus slate goat'.split())

SHEEP, GOATS = ['sheep'] * 4, ['goat'] * 3
ALL = SHEEP + GOATS
MIXED = ['goat', 'sheep', 'sheep', 'goat', 'sheep', 'goat', 'sheep']
assert (len(SHEEP), len(GOATS), len(ALL)) == (4, 3, 7)
assert sorted(MIXED) == sorted(ALL)                                    # the same animals, only in another order
CABBAGES = [2 if kind == 'sheep' else 1 for kind in ALL]               # one for each sheep, then one for everybody
assert CABBAGES == [2, 2, 2, 2, 1, 1, 1]

STEP, GOAT, EDGE = 66, 72, 44                                          # from sheep to sheep, from goat to goat, and the free end of a raft at the seam
WIDE = {'sheep': 4 * STEP + EDGE, 'goat': 3 * GOAT + EDGE}


def tied(s, x, y, k=1.0, ropes=True):
    """The two rafts side by side with their animals. Returns the seam and where the animals stand."""
    seam = x + k * WIDE['sheep']
    raft(s, x, y, k * WIDE['sheep'], k)
    raft(s, seam, y, k * WIDE['goat'], k)
    places = aboard(s, SHEEP, x + 36 * k, y + 44 * k, STEP * k, k) + aboard(s, GOATS, seam + (EDGE + 30) * k, y + 44 * k, GOAT * k, k)
    if ropes:
        rope_plus(s, seam, y + 30 * k, 31 * k, .8 * k)
    return seam, places


def chalk(s, x, y, r, sign):
    """A sign in chalk with its middle at (x, y): the crossed ropes or the two oars as Ebba draws them."""
    lines = (((-r, 0), (r, 0)), ((0, -r), (0, r))) if sign == '+' else (((-r, -11), (r, -11)), ((-r, 11), (r, 11)))
    for (a, b), (c, d) in lines:
        s.path(f'M{x + a:.1f} {y + b} L{x + c:.1f} {y + d}', stroke=CREAM, width=10, opacity=0, extra='stroke-linecap="round"')


def far(s):
    """The landing with Ebba, who mends her net, and the two children."""
    harbour(s)
    s.add(guest('ebba', 330, 172, .82, 1, -20))
    s.path('M356 120 q26 -10 44 8 q4 26 -2 46 q-26 8 -50 -2 q12 -26 8 -52 Z M360 134 q20 8 40 0 M360 150 q20 8 40 0 M372 118 V176 M386 120 V176', fill='#f3e6c4', stroke='#8a6238', width=1.6, opacity=.55)


TEXT = {
    'en': dict(apart='Two rafts float on the water, one with four sheep and one with three goats, and Ebba stands on the landing with a net',
               tied='The two rafts lie side by side, and two pieces of rope cross over the seam', cabbages='On the tied rafts each sheep has two cabbages and each goat has one',
               plus='Above are the tied rafts and below is a slate with a 4, a cross of chalk and a 3', equal='At the left are the tied rafts and at the right one raft with the same seven animals, and below stands 4 + 3 = 7. Two oars lie over the equals sign',
               goat='A goat with chalk on its nose stands beside a slate with 4, a gap, 3 = 7', table='Five spoons lie on a blue cloth and three potatoes on a red cloth'),
    'vi': dict(apart='Hai chiếc bè trên mặt nước, một bè có bốn con cừu, một bè có ba con dê, bác Ebba đứng trên cầu tàu với tấm lưới',
               tied='Hai chiếc bè nằm sát nhau, hai sợi dây bắt chéo qua chỗ nối', cabbages='Trên bè ghép, mỗi con cừu có hai cái bắp cải, mỗi con dê có một cái',
               plus='Phía trên là hai bè đã buộc vào nhau, phía dưới là tấm bảng có số 4, một hình chữ thập bằng phấn và số 3', equal='Bên trái là hai bè buộc vào nhau, bên phải là một bè có đúng bảy con vật ấy, phía dưới là 4 + 3 = 7, phía trên dấu bằng có hai mái chèo',
               goat='Một con dê dính phấn trên mũi đứng cạnh tấm bảng có số 4, một chỗ trống, rồi 3 = 7', table='Năm cái thìa nằm trên khăn xanh, ba củ khoai tây nằm trên khăn đỏ'),
}


def draw(lang, t, num):
    # 1: two rafts that drift
    s = Sheet(700, 400)
    far(s)
    s.add(kit.person('oliver', 470, 172, .82, -1), kit.person('alice', 516, 172, .82, -1, 10), kit.cat(232, 172, .8, '#26241f'))
    raft(s, 16, 232, WIDE['sheep'] - 20)
    aboard(s, SHEEP, 58, 276, STEP, look=-1)
    s.add(oar(40, 289, 120, .8))
    raft(s, 430, 312, WIDE['goat'] - 4)
    aboard(s, GOATS, 466, 356, GOAT)
    s.add(oar(470, 369, 120, .8))
    waves(s, ((350, 300), (380, 262), (330, 350)))
    s.save('01', lang, t['apart'])

    # 2: the ropes cross over the seam
    s = Sheet(700, 360)
    harbour(s)
    s.add(guest('ebba', 380, 172, .82, -1, -30), kit.person('oliver', 200, 172, .82, 1, 5), kit.person('alice', 480, 172, .82, -1, 10), kit.cat(550, 172, .8, '#26241f', -1))
    tied(s, 62, 256)
    s.save('02', lang, t['tied'])

    # 3: the cabbages
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#9dcbd8')
    waves(s, ((60, 40), (300, 30), (560, 44), (180, 220), (480, 226)))
    _, places = tied(s, 62, 96)
    for (x, y), n in zip(places, CABBAGES, strict=True):
        for i in range(n):
            s.add(cabbage(x - 13 * (n - 1) + 26 * i, y + 20, .95))
    s.save('03', lang, t['cabbages'])

    # 4: the ropes come on the slate
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#9dcbd8')
    waves(s, ((40, 32), (330, 24), (590, 40)))
    seam, places = tied(s, 62, 82)
    slate(s, 68, 196, 560, 110)
    middle = [sum(x for x, _ in group) / len(group) for group in (places[:4], places[4:])]
    for x, n in zip(middle, (len(SHEEP), len(GOATS)), strict=True):
        s.text(round(x, 1), 276, str(n), colour=CREAM, size=70, bold=True)
    chalk(s, seam, 251, 27, '+')
    s.save('04', lang, t['plus'])

    # 5: the same number on both sides
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#9dcbd8')
    waves(s, ((40, 32), (330, 24), (590, 40)))
    k = .58
    seam, places = tied(s, 14, 92, k)
    raft(s, 432, 92, 7 * STEP * k - 18, k)
    assert len(aboard(s, MIXED, 451, 92 + 44 * k, (STEP - 4) * k, k)) == len(places) == 7
    slate(s, 18, 170, 664, 108)
    middle = [sum(x for x, _ in group) / len(group) for group in (places[:4], places[4:])]
    for x, n in zip([*middle, 560], (4, 3, 7), strict=True):
        s.text(round(x, 1), 246, str(n), colour=CREAM, size=70, bold=True)
    chalk(s, round(seam, 1), 221, 25, '+')
    chalk(s, 386, 221, 25, '=')
    for y in (104, 126):
        s.add(oar(349, y, 74, .7))
    s.save('05', lang, t['equal'])

    # 6: the goat and the chalk
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#dff0f4')
    s.rect(0, 230, 700, 70, '#bcd6a0')
    slate(s, 44, 84, 420, 130)
    for x, sign in ((100, '4'), (252, '3'), (408, '7')):
        s.text(x, 176, sign, colour=CREAM, size=76, bold=True)
    chalk(s, 330, 149, 25, '=')
    smear = 'stroke-linecap="round" stroke-opacity=".34"'                 # a cross that a tongue has gone over
    for d in ('M150 150 q28 5 56 -3', 'M177 121 q5 28 -1 57'):
        s.path(d, stroke='#c9d2d3', width=19, opacity=0, extra=smear)
        s.path(d, stroke='#e6ecec', width=5, opacity=0, extra='stroke-linecap="round" stroke-opacity=".3" stroke-dasharray="9 13"')
    s.add(goat(590, 262, 2.1, -1))
    s.add('<circle cx="512" cy="174" r="7" fill="#fff"/><circle cx="522" cy="184" r="5" fill="#fff"/><circle cx="505" cy="184" r="3.5" fill="#fff"/>')
    s.save('06', lang, t['goat'])

    # 7: now you
    s = Sheet(700, 320)
    A['table'](s)
    A['cloth'](s, 104, 116, 270, 146, '#3f78b5')
    A['cloth'](s, 398, 116, 196, 146, '#cf4a3c')
    spoons, potatoes = [(145 + 47 * i, 202) for i in range(5)], [(448, 158), (544, 162), (496, 224)]
    assert (len(spoons), len(potatoes)) == (5, 3)
    for x, y in spoons:
        s.add(A['spoon'](x, y, .74, -90))
    for x, y in potatoes:
        s.add(A['potato'](x, y, .7))
    s.save('07', lang, t['table'])


both(draw, TEXT)
