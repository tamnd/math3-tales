"""The pictures of S2 4.2: 47 rods lie on the counting table and 26 come. Nine rods fit into the plain tray, and Oliver stands there with the others.

START and LOAD are numbers as (bundles, loose rods). The asserts follow the hands: lay, take ten, tie, carry.
"""
import kit
from lane import CREAM, DARK, GROOVES, INK, RED, band, bundle, guest, heap, heap_width, knot, lane, rod, table
from sheet import Sheet, both

START, LOAD = (4, 7), (2, 6)                                   # 47 and 26
TENS, ONES = START[0] + LOAD[0], START[1] + LOAD[1]
FREE = GROOVES - START[1]
IN_HAND = LOAD[1] - FREE
STAY = ONES - 10
HOME = (2, 8), (1, 5)                                          # 28 and 15 for the plates

assert (FREE, IN_HAND, TENS, ONES, STAY) == (2, 4, 6, 13, 3)
assert IN_HAND - 1 == STAY and GROOVES + 1 == 10               # one rod from the hand makes the nine ten, and three stay in the hand
assert 10 * (TENS + 1) + STAY == 73 == 47 + 26
assert f'{TENS}{ONES}' == '613' and 10 * TENS + STAY == 63     # the two wrong answers
K, X, Y = .86, 52, 196                                         # the table: its size and its upper left corner


def scene(height=548):
    s = Sheet(700, height)
    lane(s, 130)
    return s


def counting(s, red, loose, waiting=()):
    return table(s, X, Y, K, 0, red, loose, waiting=waiting)


def spread(s, x, y, w, h):
    """A cloth on the ground: soft edges, a yellow hem, and one corner that is turned over."""
    s.path(f'M{x} {y} q{w / 4} -7 {w / 2} 0 t{w / 2} 0 q6 {h / 2} 0 {h - 20} l-24 20 q{-w / 4 + 6} 6 {-w / 2 + 12} 0 T{x} {y + h} q-6 {-h / 2} 0 {-h} Z', fill=CREAM, stroke=DARK, width=2.6)
    s.path(f'M{x + 7} {y + 6} V{y + h - 8} M{x + w - 7} {y + 6} V{y + h - 26} M{x + 13} {y + 6} V{y + h - 8} M{x + w - 13} {y + 6} V{y + h - 24}', stroke='#e0b24e', width=2.4)
    s.path(f'M{x + w} {y + h - 20} l-24 20 l-3 -21 Z', fill='#e0b24e', stroke=DARK, width=2)


def cloth(s, load, y, k=.66):
    """A new load on a cloth on the ground, in front of the table."""
    wide = heap_width(0, *load, k)
    spread(s, 350 - wide / 2 - 30, y - 132 * k - 12, wide + 60, 132 * k + 26)
    s.add(heap(350 - wide / 2, y, 0, *load, k))


def fan(x, y, n, k=.5, step=13):
    """Rods in one hand, spread so that one can count them."""
    return ''.join(rod(x + 3 * (i - (n - 1) / 2), y + 12, k, step * (i - (n - 1) / 2)) for i in range(n))


def itch(x, y):
    """Four lines and a little star beside the nose of Oliver."""
    return ''.join(f'<path d="M{x + a} {y + b} l{c} {d}" stroke="{kit.PAPER}" stroke-width="8" stroke-linecap="round"/><path d="M{x + a} {y + b} l{c} {d}" stroke="{INK}" stroke-width="3.6" stroke-linecap="round"/>' for a, b, c, d in ((-3, -10, -11, -10), (-6, -2, -15, -2), (-4, 7, -12, 7)))


def card(x, y, words):
    """A label of paper, 92 wide."""
    return (f'<g transform="translate({x} {y}) rotate(-5)"><rect x="-46" y="-28" width="92" height="52" rx="4" fill="{CREAM}" stroke="{INK}" stroke-width="2.4"/>'
            f'<text y="12" font-size="40" font-weight="600" fill="{INK}" text-anchor="middle">{words}</text></g>')


TEXT = {
    'en': dict(start='Four bundles lie in the red tray and seven loose rods in the plain tray. Two bundles and six rods lie on a cloth in front of the table',
               full='Six bundles lie in the red tray, each groove of the plain tray has a rod, and Oliver holds four more rods', card='Magnus holds a card with the number 613 over the empty blue tray',
               tie='Ten rods lie side by side on a cloth with one red band round them. Oliver holds three rods', edge='One bundle lies on the upper edge of the red tray. Six bundles lie in the tray, and three loose rods in the plain tray',
               last='Seven bundles lie in the red tray and three loose rods in the plain tray', plates='Two plates: one with two bundles, one with eight loose straws. One bundle, five loose straws and an open rubber band lie in front'),
    'vi': dict(start='Khay đỏ có bốn bó, khay gỗ có bảy que lẻ. Trên tấm vải trước bàn có hai bó và sáu que',
               full='Khay đỏ có sáu bó, khay gỗ rãnh nào cũng có que, còn Oliver cầm thêm bốn que', card='Magnus giơ tấm thẻ ghi số 613 phía trên khay xanh trống trơn',
               tie='Mười que nằm cạnh nhau trên tấm vải, một sợi dây đỏ vòng quanh. Oliver còn cầm ba que', edge='Một bó nằm trên mép khay đỏ. Trong khay đỏ có sáu bó, trong khay gỗ có ba que lẻ',
               last='Khay đỏ có bảy bó, khay gỗ có ba que lẻ', plates='Hai cái đĩa: một đĩa có hai bó, một đĩa có tám que lẻ. Phía trước còn một bó, năm que lẻ và một sợi dây thun'),
}


def draw(lang, t, num):
    # 1: 47, and 26 on the cloth
    s = scene(606)
    s.add(guest('magnus', 330, 214, 1.05, 1), kit.person('oliver', 520, 218, 1, -1), kit.person('alice', 160, 218, 1, 1))
    counting(s, *START)
    cloth(s, LOAD, 588)
    s.save('01', lang, t['start'])

    # 2: no groove left
    s = scene()
    s.add(guest('magnus', 330, 214, 1.05, 1), kit.person('oliver', 520, 218, 1, -1, -16), fan(468, 168, IN_HAND), itch(502, 117), kit.person('alice', 160, 218, 1, 1))
    counting(s, TENS, GROOVES)
    s.save('02', lang, t['full'])

    # 3: the card 613
    s = scene()
    s.add(guest('magnus', 250, 214, 1.05, -1, 10), card(178, 108, f'{TENS}{ONES}'), kit.person('oliver', 520, 218, 1, -1, -16), fan(468, 168, IN_HAND), itch(502, 117), kit.person('alice', 92, 218, 1, 1, -30))
    counting(s, TENS, GROOVES)
    s.save('03', lang, t['card'])

    # 4: nine and one are ten, and a band goes round them
    s = Sheet(700, 470)
    lane(s, 130)
    spread(s, 70, 252, 560, 196)
    s.add(kit.person('alice', 130, 244, 1.25, 1, -25), kit.person('oliver', 590, 244, 1.25, -1, 20), fan(530, 150, STAY, .8, 15))
    xs = [146 + 45 * i for i in range(10)]
    assert len(xs) == GROOVES + 1
    s.path('M118 352 C118 330 582 330 582 352', stroke=DARK, width=13)
    s.path('M118 352 C118 330 582 330 582 352', stroke=RED, width=9)
    for x in xs:
        s.add(rod(x, 426, 1.25))
    s.path('M118 352 C118 376 582 376 582 352', stroke='#86271c', width=17)
    s.path('M118 352 C118 376 582 376 582 352', stroke=RED, width=12)
    s.add(knot(350, 370, RED, '#86271c', 2))
    s.save('04', lang, t['tie'])

    # 5: the bundle waits on the edge
    s = scene()
    s.add(guest('magnus', 250, 214, 1.05, 1, -35), kit.person('oliver', 520, 218, 1, -1, 52), kit.person('alice', 160, 218, 1, 1))
    counting(s, TENS, STAY, ('red',))
    s.save('05', lang, t['edge'])

    # 6: 73
    s = scene()
    s.add(guest('magnus', 250, 214, 1.05, 1), kit.person('oliver', 520, 218, 1, -1), kit.person('alice', 160, 218, 1, 1))
    counting(s, TENS + 1, STAY)
    s.save('06', lang, t['last'])

    # 7: 28 on two plates, and 15
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f0dcb8')
    for x, rx in ((190, 150), (500, 150)):
        s.add(f'<ellipse cx="{x}" cy="128" rx="{rx}" ry="100" fill="#fff" stroke="#9fb4c0" stroke-width="3"/><ellipse cx="{x}" cy="128" rx="{rx - 26}" ry="78" fill="none" stroke="#c9d6dd" stroke-width="2"/>')
    (two, eight), (one, five) = HOME
    assert 10 * two + eight + 10 * one + five == 43
    for i in range(two):
        s.add(bundle(150 + 80 * i, 186, .95))
    for i in range(eight):
        s.add(rod(416 + 24 * i, 184, .95))
    for i in range(one):
        s.add(bundle(190 + 80 * i, 382, .95))
    for i in range(five):
        s.add(rod(452 + 30 * i, 380, .95))
    s.add(band(330, 320, 1.2))
    s.save('07', lang, t['plates'])


both(draw, TEXT)
