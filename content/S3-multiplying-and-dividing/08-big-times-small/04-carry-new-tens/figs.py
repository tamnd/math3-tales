"""The pictures of tale S3 8.4: three crates with 47 eggs each, two new racks on the roof, and one egg that is left.

The data of the scene stand below, and the asserts hold the numbers of the text.
"""
import runpy
from pathlib import Path

import kit
from landing import bundle, reed
from market import BED, INK, ROOF, ROOF_RED, RUST, cart, cloth, donkey, hen, rack, rack_side, yard
from sheet import Sheet, both

F = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'loading.py'))
crate, slate, loose, stack, sum_in_columns, egg = (F[n] for n in 'crate slate loose stack sum_in_columns egg'.split())

CRATES, RACKS, LOOSE = 3, 4, 7
NEW, LEFT = divmod(CRATES * LOOSE, 10)
IN = CRATES * RACKS
assert (NEW, LEFT, IN) == (2, 1, 12) and 10 * (IN + NEW) + LEFT == 141 == CRATES * 47
WRONG = 10 * CRATES * (RACKS + NEW) + LEFT
assert WRONG == 181 and CRATES * NEW == 6
HOME = (3, 2, 6)
assert HOME[0] * (10 * HOME[1] + HOME[2]) == 78

TEXT = {'en': dict(t1='Three open crates, each with four racks and seven loose eggs', t2='The loose eggs on a cloth, and empty racks beside them', t3='The cart with a roof, and two full racks on the roof',
                   t4='The full cart, one egg beside it, and the written sum', t5='Three crates with four racks each, and above them two more racks in each crate, drawn with dashes. A hen looks at the number 181', t6='Alice walks behind the cart and holds one egg in her hands',
                   t7='Three plates with two bundles and six single straws each, and a book beside them'),
        'vi': dict(t1='Ba cái thùng mở, mỗi thùng bốn vỉ và bảy quả lẻ', t2='Trứng lẻ trên tấm khăn, bên cạnh là mấy vỉ trống', t3='Chiếc xe có mui, trên nóc có hai vỉ đầy',
                   t4='Chiếc xe đã xếp đủ, một quả trứng bên cạnh, và phép tính đặt theo cột', t5='Ba cái thùng, mỗi thùng bốn vỉ, bên trên vẽ thêm hai vỉ bằng nét đứt. Một cô gà mái nhìn số 181', t6='Alice đi sau xe, hai tay giữ một quả trứng',
                   t7='Ba cái đĩa, mỗi đĩa hai bó và sáu ống hút lẻ, bên cạnh có một quyển sách')}


def roofed(x, y, k):
    """The cart with its roof. The roof is blue here, because the hen house has a red one, and the tale speaks about the roof of the cart."""
    return cart(x, y, k, 1, True).replace(ROOF_RED, '#4b87a8')


def on_the_roof(s, x, y, k, size):
    """The two new racks side by side on the roof of a cart at (x, y)."""
    for side in (-1, 1):
        s.add(rack_side(x + side * 66 * k, y - ROOF * k, size))


def inside(s, x, y, k, size):
    """The twelve racks out of the crates, in two stacks of six between the posts."""
    for side in (-1, 1):
        s.add(stack(x + side * 42 * k, y - BED * k, size, IN // 2))


def draw(lang, t, num):
    # 1: three crates
    s = Sheet(700, 300)
    yard(s, 110, False)
    for i in range(CRATES):
        s.add(crate(120 + 230 * i, 276, .64, RACKS, LOOSE))
    s.save('01', lang, t['t1'])

    # 2: the loose eggs, and more empty racks than one needs
    s = Sheet(700, 270)
    cloth(s)
    s.add(loose(50, 82, CRATES * LOOSE, 1.18, each=LOOSE, gap=38))
    for i in range(3):
        rack(s, 522, 72 + 64 * i, .58, 0)
    s.save('02', lang, t['t2'])

    # 3: two racks on the roof
    s = Sheet(700, 400)
    yard(s, 300, False)
    s.add(roofed(232, 376, 1.5), donkey(488, 376, 1.36), hen(630, 384, .8, -1, 'white'))
    on_the_roof(s, 232, 376, 1.5, .6)
    s.save('03', lang, t['t3'])

    # 4: the cart and the sum
    s = Sheet(760, 400)
    yard(s, 300, False)
    s.add(roofed(226, 376, 1.5))
    on_the_roof(s, 226, 376, 1.5, .6)
    inside(s, 226, 376, 1.5, .395)
    s.rect(488, 14, 252, 258, '#fffdf7', '#8a8a8a', 2, r=6)
    sum_in_columns(s, 658 if lang == 'en' else 642, 104, 47, CRATES, 141, NEW, lang, 56)
    s.add(f'<ellipse cx="620" cy="366" rx="44" ry="13" fill="{F["STRAW"]}" stroke="#8d6f26" stroke-width="2"/>', egg(620, 346, 1.15))
    s.save('04', lang, t['t4'])

    # 5: what the wrong sum needs
    s = Sheet(700, 334)
    cloth(s)
    slate(s, 350, 60, str(WRONG), 130, 66, 42)
    for i in range(CRATES):
        x = 120 + 230 * i
        s.add(crate(x, 312, .64, RACKS, 0, room=6))
        for j in range(NEW):
            y = 312 - 10 * .64 - 46 * .64 * (RACKS + j)
            s.add(f'<rect x="{x - 84}" y="{y - 24}" width="168" height="23" rx="5" fill="#f6ead0" stroke="{RUST}" stroke-width="3" stroke-dasharray="7 5"/>')
    s.add(hen(600, 120, .95, -1))
    s.save('05', lang, t['t5'])

    # 6: the last egg
    s = Sheet(820, 360)
    yard(s, 260, False)
    s.add(roofed(392, 330, 1.15), donkey(590, 330, 1.05), hen(752, 338, .7, -1, 'grey'))
    on_the_roof(s, 392, 330, 1.15, .46)
    inside(s, 392, 330, 1.15, .302)
    s.add(kit.person('alice', 110, 338, 1.5, 1, -14), egg(178, 242, 1.1))
    s.save('06', lang, t['t6'])

    # 7: at home
    s = Sheet(760, 250)
    cloth(s, '#f0dfc0')
    for i in range(HOME[0]):
        x = 110 + 194 * i
        s.add(f'<ellipse cx="{x}" cy="190" rx="92" ry="36" fill="#fff" stroke="#8a8a8a" stroke-width="2.4"/><ellipse cx="{x}" cy="188" rx="74" ry="25" fill="none" stroke="#c9c9c9" stroke-width="2"/>')
        s.add(''.join(bundle(x - 62 + 42 * j, 196, .58) for j in range(HOME[1])), ''.join(reed(x + 10 + 13 * j, 196, .58) for j in range(HOME[2])))
    s.add(f'<path d="M600 168 L716 168 L736 200 H612 Z" fill="#3c6a94" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/><path d="M612 200 v20 H736 v-20 Z" fill="#fffdf7" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/><path d="M618 207 H732 M618 213 H732" stroke="#b9b2a4" stroke-width="1.6"/>')
    s.save('07', lang, t['t7'])


both(draw, TEXT)
