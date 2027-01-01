"""The pictures of S2 4.4: 85 and 47 on a table without the blue tray, so that Magnus finds no place for a hundred. For "Think about it" 365 and 35, where two bands follow each other.

Numbers are written as (big bundles, bundles, loose rods). The asserts follow the hands: tie ten rods, look on the edge, tie ten bundles.
"""
import kit
from lane import BLUE, BLUE_EDGE, CREAM, DARK, GROOVES, band, bundle, guest, heap, heap_width, lane, raft, rod, table, table_width
from sheet import Sheet, both

FIRST, LOAD = (8, 5), (4, 7)                                   # 85 and 47
SECOND, MORE = (3, 6, 5), (3, 5)                               # 365 and 35
HOME, COMES = (5, 8), (6, 6)                                   # 58 and 66
RODS, SEEN = FIRST[1] + LOAD[1], FIRST[0] + LOAD[0]            # twelve rods, and twelve bundles without the one on the edge
TWO, IN_FRONT, STAY = RODS - 10, SEEN - GROOVES, SEEN + 1 - 10

assert (RODS, SEEN, TWO, IN_FRONT, STAY) == (12, 12, 2, 3, 3)
assert 100 + 10 * STAY + TWO == 132 == 85 + 47
assert 10 * STAY + TWO == 32 and 100 + 10 * (SEEN - 10) + TWO == 122      # without the hundred, and without the bundle on the edge
assert SECOND[2] + MORE[1] == 10 and SECOND[1] + MORE[0] == GROOVES       # ten rods in a band, nine bundles, and the tenth on the edge
assert 100 * (SECOND[0] + 1) == 400 == 365 + 35
assert HOME[1] + COMES[1] == 14 and HOME[0] + COMES[0] + 1 == 12 and 58 + 66 == 124
K, X, Y = .86, 52, 196                                         # the table: its size and its upper left corner
TWO_TRAYS = ('red', 'plain')
XT = 350 - table_width(TWO_TRAYS, K) / 2                       # the same table, when only two trays stand on it


def scene(height=548):
    s = Sheet(700, height)
    lane(s, 130)
    return s


def short(s, red, loose, **more):
    return table(s, XT, Y, K, 0, red, loose, trays=TWO_TRAYS, **more)


def spread(s, x, y, w, h):
    """A cloth on the ground: soft edges, a yellow hem, and one corner that is turned over."""
    s.path(f'M{x} {y} q{w / 4} -7 {w / 2} 0 t{w / 2} 0 q6 {h / 2} 0 {h - 20} l-24 20 q{-w / 4 + 6} 6 {-w / 2 + 12} 0 T{x} {y + h} q-6 {-h / 2} 0 {-h} Z', fill=CREAM, stroke=DARK, width=2.6)
    s.path(f'M{x + 7} {y + 6} V{y + h - 8} M{x + w - 7} {y + 6} V{y + h - 26} M{x + 13} {y + 6} V{y + h - 8} M{x + w - 13} {y + 6} V{y + h - 24}', stroke='#e0b24e', width=2.4)
    s.path(f'M{x + w} {y + h - 20} l-24 20 l-3 -21 Z', fill='#e0b24e', stroke=DARK, width=2)


def cloth(s, load, y, k):
    """A new load on a cloth on the ground, in front of the table."""
    wide = heap_width(0, *load, k)
    spread(s, 350 - wide / 2 - 30, y - 132 * k - 12, wide + 60, 132 * k + 26)
    s.add(heap(350 - wide / 2, y, 0, *load, k))


def plate(s, x, rx=150, ry=92, y=112):
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff" stroke="#9fb4c0" stroke-width="3"/><ellipse cx="{x}" cy="{y}" rx="{rx - 20}" ry="{ry - 18}" fill="none" stroke="#c9d6dd" stroke-width="2"/>')


TEXT = {
    'en': dict(start='A table with two trays. Eight bundles lie in the red tray and five loose rods in the plain tray. Four bundles and seven rods lie on a cloth in front of it',
               edge='Nine bundles lie in the red tray, one on its upper edge, and three on a cloth in front of the table. Two loose rods lie in the plain tray', walk='Magnus walks round the table with a big bundle. The dashed line shows his way. Three bundles and two rods lie in the two trays',
               third='Three trays: one big bundle in the blue one, three bundles in the red one and two loose rods in the plain one', full='Three big bundles lie in the blue tray, nine bundles in the red tray and one on its upper edge. The plain tray is empty',
               plates='Two plates: one with five bundles, one with eight loose straws. Six bundles, six loose straws, a rubber band and a blue ribbon lie in front'),
    'vi': dict(start='Trên bàn có hai khay. Khay đỏ có tám bó, khay gỗ có năm que lẻ. Trên tấm vải trước bàn có bốn bó và bảy que',
               edge='Khay đỏ có chín bó, trên mép khay có một bó, trên tấm vải trước bàn có ba bó. Khay gỗ có hai que lẻ', walk='Magnus ôm một bó to đi vòng quanh bàn. Đường gạch đứt là lối ông đi. Trong hai khay có ba bó và hai que',
               third='Ba khay: khay xanh có một bó to, khay đỏ có ba bó, khay gỗ có hai que lẻ', full='Khay xanh có ba bó to, khay đỏ có chín bó, trên mép khay đỏ có một bó. Khay gỗ trống',
               plates='Hai cái đĩa: một đĩa có năm bó, một đĩa có tám que lẻ. Phía trước có sáu bó, sáu que lẻ, một sợi dây thun và một dải ruy băng xanh'),
}


def draw(lang, t, num):
    oliver = kit.person('oliver', 580, 218, 1, -1)

    # 1: 85 on two trays, and 47 on the cloth
    s = scene(606)
    s.add(guest('magnus', 220, 214, 1.05, 1), kit.person('alice', 400, 218, 1, -1), kit.person('oliver', 490, 218, 1, -1))
    short(s, *FIRST)
    cloth(s, LOAD, 588, .62)
    s.save('01', lang, t['start'])

    # 2: nine bundles, three in front, and one on the edge
    s = scene(606)
    s.add(guest('magnus', 250, 214, 1.05, 1), kit.person('alice', 400, 218, 1, -1, -20), kit.person('oliver', 490, 218, 1, -1))
    short(s, GROOVES, TWO, waiting=('red',))
    cloth(s, (IN_FRONT, 0), 588, .62)
    s.save('02', lang, t['edge'])

    # 3: round and round the table
    s = Sheet(700, 560)
    lane(s, 130)
    way = 'stroke-dasharray="4 15" stroke-linecap="round"'
    s.path('M58 372 C58 190 642 190 642 372', stroke=DARK, width=7, extra=way)
    s.add(kit.person('abel', 566, 240, 1, -1), kit.person('alice', 300, 218, .9, 1), kit.person('oliver', 420, 218, .9, -1))
    table(s, 350 - table_width(TWO_TRAYS, .74) / 2, 210, .74, 0, STAY, TWO, trays=TWO_TRAYS)
    s.path('M642 372 C642 575 250 566 150 528', stroke=DARK, width=7, extra=way)
    s.add(guest('magnus', 104, 512, 1.5, -1), raft(104, 408, .62))
    s.save('03', lang, t['walk'])

    # 4: the third tray is there
    s = scene()
    s.add(guest('magnus', 130, 214, 1.05, 1), kit.person('alice', 250, 218, 1, -1), kit.person('abel', 420, 214, 1, -1), oliver)
    table(s, X, Y, K, 1, STAY, TWO)
    s.save('04', lang, t['third'])

    # 5: 58 on two plates, and 66 in front
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f0dcb8')
    plate(s, 182)
    plate(s, 518)
    for i in range(HOME[0]):
        s.add(bundle(94 + 44 * i, 160, .74))
    for i in range(HOME[1]):
        s.add(rod(441 + 22 * i, 158, .72))
    for i in range(COMES[0]):
        s.add(bundle(52 + 44 * i, 380, .74))
    for i in range(COMES[1]):
        s.add(rod(334 + 22 * i, 380, .74))
    s.add(band(514, 336, .9))
    for colour, width in ((BLUE_EDGE, 17), (BLUE, 12)):
        s.path('M572 286 C600 256 630 346 672 290 M572 286 C556 330 580 380 612 352 S656 350 676 366', stroke=colour, width=width, extra='stroke-linecap="round"')
    s.save('05', lang, t['plates'])

    # 6, for "Think about it": nine lie, and the tenth waits on the edge
    s = scene()
    s.add(guest('magnus', 350, 214, 1.05, 1), kit.person('alice', 470, 218, 1, -1), oliver)
    table(s, X, Y, K, SECOND[0], GROOVES, 0, waiting=('red',))
    s.save('06', lang, t['full'])


both(draw, TEXT)
