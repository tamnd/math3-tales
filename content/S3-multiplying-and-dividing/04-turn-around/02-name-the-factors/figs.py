"""The pictures of S3 4.2: three trays with 18 nests, and a shelf into which only one of them goes.

The shelf is as wide as six nests and as high as three. All trays of one picture have one scale, so the eye can compare them with the shelf.
"""
# ruff: noqa: E501
import random
import sys
from pathlib import Path

import kit
from market import CREAM, DARK, INK, WOOD, cloth, egg, guest, hall, hand, hen, label, nest, tray, tray_size
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from turning import beans  # noqa: E402

NESTS = 18
TRAYS = [(2, 9), (1, 18), (3, 6)]                                                  # rows, columns, in the order of the tale
SHELF = (3, 6)
FEW, MANY = (3, 6), (6, 3)                                                         # hens, eggs of each
assert all(a * b == NESTS for a, b in [*TRAYS, FEW, MANY])
assert {(a, NESTS // a) for a in range(1, 19) if NESTS % a == 0 and a <= NESTS // a} == set(TRAYS)     # there is no fourth tray

TEXT = {
    'en': dict(label='Mina stands beside an empty shelf and holds a label with 18, and Oliver looks at it', first='Oliver holds a tray with 2 rows of 9 empty nests before the shelf; it is wider than the shelf', long='Oliver carries a tray with one long row of 18 nests on his head through the hall, and Mina and the black cat look up at it',
               shelf='Six eggs lie side by side on the floor of the empty shelf and fill it from wall to wall', fits='A tray with 3 rows of 6 nests stands in the shelf and fills it', match='Three trays with 18 nests, one with 3 rows, one with 2 rows and one with a single row, and three labels with two factors each',
               hens='Left: three hens, each with a nest of 6 eggs. Right: six hens, each with a nest of 3 eggs', home='Eighteen large beans lie scattered on a table beside three empty paper labels and a pencil'),
    'vi': dict(label='Bà Mina đứng cạnh chiếc kệ trống, tay cầm tấm nhãn ghi số 18, Oliver nhìn tấm nhãn', first='Oliver giơ chiếc khay 2 hàng, mỗi hàng 9 ổ, trước chiếc kệ; khay rộng hơn kệ', long='Oliver đội trên đầu chiếc khay chỉ có một hàng dài 18 ổ đi qua chợ, bà Mina và mèo đen ngước nhìn',
               shelf='Sáu quả trứng nằm cạnh nhau trên kệ trống, vừa khít từ vách bên này sang vách bên kia', fits='Chiếc khay 3 hàng, mỗi hàng 6 ổ nằm vừa khít trong kệ', match='Ba chiếc khay cùng có 18 ổ: khay 3 hàng, khay 2 hàng và khay một hàng, cùng ba tấm nhãn, mỗi tấm ghi hai thừa số',
               hens='Bên trái: ba cô gà, mỗi ổ 6 quả trứng. Bên phải: sáu cô gà, mỗi ổ 3 quả trứng', home='Mười tám hạt đậu to nằm rải rác trên bàn, bên cạnh ba tấm nhãn giấy còn trống và một chiếc bút chì'),
}


def product(lang, rows, columns):
    """English says the number of rows first, Vietnamese the number in a row."""
    return f'{rows} × {columns}' if lang == 'en' else f'{columns} × {rows}'


def shelf(s, x, y, k):
    """The shelf from the front, open and empty: as wide as six nests and as high as three. (x, y) is its middle."""
    w, h = tray_size(*SHELF, k)
    w, h = w + 6, h + 6
    s.rect(x - w / 2 - 13, y - h / 2 - 13, w + 26, h + 26, WOOD, DARK, 3, r=3)
    s.rect(x - w / 2, y - h / 2, w, h, '#6b4a2b', INK, 2)
    return w, h


def posts(s, x, k, ground):
    w = tray_size(*SHELF, k)[0] / 2 + 28
    for a in (x - w, x + w):
        s.rect(a - 9, 60, 18, ground - 50, WOOD, DARK, 2)


def draw(lang, t, num):
    # 1: a label with one number
    s = Sheet(700, 420)
    hall(s, 290, behind=False)
    posts(s, 480, .85, 300)
    shelf(s, 480, 180, .85)
    s.add(kit.person('oliver', 76, 384, 1.5, 1, -62), guest('mina', 250, 384, 1.5, -1, 25, False))
    x, y = hand('mina', 250, 384, 1.5, -1, 25)
    label(s, x - 4, y - 22, '18', 30)
    s.save('01', lang, t['label'])

    # 2: two rows of nine
    s = Sheet(700, 420)
    hall(s, 290, behind=False)
    posts(s, 420, .85, 300)
    shelf(s, 420, 180, .85)
    s.add(kit.person('oliver', 196, 384, 1.5, 1, 35), guest('mina', 640, 384, 1.5, -1, 45, False))
    tray(s, 420, 250, *TRAYS[0], .85, eggs=False)
    s.save('02', lang, t['first'])

    # 3: one row of eighteen
    s = Sheet(700, 420)
    hall(s, 290, behind=False, posts=(-30, 730))
    s.add(kit.person('oliver', 350, 384, 1.5, 1, 78), guest('mina', 596, 388, 1.5, -1, 20, False), kit.cat(110, 384, 1.3, '#26241f'))
    tray(s, 350, 172, *TRAYS[1], .8, eggs=False)
    s.save('03', lang, t['long'])

    # 4: six eggs fill the shelf
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#e4f1f2')
    shelf(s, 350, 165, 1.35)
    for c in range(SHELF[1]):
        s.add(egg(350 + (c - 2.5) * 44 * 1.35, 165 + tray_size(*SHELF, 1.35)[1] / 2 - 21, 1.24))
    s.save('04', lang, t['shelf'])

    # 5: three rows of six
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#e4f1f2')
    shelf(s, 350, 165, 1.35)
    tray(s, 350, 165, *SHELF, 1.35, eggs=False)
    s.save('05', lang, t['fits'])

    # 6: which label belongs to which tray?
    s = Sheet(700, 470)
    cloth(s)
    tray(s, 154, 104, 3, 6, .74, eggs=False)
    tray(s, 510, 104, 2, 9, .74, eggs=False)
    tray(s, 350, 238, 1, 18, .74, eggs=False)
    for x, (a, b) in zip((130, 350, 570), ((1, 18), (3, 6), (2, 9)), strict=True):
        label(s, x, 388, f'{product(lang, a, b)} = {NESTS}', 27, 196)
    s.save('06', lang, t['match'])

    # 7: two stories
    s = Sheet(700, 330)
    cloth(s, '#e2e9cf')
    s.line(350, 28, 350, 302, '#8a8a8a', 2.5, '4 9')
    shades = ('brown', 'white', 'grey')
    spots = [(72 + 104 * i, 210) for i in range(3)], [(420 + 104 * (i % 3), 146 + 142 * (i // 3)) for i in range(6)]
    for places, (hens, eggs) in zip(spots, (FEW, MANY), strict=True):
        assert len(places) == hens
        for i, (x, y) in enumerate(places):
            s.add(hen(x, y - 46, .9, 1, shades[i % 3], sit=True), nest(x, y, eggs, .88))
    s.save('07', lang, t['hens'])

    # 8: at home
    s = Sheet(700, 360)
    cloth(s, '#ecd2a8')
    r = random.Random(5)
    places = [(74 + 66 * (i % 6) + r.uniform(-6, 6), 88 + 92 * (i // 6) + r.uniform(-20, 20)) for i in range(NESTS)]
    beans(s, places, 1.3)
    for i in range(3):
        label(s, 580, 84 + 78 * i, '', 32, 150)
    s.add(f'<g transform="translate(470 318) rotate(-8)" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M0 -6 H150 L172 0 L150 6 H0 Z" fill="#e0a030"/><path d="M150 -6 L172 0 L150 6 Z" fill="{CREAM}"/><path d="M166 -2 L172 0 L166 2 Z" fill="{INK}"/></g>')
    s.save('08', lang, t['home'])


both(draw, TEXT)
