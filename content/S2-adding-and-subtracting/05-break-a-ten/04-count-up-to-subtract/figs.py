"""The pictures of S2 5.4: 503 take away 497. Boris opens every band, and Oliver finds on the white line that the two numbers are neighbours.

The flood of rods has exactly START rods, and the places on the wall are true places. The asserts compare all numbers with the words of the tale.
"""
import random

from landing import GOLD
from lane import BLUE, BLUE_EDGE, DARK, INK, WILLOW, WILLOW_EDGE, cottage, guest, jump, lane, open_line, table, wall
from sheet import Sheet, both

START, WANTED, LEFT, ROUND = 503, 497, 6, 500
NEAR, FAR = (52, 49, 3), (52, 9, 43)

assert START - WANTED == LEFT == (ROUND - WANTED) + (START - ROUND) and ROUND - WANTED == START - ROUND == 3
assert all(a - b == c for a, b, c in (NEAR, FAR, (402, 398, 4), (91, 88, 3), (91, 6, 85), (700, 699, 1), (503, 7, 496)))
assert 100 * (5 - 4) + 10 * (9 - 0) + (7 - 3) == 194     # the small digit from the large one in each place


def thin(x, y, turn, size=46):
    """A loose rod on the ground with its middle at (x, y)."""
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({turn:.0f})"><rect x="-3" y="{-size / 2:.0f}" width="6" height="{size}" rx="3" fill="{WILLOW}" stroke="{WILLOW_EDGE}" stroke-width="1.5"/></g>'


def shoe(x, y, k=1.0, look=1):
    """One shoe of Boris, 110 k long; (x, y) is the ground under its middle."""
    return (f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="3" stroke-linejoin="round"><path d="M-50 -8 V-58 Q-32 -66 -12 -58 C-10 -40 6 -36 30 -32 Q54 -28 54 -8 Z" fill="#8a5a36"/>'
            f'<ellipse cx="-31" cy="-58" rx="19" ry="6" fill="#4a2f1c"/><rect x="-54" y="-10" width="110" height="10" rx="4" fill="#4a2f1c"/><path d="M-8 -50 L6 -56 M0 -42 L13 -50 M10 -37 L21 -46" fill="none" stroke="#f0d9b0" stroke-width="3.4" stroke-linecap="round"/></g>')


def standing(x, y, size=92, turn=0):
    """A loose rod with its lower end at (x, y)."""
    return f'<g transform="translate({x} {y}) rotate({turn})"><rect x="-6" y="{-size}" width="12" height="{size}" rx="5" fill="{WILLOW}" stroke="{WILLOW_EDGE}" stroke-width="2.4"/><ellipse cy="{-size + 4}" rx="5" ry="3.4" fill="#f4efc4" stroke="{WILLOW_EDGE}" stroke-width="1.6"/></g>'


def pin(s, x, y, colour):
    """A flag that points down at (x, y)."""
    s.poly([(x, y), (x - 13, y - 30), (x + 13, y - 30)], fill=colour, stroke=INK, width=2)


TEXT = {
    'en': dict(start='Five big bundles lie in the blue tray, the red tray is empty, and three loose rods lie in the right tray. Greta sits at the left, Boris stands at the right',
               flood='The ground in front of the house is full of loose rods. Boris stands between them with his arm up, and two big shoes look out of the rods',
               marks='A piece of the wall with the white line from 490 to 510. One flag stands on 497 and one on 503',
               walk='The white line near 500. Three hops go from 497 to 500, and three more go from 500 to 503',
               parts='The white line from 0 to 503. The piece from 0 to 497 is nearly all of it. The piece from 497 to 503 is tiny',
               left='The doorstep of the house with six loose rods and two big shoes',
               home='Two lines from 0 to 60. On the upper one 49 and 52 are marked, on the lower one 9 and 52'),
    'vi': dict(start='Năm bó to nằm trong khay xanh, khay đỏ trống, ba que lẻ nằm trong khay bên phải. Bà Greta ngồi bên trái, bác Boris đứng bên phải',
               flood='Mặt đất trước nhà đầy que lẻ. Bác Boris đứng giữa đám que, giơ tay lên, hai chiếc giày to thò ra từ đám que',
               marks='Một đoạn tường có vạch sơn trắng từ 490 đến 510. Một lá cờ cắm ở 497, một lá cờ cắm ở 503',
               walk='Vạch sơn trắng quanh số 500. Ba bước nhảy từ 497 đến 500, rồi ba bước nữa từ 500 đến 503',
               parts='Vạch sơn trắng từ 0 đến 503. Đoạn từ 0 đến 497 dài gần hết vạch. Đoạn từ 497 đến 503 bé tí',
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

    # 2: the flood
    s = Sheet(700, 430)
    lane(s, 130, houses=False)
    s.add(cottage(112, 236, 1.5))
    s.add(guest('boris', 420, 446, 1.72, -1, 62), shoe(196, 352, .72), shoe(600, 306, .66, -1))
    r = random.Random(503)
    places = []
    while len(places) < START:
        x, y = r.uniform(14, 686), 246 + 172 * r.random() ** .85
        if 250 > x and y < 262 or (abs(x - 196) < 34 and y < 342) or (abs(x - 600) < 32 and y < 296):       # the house and the two shoes stay free
            continue
        places.append((y, x, r.uniform(0, 180)))
    assert len(places) == START
    s.add(''.join(thin(x, y, turn) for y, x, turn in sorted(places)))
    s.save('02', lang, t['flood'])

    # 3: the piece of the wall
    s = Sheet(700, 250)
    lane(s, 60, houses=False)
    at = wall(s, 50, 158, 600, 490, 510, numbers=[490, WANTED, ROUND, START, 510], size=22)
    pin(s, at(WANTED), 144, GOLD)
    pin(s, at(START), 144, '#a9cbe9')
    s.save('03', lang, t['marks'])

    # 4: the walk
    s = Sheet(700, 290)
    lane(s, 50, houses=False)
    at = wall(s, 50, 196, 600, 496, 504, numbers=[WANTED, ROUND, START], size=24)
    for n in range(WANTED, START):
        jump(s, at(n), at(n + 1), 150, 32, '#a8481c' if n < ROUND else BLUE_EDGE)
    for a, b, c in ((WANTED, ROUND, '#a8481c'), (ROUND, START, BLUE_EDGE)):
        s.text((at(a) + at(b)) / 2, 92, str(b - a), c, size=30, bold=True)
    s.save('04', lang, t['walk'])

    # 5: the two pieces of 503
    s = Sheet(700, 280)
    lane(s, 50, houses=False)
    at = wall(s, 24, 186, 640, 0, START, numbers=[0, 100, 200, 300, 400], size=20)
    s.rect(at(START), 138, 700 - at(START), 130, '#ecdcb4')           # the wall behind 503 is not needed here
    s.rect(at(0), 176, at(WANTED) - at(0), 20, '#8d5f94', INK, 2)
    s.rect(at(WANTED), 168, at(START) - at(WANTED), 36, GOLD, INK, 2)
    s.text(at(WANTED / 2), 120, f'Greta: {WANTED}', size=26, bold=True)
    s.line(at(0) + 2, 132, at(WANTED) - 2, 132, INK, 2.4)
    s.line(at(0) + 2, 126, at(0) + 2, 140, INK, 2.4)
    s.line(at(WANTED) - 2, 126, at(WANTED) - 2, 140, INK, 2.4)
    s.text(at(WANTED) + 4, 82, '?', size=30, bold=True)
    s.arrow(at(WANTED) + 4, 94, at(WANTED) + 4, 164, INK, 3)
    s.save('05', lang, t['parts'])

    # 6: the doorstep in the evening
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
    s.save('06', lang, t['left'])

    # 7: now you
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#fffdf6')
    for y, pair in ((84, NEAR), (220, FAR)):
        big, small, _ = pair
        at = open_line(s, 40, y, 620, 0, 60, {n: '' for n in range(0, 61, 10)}, dust=False)
        for n in (0, 60):
            s.text(at(n), y + 36, str(n), size=20)
        for n in (small, big):
            s.add(f'<circle cx="{at(n):.1f}" cy="{y}" r="9" fill="{BLUE}" stroke="{INK}" stroke-width="2.5"/>')
            s.text(at(n), y - 22, str(n), size=24, bold=True)
    s.save('07', lang, t['home'])


both(draw, TEXT)
