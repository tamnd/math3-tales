"""Pictures of "Geese on Both Sides". Seven geese, a wall with two sides, and three rings of rope."""
import kit
from landing import CREAM, DARK, INK, RUST, goose, guest, meadow, oak, whole_and_parts
from sheet import Sheet, both

# One goose: x, y of its feet, size, and where it looks.
OLIVER_SIDE = [(210, 300, .78, 1), (318, 372, .84, -1), (420, 290, .78, 1), (520, 372, .84, 1), (622, 300, .78, -1)]
ALICE_SIDE = [(160, 350, .84, 1), (330, 310, .8, -1)]
BOTH = {'left': [(60, 250, .5, 1), (180, 262, .52, -1), (70, 340, .64, 1), (200, 366, .68, 1), (95, 436, .74, -1)],
        'right': [(500, 268, .56, -1), (620, 400, .7, 1)]}
WHOLE, LEFT, RIGHT = 7, 5, 2
assert len(OLIVER_SIDE) == LEFT == len(BOTH['left'])
assert len(ALICE_SIDE) == RIGHT == len(BOTH['right'])
assert LEFT + RIGHT == WHOLE
SPOONS = dict(left=4, right=3)
assert sum(SPOONS.values()) == WHOLE

STONE, EDGE = '#cfc6b4', '#8b8271'

TEXT = {
    'en': dict(
        t1='Oliver in front of a long wall with some geese. The cat Euclid sits on the wall',
        t2='The other side of the wall: Alice with some geese, and the cat on the wall',
        t3='The end of the wall, with the man Enzo and the cat. There are geese on the left and on the right of the wall',
        t4='Three rings of rope. All geese stand in the upper ring, and the two lower rings are empty',
        t5='Three rings of rope. The geese stand in the two lower rings, and the upper ring is empty',
        t6='Three rings of rope with the numbers 7, 5 and 2',
        t7='Enzo walks home and the geese walk behind him in a line',
        t8='A cereal box stands on a table. Spoons lie on both sides of it',
        box='OATS'),
    'vi': dict(
        t1='Oliver đứng trước bức tường dài, quanh cậu có mấy con ngỗng. Mèo Euclid ngồi trên tường',
        t2='Mặt bên kia của bức tường: Alice với mấy con ngỗng, và chú mèo trên tường',
        t3='Chỗ hết tường, có bác Enzo và chú mèo. Bên trái và bên phải tường đều có ngỗng',
        t4='Ba vòng dây thừng. Cả đàn ngỗng đứng trong vòng trên, hai vòng dưới còn trống',
        t5='Ba vòng dây thừng. Đàn ngỗng đứng trong hai vòng dưới, vòng trên không có con nào',
        t6='Ba vòng dây thừng với các số 7, 5 và 2',
        t7='Bác Enzo đi về, đàn ngỗng nối đuôi nhau theo sau',
        t8='Một hộp ngũ cốc đứng trên bàn. Hai bên hộp có những chiếc thìa',
        box='YẾN MẠCH'),
}


def wall(s, y, h, shift):
    """A long wall across the sheet. Its foot is at y. shift moves the stones, so that its two sides differ."""
    s.rect(-6, y - h, s.w + 12, h, STONE, EDGE, 2.5)
    for row in range(3):
        top = y - h + row * h / 3
        if row:
            s.line(0, top, s.w, top, EDGE, 1.6)
        for i in range(-1, 9):
            x = i * 92 + (row % 2) * 46 + shift
            s.line(x, top + 2, x, top + h / 3 - 2, EDGE, 1.6)
    s.rect(-6, y - h - 11, s.w + 12, 14, '#ded6c6', EDGE, 2.5, r=5)


def flower(x, y, colour):
    petals = ''.join(f'<circle cx="{x + a}" cy="{y + b}" r="5.5" fill="{colour}"/>' for a, b in ((-6, 0), (6, 0), (0, -6), (0, 6)))
    return f'<path d="M{x} {y} V{y + 26}" stroke="#5f8f5b" stroke-width="3"/>{petals}<circle cx="{x}" cy="{y}" r="4" fill="#f2c230"/>'


def rope_coil(x, y):
    return f'<g fill="none" stroke="#7a5a2c" stroke-width="3"><ellipse cx="{x}" cy="{y}" rx="17" ry="24" fill="#e9cf97"/><ellipse cx="{x}" cy="{y}" rx="9" ry="15" fill="#abc98d"/></g>'


def corn_bag(x, y):
    return f'<g stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M{x - 7} {y - 12} Q{x - 24} {y + 26} {x} {y + 26} Q{x + 24} {y + 26} {x + 7} {y - 12} Z" fill="#dcb673"/><path d="M{x - 11} {y - 20} L{x + 11} {y - 20} L{x + 7} {y - 11} H{x - 7} Z" fill="#dcb673"/><circle cx="{x - 4}" cy="{y + 12}" r="3.4" fill="#f2c230"/><circle cx="{x + 6}" cy="{y + 9}" r="3.4" fill="#f2c230"/></g>'


def ring_places(centre, n, k):
    """Places for the feet of n geese in the ring around centre: two rows, the back row first."""
    x, y = centre
    rows = {7: (4, 3), 5: (3, 2), 2: (2,)}[n]
    places = []
    for r, count in enumerate(rows):
        step = 92 * k + 16
        for i in range(count):
            places.append((x + (i - (count - 1) / 2) * step - 1, y + (4 if len(rows) == 2 else 30) + r * (108 * k + 4)))
    assert len(places) == n
    return places


def rings(s, whole=0, left=0, right=0, k=.5):
    s.rect(0, 0, s.w, s.h, '#abc98d')
    at = whole_and_parts(s, 0, 8)
    for name, n, size in (('whole', whole, k), ('left', left, k), ('right', right, k)):
        if n:
            for i, (x, y) in enumerate(ring_places(at[name], n, size)):
                s.add(goose(round(x, 1), round(y, 1), size, 1 if i % 3 else -1))
    return at


def draw(lang, t, num):
    s = Sheet(700, 400)
    meadow(s, 110)
    wall(s, 226, 92, 0)
    s.add(kit.cat(590, 126, 1, '#26241f', -1))
    for x, y in ((30, 250), (150, 346), (665, 350)):
        s.add(flower(x, y, '#cf4a3c'))
    s.add(kit.person('oliver', 92, 384, 1.2, 1, arm=10))
    s.add(*(goose(*g) for g in OLIVER_SIDE))
    s.save('01', lang, t['t1'])

    s = Sheet(700, 400)
    meadow(s, 110, sea=False)
    s.add(oak(500, 138, .9))
    wall(s, 226, 92, 30)
    s.add(kit.cat(110, 126, 1, '#26241f', 1))
    for x, y in ((48, 262), (440, 356), (250, 360)):
        s.add(flower(x, y, '#ffffff'))
    s.add(kit.person('alice', 590, 384, 1.25, -1, arm=10))
    s.add(*(goose(*g) for g in ALICE_SIDE))
    s.save('02', lang, t['t2'])

    s = Sheet(700, 460)
    meadow(s, 110)
    s.add(oak(622, 176, .72))
    for x, y, colour in ((140, 300, '#cf4a3c'), (30, 388, '#cf4a3c'), (560, 330, '#ffffff'), (668, 300, '#ffffff')):
        s.add(flower(x, y, colour))
    s.poly([(300, 226), (400, 226), (368, 128), (332, 128)], '#ded6c6', EDGE, 2.5)
    s.rect(300, 226, 100, 150, STONE, EDGE, 2.5)
    for i, y in enumerate((226, 264, 301, 338)):
        if i:
            s.line(300, y, 400, y, EDGE, 1.6)
        x = 350 if i % 2 else 325
        s.line(x, y + 2, x, y + 35, EDGE, 1.6)
        if i % 2 == 0:
            s.line(378, y + 2, 378, y + 35, EDGE, 1.6)
    s.add(kit.cat(350, 196, .8, '#26241f', 1))
    for side in BOTH.values():
        s.add(*(goose(*g) for g in side))
    s.add(kit.person('oliver', 320, 416, .98, 1))
    s.add(kit.person('alice', 378, 416, 1.02, -1))
    s.add(guest('enzo', 490, 442, 1.1, -1, arm=-40), rope_coil(518, 378), corn_bag(456, 392))
    s.save('03', lang, t['t3'])

    s = Sheet(700, 400)
    rings(s, whole=WHOLE, k=.47)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 400)
    rings(s, left=LEFT, right=RIGHT)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 400)
    at = rings(s)
    for name, n in (('whole', WHOLE), ('left', LEFT), ('right', RIGHT)):
        x, y = at[name]
        s.text(x, y + 32, n, INK, size=92, bold=True)
    s.save('06', lang, t['t6'])

    s = Sheet(700, 300)
    meadow(s, 110)
    s.path('M0 236 Q350 214 700 236 V286 Q350 264 0 286 Z', fill='#e3cfa2')
    s.add(guest('enzo', 636, 262, 1.15, 1, arm=10))
    line = [(50 + i * 76, 262 - 5 * (1 - abs(i - 3) / 3), .66, 1) for i in range(WHOLE)]
    assert len(line) == WHOLE
    s.add(*(goose(round(x, 1), round(y, 1), k, look) for x, y, k, look in line))
    s.save('07', lang, t['t7'])

    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#f3ead8')
    s.poly([(60, 110), (640, 110), (700, 340), (0, 340)], '#dcbb8c', DARK, 2)
    s.poly([(318, 60), (382, 60), (396, 250), (304, 250)], '#edc03e', DARK, 2.5)
    s.poly([(318, 60), (328, 44), (372, 44), (382, 60)], '#d9a41c', DARK, 2.5)
    s.add(f'<text x="0" y="0" transform="translate(360 156) rotate(-90)" text-anchor="middle" font-size="28" font-weight="700" fill="{RUST}">{t["box"]}</text>')
    places = [(246, 138), (240, 170), (236, 202), (230, 234), (444, 146), (450, 184), (456, 222)]
    assert sum(x < 304 for x, _ in places) == SPOONS['left'] and sum(x > 396 for x, _ in places) == SPOONS['right']
    for i, (x, y) in enumerate(places):
        s.add(f'<g transform="translate({x} {y}) rotate({(-5, 4, -3, 5, 4, -5, 3)[i]})" stroke="{INK}" stroke-width="1.8"><rect x="-10" y="-4" width="62" height="8" rx="4" fill="#dfe4e6"/><ellipse cx="-22" cy="0" rx="20" ry="13" fill="#eef1f2"/><path d="M-32 -3 q8 -5 16 -2" fill="none" stroke="{CREAM}" stroke-width="3"/></g>')
    s.save('08', lang, t['t8'])


both(draw, TEXT)
