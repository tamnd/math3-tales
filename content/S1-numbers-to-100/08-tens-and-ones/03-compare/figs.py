"""The pictures of S1 8.3: nine loose reeds against one bundle, 29 against 31, and a red band that is too wide for nine.

HAVE says how many bundles and how many loose reeds each one has.
"""
from math import cos, radians, sin

import kit
from landing import CREAM, DARK, INK, RUST, WOOD, bundle, duck, guest, meadow, reed
from sheet import Sheet, both

HAVE = dict(oliver=(2, 9), alice=(3, 1), benno=(3, 5))
HOME = ((2, 1), (1, 9))                                   # the two rows of straws, the upper one first
WORTH = {name: 10 * tens + ones for name, (tens, ones) in HAVE.items()}
assert WORTH == dict(oliver=29, alice=31, benno=35)
assert WORTH['oliver'] < WORTH['alice'] < WORTH['benno'] and HAVE['oliver'][1] > HAVE['alice'][1]
assert WORTH['oliver'] - 9 + 10 == WORTH['alice'] - 10 + 9 == 30                       # the trade in "Think about it"
assert all(ones < 10 for _, ones in HAVE.values())
COLUMNS = [176, 268, 360]                                 # the places of the bundles
COLOURS = ['#e8836f', '#7fb0d6', '#f0cf62', '#9cc28a']


def hand(x, y, k, look, arm, height):
    """Where the hand of Oliver or Alice is."""
    return x + look * k * (7 + 34 * cos(radians(arm))), y + k * (-height + 42 - 34 * sin(radians(arm)))


def planks(s):
    s.rect(0, 0, s.w, s.h, '#cfae7f')
    for y in range(0, s.h, 43):
        s.line(0, y, s.w, y, '#a98355', 2)


def rows(s, upper, lower):
    """Bundle against bundle, and after them the loose reeds. Partners have a line between them."""
    for (tens, ones), y in ((HAVE[upper], 196), (HAVE[lower], 408)):
        s.add(*(bundle(COLUMNS[i], y, .88) for i in range(tens)))
        s.add(*(reed(446 + 27 * i, y, 1.05) for i in range(ones)))
    for i in range(min(HAVE[upper][0], HAVE[lower][0])):
        s.line(COLUMNS[i], 206, COLUMNS[i], 262, CREAM, 11)
        s.line(COLUMNS[i], 206, COLUMNS[i], 262, RUST, 5)


def straw(x, y, length, colour):
    return f'<path d="M{x} {y} h{length}" stroke="{INK}" stroke-width="10.5" stroke-linecap="round"/><path d="M{x} {y} h{length}" stroke="{colour}" stroke-width="7.5" stroke-linecap="round"/>'


TEXT = {
    'en': dict(fists='Oliver holds up a fist full of loose reeds, and Alice holds up a single reed', rows='The bundles of Alice and Oliver stand in two rows, one against the other, and the loose reeds stand behind them',
               band='A red band hangs low and wide round some loose reeds. Beside them stands a bundle with a tight band', benno='The bundles of Alice and Benno stand one against the other, and the loose reeds stand behind them',
               duck='Oliver looks for something in the grass, and behind him the duck stands on a reed', cloth='Two rows of straws on a table. A cloth lies over the left part, and only the loose straws at the right can be seen'),
    'vi': dict(fists='Oliver giơ cao một nắm sậy lẻ, Alice giơ lên một cây sậy', rows='Các bó sậy của Alice và Oliver đứng thành hai dãy, bó này đối diện bó kia, sậy lẻ đứng ở cuối dãy',
               band='Sợi dây đỏ trễ xuống, rộng thùng thình quanh mấy cây sậy lẻ. Bên cạnh là một bó sậy buộc chặt', benno='Các bó sậy của Alice và bác Benno đứng đối diện nhau, sậy lẻ đứng ở cuối dãy',
               duck='Oliver tìm gì đó trong cỏ, còn sau lưng cậu vịt đứng trên một cây sậy', cloth='Hai dãy ống hút trên bàn. Tấm khăn phủ phần bên trái, chỉ còn thấy các ống hút lẻ ở bên phải'),
}


def draw(lang, t, num):
    # 1: the two fists
    s = Sheet(700, 430)
    meadow(s, 200)
    for name, x, look, arm, height in (('oliver', 170, 1, 30, 118), ('alice', 540, -1, 48, 104)):
        k = 2.3
        hx, hy = hand(x, 470, k, look, arm, height)
        ones = HAVE[name][1]
        s.add(*(reed(hx - (16 if ones > 1 else 0) + 5 * (i - (ones - 1) / 2), hy + 66, 1.75, (16 if ones > 1 else 0) + 6.5 * (i - (ones - 1) / 2)) for i in range(ones)))
        s.add(kit.person(name, x, 470, k, look, arm))
        s.add(f'<ellipse cx="{hx}" cy="{hy}" rx="{26 if ones > 1 else 13}" ry="13" fill="{kit.SKIN}" stroke="{INK}" stroke-width="1.5"/>')
    s.save('01', lang, t['fists'])

    # 2: bundle against bundle
    s = Sheet(700, 430)
    planks(s)
    rows(s, 'alice', 'oliver')
    s.add(kit.person('alice', 66, 200, 1.35, 1, -20), kit.person('oliver', 66, 412, 1.35, 1, -20))
    s.save('02', lang, t['rows'])

    # 3: the band does not hold
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#bcd6a0')
    s.rect(0, 392, 700, 38, '#a6c68b')
    n = HAVE['oliver'][1]
    s.path('M110 332 C110 306 390 306 390 332', stroke='#8f2d22', width=20, opacity=0)
    s.add(*(reed(250 + 23 * (i - (n - 1) / 2), 400, 2.5, 1.6 * (i - (n - 1) / 2)) for i in range(n)))
    d = 'M110 332 C110 372 390 372 390 332'
    s.path(d, stroke='#8f2d22', width=24, opacity=0, extra='stroke-linecap="round"')
    s.path(d, stroke='#cf4a3c', width=19, opacity=0, extra='stroke-linecap="round"')
    for x in (84, 416):
        s.arrow(x, 206, x, 300, RUST, 5, head=18)
    s.add(bundle(560, 400, 2.1))
    s.save('03', lang, t['band'])

    # 4: Alice and Benno
    s = Sheet(700, 430)
    planks(s)
    rows(s, 'alice', 'benno')
    s.add(kit.person('alice', 66, 200, 1.35, 1, -20), guest('benno', 66, 414, 1.25, 1, -20))
    s.save('04', lang, t['benno'])

    # 5: the tenth reed
    s = Sheet(700, 400)
    meadow(s)
    s.add(reed(560, 362, 2.0, -84), duck(460, 338, 1.9, -1))
    for dx in (-16, 16):
        s.path(f'M{460 + dx} 332 v18 h-12', stroke='#e58a2e', width=6, opacity=0, extra='stroke-linecap="round"')
    s.add(kit.person('oliver', 190, 340, 1.6, -1, -50), kit.cat(70, 352, 1.5, '#26241f'))
    for x, y in ((130, 380), (250, 372), (330, 300), (620, 300), (640, 386), (40, 300)):
        s.path(f'M{x} {y} l-9 -18 M{x} {y} v-23 M{x} {y} l9 -18', stroke='#7fa865', width=4, opacity=0)
    s.save('05', lang, t['duck'])

    # 6: now you
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#f0dfc2')
    s.rect(0, 322, 700, 38, WOOD)
    s.line(0, 322, 700, 322, DARK, 2.5)
    for (_, ones), y in zip(HOME, (66, 224), strict=True):
        for i in range(ones):
            s.add(straw(440 + 9 * (i % 2), y + 18 * (i - (ones - 1) / 2), 210, COLOURS[i % 4]))
    s.line(20, 112, 680, 112, '#c9ad82', 2.5)
    s.path('M34 26 Q160 16 250 28 T404 24 Q412 110 400 170 T406 300 Q300 312 210 300 T38 304 Q26 220 36 160 T34 26 Z', fill='#fffdf7', stroke=INK, width=2)
    for y in (52, 66, 268, 282):
        s.path(f'M36 {y} Q160 {y - 8} 250 {y + 2} T402 {y}', stroke='#cf4a3c', width=4, opacity=0)
    s.path('M110 90 q40 14 20 60 M300 110 q-30 40 14 100 M180 180 q30 20 20 60', stroke='#cfc8ba', width=3, opacity=0, extra='stroke-linecap="round"')
    s.save('06', lang, t['cloth'])


both(draw, TEXT)
