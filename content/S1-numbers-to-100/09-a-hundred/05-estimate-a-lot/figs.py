"""The pictures of S1 9.5: a floor with 47 shells, a loop of red string round ten of them, and four heaps of ten with seven loose ones.

The places are chosen with a fixed seed, each one far from the others. Exactly ten lie in each loop, and nothing lies under the string.
"""
from math import cos, hypot, pi, sin
from random import Random

import kit
from landing import DARK, INK, guest, meadow, oak
from sheet import Sheet, both

WALL, FLOOR = '#f6ecd8', '#e3cba2'
COLOURS = ['#f7ddd0', '#f3c6b4', '#fdf3df', '#e9b9a8']
SHELLS, LOOSE = 47, 7


def spread(groups, box, seed, tries=120):
    """Places that lie evenly. groups is a list of (how many, where they may lie); each new place is the one of many tries that is farthest from the others."""
    r, out = Random(seed), []
    for wanted, allowed in groups:
        for _ in range(wanted):
            best, far, k = None, -1, 0
            while k < tries:
                x, y = r.uniform(box[0], box[2]), r.uniform(box[1], box[3])
                if allowed(x, y):
                    k += 1
                    d = min((hypot(x - a, y - b) for a, b, _ in out), default=999)
                    if d > far:
                        best, far = (x, y), d
            out.append((*best, r.uniform(-60, 60)))
    return out


def scatter(columns, rows, step, x0, y0, push, seed):
    """Places on a grid; each one is pushed by at most push."""
    r = Random(seed)
    return [(x0 + step * j + r.uniform(-push, push), y0 + step * i + r.uniform(-push, push)) for i in range(rows) for j in range(columns)]


def lay_ring(places, x, y, r, gap, wanted=10):
    """A loop of radius r round exactly the wanted number. What would lie under the string is pushed away from it, straight inwards or outwards."""
    out = []
    for a, b in places:
        d = hypot(a - x, b - y)
        new = min(d, r - gap) if d < r else max(d, r + gap)
        out.append((x + (a - x) * new / d, y + (b - y) * new / d))
    assert sum(hypot(a - x, b - y) < r for a, b in out) == wanted
    return out


def loop(s, x, y, r, faint=False):
    """Flora's loop of red string, with its two ends crossed at the top, so that one can pull it tighter or let it out. faint: only the eyes lay it there."""
    if faint:
        s.ring(x, y, r, colour='#cf4a3c', width=3.4, dash='3 11')
        return
    knot = y - r
    s.add(f'<g fill="none" stroke-linecap="round"><circle cx="{x}" cy="{y}" r="{r}" stroke="#fffaf0" stroke-width="8"/><circle cx="{x}" cy="{y}" r="{r}" stroke="#cf4a3c" stroke-width="5"/>'
          f'<path d="M{x - 7} {knot} Q{x + 6} {knot} {x + 20} {knot - 15} M{x + 7} {knot} Q{x - 6} {knot} {x - 20} {knot - 15}" stroke="#cf4a3c" stroke-width="5"/></g>')


def shell(x, y, k=1.0, turn=0, colour=COLOURS[0]):
    """A scallop shell, 34 k wide, with its middle at (x, y)."""
    rim = ' '.join(f'Q{20.5 * sin(a + pi / 16):.1f} {12 - 24.5 * cos(a + pi / 16):.1f} {17 * sin(a + pi / 8):.1f} {12 - 21 * cos(a + pi / 8):.1f}' for a in (pi * (-.5 + i / 8) for i in range(8)))
    ribs = ' '.join(f'M0 13 L{13 * sin(a):.1f} {12 - 17 * cos(a):.1f}' for a in (-1, -.5, 0, .5, 1))
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn:.0f}) scale({k})" stroke="#8a5a4a" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M-17 12 {rim} L5 16 H-5 Z" fill="{colour}"/>'
            f'<path d="{ribs}" fill="none" stroke-width="1.1"/></g>')


def pasta(x, y, turn):
    """A short tube of pasta with ribs, cut off slantwise, 46 wide."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn:.0f})" stroke="#9a6a1c" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M-23 -8 H13 L23 8 H-13 Z" fill="#f3cf72"/>'
            '<path d="M-16 -3 H10 M-12 2 H13" stroke-width="1"/><path d="M13 -8 Q24 -6 23 8 Q11 6 13 -8 Z" fill="#8a5a1c"/></g>')


def star(x, y, r, colour='#fff3c4'):
    pts = ' '.join(f'{x + r * (1 if i % 2 == 0 else .45) * sin(i * pi / 5):.1f},{y - r * (1 if i % 2 == 0 else .45) * cos(i * pi / 5):.1f}' for i in range(10))
    return f'<polygon points="{pts}" fill="{colour}"/>'


def sack(x, y, k=1.0, turn=0):
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{DARK}" stroke-width="2.6" stroke-linejoin="round"><path d="M-12 -50 Q-20 -62 -10 -66 H10 Q20 -62 12 -50 Q44 -30 38 8 Q30 30 0 30 Q-32 30 -38 8 Q-44 -30 -12 -50 Z" fill="#d9bd88"/>'
            '<path d="M-13 -50 H13" stroke="#cf4a3c" stroke-width="5"/><path d="M-34 14 L-22 2 L-16 12 L-10 22 L-22 26 Z" fill="#5b4327"/></g>')


R, MIDDLE = 115, 162
LOOPS = [(117, MIDDLE), (350, MIDDLE), (583, MIDDLE)]                                # the first one is real, the other two are laid with the eyes
STRING, SKY_RING = (222, 195, 118), (330, 188, 52)                                  # the middle and the radius
IN_LOOPS = [(10, lambda x, y, c=c: hypot(x - c[0], y - c[1]) < R - 23) for c in LOOPS]
ENDS = (117, 32)                                                                     # here the two ends of the string cross
FLOOR_SHELLS = spread([*IN_LOOPS, (17, lambda x, y: all(hypot(x - a, y - b) > R + 20 for a, b in LOOPS) and hypot(x - ENDS[0], y - ENDS[1]) > 42)], (21, 19, 679, 305), 53)
TRAY = spread([(10, lambda x, y: hypot(x - STRING[0], y - STRING[1]) < STRING[2] - 31), (28, lambda x, y: hypot(x - STRING[0], y - STRING[1]) > STRING[2] + 30)], (114, 58, 586, 332), 452)
SKY = lay_ring(scatter(24, 14, 29, 16, 16, 8, 1202), *SKY_RING, 10)

assert len(FLOOR_SHELLS) == SHELLS == 4 * 10 + LOOSE and len(TRAY) == 38 and abs(SHELLS - 50) == 3
assert [sum(hypot(x - a, y - b) < R for x, y, _ in FLOOR_SHELLS) for a, b in LOOPS] == [10, 10, 10] and 10 < SHELLS - 30 < 20   # so the rest fills nearly two more loops
assert sum(hypot(x - STRING[0], y - STRING[1]) < STRING[2] for x, y, _ in TRAY) == 10
for things, apart in ((FLOOR_SHELLS, 50), (TRAY, 46)):
    assert min(hypot(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(things) for b in things[:i]) > apart
assert 30 < 700 * 420 / (pi * SKY_RING[2] ** 2) < 40                                # more than thirty loops of ten on this piece of the sky, and the sky goes on


TEXT = {
    'en': dict(sack='Oliver walks along with a sack on his back. The sack has a hole, and behind him shells lie on the path', floor='Many shells lie all over the floor', ring='The same shells lie on the floor, and a loop of red string lies round some of them at the left',
               more='The same shells. Beside the red loop two dotted loops of the same size show where the eyes lay it, and some shells lie in the gaps', heaps='Four heaps of shells, and some loose shells beside them', sky='Oliver holds the red loop up to a sky full of very many small stars, and some stars stand inside the loop',
               tray='Pieces of pasta lie on a tray', string='The same tray, and a loop of red string lies round some pieces'),
    'vi': dict(sack='Oliver đi bộ, lưng đeo một cái bao. Cái bao thủng một lỗ, vỏ sò rơi trên đường phía sau cậu', floor='Rất nhiều vỏ sò nằm khắp sàn nhà', ring='Vẫn những vỏ sò ấy trên sàn, một vòng dây đỏ nằm quanh mấy chiếc ở bên trái',
               more='Vẫn những vỏ sò ấy. Bên cạnh vòng dây đỏ có hai vòng chấm chấm to bằng thế, là chỗ đôi mắt đặt vòng. Còn mấy chiếc nằm ở kẽ hở', heaps='Bốn đống vỏ sò, bên cạnh là mấy chiếc rời', sky='Oliver giơ vòng dây đỏ lên bầu trời dày đặc những ngôi sao nhỏ, trong vòng có mấy ngôi sao',
               tray='Nhiều miếng nui nằm trên khay', string='Vẫn khay nui ấy, một vòng dây đỏ nằm quanh mấy miếng'),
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

    # 2, 3 and 4: the floor, then with the loop, then with two loops that only the eyes lay
    for name, words in (('02', 'floor'), ('03', 'ring'), ('04', 'more')):
        s = Sheet(700, 324)
        floor(s, 324)
        for i, (x, y, turn) in enumerate(FLOOR_SHELLS):
            s.add(shell(x, y, 1, turn, COLOURS[i * 7 % 4]))
        if name != '02':
            loop(s, *LOOPS[0], R)
        if name == '04':
            loop(s, *LOOPS[1], R, faint=True)
            loop(s, *LOOPS[2], R, faint=True)
        s.save(name, lang, t[words])

    # 5: heaps of ten
    s = Sheet(700, 340)
    floor(s, 340)
    for h in range(4):
        cx, cy = 116 + 226 * (h % 2), 88 + 166 * (h // 2)
        for i in range(10):
            row = 0 if i < 3 else 1 if i < 7 else 2
            col = i - (0, 3, 7)[row]
            s.add(shell(cx + 39 * (col - (1, 1.5, 1)[row]), cy - 38 + 38 * row, .95, 29 * i % 70 - 35, COLOURS[(i + h) % 4]))
    for i in range(LOOSE):
        s.add(shell(520 + 62 * (i % 3) + (32 if i == 6 else 0) + 12 * (i // 3 % 2), 74 + 90 * (i // 3), .95, 41 * i % 80 - 40, COLOURS[i % 4]))
    s.save('05', lang, t['heaps'])

    # 6: the stars
    s = Sheet(700, 520)
    s.rect(0, 0, 700, 520, '#26345a')
    for i, (x, y) in enumerate(SKY):
        s.add(star(x, y, 4.6 if i % 3 else 6))
    s.path('M0 420 Q180 380 360 412 T700 400 V520 H0 Z', fill='#3f5a48')
    s.add(kit.person('oliver', 250, 474, 2.25, 1, 55))
    loop(s, *SKY_RING)
    s.add(guest('flora', 540, 496, 2.05, -1))
    s.save('06', lang, t['sky'])

    # 7 and 8: pasta on a tray, without the loop and with it
    for name, words in (('07', 'tray'), ('08', 'string')):
        s = Sheet(700, 390)
        s.rect(0, 0, 700, 390, '#fbf3e2')
        s.rect(72, 14, 556, 362, '#b9cfd6', INK, 3, r=34)
        s.rect(86, 28, 528, 334, '#d8e6ea', '#8fa3ad', 1.6, r=24)
        for x, y, turn in TRAY:
            s.add(pasta(x, y, turn))
        if name == '08':
            loop(s, *STRING)
        s.save(name, lang, t[words])


both(draw, TEXT)
