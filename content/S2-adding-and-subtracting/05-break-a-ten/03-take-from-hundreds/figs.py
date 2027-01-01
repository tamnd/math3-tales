"""The pictures of S2 5.3: 325 take away 172. One blue band is opened, ten red bundles roll out, and Euclid lies down in the empty band.

START, WANTED, OPEN and LEFT are (big bundles, bundles, loose rods). The asserts compare them with the words of the tale.
"""
import kit
from lane import BLUE, BLUE_EDGE, DARK, INK, TINT, TRAY, bundle, cottage, euclid_asleep, guest, lane, raft, rod, table
from sheet import Sheet, both

START, WANTED = (3, 2, 5), (1, 7, 2)                     # 325 and 172
OPEN = (START[0] - 1, START[1] + 10, START[2])           # after the blue band is open
LEFT = tuple(a - b for a, b in zip(OPEN, WANTED, strict=True))
HOME, HOME_WANTED = (1, 1, 4), (0, 6, 0)                 # 114 and 60


def number(three):
    return 100 * three[0] + 10 * three[1] + three[2]


assert (number(START), number(WANTED), number(LEFT)) == (325, 172, 153) and LEFT == (1, 5, 3)
assert START[2] >= WANTED[2] and START[1] < WANTED[1] and OPEN[1] == 12 and number(OPEN) == number(START)
assert number((LEFT[0] + 1, *LEFT[1:])) == 253           # the empty band counted as a hundred
assert 100 * (START[0] - WANTED[0]) + 10 * (WANTED[1] - START[1]) + START[2] - WANTED[2] == 253          # the turned place
assert number(HOME) - number(HOME_WANTED) == 54 and HOME[1] < HOME_WANTED[1]


ZONE = dict(blue=(14, 300), red=(322, 264), plain=(594, 92))          # the left edge and the width of the three parts of the board


def board(s, high=400):
    """The table from above: a blue, a red and a plain part, as the three trays."""
    s.rect(0, 0, s.w, s.h, '#c69a68')
    for name, (x, wide) in ZONE.items():
        s.rect(x, 14, wide, high, TINT[name], TRAY[name][1], 4, r=12)


def reds(n, y=128, k=.8, step=50):
    """n red bundles in rows of five in the red part."""
    return ''.join(bundle(ZONE['red'][0] + 32 + step * (i % 5), y + 118 * (i // 5), k) for i in range(n))


def rods(n, y=196, k=1.1):
    return ''.join(rod(ZONE['plain'][0] + 24 + 22 * i, y, k) for i in range(n))


def long_cat(x, y, k=1.0, c='#26241f'):
    """Euclid as somebody holds him up under his arms: (x, y) is his neck, and he hangs 190 k down."""
    g = f'<g transform="translate({x} {y}) scale({k})" stroke-linecap="round" stroke-linejoin="round"><path d="M-14 150 C-40 190 -46 150 -62 168" fill="none" stroke="{c}" stroke-width="9"/>'
    g += f'<path d="M-17 2 C-22 60 -27 110 -22 150 Q0 168 22 150 C27 110 22 60 17 2 Z" fill="{c}"/><path d="M-8 20 C-12 70 -13 110 -8 140 Q0 146 8 140 C13 110 12 70 8 20 Z" fill="#5d5a52"/>'
    g += f'<path d="M-13 150 V184 M13 150 V184 M-15 14 L-40 4 M15 14 L40 4" fill="none" stroke="{c}" stroke-width="13"/>'
    g += f'<path d="M-24 -22 L-25 -54 L-6 -40 Z M24 -22 L25 -54 L6 -40 Z" fill="{c}"/><circle cy="-20" r="25" fill="{c}"/><path d="M-16 -23 q6 6 12 0 M4 -23 q6 6 12 0" fill="none" stroke="#f6d65c" stroke-width="3"/>'
    return g + '<path d="M-4 -12 h8 l-4 5 Z" fill="#e9a9a0"/><path d="M-7 -2 q3.5 -4 7 0 q3.5 -4 7 0 M-20 -11 L-40 -15 M-20 -7 L-40 -4 M20 -11 L40 -15 M20 -7 L40 -4" fill="none" stroke="#cfcac0" stroke-width="1.8"/></g>'


def bud(x, y, k=1.0):
    """A cotton bud, 90 k long, standing on (x, y)."""
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{INK}" stroke-width="1.8"><rect x="-3" y="-84" width="6" height="78" fill="#8fc7d6"/><rect x="-6" y="-92" width="12" height="20" rx="6" fill="#fff"/><rect x="-6" y="-18" width="12" height="20" rx="6" fill="#fff"/></g>'


def bud_pack(x, y, k=1.0):
    """Ten cotton buds in a rubber band, 56 k wide, standing on (x, y)."""
    spots = [(-18 + 12 * i, -16) for i in range(4)] + [(-12 + 12 * i, -10) for i in range(3)] + [(-6 + 12 * i, -4) for i in range(2)] + [(0, 2)]
    assert len(spots) == 10
    return ''.join(bud(x + a * k, y + b * k, k) for a, b in spots) + f'<rect x="{x - 25 * k:.1f}" y="{y - 58 * k:.1f}" width="{50 * k:.1f}" height="{10 * k:.1f}" rx="{5 * k:.1f}" fill="#c99a3b" stroke="{DARK}" stroke-width="2"/>'


def toy(x, y, k=1.0):
    """A small toy rabbit, 130 k high, sitting on (x, y)."""
    g = f'<g transform="translate({x} {y}) scale({k})" fill="#d8b4a0" stroke="{INK}" stroke-width="3" stroke-linejoin="round"><path d="M-14 -84 C-34 -130 -12 -140 -5 -92 Z M14 -84 C34 -130 12 -140 5 -92 Z"/><ellipse cy="-28" rx="30" ry="30"/><circle cy="-72" r="24"/>'
    return g + f'<ellipse cx="-20" cy="-4" rx="16" ry="9"/><ellipse cx="20" cy="-4" rx="16" ry="9"/><path d="M-26 -42 l-14 16 M26 -42 l14 16" stroke-width="9"/><circle cx="-8" cy="-76" r="3" fill="{INK}"/><circle cx="8" cy="-76" r="3" fill="{INK}"/><path d="M-5 -64 q5 5 10 0" fill="none"/></g>'


def opened(x, y, k=1.0, colour=(BLUE, BLUE_EDGE), size=(62, 36, 14), turn=0):
    """A band that somebody has opened, with its middle at (x, y): no bow, and two loose ends at the lower side."""
    (c, edge), (rx, ry, w) = colour, size
    d = f'M{-rx * .5:.1f} {ry * 1.7:.1f} Q{-rx * .1:.1f} {ry * 1.25:.1f} {-rx * .42:.1f} {ry * .9:.1f} A{rx} {ry} 0 1 1 {rx * .42:.1f} {ry * .9:.1f} Q{rx * .2:.1f} {ry * 1.3:.1f} {rx * .62:.1f} {ry * 1.6:.1f}'
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{d}" stroke="{edge}" stroke-width="{w + 4}"/><path d="{d}" stroke="{c}" stroke-width="{w}"/></g>'


def other_arm(x1, y1, x2, y2):
    """The second arm of Oliver, in the colours and the width of his first one at 2.3."""
    way = f'<path d="M{x1} {y1} Q{(x1 + x2) / 2} {max(y1, y2) + 14} {x2} {y2}" fill="none" stroke-linecap="round" stroke='
    return f'{way}"#fffdf7" stroke-width="25"/>{way}"#2f6f8f" stroke-width="18"/><circle cx="{x2}" cy="{y2}" r="10.6" fill="{kit.SKIN}"/>'


TEXT = {
    'en': dict(start='Three big bundles with blue bands, two red bundles and five loose rods lie on the counting table, and the black cat sits on its edge. Greta sits at the left, Boris stands at the right',
               open='The table from above. Two big bundles and an open blue band lie at the left, two red bundles above and ten below in the middle, and three loose rods at the right',
               nest='One big bundle and an empty blue band lie at the left, and the cat sleeps in the band. Five red bundles lie in the middle and three loose rods at the right',
               long='Oliver holds up the sleeping cat, who is very long. Under him is an open blue band with nothing in it',
               where='Twelve red bundles in two groups: two old ones, and ten that came out of the blue band. Seven of the ten are only an outline',
               home='Ten packs of cotton buds in a blue ribbon, one more pack, four loose cotton buds, and a toy rabbit'),
    'vi': dict(start='Ba bó to buộc dây xanh, hai bó đỏ và năm que lẻ nằm trên bàn đếm, mèo đen ngồi trên mép bàn. Bà Greta ngồi bên trái, bác Boris đứng bên phải',
               open='Mặt bàn nhìn từ trên xuống. Bên trái là hai bó to và một sợi dây xanh đã tháo, ở giữa, phía trên có hai bó đỏ, phía dưới có mười bó đỏ, bên phải là ba que lẻ',
               nest='Bên trái là một bó to và một vòng dây xanh, mèo Euclid ngủ trong vòng dây. Ở giữa là năm bó đỏ, bên phải là ba que lẻ',
               long='Oliver nhấc mèo Euclid đang ngủ lên, mèo dài thườn thượt. Bên dưới là vòng dây xanh trống không',
               where='Mười hai bó đỏ chia làm hai nhóm: hai bó cũ, và mười bó từ dây xanh lăn ra. Bảy trong mười bó ấy chỉ còn nét đứt',
               home='Mười bó tăm bông buộc chung bằng ruy băng xanh, một bó nữa, bốn cái tăm bông lẻ và một chú thỏ đồ chơi'),
}


def draw(lang, t, num):
    # 1: the cat looks for a bed
    s = Sheet(700, 430)
    lane(s, 150, houses=False)
    s.add(cottage(74, 212, 1.05))
    table(s, 138, 176, .66, *START, legs=20)
    s.add(guest('greta', 74, 412, 1.1), guest('boris', 644, 412, 1.4, -1, 10), kit.cat(400, 180, 1.15, INK, -1))
    s.save('01', lang, t['start'])

    # 2: a blue band is open
    s = Sheet(700, 430)
    board(s)
    s.add(raft(88, 176, 1), raft(236, 176, 1))
    assert OPEN[0] == 2
    s.add(opened(152, 296, 1.5), reds(START[1], 132), reds(10, 278), rods(LEFT[2]))               # the two old bundles lie above, the ten new ones below
    assert START[1] + 10 == OPEN[1]
    s.line(338, 152, 570, 152, TRAY['red'][1], 2.5, dash='8 7')
    s.arrow(262, 290, 316, 262, BLUE, 6)
    s.save('02', lang, t['open'])

    # 3: the nest
    s = Sheet(700, 430)
    board(s)
    s.add(raft(164, 166, 1.06), opened(164, 304, 1.55), euclid_asleep(164, 300, 1.75), reds(LEFT[1], 180), rods(LEFT[2]))
    assert LEFT[0] == 1
    s.save('03', lang, t['nest'])

    # 4: a long cat
    s = Sheet(700, 430)
    lane(s, 130, houses=False)
    s.add(kit.person('oliver', 300, 420, 2.3, 1, 33), long_cat(418, 92, 1.06), other_arm(318, 252, 412, 236))
    s.rect(0, 318, 700, 112, '#c69a68')
    s.line(0, 318, 700, 318, DARK, 4)
    s.add(opened(418, 352, 1))
    s.save('04', lang, t['long'])

    # 5: where the hundred went
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, TINT['red'])
    s.add(''.join(bundle(40 + 54 * i, 300, .95) for i in range(START[1])))
    xs = [176 + 54 * i for i in range(10)]
    stay = 10 - WANTED[1]
    s.add(''.join(bundle(x, 300, .95, ghost=i >= stay) for i, x in enumerate(xs)))
    assert stay + START[1] == LEFT[1]
    s.add(opened(419, 52, .95))
    for x in xs:
        s.arrow(419 + (x - 419) * .32, 116, x, 166, BLUE, 3)
    s.save('05', lang, t['where'])

    # 6: now you
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#dcb98a')
    for y in (76, 170, 264):
        s.line(0, y, 700, y, '#c9a473', 2)
    for row in range(2):
        for i in range(5):
            s.add(bud_pack(56 + 58 * i, 152 + 130 * row, 1))
    for c, w in ((BLUE_EDGE, 15), (BLUE, 10)):
        s.path('M20 168 C10 20 40 22 172 22 C310 22 338 20 326 168 C338 318 310 312 172 312 C40 312 10 316 20 168 Z', stroke=c, width=w, opacity=0)
    for c, w in ((BLUE_EDGE, 13), (BLUE, 8)):
        s.path('M172 312 C140 280 120 346 172 312 C224 346 204 280 172 312 M172 312 L150 350 M172 312 L196 350', stroke=c, width=w, opacity=0)
    s.add(bud_pack(390, 226, 1.05), ''.join(bud(450 + 26 * i, 220, 1.05) for i in range(HOME[2])), toy(624, 246, 1.05))
    assert HOME[:2] == (1, 1)
    s.save('06', lang, t['home'])


both(draw, TEXT)
