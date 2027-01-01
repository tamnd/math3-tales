"""The pictures of S2 4.1: 34 rods on the counting table, five more in the wrong tray, and then a load of two bundles and five rods.

START, MORE and LOAD are numbers as (bundles, loose rods). The asserts compare them with the words of the tale.
"""
import kit
from lane import CREAM, DARK, INK, bundle, guest, heap, heap_width, lane, rod, table
from sheet import Sheet, both

START, MORE, LOAD = (3, 4), (0, 5), (2, 5)                     # 34, 5 and 25


def value(tens, ones):
    return 10 * tens + ones


def together(a, b):
    """Rods to rods, bundles to bundles. No tray gets a tenth thing in this tale."""
    c = a[0] + b[0], a[1] + b[1]
    assert max(c) <= 9 and value(*c) == value(*a) + value(*b)
    return c


FIRST, SECOND = together(START, MORE), together(START, LOAD)
WRONG = START[0] + MORE[1], START[1]                           # the five rods among the bundles
assert (value(*START), value(*FIRST), value(*SECOND)) == (34, 39, 59)
assert WRONG == (8, 4) and value(*WRONG) == 84 == value(*START) + 50
K, X, Y = .86, 52, 196                                         # the table: its size and its upper left corner


def scene(height=548):
    s = Sheet(700, height)
    lane(s, 130)
    return s


def counting(s, red, loose, odd=0):
    """The table with its trays. odd: loose rods that lie in the grooves of the red tray, after the bundles."""
    t = table(s, X, Y, K, 0, red, loose)
    for i in range(odd):
        s.add(rod(*t.groove('red', red + i + 1), .53 * K))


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


TEXT = {
    'en': dict(start='The counting table: the blue tray is empty, three bundles lie in the red tray and four loose rods in the plain tray. Alice comes with five more rods',
               odd='Five thin loose rods lie in the grooves of the red tray, beside the three bundles', falls='Magnus holds three bundles in his hand. Five loose rods fall, and two of them lie on his shoes',
               first='Three bundles lie in the red tray and nine loose rods in the plain tray', load='Three bundles and four rods lie in the trays. Two bundles and five rods lie on a cloth in front of the table',
               second='Five bundles lie in the red tray and nine loose rods in the plain tray', plates='Two plates: one with two bundles of ten straws, one with three loose straws. Four loose straws lie in front'),
    'vi': dict(start='Bàn đếm que: khay xanh để trống, khay đỏ có ba bó, khay gỗ có bốn que lẻ. Alice mang thêm năm que tới',
               odd='Năm que lẻ mảnh khảnh nằm trong khay đỏ, cạnh ba bó que', falls='Tay Magnus giữ ba bó. Năm que lẻ rơi xuống, hai que nằm trên giày ông',
               first='Khay đỏ có ba bó, khay gỗ có chín que lẻ', load='Trong khay có ba bó và bốn que lẻ. Trên tấm vải trước bàn có thêm hai bó và năm que',
               second='Khay đỏ có năm bó, khay gỗ có chín que lẻ', plates='Hai cái đĩa: một đĩa có hai bó, mỗi bó mười que, một đĩa có ba que lẻ. Phía trước còn bốn que lẻ'),
}


def draw(lang, t, num):
    magnus, oliver = guest('magnus', 560, 214, 1.05, -1), kit.person('oliver', 210, 218, 1, 1)

    # 1: 34 on the table, and Alice has five more
    s = scene()
    s.add(magnus, oliver, kit.person('alice', 352, 218, 1, 1, 20), fan(401, 142, MORE[1]))
    counting(s, *START)
    s.save('01', lang, t['start'])

    # 2: the five rods lie in the red tray
    s = scene()
    s.add(magnus, kit.person('oliver', 210, 218, 1, 1, -20), kit.person('alice', 352, 218, 1, 1))
    counting(s, *START, odd=MORE[1])
    s.save('02', lang, t['odd'])

    # 3: the rods fall, the bundles stay
    s = Sheet(700, 480)
    lane(s, 150)
    s.add(guest('magnus', 250, 452, 2.35, 1, 4))
    for i in range(START[0]):
        s.add(bundle(330 + 62 * i, 224, 1.1))
    s.add(f'<path d="M272 176 L478 210" stroke="{kit.PAPER}" stroke-width="32" stroke-linecap="round"/><path d="M272 176 L478 210" stroke="#b8501e" stroke-width="26" stroke-linecap="round"/>', thick_hand(486, 208))
    falling = [(366, 372, -14), (470, 356, 12), (196, 436, 72), (262, 424, 97), (452, 458, 84)]
    assert len(falling) == MORE[1]
    for a, b, turn in falling:
        s.add(rod(a, b, 1.1, turn))
    s.save('03', lang, t['falls'])

    # 4: 39
    s = scene()
    s.add(magnus, kit.person('oliver', 210, 218, 1, 1, -20), kit.person('alice', 352, 218, 1, 1, -30))
    counting(s, *FIRST)
    s.save('04', lang, t['first'])

    # 5: a load of 25
    s = scene(606)
    s.add(guest('magnus', 430, 214, 1.05, -1), oliver, kit.person('alice', 590, 218, 1, -1))
    counting(s, *START)
    cloth(s, LOAD, 588)
    s.save('05', lang, t['load'])

    # 6: 59
    s = scene()
    s.add(guest('magnus', 430, 214, 1.05, -1, -30), oliver, kit.person('alice', 590, 218, 1, -1, -30))
    counting(s, *SECOND)
    s.save('06', lang, t['second'])

    # 7: two plates and some straws
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#f0dcb8')
    for x, rx in ((190, 150), (500, 150)):
        s.add(f'<ellipse cx="{x}" cy="128" rx="{rx}" ry="100" fill="#fff" stroke="#9fb4c0" stroke-width="3"/><ellipse cx="{x}" cy="128" rx="{rx - 26}" ry="78" fill="none" stroke="#c9d6dd" stroke-width="2"/>')
    for i in range(2):
        s.add(bundle(150 + 80 * i, 186, .95))
    for i in range(3):
        s.add(rod(455 + 45 * i, 184, .95))
    for i in range(4):
        s.add(rod(248 + 44 * i, 318, .7, 8 * (i % 2)))
    s.save('07', lang, t['plates'])


def thick_hand(x, y, k=1.0):
    """The fist of Magnus from near: four thick fingers."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" fill="{kit.SKIN}" stroke="{INK}" stroke-width="2" stroke-linejoin="round">'
            + ''.join(f'<rect x="{-12 + i}" y="{-28 + 14 * i}" width="{44 - 3 * i}" height="15" rx="7"/>' for i in range(4)) + '</g>')


both(draw, TEXT)
