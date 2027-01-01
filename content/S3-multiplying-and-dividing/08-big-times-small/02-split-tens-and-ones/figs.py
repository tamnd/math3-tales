"""The pictures of tale S3 8.2: two crates with 34 eggs each, six racks on the cart, and eight eggs that nobody took.

The data of the scene stand below, and the asserts hold the numbers of the text.
"""
import runpy
from pathlib import Path

import kit
from landing import bundle, reed
from market import BED, INK, basket, cart, cloth, donkey, guest, rack, rack_side, yard
from sheet import Sheet, both

F = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'loading.py'))
crate, slate, loose, STRAW = (F[n] for n in 'crate slate loose STRAW'.split())
egg = F['egg']

CRATES, RACKS, LOOSE = 2, 3, 4
assert CRATES * RACKS == 6 and CRATES * LOOSE == 8 and CRATES * (10 * RACKS + LOOSE) == 68
WRONG = CRATES * RACKS * 10 + LOOSE
assert WRONG == 64
HOME = (3, 2, 3)                                              # plates, bundles, single straws
assert HOME[0] * (10 * HOME[1] + HOME[2]) == 69

TEXT = {'en': dict(t1='An open crate with three racks and four loose eggs, and a slate with 34', t2='Oliver waves to the donkey, six racks lie on the cart, and eggs roll behind him',
                   t3='Two empty crates stand askew, and eggs roll out of both', t4='Six racks at the left and loose eggs at the right', t5='The cart with six racks, and Alice carries a basket with the loose eggs',
                   t6='Three plates, each with two bundles and three single straws'),
        'vi': dict(t1='Một cái thùng mở có ba vỉ và bốn quả lẻ, bên cạnh là bảng con ghi 34', t2='Oliver vẫy chú lừa, trên xe có sáu vỉ, sau lưng cậu trứng đang lăn',
                   t3='Hai cái thùng rỗng nghiêng một bên, trứng lăn ra từ cả hai thùng', t4='Sáu vỉ ở bên trái, trứng lẻ ở bên phải', t5='Chiếc xe chở sáu vỉ, Alice xách giỏ đựng mấy quả lẻ',
                   t6='Ba cái đĩa, mỗi đĩa hai bó và ba ống hút lẻ')}


def load(s, x, y, k, n):
    for i in range(n):
        s.add(rack_side(x, y - 46 * k * i, k))


def straw(x, y, w):
    """A flat heap of straw on the floor."""
    return f'<path d="M{x - w / 2} {y} q{w * .06} -16 {w * .16} -12 q{w * .14} -14 {w * .3} -4 q{w * .2} -14 {w * .32} 0 q{w * .14} -6 {w * .22} 16 Z" fill="{STRAW}" stroke="#8d6f26" stroke-width="2"/>'


def rolling(x, y, k, turn, lines):
    """An egg on its way, with two short lines behind it."""
    return egg(x, y, k, 'plain', turn) + ('' if not lines else f'<path d="M{x - 27 * k} {y - 9 * k} h{-13 * k} M{x - 29 * k} {y + 5 * k} h{-18 * k}" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>')


def draw(lang, t, num):
    # 1: into the crate
    s = Sheet(700, 330)
    yard(s, 130)
    s.add(crate(250, 308, 1.26, RACKS, LOOSE))
    slate(s, 585, 240, '34', 130, 92, 52)
    s.save('01', lang, t['t1'])

    # 2: the wave
    s = Sheet(700, 340)
    yard(s, 250)
    s.add(cart(405, 310, 1.05), donkey(568, 310, .98))
    load(s, 405, 310 - BED * 1.05, .58, CRATES * RACKS)
    s.add(straw(95, 322, 180))
    places = [(36, 290), (74, 296), (112, 290), (150, 296), (24, 322), (64, 326), (104, 322), (144, 326)]
    assert len(places) == CRATES * LOOSE
    s.add(''.join(egg(a, b, .68, 'plain', 90 + 20 * (i % 3)) for i, (a, b) in enumerate(places)))
    s.add(kit.person('oliver', 226, 312, 1.15, 1, 62))
    slate(s, 262, 142, str(WRONG), 84, 54, 34)
    s.save('02', lang, t['t2'])

    # 3: both crates have lost their loose eggs
    s = Sheet(700, 330)
    yard(s, 110)
    for x in (128, 468):
        s.add(straw(x + 125, 306, 190), f'<g transform="rotate(13 {x + 100} 292)">' + crate(x, 292, .6, 0, 0, room=4) + '</g>')
        s.add(''.join(rolling(x + a, b, .9, turn, a > 180) for a, b, turn in ((140, 262, 80), (200, 268, 110), (136, 308, 100), (204, 310, 75))))
    s.save('03', lang, t['t3'])

    # 4: racks left, loose eggs right
    s = Sheet(700, 330)
    cloth(s)
    for i in range(CRATES * RACKS):
        rack(s, 212, 52 + 40 * i + (28 if i >= RACKS else 0), .66)
    s.line(428, 28, 428, 302, '#fff', 5)
    for i in range(CRATES):
        s.add(loose(478, 92 + 148 * i, LOOSE, 1.45, each=LOOSE))
    s.save('04', lang, t['t4'])

    # 5: now everything goes
    s = Sheet(700, 330)
    yard(s, 250)
    s.add(cart(345, 300, 1.05), donkey(512, 300, .98), guest('quin', 660, 300, 1.05, -1))
    load(s, 345, 300 - BED * 1.05, .58, CRATES * RACKS)
    s.add(kit.person('alice', 196, 302, 1.15, -1, -40), basket(120, 300, 'red', CRATES * LOOSE, 1.05))
    s.save('05', lang, t['t5'])

    # 6: at home
    s = Sheet(700, 230)
    cloth(s, '#f0dfc0')
    for i in range(HOME[0]):
        x = 122 + 228 * i
        s.add(f'<ellipse cx="{x}" cy="172" rx="104" ry="36" fill="#fff" stroke="#8a8a8a" stroke-width="2.4"/><ellipse cx="{x}" cy="170" rx="84" ry="25" fill="none" stroke="#c9c9c9" stroke-width="2"/>')
        s.add(''.join(bundle(x - 62 + 50 * j, 178, .66) for j in range(HOME[1])), ''.join(reed(x + 28 + 24 * j, 178, .66) for j in range(HOME[2])))
    s.save('06', lang, t['t6'])


both(draw, TEXT)
