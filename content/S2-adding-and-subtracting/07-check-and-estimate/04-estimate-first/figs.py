"""The pictures of tale S2 7.4: bowls for 468 and 357 guests, two quick numbers and an exact one that comes late.

The three answers and the bowls that are left are checked with asserts. Nobody counts the crowd: cards say how many there are.
"""
import runpy
from pathlib import Path

import kit
from lane import CREAM, DARK, GOLD, INK, WOOD, cart, columns, kip, lane, room
from sheet import Sheet, both

F = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'fair.py'))
tag, pot, bowl, cook, crowd, bubble = (F[n] for n in 'tag pot bowl cook crowd bubble'.split())
INSIDE, GATE = 468, 357
EXACT, OLIVER, KIP = INSIDE + GATE, 470 + 360, 500 + 400
LEFT = OLIVER - EXACT
assert (EXACT, OLIVER, KIP, LEFT, KIP - EXACT) == (825, 830, 900, 5, 75)
assert (470 - INSIDE, 360 - GATE) == (2, 3) and 464 + 353 == 817 and 460 + 350 == 810 and 23 + 18 == 41
TEXT = {'en': dict(about='about'), 'vi': dict(about='khoảng')}


def bench(s, x, y, w):
    s.rect(x, y, w, 9, WOOD, DARK, 2, r=3)
    for a in (x + 14, x + w - 18):
        s.rect(a, y + 9, 6, 16, WOOD, DARK, 1.6)


def gate(x, y, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="3" stroke-linejoin="round"><rect x="-8" y="-150" width="16" height="150" fill="{WOOD}"/><path d="M-14 -150 L0 -168 L14 -150 Z" fill="#cf4a3c"/></g>')


def stack(x, y, n, k=1.0):
    """Empty bowls one in the other, standing on (x, y)."""
    return ''.join(bowl(x, y - 11 * k * i, k, full=False) for i in range(n))


def table(s, x, y, w, h=62):
    s.rect(x, y, w, 12, '#c98f56', DARK, 2.4, r=4)
    for a in (x + 16, x + w - 26):
        s.rect(a, y + 12, 10, h, WOOD, DARK, 2)


def draw(lang, t, num):
    s = Sheet(700, 350)
    lane(s, 130, houses=False)
    benches, outside = ((168, 7), (222, 7), (276, 7)), (4, 4)
    assert sum(n for _, n in benches) > outside[0] * outside[1]                 # more guests are drawn for 468 than for 357
    for y, n in benches:
        s.add(crowd(22, y, n, 1, 1.1))
        bench(s, 14, y, 250)
    s.add(crowd(528, 276, *outside, 1.15), gate(506, 292, 1), tag(140, 98, INSIDE, 1.1), tag(606, 130, GATE, 1.1))
    s.add(pot(350, 300, 1), cook(440, 322, 1.25, -1, 30))
    s.save('01', lang, 'Guests on benches with the number 468, more guests behind a gate with the number 357, and between them the cook with a hot pot and no bowls')

    s = Sheet(700, 350)
    lane(s, 150, houses=False)
    s.add(pot(120, 300, 1.15, hot=False), f'<g stroke="{INK}" stroke-width="3"><path d="M46 214 Q50 186 120 184 Q190 186 194 214 Q120 232 46 214 Z" fill="#98a5ad"/><rect x="98" y="174" width="44" height="11" rx="5" fill="{WOOD}"/></g>', kip(120, 172, 1.05, 1, beak=True))
    bubble(s, 282, 60, 190, 54, f'{t["about"]} {KIP}', (162, 112), 27)
    s.add(kit.person('oliver', 420, 322, 1.35, -1, 10))
    bubble(s, 500, 84, 190, 54, f'{t["about"]} {OLIVER}', (424, 158), 27)
    table(s, 540, 262, 140, 50)
    s.add(kit.person('alice', 584, 316, 1.3, 1, -18))
    s.rect(600, 256, 62, 7, CREAM, INK, 2)
    s.line(636, 252, 650, 226, GOLD, 5)
    s.save('02', lang, 'Kip sits on the edge of the pot and calls about 900, Oliver calls about 830, and Alice sits at a table and writes')

    s = Sheet(700, 330)
    lane(s, 140, houses=False)
    s.add(cart(236, 300, 1.05, look=1, step=True, rack=False))
    bed = 300 - 66 * 1.05
    for i in range(6):
        s.add(stack(92 + 58 * i, bed, 7 - i % 2, .85))
    s.add(tag(236, 92, OLIVER, 1.15), cook(630, 316, 1.3, 1, -50))
    s.save('03', lang, 'The donkey pulls the cart with high stacks of bowls and the number 830, and the cook runs ahead')

    s = Sheet(700, 290)
    room(s, 60)
    s.add('<rect x="0" y="52" width="700" height="238" fill="#cfa673"/>')
    columns(s, 130, 30, INSIDE, GATE, '+', way=lang, word='nhớ' if lang == 'vi' else '')
    s.add(bowl(540, 220, 2.1))
    s.line(600, 130, 560, 200, '#9aa3a8', 7)
    s.add('<ellipse cx="604" cy="122" rx="11" ry="16" fill="#9aa3a8" stroke="#2b2b2b" stroke-width="2"/>')
    s.save('04', lang, 'The page with the finished sum, and beside it a full bowl of soup without steam')

    s = Sheet(700, 250)
    at = lambda n: 110 + (n - 820) * 6.6                                          # noqa: E731
    s.line(20, 170, 680, 170, INK, 4)
    for n in range(800, 914):
        if 20 <= at(n) <= 680:
            big = n % 100 == 0
            s.line(at(n), 170 - (18 if big else 12 if n % 10 == 0 else 6), at(n), 170 + (18 if big else 12 if n % 10 == 0 else 6), INK, 5 if big else 3 if n % 10 == 0 else 1.4)
    for n, x, y in ((EXACT, at(EXACT) - 30, 218), (OLIVER, at(OLIVER) + 30, 218), (KIP, at(KIP), 222)):
        s.add(tag(x, y, n, .95))
        s.line(x, y - 19, at(n), 174, '#c2410c', 3)
        s.dot(at(n), 170, '#c2410c', 7)
    s.add(kit.person('alice', at(EXACT), 158, .9, 1), kit.person('oliver', at(OLIVER), 158, .9, 1), kip(at(KIP), 158, .9, -1))
    s.save('05', lang, 'A line with Alice at 825, Oliver at 830 and Kip at 900')

    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#33456b')
    s.add(f'<circle cx="640" cy="46" r="22" fill="{GOLD}"/>', *(f'<circle cx="{a}" cy="{b}" r="2.4" fill="#fff"/>' for a, b in ((60, 40), (180, 24), (330, 50), (470, 26), (560, 70))))
    s.rect(0, 250, 700, 90, '#6d5b45')
    who = [kit.person('alice', 68, 290, 1.5, 1, -62), cook(196, 290, 1.25, 1), kit.person('oliver', 322, 290, 1.4, 1, -62), kit.person('abel', 448, 290, 1.2, 1), kit.cat(642, 232, 1.4, look=-1)]
    assert len(who) == LEFT
    s.add(*who)
    table(s, 24, 232, 652, 74)
    for x in (128, 256, 384, 508, 584):
        s.add(bowl(x, 232, .9, hot=True))
    s.save('06', lang, 'Evening: Alice, the cook, Oliver, the professor and the cat at a long table with hot bowls')

    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#f3ead8')
    s.add(f'<g stroke="{DARK}" stroke-width="3" stroke-linejoin="round"><path d="M24 90 V190 M24 150 H150 V190 M150 128 V190" fill="none" stroke-width="8"/><rect x="28" y="120" width="120" height="30" rx="8" fill="#a9cbe9"/><rect x="32" y="106" width="36" height="20" rx="8" fill="#fff"/></g>')
    table(s, 296, 126, 108, 52)
    s.add(f'<g stroke="{DARK}" stroke-width="3"><rect x="590" y="60" width="76" height="130" fill="#b5713c"/><circle cx="604" cy="128" r="5" fill="{GOLD}"/></g>')
    for a, b, n in ((168, 284, 23), (418, 576, 18)):
        s.arrow(a, 186, b, 186, INK, 4, head=14)
        s.add(tag((a + b) / 2, 152, n, 1))
    s.line(10, 192, 690, 192, '#cdbf9f', 2)
    s.save('07', lang, 'A bed, a table and a door; the way from the bed to the table has the number 23, and from the table to the door 18')


both(draw, TEXT)
