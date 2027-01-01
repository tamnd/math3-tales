"""The pictures of S3 7.3: 19 eggs in bags of five, and the plate with four hollows.

A plate has as many hollows as eggs can be left over. TABLE is that rule for 15 to 20 eggs, and the plates on the wall are the same rule for bags of 1 to 6.
"""
from math import cos, radians, sin

import kit
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD
from market import cloth, egg, guest
from sheet import Sheet, both

EGGS, BAG = 19, 5
assert divmod(EGGS, BAG) == (3, 4)
TABLE = {n: divmod(n, BAG) for n in range(15, 21)}
assert [left for _, left in TABLE.values()] == [0, 1, 2, 3, 4, 0]


def holes(x, y, r, n):
    """The places of n hollows on a plate with its middle at (x, y)."""
    if n <= 1:
        return [(x, y)] * n
    start = {2: 0, 3: 90, 4: 45, 5: 90}[n]
    return [(x + r * cos(radians(start + 360 * i / n)), y - r * sin(radians(start + 360 * i / n))) for i in range(n)]


def plate(s, x, y, hollows=4, eggs=0, k=1.0):
    """A white plate with a blue rim, from above. It has as many hollows as it says, and the eggs lie in the first ones."""
    assert eggs <= hollows
    s.add(f'<circle cx="{x}" cy="{y}" r="{100 * k}" fill="#ffffff" stroke="{INK}" stroke-width="2.4"/><circle cx="{x}" cy="{y}" r="{90 * k}" fill="none" stroke="#3f78b5" stroke-width="{7 * k}"/>')
    for i, (a, b) in enumerate(holes(x, y, 47 * k, hollows)):
        s.add(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{25 * k:.1f}" fill="#d3dde4" stroke="#8b9aa5" stroke-width="2"/>')
        if i < eggs:
            s.add(egg(a, b, 1.05 * k))


def bag(s, x, y, eggs=5, k=1.0):
    """A net bag of string, 120 x 150 times k, with its middle at (x, y). One can count the eggs in it. An empty one is open."""
    assert eggs in (0, 5)
    g = f'<g transform="translate({x} {y}) scale({k})">'
    shape = 'M-16 -44 C-64 -26 -68 62 -40 66 H40 C68 62 64 -26 16 -44 Z' if eggs else 'M-46 -50 C-64 -10 -66 62 -40 66 H40 C66 62 64 -10 46 -50 Z'
    g += f'<path d="{shape}" fill="#f6e3c5" stroke="{RUST}" stroke-width="3"/>'
    for x0 in (-44, -22, 0, 22, 44):
        g += f'<path d="M{x0 * (.35 if eggs else .9)} -42 Q{x0 * 1.35} 10 {x0 * .85} 65" fill="none" stroke="{RUST}" stroke-width="1.3" opacity=".55"/>'
    for a, b in ([(-32, 42), (0, 42), (32, 42), (-16, 4), (16, 4)] if eggs else []):
        g += egg(a, b, 1.05)
    if eggs:
        g += f'<path d="M-16 -44 L-26 -72 H26 L16 -44 Z" fill="#f6e3c5" stroke="{RUST}" stroke-width="3" stroke-linejoin="round"/><path d="M-19 -44 H19" stroke="{GOLD}" stroke-width="9" stroke-linecap="round"/>'
    s.add(g + '</g>')


def block(x, y, colour):
    return (f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><rect x="-22" y="-16" width="36" height="36" fill="{colour}"/><path d="M-22 -16 L-12 -27 H24 L14 -16 Z" fill="#fff" fill-opacity=".85"/>'
            f'<path d="M14 -16 L24 -27 V9 L14 20 Z" fill="{colour}"/></g>')


TEXT = {
    'en': dict(slip='9 left over', eggs='{} eggs', bags='{} bags', p1='A white plate with a blue rim and four hollows', p2='Two bags of five eggs, a plate with an egg in each of its four hollows, and five eggs that roll away over the table',
               p3='Two full bags and an empty one, and five eggs go to the empty bag', p4='Three bags of five eggs, a plate with four eggs in four hollows, and a slip on which Alice wrote: 9 left over', p5='Plates for 15 to 19 eggs with none, one, two, three and four eggs, and for 20 eggs a question mark',
               p6='Plates hang on a wall: with no hollow, with one, two and three, then an empty nail, then a plate with five. Alice and Pim look at them', p7='A paper plate without hollows, a pencil and twenty building blocks'),
    'vi': dict(slip='còn 9 quả', eggs='{} quả', bags='{} túi', p1='Chiếc đĩa trắng viền xanh có bốn hõm', p2='Hai túi trứng, mỗi túi năm quả, chiếc đĩa có trứng ở cả bốn hõm, và năm quả trứng lăn ra bàn',
               p3='Hai túi đầy và một túi rỗng, năm quả trứng đi về phía túi rỗng', p4='Ba túi trứng, mỗi túi năm quả, chiếc đĩa có bốn quả trong bốn hõm, và mẩu giấy Alice ghi: còn 9 quả', p5='Những chiếc đĩa ứng với 15 đến 19 quả trứng, có 0, 1, 2, 3 và 4 quả, còn 20 quả thì là dấu hỏi',
               p6='Đĩa treo trên tường: đĩa không có hõm nào, đĩa một, hai, ba hõm, rồi một chiếc đinh trống, rồi đĩa năm hõm. Alice và ông Pim đứng nhìn', p7='Chiếc đĩa giấy chưa có hõm nào, bút chì và hai mươi khối gỗ'),
}


def draw(lang, t, num):
    # 1: the plate
    s = Sheet(700, 290)
    cloth(s)
    plate(s, 350, 145, 4, 0, 1.2)
    s.save('01', lang, t['p1'])

    # 2: nine on a plate for four
    s = Sheet(700, 400)
    cloth(s)
    bag(s, 100, 130)
    bag(s, 100, 290)
    plate(s, 420, 200, 4, 4, 1.15)
    rolling = [(240, 96, -70), (262, 322, 110), (584, 84, 60), (606, 232, 100), (540, 342, 35)]
    assert 2 * BAG + 4 + len(rolling) == EGGS
    for x, y, turn in rolling:
        s.add(egg(x, y, 1.1, turn=turn))
        away = 1 if x > 420 else -1
        s.path(f'M{x - 34 * away} {y - 16} q{-12 * away} 14 0 28 M{x - 46 * away} {y - 10} q{-8 * away} 9 0 18', stroke=DARK, width=2.4, opacity=0, extra='stroke-linecap="round"')
    s.save('02', lang, t['p2'])

    # 3: five eggs are a bag
    s = Sheet(700, 250)
    cloth(s)
    bag(s, 88, 128)
    bag(s, 224, 128)
    bag(s, 372, 128, 0)
    s.add(*[egg(a, b, 1.1) for a, b in ((548, 100), (588, 100), (628, 100), (568, 150), (608, 150))])
    s.arrow(522, 125, 446, 125, RUST, 5, head=18)
    s.save('03', lang, t['p3'])

    # 4: three bags and a full plate
    s = Sheet(700, 350)
    cloth(s)
    for i in range(3):
        bag(s, 88 + 136 * i, 132)
    plate(s, 560, 150, 4, 4, 1.02)
    s.add(f'<g transform="rotate(-3 220 290)"><rect x="70" y="258" width="300" height="62" rx="4" fill="#fffdf7" stroke="{INK}" stroke-width="2"/></g>')
    s.text(220, 302, t['slip'], size=32, bold=True)
    s.save('04', lang, t['p4'])

    # 5: one egg more each time
    s = Sheet(700, 560)
    s.rect(0, 0, 700, 560, CREAM)
    for i, (n, (bags, left)) in enumerate(TABLE.items()):
        x, y = 122 + 228 * (i % 3), 136 + 272 * (i // 3)
        s.text(x, y - 92, t['eggs'].format(num(n)), size=24, bold=True)
        if n < 20:
            plate(s, x, y, 4, left, .76)
            s.text(x, y + 104, t['bags'].format(num(bags)), size=22)
        else:
            s.ring(x, y, 76, 76, RUST, 3, '8 7')
            s.text(x, y + 20, '?', RUST, size=60, bold=True)
    s.save('05', lang, t['p5'])

    # 6: the wall behind the door
    s = Sheet(700, 370)
    s.rect(0, 0, 700, 370, '#eadfc8')
    for y in range(0, 370, 60):
        s.line(0, y, 700, y, '#d6c6a4', 2)
    for i, hollows in enumerate((0, 1, 2, 3, None, 5)):
        x, y = 84 + 158 * (i % 3), 92 + 176 * (i // 3)
        if hollows is not None:
            plate(s, x, y, hollows, 0, .72)
        else:
            s.add(f'<path d="M{x} {y - 58} q-3 16 2 24" fill="none" stroke="{DARK}" stroke-width="7" stroke-linecap="round"/><circle cx="{x}" cy="{y - 60}" r="7" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>')
    s.add(guest('pim', 632, 352, 1.5, -1), kit.person('alice', 536, 352, 1.5, -1, 20))
    s.save('06', lang, t['p6'])

    # 7: at home
    s = Sheet(700, 290)
    cloth(s, '#f3dfb8')
    s.add(f'<circle cx="160" cy="145" r="104" fill="#fff" stroke="{INK}" stroke-width="2.2"/><circle cx="160" cy="145" r="78" fill="none" stroke="#d5d5d0" stroke-width="2.4"/>')
    s.add(f'<g transform="translate(288 232) rotate(-62)" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"><path d="M0 0 L16 -7 V7 Z" fill="#f0cba8"/><rect x="16" y="-7" width="120" height="14" fill="{GOLD}"/></g>')
    colours = ('#cf4a3c', '#3f78b5', '#edc03e', '#4f8a5b')
    mixed = '01321030213201323120'                                                  # no row and no column of one colour: the picture does not pack for the child
    places = [(408 + 60 * (i % 5) + 7 * (i // 5 % 2), 62 + 62 * (i // 5)) for i in range(20)]
    assert len(mixed) == len(places) == 20
    s.add(*[block(x, y, colours[int(c)]) for c, (x, y) in zip(mixed, places, strict=True)])
    s.save('07', lang, t['p7'])


both(draw, TEXT)
