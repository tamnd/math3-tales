"""The pictures of S2 5.4: 503 take away 497. Boris opens every band, and Oliver finds on the white line that the two numbers are close together.

The flood of rods has exactly START rods, and the places on the wall are true places. The asserts compare all numbers with the words of the tale.
"""
import random

from landing import GOLD
from lane import BLUE, BLUE_EDGE, DARK, INK, TINT, TRAY, WILLOW, WILLOW_EDGE, band, bundle, cottage, guest, jump, lane, open_line, raft, rod, table, wall
from sheet import Sheet, both

START, WANTED, LEFT, ROUND = 503, 497, 6, 500
NEAR, FAR = (52, 49, 3), (52, 9, 43)

assert START - WANTED == LEFT == (ROUND - WANTED) + (START - ROUND) and ROUND - WANTED == START - ROUND == 3
assert all(a - b == c for a, b, c in (NEAR, FAR, (402, 398, 4), (91, 88, 3), (91, 6, 85), (700, 699, 1), (503, 7, 496)))
assert 100 * (5 - 4) + 10 * (9 - 0) + (7 - 3) == 194     # the small digit from the large one in each place


STEPS = ((5, 0, 3), (4, 10, 3), (4, 9, 13))               # one blue band is opened, and then one red one
assert all(100 * a + 10 * b + c == START for a, b, c in STEPS) and STEPS[2][2] - 7 == 6 and 400 + 90 + 6 == 496


def thin(x, y, turn, size=46):
    """A loose rod on the ground with its middle at (x, y)."""
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({turn:.0f})"><rect x="-3" y="{-size / 2:.0f}" width="6" height="{size}" rx="3" fill="{WILLOW}" stroke="{WILLOW_EDGE}" stroke-width="1.5"/></g>'


def shoe(x, y, k=1.0, look=1):
    """One shoe of Boris, 110 k long; (x, y) is the ground under its middle."""
    return (f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="3" stroke-linejoin="round"><path d="M-50 -8 V-58 Q-32 -66 -12 -58 C-10 -40 6 -36 30 -32 Q54 -28 54 -8 Z" fill="#3b3a46"/>'
            f'<ellipse cx="-31" cy="-58" rx="19" ry="6" fill="#1d1c22"/><rect x="-54" y="-10" width="110" height="10" rx="4" fill="#1d1c22"/><path d="M-8 -50 L6 -56 M0 -42 L13 -50 M10 -37 L21 -46" fill="none" stroke="#f0d9b0" stroke-width="3.4" stroke-linecap="round"/></g>')


def standing(x, y, size=92, turn=0):
    """A loose rod with its lower end at (x, y)."""
    return f'<g transform="translate({x} {y}) rotate({turn})"><rect x="-6" y="{-size}" width="12" height="{size}" rx="5" fill="{WILLOW}" stroke="{WILLOW_EDGE}" stroke-width="2.4"/><ellipse cy="{-size + 4}" rx="5" ry="3.4" fill="#f4efc4" stroke="{WILLOW_EDGE}" stroke-width="1.6"/></g>'


def pin(s, x, y, colour):
    """A flag on a pole that stands on (x, y)."""
    s.line(x, y, x, y - 52, INK, 4)
    s.poly([(x, y - 52), (x + 38, y - 41), (x, y - 30)], fill=colour, stroke=INK, width=2)


def bare_foot(x, y, k=1.0):
    """One bare foot of Boris that points to the left, with its heel at (x, y), and the end of the leg above it."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"><path d="M-8 -22 H7 L6 -2 Q4 2 -4 1 L-22 1 Q-30 0 -27 -6 Q-16 -10 -8 -13 Z" fill="#f0cba8"/>'
            + ''.join(f'<circle cx="{-27 + 4 * i}" cy="{-2.5 - .8 * i}" r="2.6" fill="#f0cba8" stroke-width="1"/>' for i in range(4)) + '</g>')


TEXT = {
    'en': dict(start='Five big bundles lie in the blue tray, the red tray is empty, and three loose rods lie in the right tray. Greta sits at the left, Boris stands at the right',
               two='Three rows, and each is 503. First five big bundles and three loose rods, then four big bundles, ten red ones and three loose rods, then four big bundles, nine red ones and thirteen loose rods',
               flood='The ground in front of the house is full of loose rods and open bands. Boris stands between them on bare feet with his arm up, and two big black shoes look out of the rods',
               marks='A piece of the wall with the white line from 490 to 510. One flag stands on 497 and one on 503',
               walk='The white line near 500. Three hops go from 497 to 500, and three more go from 500 to 503',
               parts='The white line from 0 to 1000. The piece from 0 to 497 is half of it, and the piece from 497 to 503 is tiny. Below, the tiny piece is drawn large: six steps, and one rod lies on each',
               left='The doorstep of the house with six loose rods and two big shoes',
               home='Two lines from 0 to 60. On the upper one 49 and 52 are marked, on the lower one 9 and 52'),
    'vi': dict(start='Năm bó to nằm trong khay xanh, khay đỏ trống, ba que lẻ nằm trong khay bên phải. Bà Greta ngồi bên trái, bác Boris đứng bên phải',
               two='Ba hàng, hàng nào cũng là 503. Lúc đầu có năm bó to và ba que lẻ, rồi bốn bó to, mười bó đỏ và ba que lẻ, rồi bốn bó to, chín bó đỏ và mười ba que lẻ',
               flood='Mặt đất trước nhà đầy que lẻ và dây đã tháo. Bác Boris đi chân đất đứng giữa đám que, giơ tay lên, hai chiếc giày đen to thò ra từ đám que',
               marks='Một đoạn tường có đường sơn trắng từ 490 đến 510. Một lá cờ cắm ở 497, một lá cờ cắm ở 503',
               walk='Vạch sơn trắng quanh số 500. Ba bước nhảy từ 497 đến 500, rồi ba bước nữa từ 500 đến 503',
               parts='Vạch sơn trắng từ 0 đến 1000. Đoạn từ 0 đến 497 dài gần nửa vạch, đoạn từ 497 đến 503 bé tí. Ở dưới, đoạn bé tí được vẽ to lên: sáu bước, mỗi bước có một que nằm',
               left='Bậc cửa nhà có sáu que lẻ và hai chiếc giày to',
               home='Hai tia số từ 0 đến 60. Tia trên đánh dấu 49 và 52, tia dưới đánh dấu 9 và 52'),
}


def draw(lang, t, num):
    # 1: the table
    s = Sheet(700, 430)
    lane(s, 150, houses=False)
    s.add(cottage(74, 212, 1.05))
    table(s, 138, 176, .66, START // 100, START // 10 % 10, START % 10, legs=20)
    s.add(guest('greta', 74, 412, 1.1), guest('boris', 644, 412, 1.4, -1, 10))
    s.save('01', lang, t['start'])

    # 2: one blue band, and then one red band
    s = Sheet(700, 540)
    s.rect(0, 0, 700, 540, '#c69a68')
    for row, (big, red, loose) in enumerate(STEPS):
        y = 12 + 176 * row
        for name, x, wide in (('blue', 12, 226), ('red', 248, 228), ('plain', 486, 202)):
            s.rect(x, y, wide, 164, TINT[name], TRAY[name][1], 3.5, r=10)
        s.add(''.join(raft(51 + 74 * (i % 3), y + 76 + 78 * (i // 3), .49) for i in range(big)))
        s.add(''.join(bundle(274 + 44 * (i % 5), y + 76 + 78 * (i // 5), .53) for i in range(red)))
        s.add(''.join(rod(504 + 18.4 * (i % 10), y + 76 + 78 * (i // 10), .55) for i in range(loose)))
    s.save('02', lang, t['two'])

    # 3: the flood
    s = Sheet(700, 430)
    lane(s, 130, houses=False)
    s.add(cottage(112, 236, 1.5))
    s.add(guest('boris', 420, 388, 1.5, -1, 62), bare_foot(417, 388, 1.3), bare_foot(437, 391, 1.3))
    r = random.Random(503)
    places = []
    shoes = ((206, 372, .7, 1), (604, 330, .64, -1))      # only the upper half of each shoe looks out of the rods
    while len(places) < START:
        x, y = r.uniform(14, 686), 246 + 172 * r.random() ** .85
        if 250 > x and y < 262 or (abs(x - 418) < 52 and y < 412) or any(abs(x - a) < 46 and b - 66 < y < b - 2 for a, b, _, _ in shoes):       # the house, the feet and the shoes stay free
            continue
        places.append((y, x, r.uniform(0, 180)))
    assert len(places) == START
    s.add(*(shoe(*one) for one in shoes), ''.join(thin(x, y, turn) for y, x, turn in sorted(places)))
    bands = [('blue', 86 + 128 * i, 300 + 34 * (i % 2), .3) for i in range(5)] + [('red', 30 + 69.5 * (i % 10) + 9 * (i // 10 % 2), 272 + 32 * (i // 10) + 5 * (i % 3), .42) for i in range(50)]
    s.add(''.join(band(x, y, k, c, 'open', r.uniform(-40, 40)) for c, x, y, k in bands if abs(x - 418) > 46 and not any(abs(x - a) < 44 and b - 60 < y < b for a, b, _, _ in shoes)))
    s.save('03', lang, t['flood'])

    # 4: the piece of the wall
    s = Sheet(700, 250)
    lane(s, 60, houses=False)
    at = wall(s, 50, 158, 600, 490, 510, numbers=[490, WANTED, ROUND, START, 510], size=22)
    pin(s, at(WANTED), 144, GOLD)
    pin(s, at(START), 144, '#a9cbe9')
    s.line(0, 158, 700, 158, '#ffffff', 5)
    s.save('04', lang, t['marks'])

    # 5: the walk
    s = Sheet(700, 290)
    lane(s, 50, houses=False)
    at = wall(s, 50, 196, 600, 496, 504, numbers=[WANTED, ROUND, START], size=24)
    s.line(0, 196, 700, 196, '#ffffff', 5)                            # the line goes on at both sides
    for n in range(WANTED, START):
        jump(s, at(n), at(n + 1), 150, 32, '#a8481c' if n < ROUND else BLUE_EDGE)
    for a, b, c in ((WANTED, ROUND, '#a8481c'), (ROUND, START, BLUE_EDGE)):
        s.text((at(a) + at(b)) / 2, 92, str(b - a), c, size=30, bold=True)
    s.save('05', lang, t['walk'])

    # 6: the two pieces of 503, and the small one drawn large
    s = Sheet(700, 430)
    lane(s, 40, houses=False)
    s.rect(0, 220, 700, 210, '#f7ecd2')
    at = wall(s, 30, 140, 640, 0, 1000, numbers=[0, 200, 400, 600, 800, 1000], size=20, stones=False)
    s.rect(at(0), 131, at(WANTED) - at(0), 18, '#b98fc0', INK, 2)
    s.rect(at(WANTED), 124, at(START) - at(WANTED), 32, GOLD, INK, 1)
    s.text(at(WANTED / 2), 84, f'Greta: {WANTED}', size=24, bold=True)
    left, unit = 86, 88
    for a, b in ((at(WANTED), left), (at(START), left + LEFT * unit)):
        s.line(a, 158, b, 300, '#8a6d1f', 2, '6 6')
    s.rect(left, 300, LEFT * unit, 54, '#fbe7ae', '#8a6d1f', 2)
    s.line(20, 354, 680, 354, INK, 5)
    for i in range(LEFT + 1):
        s.line(left + unit * i, 342, left + unit * i, 366, INK, 3)
        if i < LEFT:
            s.add(rod(left + unit * i + 4, 328, .66, 90))
    for n in (WANTED, ROUND, START):
        s.text(left + unit * (n - WANTED), 394, str(n), size=24, bold=True)
    s.save('06', lang, t['parts'])

    # 7: the doorstep in the evening
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 270, '#e9dcc8')
    s.rect(190, 0, 250, 270, '#8a5a34', DARK, 4)
    for x in (252, 315, 378):
        s.line(x, 0, x, 268, '#6d4526', 3)
    s.add(f'<circle cx="410" cy="150" r="10" fill="{GOLD}" stroke="{DARK}" stroke-width="3"/>')
    s.rect(0, 270, 700, 90, '#d9c08c')
    s.rect(60, 262, 580, 52, '#b9b2a6', DARK, 4, r=6)
    for i in range(LEFT):
        s.add(standing(122 + 30 * i, 264, 130, -5 + 2 * i))
    s.add(shoe(420, 264, 1.1), shoe(556, 264, 1.1))
    s.save('07', lang, t['left'])

    # 8: now you
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#fffdf6')
    for y, pair in ((84, NEAR), (220, FAR)):
        big, small, _ = pair
        at = open_line(s, 40, y, 620, 0, 60, {n: '' for n in range(0, 61, 10)}, dust=False)
        for n in range(61):
            s.line(at(n), y - (12 if n % 10 == 0 else 6), at(n), y + (12 if n % 10 == 0 else 6), DARK, 4 if n % 10 == 0 else 1.6)
        for n in (0, 10, 50, 60):
            s.text(at(n), y + 36, str(n), size=20)
        for n in (small, big):
            s.add(f'<circle cx="{at(n):.1f}" cy="{y}" r="7" fill="{BLUE}" stroke="{INK}" stroke-width="2.5"/>')
            s.text(at(n) + (0 if big - small > 9 else 9 if n == small else -9), y - 22, str(n), at='middle' if big - small > 9 else 'end' if n == small else 'start', size=24, bold=True)
    s.save('08', lang, t['home'])


both(draw, TEXT)
