"""The pictures of S1 8.1: a heap of 34 reeds, a duck who walks over it, and three bundles with a red band.

REEDS, BUNDLES and LOOSE are the numbers of the tale, and each picture draws exactly as many reeds as they say.
"""
from math import cos, radians, sin
from random import Random

import kit
from landing import CREAM, DARK, INK, RUST, WOOD, bundle, duck, guest, meadow, reed
from sheet import Sheet, both

REEDS, BUNDLES, LOOSE = 34, 3, 4
OLIVER, ALICE = 33, 35                                    # the first two counts of the heap, and both are wrong
AT_HOME = (2, 6)                                          # the straws on the kitchen table
assert REEDS == 10 * BUNDLES + LOOSE and LOOSE < 10
assert REEDS not in (OLIVER, ALICE, BUNDLES + LOOSE) and BUNDLES + LOOSE == 7


def lying(x, y, k, turn):
    """A reed whose middle is at (x, y)."""
    a = radians(turn)
    return reed(round(x - 59 * k * sin(a), 1), round(y + 59 * k * cos(a), 1), k, round(turn))


def heap(x, y, seed, k=.95, wide=150):
    """All the reeds in one tangle. Its foot is at y."""
    dice = Random(seed)
    rows = [10, 9, 7, 5, 3]                               # from the ground up
    assert sum(rows) == REEDS
    out = []
    for level, n in enumerate(rows):
        half = wide * (1 - level * .19)
        for i in range(n):
            out.append(lying(x - half + 2 * half * (i + .5) / n + dice.uniform(-8, 8), y - 20 - 26 * level + dice.uniform(-9, 9), k, 90 + dice.choice((-1, 1)) * dice.uniform(6, 58)))
    dice.shuffle(out)
    assert len(out) == REEDS
    return ''.join(out)


def duck_house(x, y, k=1.0):
    """The duck house without its roof: two posts, a low wall, a door and the bare beams. 220 x 190 times k, the lower left corner at (x, y)."""
    g = f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.5" stroke-linejoin="round">'
    g += ''.join(f'<path d="M{a} -128 L{a + 12} -186" stroke-width="6"/>' for a in (10, 74, 138, 200))
    g += f'<rect x="0" y="-70" width="220" height="70" fill="{WOOD}"/>' + ''.join(f'<path d="M4 {b} H216" stroke-width="1.4"/>' for b in (-24, -47))
    g += f'<rect x="0" y="-130" width="12" height="130" fill="{WOOD}"/><rect x="208" y="-130" width="12" height="130" fill="{WOOD}"/><rect x="-8" y="-138" width="236" height="11" fill="{WOOD}"/><rect x="8" y="-196" width="210" height="11" fill="{WOOD}"/>'
    g += f'<rect x="144" y="-127" width="54" height="125" fill="#cba06b"/><path d="M162 -127 V-2 M180 -127 V-2" stroke-width="1.4"/><circle cx="154" cy="-62" r="3.6" fill="{INK}" stroke="none"/>'
    return g + '</g>'


def fence(s, y):
    """Two rails on posts. Bundles and reeds lean on them."""
    for x in (24, 150, 664):
        s.rect(x, y - 112, 12, 112, WOOD, DARK, 1.5)
    for top in (98, 52):
        s.rect(0, y - top, 700, 11, WOOD, DARK, 1.5)


def hops(s, hand, tops, colour=RUST, big=0):
    """One jump of the finger for each top; the last one has an arrow. The first `big` jumps are drawn thicker."""
    stops = [hand, *tops]
    for i, ((x1, y1), (x2, y2)) in enumerate(zip(stops, stops[1:], strict=False)):
        up = min(y1, y2) - (46 if i < big else 34)
        thick = 5 if i < big else 3.6
        d = f'M{x1} {y1} Q{(x1 + x2) / 2} {up} {x2} {y2}'
        s.path(d, stroke=CREAM, width=thick + 4, opacity=0, extra='stroke-linecap="round" stroke-opacity=".9"')
        s.path(d, stroke=colour, width=thick, opacity=0, extra=f'stroke-linecap="round" stroke-dasharray="1 {thick * 2}"')
        s.poly([(x2, y2 + 6), (x2 - 8, y2 - 8), (x2 + 8, y2 - 8)], fill=colour, stroke=CREAM, width=1.5)


def row(s, y):
    """Three bundles and four loose reeds on the fence. It returns the tops, from left to right."""
    xs, loose = [200, 300, 400], [462, 510, 558, 606]
    assert (len(xs), len(loose)) == (BUNDLES, LOOSE)
    assert loose[0] - xs[-1] < .7 * (xs[1] - xs[0])       # the jump to the first loose reed is a small one
    s.add(*(bundle(x, y, 1.0) for x in xs), *(reed(x, y, 1.05) for x in loose))
    return [(x, y - 168) for x in xs] + [(x, y - 134) for x in loose]


def straw(x, y, length, colour):
    return f'<path d="M{x} {y} h{length}" stroke="{INK}" stroke-width="10.5" stroke-linecap="round"/><path d="M{x} {y} h{length}" stroke="{colour}" stroke-width="7.5" stroke-linecap="round"/>'


TEXT = {
    'en': dict(heap='A heap of reeds lies in the grass before a duck house with walls and a door but without a roof. A duck looks over the wall',
               walk='The duck walks over the heap, and the reeds lie in another way than before', ten='A row of reeds lies side by side across a red band',
               jumps='Oliver points, and his finger jumps once on each bundle and once on each loose reed', top='The top of one bundle with its round ends and the red band',
               count='Three bundles with the numbers 10, 20 and 30, and after them four loose reeds with the numbers 31, 32, 33 and 34', table='Straws on a table: some lie in bundles with a rubber band, and some lie loose'),
    'vi': dict(heap='Một đống sậy nằm trên cỏ trước ngôi nhà vịt có tường, có cửa mà chưa có mái. Cô vịt nhìn qua tường',
               walk='Vịt đi ngang qua đống sậy, và sậy nằm khác hẳn lúc trước', ten='Mấy cây sậy nằm cạnh nhau trên một sợi dây đỏ',
               jumps='Oliver chỉ tay, ngón tay nhảy một bước lên mỗi bó và một bước lên mỗi cây sậy lẻ', top='Đầu một bó sậy với những đầu que tròn và sợi dây đỏ',
               count='Ba bó sậy mang số 10, 20, 30, rồi đến bốn que lẻ mang số 31, 32, 33, 34', table='Ống hút trên bàn: có ống nằm trong bó buộc dây thun, có ống nằm lẻ'),
}


def draw(lang, t, num):
    # 1: the heap
    s = Sheet(700, 400)
    meadow(s)
    s.add(duck(92, 216, 1.1, 1), duck_house(24, 250, 1.0))
    s.add(guest('benno', 634, 300, 1.15, -1), heap(410, 366, 8))
    s.save('01', lang, t['heap'])

    # 2: the duck walks over it
    s = Sheet(700, 400)
    meadow(s)
    s.add(kit.person('oliver', 84, 330, 1.25, 1, -10), kit.person('alice', 620, 330, 1.25, -1, -10), heap(350, 372, 21, wide=160), duck(352, 236, 1.5, -1))
    for dx in (-14, 12):
        s.path(f'M{352 + dx} 232 v14 h-9', stroke='#e58a2e', width=5, opacity=0, extra='stroke-linecap="round"')
    s.save('02', lang, t['walk'])

    # 3: one reed for each finger
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#bcd6a0')
    for x, y in ((60, 40), (640, 60), (70, 330), (630, 326), (350, 26), (250, 342), (480, 340)):
        s.path(f'M{x} {y} l-7 -14 M{x} {y} v-17 M{x} {y} l7 -14', stroke='#8fb374', width=3, opacity=0)
    s.path('M10 196 Q40 176 80 188 H620 Q664 196 690 172', stroke='#8f2d22', width=24, opacity=0, extra='stroke-linecap="round"')
    s.path('M10 196 Q40 176 80 188 H620 Q664 196 690 172', stroke='#cf4a3c', width=20, opacity=0, extra='stroke-linecap="round"')
    places = [98 + 56 * i for i in range(10)]
    assert len(places) == 10                               # as many as a child has fingers
    s.add(*(reed(x, 308 + 7 * (i % 2), 2.05) for i, x in enumerate(places)))
    s.save('03', lang, t['ten'])

    # 4: a finger that jumps seven times
    s = Sheet(700, 400)
    meadow(s, 100)
    fence(s, 360)
    tops = row(s, 360)
    assert len(tops) == 7
    s.add(kit.person('oliver', 82, 366, 1.5, 1, 52))
    hops(s, (122, 196), tops)
    s.save('04', lang, t['jumps'])

    # 5: the top of a bundle, near by
    s = Sheet(700, 390)
    s.rect(0, 0, 700, 390, '#bcd6a0')
    s.add(bundle(350, 542, 3.1), kit.cat(590, 360, 2.0, '#26241f', -1))
    s.save('05', lang, t['top'])

    # 6: ten, twenty, thirty and four more
    s = Sheet(700, 430)
    meadow(s, 100)
    fence(s, 350)
    tops = row(s, 350)
    s.add(kit.person('oliver', 82, 356, 1.5, 1, 52))
    hops(s, (122, 186), tops, big=BUNDLES)
    words = [10 * (i + 1) for i in range(BUNDLES)] + [10 * BUNDLES + i + 1 for i in range(LOOSE)]
    assert words[-1] == REEDS
    for (x, _), word in zip(tops, words, strict=True):
        big = word % 10 == 0
        s.rect(x - (30 if big else 22), 366, 60 if big else 44, 44 if big else 36, CREAM, DARK, 2, r=8)
        s.text(x, 398 if big else 392, word, size=32 if big else 24, bold=True)
    s.save('06', lang, t['count'])

    # 7: now you
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#f0dfc2')
    s.rect(0, 292, 700, 38, WOOD)
    s.line(0, 292, 700, 292, DARK, 2.5)
    tens, ones = AT_HOME
    colours = ['#e8836f', '#7fb0d6', '#f0cf62', '#9cc28a']
    for b in range(tens):
        for i in range(10):
            s.add(straw(40 + 7 * (i % 2), 36 + 126 * b + 11 * i, 250, colours[(i + b) % 4]))
        s.rect(150, 26 + 126 * b, 15, 120, '#b5622d', DARK, 1.5, r=5)
    for i, (x, y, turn) in enumerate(((400, 56, 4), (430, 92, -7), (394, 136, 3), (420, 176, -5), (400, 214, 6), (426, 262, -3))):
        s.add(f'<g transform="rotate({turn} {x + 110} {y})">{straw(x, y, 220, colours[i % 4])}</g>')
        assert i < ones
    s.save('07', lang, t['table'])


both(draw, TEXT)
