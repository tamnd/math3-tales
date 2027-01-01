"""The pictures of S1 9.5: a floor with 47 shells, a ring of rope round ten of them, and four heaps of ten with seven loose ones.

The places come from a grid that is pushed a little with a fixed seed. Then the ring goes round exactly ten, and nothing lies under the rope.
"""
from math import cos, hypot, pi, sin
from random import Random

import kit
from landing import DARK, INK, guest, meadow, oak, rope_ring
from sheet import Sheet, both

WALL, FLOOR = '#f6ecd8', '#e3cba2'
COLOURS = ['#f7ddd0', '#f3c6b4', '#fdf3df', '#e9b9a8']
SHELLS, LOOSE = 47, 7


def scatter(columns, rows, step, x0, y0, push, seed, leave=()):
    """Places on a grid; each one is pushed by at most push, so that no two come nearer than step - 2 push."""
    r = Random(seed)
    out = []
    for i in range(rows):
        for j in range(columns):
            a, b, turn = r.uniform(-push, push), r.uniform(-push, push), r.uniform(-60, 60)
            if (j, i) not in leave:
                out.append((x0 + step * j + a, y0 + step * i + b, turn))
    return out


def lay_ring(places, x, y, r, gap, wanted=10):
    """A ring of radius r round exactly the wanted number. What would lie under the rope is pushed away from it, straight inwards or outwards."""
    out = []
    for a, b, turn in places:
        d = hypot(a - x, b - y)
        new = min(d, r - gap) if d < r else max(d, r + gap)
        out.append((x + (a - x) * new / d, y + (b - y) * new / d, turn))
    assert sum(hypot(a - x, b - y) < r for a, b, _ in out) == wanted
    return out


def shell(x, y, k=1.0, turn=0, colour=COLOURS[0]):
    """A scallop shell, 34 k wide, with its middle at (x, y)."""
    rim = ' '.join(f'Q{20.5 * sin(a + pi / 16):.1f} {12 - 24.5 * cos(a + pi / 16):.1f} {17 * sin(a + pi / 8):.1f} {12 - 21 * cos(a + pi / 8):.1f}' for a in (pi * (-.5 + i / 8) for i in range(8)))
    ribs = ' '.join(f'M0 13 L{13 * sin(a):.1f} {12 - 17 * cos(a):.1f}' for a in (-1, -.5, 0, .5, 1))
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn:.0f}) scale({k})" stroke="#8a5a4a" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M-17 12 {rim} L5 16 H-5 Z" fill="{colour}"/>'
            f'<path d="{ribs}" fill="none" stroke-width="1.1"/></g>')


def pasta(x, y, turn):
    """A short tube of pasta, 40 wide."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn:.0f})" stroke="#9a6a1c" stroke-width="1.8" stroke-linejoin="round"><path d="M-20 -9 H12 L20 9 H-12 Z" fill="#f3cf72"/><path d="M12 -9 L20 9 H13 L5 -9 Z" fill="#c9973a" stroke-width="1.2"/><path d="M-9 -3 H1 M-6 3 H4" stroke-width="1"/></g>')


def star(x, y, r, colour='#fff3c4'):
    pts = ' '.join(f'{x + r * (1 if i % 2 == 0 else .45) * sin(i * pi / 5):.1f},{y - r * (1 if i % 2 == 0 else .45) * cos(i * pi / 5):.1f}' for i in range(10))
    return f'<polygon points="{pts}" fill="{colour}"/>'


def sack(x, y, k=1.0, turn=0):
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{DARK}" stroke-width="2.6" stroke-linejoin="round"><path d="M-12 -50 Q-20 -62 -10 -66 H10 Q20 -62 12 -50 Q44 -30 38 8 Q30 30 0 30 Q-32 30 -38 8 Q-44 -30 -12 -50 Z" fill="#d9bd88"/>'
            '<path d="M-13 -50 H13" stroke="#cf4a3c" stroke-width="5"/><path d="M-34 14 L-22 2 L-16 12 L-10 22 L-22 26 Z" fill="#5b4327"/></g>')


RING, STRING, SKY_RING = (230, 180, 116), (284, 216, 118), (312, 166, 90)               # the middle and the radius
FLOOR_SHELLS = lay_ring(scatter(10, 5, 66, 54, 48, 10, 3, leave={(0, 0), (9, 0), (9, 4)}), *RING, 24)
TRAY = lay_ring(scatter(8, 5, 66, 120, 68, 7, 9, leave={(0, 0), (7, 4)}), *STRING, 26)
SKY = lay_ring(scatter(14, 6, 50, 26, 26, 13, 27), *SKY_RING, 15)

assert len(FLOOR_SHELLS) == SHELLS == 4 * 10 + LOOSE and len(TRAY) == 38 and abs(SHELLS - 50) == 3
for things, apart in ((FLOOR_SHELLS, 50), (TRAY, 50), (SKY, 30)):
    assert min(hypot(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(things) for b in things[:i]) > apart


TEXT = {
    'en': dict(sack='Oliver walks along with a sack on his back. The sack has a hole, and behind him shells lie on the path', floor='Many shells lie all over the floor', ring='The same shells lie on the floor, and a ring of rope lies round some of them',
               heaps='Four rings of rope with shells inside, and some loose shells beside them', sky='Oliver holds the ring of rope up to a sky full of stars, and some stars stand inside the ring', tray='Pieces of pasta lie on a tray, and a ring of string lies round some of them'),
    'vi': dict(sack='Oliver đi bộ, lưng đeo một cái bao. Cái bao thủng một lỗ, vỏ sò rơi trên đường phía sau cậu', floor='Rất nhiều vỏ sò nằm khắp sàn nhà', ring='Vẫn những vỏ sò ấy trên sàn, một vòng dây thừng nằm quanh mấy chiếc',
               heaps='Bốn vòng dây thừng có vỏ sò bên trong, bên cạnh là mấy chiếc vỏ sò rời', sky='Oliver giơ vòng dây thừng lên bầu trời đầy sao, trong vòng có mấy ngôi sao', tray='Nhiều miếng nui nằm trên khay, một vòng dây nhỏ nằm quanh mấy miếng'),
}


def floor(s, h):
    s.rect(0, 0, 700, h, FLOOR)
    for y in range(66, h, 66):
        s.line(0, y, 700, y, '#d0b381', 1.4)


def draw(lang, t, num):
    # 1: the sack with the hole
    s = Sheet(700, 360)
    meadow(s, 130)
    s.add(oak(90, 176, 1))
    s.path('M0 268 Q350 250 700 268 V338 Q350 322 0 338 Z', fill='#e6d2a2')
    s.add(sack(440, 196, 1.5, -12), kit.person('oliver', 510, 316, 1.75, 1, 30))
    for i, (x, y) in enumerate(((388, 250), (352, 302), (286, 296), (208, 306), (126, 292), (44, 310))):
        s.add(shell(x, y, .95, 37 * i - 50, COLOURS[i % 4]))
    s.save('01', lang, t['sack'])

    # 2 and 3: the floor, without the ring and with it
    for name, words in (('02', 'floor'), ('03', 'ring')):
        s = Sheet(700, 360)
        floor(s, 360)
        for i, (x, y, turn) in enumerate(FLOOR_SHELLS):
            s.add(shell(x, y, 1, turn, COLOURS[i * 7 % 4]))
        if name == '03':
            rope_ring(s, *RING[:2], RING[2], RING[2], 1)
        s.save(name, lang, t[words])

    # 4: heaps of ten
    s = Sheet(700, 360)
    floor(s, 360)
    for h in range(4):
        cx, cy = 130 + 220 * (h % 2), 94 + 172 * (h // 2)
        rope_ring(s, cx, cy, 104, 78, .9)
        for i in range(10):
            row = 0 if i < 3 else 1 if i < 7 else 2
            col = i - (0, 3, 7)[row]
            s.add(shell(cx + 42 * (col - (1, 1.5, 1)[row]), cy - 42 + 42 * row, .95, 29 * i % 70 - 35, COLOURS[(i + h) % 4]))
    for i in range(LOOSE):
        s.add(shell(510 + 64 * (i % 3) + (32 if i == 6 else 0) + 12 * (i // 3 % 2), 74 + 90 * (i // 3), .95, 41 * i % 80 - 40, COLOURS[i % 4]))
    s.save('04', lang, t['heaps'])

    # 5: the stars
    s = Sheet(700, 520)
    s.rect(0, 0, 700, 520, '#26345a')
    for i, (x, y, _) in enumerate(SKY):
        s.add(star(x, y, 6.5 if i % 3 else 8.5))
    s.path('M0 420 Q180 380 360 412 T700 400 V520 H0 Z', fill='#3f5a48')
    cx, cy, r = SKY_RING
    s.add(kit.person('oliver', cx - 40, 502, 2.25, 1, 74))
    rope_ring(s, cx, cy, r, r, 1)
    s.add(guest('flora', cx + 200, 496, 2.05, -1))
    s.save('05', lang, t['sky'])

    # 6: pasta on a tray
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#fbf3e2')
    s.rect(46, 14, 608, 372, '#b9cfd6', INK, 3, r=34)
    s.rect(64, 30, 572, 340, '#d8e6ea', '#8fa3ad', 1.6, r=24)
    for x, y, turn in TRAY:
        s.add(pasta(x, y, turn))
    cx, cy, r = STRING
    s.path(f'M{cx - r} {cy} A{r} {r} 0 1 1 {cx + r} {cy} A{r} {r} 0 1 1 {cx - r} {cy} Z', stroke='#cf4a3c', width=5, opacity=0)
    s.save('06', lang, t['tray'])


both(draw, TEXT)
