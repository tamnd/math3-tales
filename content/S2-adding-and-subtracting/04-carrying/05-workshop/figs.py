"""The pictures of the workshop of S2 chapter 4. Each sum is a pair of numbers; asserts work out the bands that it needs."""
import kit
from lane import BLUE, CREAM, DARK, GOLD, INK, RED, RED_EDGE, band, bundle, guest, heap, heap_width, knot, lane, raft, table, table_width
from sheet import Sheet, both


def bands(*numbers):
    """How many red and blue bands a sum needs."""
    red, loose = divmod(sum(n % 10 for n in numbers), 10)
    return red, (sum(n // 10 % 10 for n in numbers) + red) // 10


PLAY = {(34, 25): (0, 0), (58, 24): (1, 0), (263, 154): (0, 1), (452, 48): (1, 1)}
assert all(bands(*pair) == need for pair, need in PLAY.items())
assert [sum(pair) for pair in PLAY] == [59, 82, 417, 500]
WHERE = ('sun', (35, 24)), ('moon', (46, 44)), ('star', (71, 18))       # puzzle 1: only the moon needs a band
assert [bands(*pair) for _, pair in WHERE] == [(0, 0), (1, 0), (0, 0)]
GAME, DICE = 18, (4, 3)
assert GAME + sum(DICE) == 25
EDGE = 5, 2                                                     # puzzle 2: with the bundle on the edge 62
assert 10 * (EDGE[0] + 1) + EDGE[1] == 62
THREE = 26, 38, 17                                              # puzzle 3: twenty-one loose rods
assert sum(THREE) == 81 and bands(*THREE) == (2, 0) and sum(n % 10 for n in THREE) == 21
LOST = 8, 1                                                     # puzzle 4: 63 and 28, and one bundle lies under the table
assert 10 * (LOST[0] + 1) + LOST[1] == 91 == 63 + 28
assert [n for n in range(1, 10) if (38 + n) % 10 == 5] == [7] and 38 + 7 == 45            # puzzle 5
assert 498 + 2 == 500 and bands(498, 2) == (1, 1)               # puzzle 6
SUMS = [10 * a + b + 10 * c + d for a in (3, 5, 7, 8) for b in (3, 5, 7, 8) for c in (3, 5, 7, 8) for d in (3, 5, 7, 8) if len({a, b, c, d}) == 4]
assert (max(SUMS), min(SUMS)) == (158, 95)                      # puzzle 7
K = .86


def parts(n):
    return n // 100, n // 10 % 10, n % 10


def spread(s, x, y, w, h):
    """A cloth on the ground: soft edges, a yellow hem, and one corner that is turned over."""
    s.path(f'M{x} {y} q{w / 4} -7 {w / 2} 0 t{w / 2} 0 q6 {h / 2} 0 {h - 20} l-24 20 q{-w / 4 + 6} 6 {-w / 2 + 12} 0 T{x} {y + h} q-6 {-h / 2} 0 {-h} Z', fill=CREAM, stroke=DARK, width=2.6)
    s.path(f'M{x + 7} {y + 6} V{y + h - 8} M{x + w - 7} {y + 6} V{y + h - 26} M{x + 13} {y + 6} V{y + h - 8} M{x + w - 13} {y + 6} V{y + h - 24}', stroke='#e0b24e', width=2.4)
    s.path(f'M{x + w} {y + h - 20} l-24 20 l-3 -21 Z', fill='#e0b24e', stroke=DARK, width=2)


def sitting(x, y, k=1.0, look=1):
    """Magnus on a chest, with folded arms: he waits for something that has a band."""
    coat, grey = '#b8501e', '#6f7684'
    g = f'<rect x="-34" y="-36" width="58" height="36" rx="3" fill="#c69a68" stroke="{DARK}" stroke-width="3"/><path d="M-34 -24 H24" stroke="{DARK}" stroke-width="2"/>'
    g += f'<path d="M-4 -40 H33 V-4 H42" fill="none" stroke="{INK}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/><path d="M-4 -40 H33 V-8" fill="none" stroke="{grey}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-25 -110 H23 L19 -46 H-21 Z" fill="{coat}" stroke="{coat}" stroke-width="6" stroke-linejoin="round"/><path d="M-23 -50 H21" stroke="{BLUE}" stroke-width="9"/><rect x="3" y="-57" width="13" height="13" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>'
    for d, c, w in (('M-18 -102 L-22 -76 L16 -80', kit.PAPER, 15), ('M-18 -102 L-22 -76 L16 -80', coat, 12), ('M18 -102 L25 -74 L-12 -84', kit.PAPER, 15), ('M18 -102 L25 -74 L-12 -84', coat, 12)):
        g += f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<circle cx="-13" cy="-84" r="6.2" fill="{kit.SKIN}"/>'
    return (f'<clipPath id="head"><rect x="-60" y="-190" width="120" height="62"/></clipPath>'
            f'<g transform="translate({x} {y}) scale({k * look} {k})">{g}<g transform="translate(0 15)" clip-path="url(#head)">{guest('magnus', 0, 0, 1, 1, -88)}</g></g>')


def sky(s, kind, x, y):
    """The sign of a cloth: sun, moon or star."""
    if kind == 'sun':
        s.add(f'<circle cx="{x}" cy="{y}" r="11" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>')
        s.add(''.join(f'<path d="M{x} {y - 15} v-7" transform="rotate({45 * i} {x} {y})" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>' for i in range(8)))
    if kind == 'moon':
        s.path(f'M{x + 5} {y - 19} A19 19 0 1 0 {x + 17} {y + 11} A15 15 0 0 1 {x + 5} {y - 19} Z', fill='#c9d6dd', stroke=INK, width=2)
    if kind == 'star':
        s.add(f'<path d="M0 -21 L6 -7 L20 -6 L9 3 L13 18 L0 10 L-13 18 L-9 3 L-20 -6 L-6 -7 Z" transform="translate({x} {y})" fill="#e58b3a" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')


def die(x, y, n, turn):
    """A die with n spots, 62 wide."""
    spots = {3: ((-16, -16), (0, 0), (16, 16)), 4: ((-15, -15), (15, -15), (-15, 15), (15, 15))}[n]
    assert len(spots) == n
    return (f'<g transform="translate({x} {y}) rotate({turn})"><rect x="-31" y="-31" width="62" height="62" rx="10" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            + ''.join(f'<circle cx="{a}" cy="{b}" r="6" fill="{INK}"/>' for a, b in spots) + '</g>')


TEXT = {
    'en': dict(oliver='Oliver stands before Magnus with a red band round his coat and holds up both arms', play='Five bundles and eight rods lie in two of three trays. Two bundles and four rods lie on a cloth in front of the table. Magnus sits on a chest with folded arms',
               game='One bundle, eight loose cotton buds, two dice with four and three spots, and a rubber band', make='Alice holds a big bundle: ten bundles side by side in one blue ribbon',
               where='Three cloths with two heaps each. Sun: 35 and 24. Moon: 46 and 44. Star: 71 and 18', edge='Five bundles lie in the red tray, one lies on its edge, and two loose rods lie in the plain tray',
               three='Three cloths: 26, 38 and 17 rods', lost='Eight bundles lie in the red tray and one rod in the plain tray. One more bundle lies in the grass under the table'),
    'vi': dict(oliver='Oliver đứng trước Magnus, quanh áo buộc dây đỏ, hai tay giơ lên', play='Trong khay có năm bó và tám que lẻ. Trên tấm vải trước bàn có hai bó và bốn que. Magnus ngồi khoanh tay trên cái hòm gỗ',
               game='Một bó, tám que tăm bông lẻ, hai con xúc xắc ra bốn và ba chấm, một sợi dây thun', make='Alice ôm một bó to: mười bó đứng sát nhau trong một dải ruy băng xanh dương',
               where='Ba tấm vải, mỗi tấm có hai nhóm que. Mặt trời: 35 và 24. Mặt trăng: 46 và 44. Ngôi sao: 71 và 18', edge='Khay đỏ có năm bó, trên mép khay có một bó, khay gỗ có hai que lẻ',
               three='Ba tấm vải: 26 que, 38 que và 17 que', lost='Khay đỏ có tám bó, khay gỗ có một que. Còn một bó nằm trên cỏ dưới gầm bàn'),
}


def raised(a, b):
    """An arm of Oliver, who stands at (240, 440) and wants to be picked up: from the shoulder a to the hand b."""
    arm = ''.join(f'<path d="M{a} -76 L{b} -122" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' for c, w in ((kit.PAPER, 13), ('#2f6f8f', 10)))
    return f'<g transform="translate(240 440) scale(1.75)">{arm}<circle cx="{b}" cy="-122" r="5.4" fill="{kit.SKIN}"/></g>'


def draw(lang, t, num):
    # 1: Oliver wants to be a bundle
    s = Sheet(700, 470)
    lane(s, 150)
    s.add(guest('magnus', 440, 446, 2.35, -1), raised(-6, -30), kit.person('oliver', 240, 440, 1.75, 1, 61), raised(7, 32))
    s.rect(208, 340, 64, 15, RED, RED_EDGE, 3, r=6)
    s.add(knot(240, 348, RED, RED_EDGE, 1.1))
    s.save('01', lang, t['oliver'])

    # 2: the play: 58 and 24
    s = Sheet(700, 664)
    lane(s, 130)
    s.add(kit.person('alice', 400, 218, 1, -1), kit.person('oliver', 540, 218, 1, -1))
    table(s, 52, 196, K, *parts(58))
    wide = heap_width(*parts(24), .62)
    spread(s, 440 - wide / 2 - 30, 544, wide + 60, 106)
    s.add(heap(440 - wide / 2, 636, *parts(24), .62), sitting(150, 646, 1.15))
    s.save('02', lang, t['play'])

    # 3: throw and tie
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#f0dcb8')
    s.add(heap(56, 236, *parts(GAME), 1.05), die(478, 118, DICE[0], -9), die(584, 150, DICE[1], 12), band(530, 242, 1))
    s.save('03', lang, t['game'])

    # 4: a hundred for the hand
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f0dcb8')
    s.add(kit.person('alice', 180, 386, 3, 1, -18), raft(420, 330, 2.1), f'<circle cx="292" cy="246" r="13" fill="{kit.SKIN}" stroke="{INK}" stroke-width="2"/>')
    s.save('04', lang, t['make'])

    # 5: for which cloth does Magnus get up
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#cfe3b4')
    for i, (kind, pair) in enumerate(WHERE):
        y = 16 + 138 * i
        spread(s, 14, y, 672, 122)
        sky(s, kind, 62, y + 60)
        for n, x in zip(pair, (104, 430), strict=True):
            s.add(heap(x, y + 98, *parts(n), .58))
    s.save('05', lang, t['where'])

    # 6: a bundle on the edge
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#cfe3b4')
    two = ('red', 'plain')
    table(s, 350 - table_width(two, .85) / 2, 12, .85, 0, *EDGE, trays=two, waiting=('red',), legs=14)
    s.save('06', lang, t['edge'])

    # 7: three heaps
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#cfe3b4')
    for n, x, y in zip(THREE, (14, 360, 187), (14, 14, 156), strict=True):
        spread(s, x, y, 326, 130)
        s.add(heap(x + 163 - heap_width(*parts(n), .66) / 2, y + 108, *parts(n), .66))
    s.save('07', lang, t['three'])

    # 8: the lost bundle
    s = Sheet(700, 590)
    lane(s, 130)
    s.add(guest('magnus', 250, 214, 1.05, 1), kit.person('alice', 400, 218, 1, -1), kit.person('oliver', 490, 218, 1, -1, 5))
    table(s, 350 - table_width(two, K) / 2, 196, K, 0, *LOST, trays=two, legs=90)
    s.add(bundle(300, 560, .62, 82))
    s.save('08', lang, t['lost'])


both(draw, TEXT)
