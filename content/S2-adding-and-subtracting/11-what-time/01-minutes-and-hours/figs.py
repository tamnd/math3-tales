"""The pictures of S2 11.1: the chalk clock on the square, and two children who are its hands.

One small mark of the ring is one step of Alice and one minute. The asserts compare the steps, the numbers that she passes and the way of the short hand.
"""
from math import cos, pi, sin

import kit
from lane import CREAM, DARK, GOLD, INK, RUST, guest
from sheet import Sheet, both

STONE, CHALK = '#8f8577', '#fffdf6'
START = 9                                                 # the hour at which the children begin
STEPS = 20                                                # where Alice stops for the first time
assert STEPS == 4 * 5                                     # four numbers, and five small marks from one number to the next
assert 12 * 5 == 60                                       # a whole round
SHORT = START + STEPS / 60                                # the short hand between the 9 and the 10, one third of its way
assert START < SHORT < START + 1


def spot(cx, cy, r, turn):
    """The place on a ring, turn from 0 to 1 clockwise from the top."""
    return cx + r * sin(2 * pi * turn), cy - r * cos(2 * pi * turn)


def ground(s):
    s.rect(0, 0, s.w, s.h, STONE)
    for i, y in enumerate(range(0, s.h, 52)):
        s.line(0, y, s.w, y, '#7f7668', 2)
        for x in range(30 + 45 * (i % 2), s.w, 90):
            s.line(x, y, x, y + 52, '#7f7668', 2)


def dial(s, cx, cy, r):
    """The chalk ring with sixty marks and twelve numbers. The marks of the numbers are longer."""
    s.ring(cx, cy, r, colour=CHALK, width=4, dash='')
    for m in range(60):
        long = m % 5 == 0
        s.line(*spot(cx, cy, r, m / 60), *spot(cx, cy, r * (.9 if long else .95), m / 60), CHALK, 5 if long else 2.4)


def numbers(s, cx, cy, r, size=27, over=None):
    """The twelve numbers. The long ribbon passes under the number over, so this one stands on a clean stone."""
    for n in range(1, 13):
        x, y = spot(cx, cy, r * .79, n / 12)
        if n == over:
            s.dot(round(x, 1), round(y, 1), STONE, 18)
        s.add(f'<text x="{x:.1f}" y="{y + size * .36:.1f}" font-size="{size}" font-weight="600" text-anchor="middle" fill="{CHALK}" stroke="{STONE}" stroke-width="7" paint-order="stroke">{n}</text>')


def ribbon(s, a, b, colour, width):
    s.line(*a, *b, '#fffdf6', width + 4)
    s.line(*a, *b, colour, width)


def foot(x, y, turn, left):
    """One print of a small shoe that walks clockwise along the ring."""
    d = -4 if left else 4
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn * 360 + 90:.1f}) translate({d} 0)" fill="{CHALK}"><ellipse cy="-3.5" rx="4" ry="5.6"/><ellipse cy="6" rx="3" ry="3.2"/></g>'


def steps(s, cx, cy, r, n):
    """n prints on the outer side of the ring, one at each mark after the 12."""
    for m in range(1, n + 1):
        s.add(foot(*spot(cx, cy, r * 1.075, m / 60), m / 60, m % 2 == 0))


def hands(s, cx, cy, r, hour, minute):
    """The long ribbon to the ring and the short ribbon half as far. Returns both ends."""
    a, b = spot(cx, cy, r * .93, minute / 60), spot(cx, cy, r * .5, (hour % 12 + minute / 60) / 12)
    ribbon(s, (cx, cy), a, INK, 6)
    ribbon(s, (cx, cy), b, RUST, 13)
    s.dot(cx, cy, GOLD, 10)
    s.ring(cx, cy, 10, colour=DARK, width=2.5, dash='')
    return a, b


def spoon(x, y, turn):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn * 360:.1f})" fill="#cdd5d9" stroke="{INK}" stroke-width="1.8"><rect x="-3" y="-4" width="6" height="40" rx="3"/><ellipse cy="-14" rx="11" ry="15"/><ellipse cy="-15" rx="6.5" ry="10" fill="#e8eef0" stroke="none"/></g>'


TEXT = {
    'en': dict(ring='A big chalk clock with twelve numbers on the stones of the square. Rosamund stands beside it with a piece of chalk, and Alice, Oliver and the cat look on',
               start='Alice stands at the 12, at the end of a long black ribbon. Oliver stands on the side of the 9, at the end of a short red ribbon. Both ribbons are tied in the middle',
               five='A part of the chalk ring from the 12 to the 1, with small marks and footprints, and Alice at the 1', twenty='Alice stands at the 4. Her footprints go from the 12 to the 4. Oliver has moved a little from the 9 towards the 10',
               minutes='The chalk clock has new small numbers outside the ring: 5, 10, 15, 20, and then empty circles', change='Alice stands at the end of the short red ribbon, on the side of the 10, and eats an apple. Oliver stands at the 12 at the end of the long black ribbon',
               home='A clock of twelve spoons on a table, with a lemon above the first one. A long and a short ribbon start at a cup in the middle'),
    'vi': dict(ring='Một chiếc đồng hồ phấn to có mười hai số trên nền đá quảng trường. Bà Rosamund cầm viên phấn đứng bên cạnh, Alice, Oliver và chú mèo đứng xem',
               start='Alice đứng ở số 12, chỗ đầu dải ruy băng đen dài. Oliver đứng phía số 9, chỗ đầu dải ruy băng đỏ ngắn. Hai dải buộc chung ở giữa',
               five='Một đoạn vòng phấn từ số 12 đến số 1, có vạch nhỏ và dấu chân, Alice đứng ở số 1', twenty='Alice đứng ở số 4. Dấu chân của cô bé đi từ số 12 đến số 4. Oliver mới nhích một chút từ số 9 về phía số 10',
               minutes='Ngoài vòng đồng hồ phấn có thêm các số nhỏ 5, 10, 15, 20, rồi đến những ô tròn trống', change='Alice đứng phía số 10, chỗ đầu dải ruy băng đỏ ngắn, tay cầm quả táo. Oliver đứng ở số 12, chỗ đầu dải ruy băng đen dài',
               home='Chiếc đồng hồ xếp bằng mười hai chiếc thìa trên bàn, phía trên cùng có quả chanh vàng. Một dải dài và một dải ngắn đi ra từ chiếc cốc ở giữa'),
}


def draw(lang, t, num):
    # 1: the ring, and no hands
    s = Sheet(700, 470)
    ground(s)
    dial(s, 235, 235, 205)
    numbers(s, 235, 235, 205, 30)
    s.add(guest('rosamund', 500, 250, 1.25, -1, -10))
    s.add(f'<rect x="436" y="129" width="12" height="20" rx="3" fill="{CHALK}" stroke="{INK}" stroke-width="1.6"/>')
    s.add(kit.person('alice', 510, 440, 1.2, -1), kit.person('oliver', 592, 440, 1.2, -1), kit.cat(655, 440, 1.0, look=-1))
    s.save('01', lang, t['ring'])

    # 2: nine o'clock
    s = Sheet(700, 570)
    ground(s)
    cx, cy, r = 350, 322, 225
    dial(s, cx, cy, r)
    hands(s, cx, cy, r, START, 0)
    numbers(s, cx, cy, r, 30, 12)
    x, y = spot(cx, cy, r, 0)
    s.add(kit.person('alice', x + 8, y - 4, .8, -1, -60))
    x, y = spot(cx, cy, r * .5, START / 12)
    s.add(kit.person('oliver', x + 2, y + 44, .72, -1, -60))
    s.save('02', lang, t['start'])

    # 3: from the 12 to the 1, five steps
    s = Sheet(700, 360)
    ground(s)
    cx, cy, r = 190, 900, 760
    edge = [spot(cx, cy, r, m / 300) for m in range(-7, 32)]
    s.curve(edge, CHALK, 7)
    for m in range(-1, 7):
        long = m % 5 == 0
        s.line(*spot(cx, cy, r, m / 60), *spot(cx, cy, r * (.94 if long else .97), m / 60), CHALK, 9 if long else 5)
    for m in range(1, 6):
        x, y = spot(cx, cy, r + 24, m / 60)
        s.add(f'<g transform="translate({x:.1f} {y:.1f}) rotate({m * 6 + 90}) scale(2.3) translate({3 if m % 2 else -3} 0)" fill="{CHALK}"><ellipse cy="-3.5" rx="4" ry="5.6"/><ellipse cy="6" rx="3" ry="3.2"/></g>')
    for n, m in ((12, 0), (1, 5)):
        x, y = spot(cx, cy, r * .89, m / 60)
        s.text(round(x, 1), round(y + 14, 1), str(n), CHALK, size=48, bold=True)
    x, y = spot(cx, cy, r, 5 / 60)
    s.add(kit.person('alice', x + 14, y - 34, 1.2, 1))
    s.save('03', lang, t['five'])

    # 4: Alice at the 4
    s = Sheet(700, 540)
    ground(s)
    cx, cy, r = 320, 272, 225
    dial(s, cx, cy, r)
    steps(s, cx, cy, r, STEPS)
    hands(s, cx, cy, r, START, STEPS)
    numbers(s, cx, cy, r, 30, 4)
    x, y = spot(cx, cy, r * 1.05, STEPS / 60)
    s.add(kit.person('alice', x + 50, y + 44, .8, -1, -20))
    x, y = spot(cx, cy, r * .5, SHORT / 12)
    s.add(kit.person('oliver', x + 2, y + 44, .72, -1, -60))
    s.save('04', lang, t['twenty'])

    # 5: the count of the long hand
    s = Sheet(700, 560)
    ground(s)
    cx, cy, r = 350, 280, 200
    dial(s, cx, cy, r)
    hands(s, cx, cy, r, START, STEPS)
    numbers(s, cx, cy, r, 30, 4)
    for n in range(1, 13):
        x, y = spot(cx, cy, r * 1.19, n / 12)
        s.dot(round(x, 1), round(y, 1), CREAM if n <= 4 else STONE, 23)
        s.ring(round(x, 1), round(y, 1), 23, colour=CHALK, width=3, dash='' if n <= 4 else '5 6')
        if n <= 4:
            s.text(round(x, 1), round(y + 9, 1), str(5 * n), INK, size=25, bold=True)
    s.save('05', lang, t['minutes'])

    # 6: ten o'clock, and both change places
    s = Sheet(700, 570)
    ground(s)
    cx, cy, r = 350, 322, 225
    dial(s, cx, cy, r)
    hands(s, cx, cy, r, START + 1, 0)
    numbers(s, cx, cy, r, 30, 12)
    x, y = spot(cx, cy, r, 0)
    s.add(kit.person('oliver', x + 8, y - 4, .8, -1, -60))
    x, y = spot(cx, cy, r * .5, 10 / 12)
    s.add(kit.person('alice', x, y + 46, .72, 1, 25), f'<circle cx="{x + 34:.1f}" cy="{y - 20:.1f}" r="7.5" fill="#c9402f" stroke="{INK}" stroke-width="1.6"/>')
    s.add(guest('rosamund', 640, 530, 1.0, -1), kit.cat(70, 530, .9))
    s.save('06', lang, t['change'])

    # 7: a clock of spoons
    s = Sheet(700, 460)
    s.rect(0, 0, 700, 460, '#cba06b')
    for y in range(58, 460, 58):
        s.line(0, y, 700, y, '#b98d58', 2)
    cx, cy, r = 350, 244, 150
    for n in range(12):
        s.add(spoon(*spot(cx, cy, r, n / 12), n / 12))
    for (x, y), colour, width in ((spot(cx, cy, r * .68, 3 / 12), INK, 7), (spot(cx, cy, r * .42, 8.25 / 12), RUST, 13)):
        s.line(cx, cy, x, y, colour, width)
    s.dot(cx, cy, '#fffdf7', 25)
    s.ring(cx, cy, 25, colour=INK, width=2.4, dash='')
    s.ring(cx, cy, 17, colour='#b9b2a2', width=2, dash='')
    s.add(f'<path d="M322 44 Q326 26 350 26 Q374 26 381 41 L389 45 L381 51 Q374 64 350 64 Q328 64 322 44 Z" fill="#f2d33c" stroke="{DARK}" stroke-width="2.5" stroke-linejoin="round"/>')
    s.save('07', lang, t['home'])


both(draw, TEXT)
