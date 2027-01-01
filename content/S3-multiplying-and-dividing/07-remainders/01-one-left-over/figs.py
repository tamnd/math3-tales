"""The pictures of S3 7.1: thirteen eggs, four plates, three rounds and one egg in the middle.

ROUNDS is the whole sharing as data: for each round the eggs on a plate and the eggs in the middle. The asserts compare it with the 13 eggs of the tale.
"""
import kit
from landing import CREAM, DARK, INK, RUST
from market import cloth, egg, guest, hall, table
from sheet import Sheet, both

PEOPLE = ('pim', 'abel', 'alice', 'oliver')                                        # the order in which Oliver goes round
RIM = dict(pim='#4f8a5b', abel='#6b5b8c', alice='#d9a41c', oliver='#2f6f8f')       # each plate has the colour of the clothes
EGGS = 13
ROUNDS = [(n, EGGS - len(PEOPLE) * n) for n in range(4)]
assert ROUNDS == [(0, 13), (1, 9), (2, 5), (3, 1)]
WHERE = dict(pim=(112, 106), abel=(588, 106), alice=(588, 318), oliver=(112, 318))  # the plates from above, one corner for each
LYING = {1: [(0, 0)], 2: [(-20, 0), (20, 0)], 3: [(-20, -17), (20, -17), (0, 23)]}


def plate(s, x, y, who, eggs, r=70):
    """A plate from above with a coloured rim and 0 to 3 eggs."""
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fffdf7" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="{r - 7}" fill="none" stroke="{RIM[who]}" stroke-width="9"/>')
    s.add(*[egg(x + a, y + b) for a, b in LYING.get(eggs, [])])


def side_plate(s, x, y, who, eggs):
    """The same plate from the side, on a table with its top at y."""
    s.add(*[egg(x + 29 * (i - (eggs - 1) / 2), y - 24) for i in range(eggs)])
    s.path(f'M{x - 52} {y - 13} H{x + 52} Q{x + 40} {y} {x + 26} {y} H{x - 26} Q{x - 40} {y} {x - 52} {y - 13} Z', RIM[who], INK, 2)


def from_above(s, t, done):
    """The table from above after so many rounds."""
    each, rest = ROUNDS[done]
    assert each * 4 + rest == EGGS
    cloth(s)
    columns = 3
    for who, (x, y) in WHERE.items():
        plate(s, x, y, who, each)
        s.text(x, y + 98, t[who], size=20, bold=True)
    rows = [columns] * (rest // columns) + ([rest % columns] if rest % columns else [])
    for j, n in enumerate(rows):
        s.add(*[egg(350 + 46 * (i - (n - 1) / 2), 208 + 50 * (j - (len(rows) - 1) / 2)) for i in range(n)])


def helpers(s, look, arm=None, stern=False):
    """Four helpers behind the table, from left to right: Oliver, Alice, the professor and Pim."""
    arm = arm or {}
    mouth = lambda g: g.replace('q4 3.5 7 0', 'h7') if stern else g                 # nobody smiles at the last egg
    s.add(mouth(kit.person('oliver', 110 - (52 if stern else 0), 330, 1.45, look['oliver'], arm.get('oliver', -62))), mouth(kit.person('alice', 262, 330, 1.45, look['alice'], arm.get('alice', -62))),
          kit.person('abel', 432, 330, 1.35, look['abel'], arm.get('abel', -62)), guest('pim', 590, 330, 1.35, look['pim'], arm.get('pim', -62)))


def spoon(x, y, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M0 -8 V62" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M0 -8 V62" stroke="#c9d0d3" stroke-width="5" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="-26" rx="13" ry="20" fill="#c9d0d3" stroke="{INK}" stroke-width="2"/></g>')


def cup(x, y, colour):
    return (f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="2.4"><path d="M36 -62 C66 -64 64 -20 30 -22" fill="none" stroke-width="12"/><path d="M36 -62 C66 -64 64 -20 30 -22" fill="none" stroke="{colour}" stroke-width="7"/>'
            f'<path d="M-40 -78 H40 L32 -4 Q30 0 26 0 H-26 Q-30 0 -32 -4 Z" fill="{colour}"/></g>')


TEXT = {
    'en': dict(pim='Pim', abel='Professor Abel', alice='Alice', oliver='Oliver', round='Round {}', more='One more?', short='Abel',
               p1='Oliver, Alice, Professor Abel and Pim stand behind a table with thirteen eggs', p2='The table from above: one egg on each of four plates, and nine eggs in the middle',
               p3='The table from above: three eggs on each plate, and one egg in the middle', p4='Oliver holds an egg over his own plate, and Alice, the professor and Pim look at it',
               p5='Three rows with an egg for each of the four, and a fourth row with one egg and three empty places', p6='The black cat sits on the table beside one egg, between the four plates', p7='Four cups, and thirteen spoons in a row'),
    'vi': dict(pim='Ông Pim', abel='Giáo sư Abel', alice='Alice', oliver='Oliver', round='Vòng {}', more='Một vòng nữa?', short='Giáo sư Abel',
               p1='Oliver, Alice, giáo sư Abel và ông Pim đứng sau chiếc bàn có mười ba quả trứng', p2='Mặt bàn nhìn từ trên xuống: bốn đĩa, mỗi đĩa một quả trứng, giữa bàn còn chín quả',
               p3='Mặt bàn nhìn từ trên xuống: mỗi đĩa ba quả trứng, giữa bàn còn một quả', p4='Oliver cầm quả trứng ngay trên đĩa của mình, Alice, giáo sư và ông Pim cùng nhìn',
               p5='Ba hàng, hàng nào cũng đủ trứng cho bốn người, hàng thứ tư có một quả và ba chỗ trống', p6='Chú mèo đen ngồi trên bàn cạnh một quả trứng, giữa bốn chiếc đĩa', p7='Bốn chiếc cốc và mười ba chiếc thìa xếp thành hàng'),
}


def draw(lang, t, num):
    # 1: four helpers and the last eggs
    s = Sheet(700, 390)
    hall(s, 340)
    helpers(s, dict(oliver=1, alice=1, abel=-1, pim=-1))
    table(s, 350, 372, 670, 112)
    s.add(*[egg(350 + 42 * (i - 6), 243) for i in range(EGGS)], kit.cat(510, 352, 1.0))
    s.save('01', lang, t['p1'])

    # 2: after one round
    s = Sheet(700, 440)
    from_above(s, t, 1)
    s.save('02', lang, t['p2'])

    # 3: after three rounds
    s = Sheet(700, 440)
    from_above(s, t, 3)
    s.save('03', lang, t['p3'])

    # 4: the egg that Oliver gives to himself
    s = Sheet(700, 390)
    hall(s, 340)
    helpers(s, dict(oliver=1, alice=-1, abel=-1, pim=-1), dict(oliver=0), stern=True)
    table(s, 350, 372, 670, 112)
    for who, x in zip(('oliver', 'alice', 'abel', 'pim'), (128, 262, 432, 590), strict=True):
        side_plate(s, x, 262, who, 3)
    s.add(egg(58 + 1.45 * 41 + 8, 330 - 1.45 * 76 - 18))                             # in the hand of Oliver, whose arm is level, over his own plate
    s.add(kit.cat(510, 352, 1.0, look=-1))
    s.save('04', lang, t['p4'])

    # 5: each round is one row
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, CREAM)
    for i, who in enumerate(PEOPLE):
        x = 232 + 124 * i
        s.text(x, 42, t[who] if who != 'abel' else t['short'], size=20 if lang == 'en' else 18, bold=True)
        s.line(x - 46, 56, x + 46, 56, RIM[who], 8)
        for j in range(3):
            s.add(egg(x, 112 + 78 * j, 1.15))
        if i:
            s.ring(x, 364, 20, 25, DARK, 2.2, '5 6')
        else:
            s.add(egg(x, 364, 1.15))
    for j in range(3):
        s.text(24, 119 + 78 * j, t['round'].format(j + 1), at='start', size=22)
        s.rect(162, 76 + 78 * j, 514, 71, 'none', '#4f8a5b', 3, r=18)
    s.text(24, 371, t['more'], RUST, at='start', size=22, bold=True)
    s.save('05', lang, t['p5'])

    # 6: Euclid looks after it
    s = Sheet(700, 330)
    hall(s, 330)
    table(s, 350, 322, 670, 112)
    for who, x in zip(('oliver', 'alice', 'abel', 'pim'), (92, 212, 488, 608), strict=True):
        side_plate(s, x, 212, who, 3)
    s.add(kit.cat(325, 214, 1.5), egg(385, 196))
    s.save('06', lang, t['p6'])

    # 7: at home
    s = Sheet(700, 300)
    cloth(s, '#f3dfb8')
    for x, colour in zip((130, 276, 422, 568), ('#cf4a3c', '#3f78b5', '#edc03e', '#4f8a5b'), strict=True):
        s.add(cup(x - 8, 130, colour))
    s.add(*[spoon(350 + 48 * (i - 6), 206) for i in range(EGGS)])
    s.save('07', lang, t['p7'])


both(draw, TEXT)
