"""The pictures of the workshop of S2 chapter 4. Each sum is a pair of numbers; asserts work out the bands that it needs."""
import kit
from lane import CREAM, DARK, GOLD, INK, band, bundle, guest, heap, heap_width, knot, lane, raft, table, table_width
from lane import BLUE, BLUE_EDGE, RED, RED_EDGE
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


def cloth(s, x, y, w, h):
    s.rect(x, y, w, h, CREAM, DARK, 2.6, r=9)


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
    'en': dict(oliver='Oliver stands before Magnus with a red band round his coat and holds up his arm', play='Five bundles and eight rods lie in two of three trays. Two bundles and four rods lie on a cloth in front of the table',
               game='One bundle, eight loose cotton buds, two dice with four and three spots, and a rubber band', make='Alice holds a big bundle. Beside her lie ten bundles and a blue ribbon',
               where='Three cloths with two heaps each. Sun: 35 and 24. Moon: 46 and 44. Star: 71 and 18', edge='Five bundles lie in the red tray, one lies on its edge, and two loose rods lie in the plain tray',
               three='Three cloths: 26, 38 and 17 rods', lost='Eight bundles lie in the red tray and one rod in the plain tray. One more bundle lies in the grass under the table'),
    'vi': dict(oliver='Oliver đứng trước Magnus, quanh áo buộc dây đỏ, một tay giơ lên', play='Trong khay có năm bó và tám que lẻ. Trên tấm vải trước bàn có hai bó và bốn que',
               game='Một bó, tám que tăm bông lẻ, hai con xúc xắc ra bốn và ba chấm, một sợi dây thun', make='Alice ôm một bó to. Bên cạnh có mười bó và một dải ruy băng xanh',
               where='Ba tấm vải, mỗi tấm có hai nhóm que. Mặt trời: 35 và 24. Mặt trăng: 46 và 44. Ngôi sao: 71 và 18', edge='Khay đỏ có năm bó, trên mép khay có một bó, khay gỗ có hai que lẻ',
               three='Ba tấm vải: 26 que, 38 que và 17 que', lost='Khay đỏ có tám bó, khay gỗ có một que. Còn một bó nằm trên cỏ dưới gầm bàn'),
}


def draw(lang, t, num):
    # 1: Oliver wants to be a bundle
    s = Sheet(700, 470)
    lane(s, 150)
    s.add(guest('magnus', 440, 446, 2.35, -1), kit.person('oliver', 240, 440, 1.75, 1, -35))
    s.rect(208, 340, 64, 15, RED, RED_EDGE, 3, r=6)
    s.add(knot(240, 348, RED, RED_EDGE, 1.1))
    s.save('01', lang, t['oliver'])

    # 2: the play: 58 and 24
    s = Sheet(700, 606)
    lane(s, 130)
    s.add(guest('magnus', 300, 214, 1.05, 1), kit.person('alice', 440, 218, 1, -1), kit.person('oliver', 560, 218, 1, -1))
    table(s, 52, 196, K, *parts(58))
    wide = heap_width(*parts(24), .62)
    cloth(s, 350 - wide / 2 - 26, 494, wide + 52, 108)
    s.add(heap(350 - wide / 2, 588, *parts(24), .62))
    s.save('02', lang, t['play'])

    # 3: throw and tie
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#f0dcb8')
    s.add(heap(56, 236, *parts(GAME), 1.05), die(478, 118, DICE[0], -9), die(584, 150, DICE[1], 12), band(530, 242, 1))
    s.save('03', lang, t['game'])

    # 4: a hundred for the hand
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f0dcb8')
    s.add(kit.person('alice', 126, 372, 2.3, 1, -10), raft(176, 326, .95))
    for i in range(10):
        s.add(bundle(360 + 66 * (i % 5), 150 + 138 * (i // 5), .9))
    for colour, width in ((BLUE_EDGE, 17), (BLUE, 12)):
        s.path('M320 352 C380 312 420 392 480 350 S600 330 672 362', stroke=colour, width=width, extra='stroke-linecap="round"')
    s.save('04', lang, t['make'])

    # 5: for which cloth does Magnus get up
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#cfe3b4')
    for i, (kind, pair) in enumerate(WHERE):
        x = 12 + 229 * i
        cloth(s, x, 14, 218, 302)
        sky(s, kind, x + 109, 46)
        for row, n in enumerate(pair):
            s.add(heap(x + 109 - heap_width(*parts(n), .4) / 2, 166 + 118 * row, *parts(n), .4))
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
        cloth(s, x, y, 326, 130)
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
