"""The pictures of S2 4.3: 254 rods lie on the counting table and 172 come. Ten red bundles need a blue band, and the only blue thing is the belt of Magnus.

START and LOAD are numbers as (big bundles, bundles, loose rods). The asserts follow the hands.
"""
from math import cos, radians, sin

import kit
from lane import BLUE, BLUE_EDGE, CREAM, DARK, GOLD, GROOVES, INK, WOOD, band, bundle, guest, heap, heap_width, lane, raft, redraw_hand, table
from sheet import Sheet, both

START, LOAD = (2, 5, 4), (1, 7, 2)                             # 254 and 172
BIG, TENS, ONES = (a + b for a, b in zip(START, LOAD, strict=True))
IN_ARM, STAY = TENS - GROOVES, TENS - 10
HOME = 7, 3                                                    # seventy and thirty straws, as bundles

assert (BIG, TENS, ONES, IN_ARM, STAY) == (3, 12, 6, 3, 2)
assert 100 * (BIG + 1) + 10 * STAY + ONES == 426 == 254 + 172
assert 100 * BIG + 10 * STAY + ONES == 326                     # the hundred on the edge is forgotten
assert sum(HOME) == 10
K, X, Y = .86, 52, 196                                         # the table: its size and its upper left corner


def scene(height=548):
    s = Sheet(700, height)
    lane(s, 130)
    return s


def magnus(x, y, k=1.0, look=1, arm=-62, belt=True):
    """Magnus of lane.py with a jacket that ends at the waist, so that one can see his trousers. belt=False: the belt is lent, the trousers slip, the white shirt shows, and his front hand holds them."""
    grey, edge, coat = '#6f7684', '#3b3f4a', '#b8501e'
    a = radians(arm if belt else -80)
    left, right = (-82, -82) if belt else (-62, -76)           # the upper edge of the trousers
    g = '<path d="M-22 -92 H22 L22 -62 H-22 Z" fill="#fff" stroke="#9aa0a6" stroke-width="1.6"/><path d="M-12 -84 V-64 M0 -84 V-64 M12 -84 V-64" stroke="#c9d6dd" stroke-width="2"/>'
    g += f'<path d="M-23 {left} L23 {right} L21 -6 H3 L0 -48 L-3 -6 H-21 Z" fill="{grey}" stroke="{edge}" stroke-width="2.4" stroke-linejoin="round"/><path d="M-20 -3 H-2 M4 -3 H24" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    g += f'<path d="M-25 -126 H25 L23 -86 H-23 Z" fill="{coat}" stroke="{coat}" stroke-width="5" stroke-linejoin="round"/>'
    if belt:
        g += f'<path d="M-24 -81 H24" stroke="{BLUE_EDGE}" stroke-width="12"/><path d="M-23 -81 H23" stroke="{BLUE}" stroke-width="9"/><rect x="-2" y="-89" width="17" height="16" rx="2" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/><rect x="3" y="-85" width="7" height="8" fill="{BLUE}"/>'
    else:
        g += f'<path d="M-9 -60 q3 10 0 20 M11 -68 q-4 12 -2 24 M-17 -14 h12 M6 -14 h12 M-16 -20 h10" fill="none" stroke="{edge}" stroke-width="2" stroke-linecap="round"/>'
    g += redraw_hand(9 + 42 * cos(a), -120 - 42 * sin(a), a, -126, coat)
    head = 'm' + str(int(x)) + str(int(y))
    return (f'<clipPath id="{head}"><rect x="-60" y="-190" width="120" height="62"/></clipPath>'
            f'<g transform="translate({x} {y}) scale({k * look} {k})">{g}<g clip-path="url(#{head})">{guest('magnus', 0, 0, 1, 1, -88)}</g></g>')


def belted(x, y, k):
    """Ten bundles in the belt of Magnus: the big bundle of lane.py with a golden buckle instead of the bow."""
    return raft(x, y, k) + f'<rect x="{x + 16 * k:.1f}" y="{y - 68 * k:.1f}" width="{40 * k:.1f}" height="{42 * k:.1f}" rx="{5 * k:.1f}" fill="{GOLD}" stroke="{INK}" stroke-width="{4 * k:.1f}"/><rect x="{x + 28 * k:.1f}" y="{y - 57 * k:.1f}" width="{16 * k:.1f}" height="{20 * k:.1f}" fill="{BLUE}"/>'


def counting(s, big, red, loose, belt=None):
    """belt: 'edge' puts the hundred with the belt on the edge of the blue tray, 'tray' into the next groove."""
    t = table(s, X, Y, K, big, red, loose)
    if belt == 'edge':
        x, y = t.edge('blue')
        s.add(belted(x, y + K, .41 * K))
    if belt == 'tray':
        s.add(belted(*t.groove('blue', big + 1), .46 * K))


def spread(s, x, y, w, h):
    """A cloth on the ground: soft edges, a yellow hem, and one corner that is turned over."""
    s.path(f'M{x} {y} q{w / 4} -7 {w / 2} 0 t{w / 2} 0 q6 {h / 2} 0 {h - 20} l-24 20 q{-w / 4 + 6} 6 {-w / 2 + 12} 0 T{x} {y + h} q-6 {-h / 2} 0 {-h} Z', fill=CREAM, stroke=DARK, width=2.6)
    s.path(f'M{x + 7} {y + 6} V{y + h - 8} M{x + w - 7} {y + 6} V{y + h - 26} M{x + 13} {y + 6} V{y + h - 8} M{x + w - 13} {y + 6} V{y + h - 24}', stroke='#e0b24e', width=2.4)
    s.path(f'M{x + w} {y + h - 20} l-24 20 l-3 -21 Z', fill='#e0b24e', stroke=DARK, width=2)


def cloth(s, load, y, k):
    """A new load on a cloth on the ground, in front of the table."""
    wide = heap_width(*load, k)
    spread(s, 350 - wide / 2 - 30, y - 132 * k - 12, wide + 60, 132 * k + 26)
    s.add(heap(350 - wide / 2, y, *load, k))


TEXT = {
    'en': dict(start='Two big bundles, five bundles and four loose rods lie in the trays. One big bundle, seven bundles and two rods lie on a cloth in front of the table',
               full='Three big bundles lie in the blue tray, nine bundles in the red tray and six rods in the plain tray. Magnus has three more bundles in his arm', box='The box for the blue bands is empty. Oliver holds a small red band. Magnus wears a blue belt with a golden buckle round his trousers',
               tie='Ten bundles stand side by side with the blue belt round them, and two bundles stand beside them. Magnus holds his trousers, which slip', edge='The big bundle with the belt waits on the upper edge of the blue tray. Three big bundles, two bundles and six rods lie in the trays',
               last='Four big bundles, one of them with the belt, two bundles and six loose rods lie in the trays', plates='Three plates: the left one and the right one are empty, and seven bundles of straws lie on the middle one. Three bundles and a long blue ribbon lie in front'),
    'vi': dict(start='Trong khay có hai bó to, năm bó và bốn que lẻ. Trên tấm vải trước bàn có một bó to, bảy bó và hai que',
               full='Khay xanh có ba bó to, khay đỏ có chín bó, khay gỗ có sáu que. Magnus ôm thêm ba bó trên tay', box='Hộp đựng dây xanh dương trống rỗng. Oliver cầm một sợi dây đỏ nhỏ. Magnus đeo thắt lưng xanh dương, khóa vàng',
               tie='Mười bó đứng cạnh nhau, thắt lưng xanh vòng quanh, bên cạnh còn hai bó. Quần Magnus tụt xuống, ông lấy tay giữ', edge='Bó to buộc bằng thắt lưng nằm chờ trên mép khay xanh. Trong khay có ba bó to, hai bó và sáu que lẻ',
               last='Trong khay có bốn bó to, một bó buộc bằng thắt lưng, hai bó và sáu que lẻ', plates='Ba cái đĩa: đĩa trái và đĩa phải trống, đĩa giữa có bảy bó. Phía trước có ba bó và một dải ruy băng xanh dài'),
}


def draw(lang, t, num):
    oliver, alice = kit.person('oliver', 560, 218, 1, -1), kit.person('alice', 440, 218, 1, -1)

    # 1: 254, and 172 on the cloth
    s = scene(606)
    s.add(magnus(300, 214, 1.05), oliver, alice)
    counting(s, *START)
    cloth(s, LOAD, 588, .62)
    s.save('01', lang, t['start'])

    # 2: nine bundles lie, three are in the arm
    s = scene()
    s.add(magnus(270, 214, 1.05, 1, -6), oliver, alice)
    for i in range(IN_ARM):
        s.add(bundle(304 + 28 * i, 128, .5))
    counting(s, BIG, GROOVES, ONES)
    s.save('02', lang, t['full'])

    # 3: the empty box, and the belt
    s = Sheet(700, 470)
    lane(s, 150)
    s.add(magnus(500, 446, 2.35, -1), kit.person('oliver', 350, 440, 1.5, -1, 15), band(288, 309, .6), kit.person('alice', 150, 380, 1.5, 1, -50))
    s.path('M84 340 H296 L274 318 H106 Z', fill=WOOD, stroke=DARK, width=3)
    s.path('M102 336 H278 L264 322 H116 Z', fill='#5c4630')
    s.rect(84, 340, 212, 96, '#d9a766', DARK, 3, r=4)
    s.path('M84 368 H296 M84 408 H296', stroke=DARK, width=2)
    s.save('03', lang, t['box'])

    # 4: ten bundles in the belt, and two beside it
    s = Sheet(700, 480)
    lane(s, 130)
    s.add(magnus(350, 258, 1.4, 1, belt=False), kit.person('oliver', 590, 250, 1.15, -1, -30), kit.person('alice', 130, 250, 1.15, 1, -30))
    spread(s, 26, 262, 648, 200)
    xs = [78 + 49 * i for i in range(10)]
    for x in xs:
        s.add(bundle(x, 436, 1))
    s.rect(50, 401, 497, 27, BLUE, BLUE_EDGE, 3, r=5)
    s.rect(278, 394, 42, 41, GOLD, INK, 3, r=5)
    s.rect(290, 404, 18, 21, BLUE, INK, 2)
    for x in (592, 639)[:STAY]:
        s.add(bundle(x, 436, 1))
    s.save('04', lang, t['tie'])

    # 5: the hundred waits on the edge
    s = scene()
    s.add(magnus(300, 214, 1.05, -1, belt=False), kit.person('oliver', 560, 218, 1, -1, -20), alice)
    counting(s, BIG, STAY, ONES, 'edge')
    s.save('05', lang, t['edge'])

    # 6: 426
    s = scene()
    s.add(magnus(300, 214, 1.05, 1, belt=False), oliver, alice)
    counting(s, BIG, STAY, ONES, 'tray')
    s.save('06', lang, t['last'])

    # 7: three plates, seven bundles and three bundles
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f0dcb8')
    for x, rx in ((92, 80), (350, 164), (608, 80)):
        s.add(f'<ellipse cx="{x}" cy="128" rx="{rx}" ry="{100 if rx > 90 else 76}" fill="#fff" stroke="#9fb4c0" stroke-width="3"/><ellipse cx="{x}" cy="128" rx="{rx - 20}" ry="{80 if rx > 90 else 58}" fill="none" stroke="#c9d6dd" stroke-width="2"/>')
    for i in range(HOME[0]):
        s.add(bundle(230 + 40 * i, 176, .74))
    for i in range(HOME[1]):
        s.add(bundle(420 + 50 * i, 376, .74))
    s.path('M70 350 C110 290 150 390 200 330 S290 330 330 346', stroke=BLUE_EDGE, width=17, extra='stroke-linecap="round"')
    s.path('M70 350 C110 290 150 390 200 330 S290 330 330 346', stroke=BLUE, width=12, extra='stroke-linecap="round"')
    s.save('07', lang, t['plates'])


both(draw, TEXT)
