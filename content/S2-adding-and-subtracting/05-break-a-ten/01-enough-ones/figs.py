"""The pictures of S2 5.1: 58 take away 26 and 67 take away 5 on the counting table, and no band is opened.

FIRST, TAKEN and SECOND are (bundles, loose rods). Each picture is drawn from them, and the asserts compare them with the words of the tale.
"""
import kit
from lane import DARK, INK, TINT, TRAY, WOOD, bundle, cottage, guest, hand_of, heap, heap_width, lane, table
from sheet import Sheet, both

FIRST, TAKEN = (5, 8), (2, 6)                            # 58 and 26
SECOND, HANDLE = (6, 7), (0, 5)                          # 67 and 5
HOME = (4, 7)                                            # 47 straws


def number(pair):
    return 10 * pair[0] + pair[1]


assert (number(FIRST), number(TAKEN), number(SECOND), number(HANDLE), number(HOME)) == (58, 26, 67, 5, 47)
assert all(t <= n for t, n in zip(TAKEN, FIRST, strict=True)) and number(FIRST) - number(TAKEN) == 32      # no band goes
assert all(t <= n for t, n in zip(HANDLE, SECOND, strict=True)) and number(SECOND) - number(HANDLE) == 62
assert number((SECOND[0] - 5, SECOND[1])) == 17          # what Oliver leaves when he takes five bundles


def ground(s, horizon=150):
    lane(s, horizon, houses=False)


def seat(y, k=1.0, high=56):
    """Where the feet of the standing Boris would be, if he sits on a box that stands at y."""
    return y - high * k + 17 * k


def seated(x, y, k=1.0, look=1, arm=20, high=56):
    """Boris sits on a box, high k above the ground (x, y)."""
    top = y - high * k
    return (guest('boris', x, seat(y, k, high), k, look, arm)
            + f'<rect x="{x - 40 * k:.1f}" y="{top:.1f}" width="{80 * k:.1f}" height="{high * k:.1f}" rx="4" fill="{WOOD}" stroke="{DARK}" stroke-width="3"/>'
            + ''.join(f'<path d="M{x + look * a * k:.1f} {top - 6 * k:.1f} h{look * 32 * k:.1f} V{y - 5 * k:.1f} h{look * 11 * k:.1f}" fill="none" stroke="{c}" stroke-width="{13 * k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>' for a, c in ((8, '#2d2c34'), (0, '#3b3a46'))))


def plum(x, y, r=8):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#6a4a9c" stroke="{INK}" stroke-width="2"/><path d="M{x} {y - r} q2 -6 7 -7" fill="none" stroke="{DARK}" stroke-width="2.6"/>'


def big_hand(x, y, k=1.0, side=1):
    """One hand of Boris from above, with the rolled sleeve: the fingers point down and the thumb points to the middle."""
    g = f'<g transform="translate({x} {y}) scale({k * side} {k})" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"><path d="M-24 -120 H24 L20 -44 H-20 Z" fill="{kit.SKIN}"/>'
    g += '<path d="M-32 -124 H32 V-88 H-32 Z" fill="#2d4f9e"/><path d="M-36 -94 H36 V-76 H-36 Z" fill="#8fb0e6"/>'
    g += f'<path d="M26 -46 Q46 -36 46 -14 Q40 -4 32 -14 Q32 -24 22 -26 Z" fill="{kit.SKIN}"/>'
    g += ''.join(f'<rect x="{a}" y="-30" width="13" height="{h}" rx="6.5" fill="{kit.SKIN}"/>' for a, h in ((-28, 40), (-14.5, 47), (-1, 46), (12.5, 38)))
    return g + f'<path d="M-28 -46 Q-28 -58 -18 -58 H18 Q28 -56 27 -40 V-14 H-28 Z" fill="{kit.SKIN}"/><path d="M-26 -16 H25" stroke="{kit.SKIN}" stroke-width="6"/></g>'


def straw(x, y, k=1.0, colour='#e9a9a0', turn=0):
    """A drinking straw with stripes, 120 k long, standing on (x, y)."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><rect x="-5" y="-120" width="10" height="120" rx="2" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    return g + ''.join(f'<path d="M-5 {a} L5 {a - 9}" stroke="{colour}" stroke-width="5"/>' for a in range(-8, -112, -17)) + '</g>'


def pack(x, y, k=1.0):
    """Ten straws in a rubber band, 46 k wide, standing on (x, y)."""
    spots = [(-18 + 12 * i, -14) for i in range(4)] + [(-12 + 12 * i, -7) for i in range(3)] + [(-6 + 12 * i, 0) for i in range(2)] + [(0, 7)]
    spots = sorted(spots, key=lambda p: p[1])
    assert len(spots) == 10
    return ''.join(straw(x + a * k, y + b * k, k) for a, b in spots) + f'<rect x="{x - 26 * k:.1f}" y="{y - 58 * k:.1f}" width="{52 * k:.1f}" height="{12 * k:.1f}" rx="{6 * k:.1f}" fill="#c99a3b" stroke="{DARK}" stroke-width="2"/>'


TEXT = {
    'en': dict(first='Five red bundles and eight loose rods lie on the counting table. Greta sits at the left on a high stool, Boris stands at the right, and Alice and Oliver stand behind the table',
               hands='Two very large hands come down over five red bundles and eight loose rods',
               rest='Three red bundles and two loose rods are left on the table. Boris sits on a box beside it and eats a plum',
               wall='Five red bundles stand in front of Greta, and only her green headscarf looks over them. One bundle and seven loose rods are on the table',
               second='Six red bundles and two loose rods are on the table, and five loose rods are only an outline',
               home='Four packs of ten straws and seven loose straws lie on a kitchen table'),
    'vi': dict(first='Năm bó đỏ và tám que lẻ nằm trên bàn đếm. Bà Greta ngồi ghế cao bên trái, bác Boris đứng bên phải, Alice và Oliver đứng sau bàn',
               hands='Hai bàn tay rất to giơ trên năm bó đỏ và tám que lẻ',
               rest='Trên bàn còn ba bó đỏ và hai que lẻ. Bác Boris ngồi trên thùng gỗ bên cạnh, ăn mận',
               wall='Năm bó đỏ đứng chắn trước mặt bà Greta, chỉ còn thấy chiếc khăn xanh. Trên bàn còn một bó và bảy que lẻ',
               second='Trên bàn có sáu bó đỏ và hai que lẻ, năm que lẻ chỉ còn nét đứt',
               home='Bốn bó ống hút, mỗi bó mười ống, và bảy ống hút lẻ nằm trên bàn bếp'),
}


def draw(lang, t, num):
    # 1: fifty-eight on the table
    s = Sheet(700, 430)
    ground(s)
    s.add(cottage(96, 222, 1.15))
    s.add(kit.person('alice', 262, 256, 1.15, 1, 10), kit.person('oliver', 400, 262, 1.15, -1, 0))
    table(s, 176, 196, .6, red=FIRST[0], loose=FIRST[1], trays=('red', 'plain'))
    s.add(guest('greta', 92, 406, 1.15), guest('boris', 560, 402, 1.5, -1, 35))
    s.save('01', lang, t['first'])

    # 2: two large hands
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f7ecd2')
    s.rect(0, 200, 700, 200, '#c69a68')
    for name, x, wide in (('red', 20, 366), ('plain', 398, 288)):
        s.rect(x, 214, wide, 176, TINT[name], TRAY[name][1], 4, r=12)
    k = 1.06
    wide = heap_width(0, *FIRST, k)
    s.add(heap((700 - wide) / 2, 372, 0, *FIRST, k))
    s.add(big_hand(150, 150, 1.25), big_hand(350, 142, 1.25, -1))
    s.save('02', lang, t['hands'])

    # 3: three bundles and two rods stay
    s = Sheet(700, 430)
    ground(s)
    table(s, 34, 150, .78, red=FIRST[0], loose=FIRST[1], trays=('red', 'plain'), gone=(0, *TAKEN))
    s.add(seated(580, 408, 1.35, -1, 20))
    x, y = hand_of('boris', 580, seat(408, 1.35), 1.35, -1, 20)
    s.add(plum(round(x - 4), round(y - 14), 11), plum(642, 402, 9), plum(664, 400, 9))
    s.save('03', lang, t['rest'])

    # 4: fifty rods in front of Greta
    s = Sheet(700, 430)
    ground(s)
    s.add('<clipPath id="over"><rect x="0" y="0" width="700" height="310"/></clipPath><g clip-path="url(#over)">' + guest('greta', 146, 394, 1.15) + '</g>')
    s.rect(14, 356, 282, 16, WOOD, DARK, 3, r=4)
    for x in (34, 264):
        s.rect(x, 372, 14, 42, WOOD, DARK, 3)
    s.add(''.join(bundle(46 + 54 * i, 357, 1) for i in range(5)))
    s.add(kit.person('oliver', 372, 412, 1.4, -1, 20))
    table(s, 440, 206, .51, red=SECOND[0], loose=SECOND[1], trays=('red', 'plain'), gone=(0, 5, 0))
    s.save('04', lang, t['wall'])

    # 5: sixty-two
    s = Sheet(700, 400)
    ground(s, 120)
    table(s, 160, 84, .88, red=SECOND[0], loose=SECOND[1], trays=('red', 'plain'), gone=(0, *HANDLE), legs=10)
    s.add(kit.cat(660, 384, 1.1, '#26241f', -1))
    s.save('05', lang, t['second'])

    # 6: now you
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#dcb98a')
    for y in (76, 170, 264):
        s.line(0, y, 700, y, '#c9a473', 2)
    for i in range(HOME[0]):
        s.add(pack(70 + 78 * i, 226, 1.25))
    for i in range(HOME[1]):
        s.add(straw(392 + 43 * i, 234, 1.25))
    s.save('06', lang, t['home'])


both(draw, TEXT)
