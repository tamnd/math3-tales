"""The pictures of tale S3 8.2: two crates with 34 eggs each, six racks and four loose eggs on the cart, and four eggs that nobody took.

The data of the scene stand below, and the asserts hold the numbers of the text.
"""
import runpy
from pathlib import Path

import kit
from landing import bundle, reed
from market import BED, INK, basket, cart, cloth, donkey, rack, yard
from sheet import Sheet, both

F = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'loading.py'))
crate, slate, loose, stack, STRAW = (F[n] for n in 'crate slate loose stack STRAW'.split())
egg = F['egg']

CRATES, RACKS, LOOSE = 2, 3, 4
assert CRATES * RACKS == 6 and CRATES * LOOSE == 8 and CRATES * (10 * RACKS + LOOSE) == 68
ON_CART, ROLLING = LOOSE, LOOSE                                # he took the loose eggs of the first crate, and those of the second one fell out
WRONG = CRATES * RACKS * 10 + ON_CART                         # the slate says what is on the cart
assert WRONG == 64 and ON_CART + ROLLING == CRATES * LOOSE and WRONG + ROLLING == 68
HOME = (3, 2, 3)                                              # plates, bundles, single straws
assert HOME[0] * (10 * HOME[1] + HOME[2]) == 69

TEXT = {'en': dict(t1='Two open crates, each with three racks and four loose eggs, and beside each a slate with 34', t2='Six racks and a basket with four eggs are on the cart. Oliver holds a slate with 64, and an egg rolls behind him',
                   t3='Two empty crates. One stands straight, the other one is tipped, and eggs roll out of it', t4='Six racks at the left and loose eggs at the right', t5='The cart with six racks. Alice has a basket with the loose eggs, and Oliver stands in front of the donkey',
                   t6='Three plates, each with two bundles and three single straws'),
        'vi': dict(t1='Hai cái thùng mở, mỗi thùng có ba vỉ và bốn quả lẻ, cạnh mỗi thùng là bảng con ghi 34', t2='Trên xe có sáu vỉ và một cái giỏ đựng bốn quả. Oliver cầm bảng ghi 64, sau lưng cậu có một quả trứng đang lăn',
                   t3='Hai cái thùng rỗng. Một thùng đứng thẳng, thùng kia nghiêng một bên, trứng lăn từ trong ra', t4='Sáu vỉ ở bên trái, trứng lẻ ở bên phải', t5='Chiếc xe chở sáu vỉ. Alice có cái giỏ đựng mấy quả lẻ, Oliver đứng trước chú lừa',
                   t6='Ba cái đĩa, mỗi đĩa hai bó và ba ống hút lẻ')}


def straw(x, y, w):
    """A flat heap of straw on the floor."""
    return f'<path d="M{x - w / 2} {y} q{w * .06} -16 {w * .16} -12 q{w * .14} -14 {w * .3} -4 q{w * .2} -14 {w * .32} 0 q{w * .14} -6 {w * .22} 16 Z" fill="{STRAW}" stroke="#8d6f26" stroke-width="2"/>'


def rolling(x, y, k, turn, lines):
    """An egg on its way, with two short lines behind it."""
    return egg(x, y, k, 'plain', turn) + ('' if not lines else f'<path d="M{x - 27 * k} {y - 9 * k} h{-13 * k} M{x - 29 * k} {y + 5 * k} h{-18 * k}" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>')


def draw(lang, t, num):
    # 1: both crates, each with its slate
    s = Sheet(700, 300)
    yard(s, 110, False)
    for i in range(CRATES):
        s.add(crate(133 + 350 * i, 278, .74, RACKS, LOOSE))
        slate(s, 303 + 350 * i, 240, '34', 72, 56, 36)
    s.save('01', lang, t['t1'])

    # 2: he is ready. One egg alone looks into the picture, and the next picture says how many there are
    s = Sheet(700, 340)
    yard(s, 250)
    s.add(cart(375, 310, 1.2), donkey(574, 310, 1.02))
    s.add(stack(336, 310 - BED * 1.2, .5, CRATES * RACKS), basket(446, 310 - BED * 1.2, 'red', ON_CART, .72))
    s.add(straw(20, 322, 130), rolling(74, 304, .95, 100, False))
    s.path('M36 296 h-14 M36 308 h-20', stroke=INK, width=2.4, opacity=0, extra='stroke-linecap="round"')
    s.add(kit.person('oliver', 176, 312, 1.25, 1, -24))
    slate(s, 228, 232, str(WRONG), 72, 50, 32)
    s.save('02', lang, t['t2'])

    # 3: the first crate is empty, and the second one has lost its loose eggs
    s = Sheet(700, 310)
    yard(s, 110, False)
    s.add(crate(124, 284, .6, 0, 0, room=4))
    slate(s, 268, 252, '34', 66, 50, 32)
    x = 394
    s.add(straw(x + 140, 296, 210), f'<g transform="rotate(13 {x + 100} 282)">' + crate(x, 282, .6, 0, 0, room=4) + '</g>')
    places = ((138, 250, 80), (206, 260, 110), (146, 294, 100), (216, 298, 75))
    assert len(places) == ROLLING
    s.add(''.join(rolling(x + a, b, .95, turn, a > 180) for a, b, turn in places))
    slate(s, 660, 252, '34', 66, 50, 32)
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
    s.add(cart(345, 300, 1.05), donkey(512, 300, .98), kit.person('oliver', 662, 302, 1.15, -1, -20), stack(345, 300 - BED * 1.05, .58, CRATES * RACKS))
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
