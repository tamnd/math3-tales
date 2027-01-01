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
from turning import above, beans, cat_above  # noqa: E402

NESTS = 18
TRAYS = [(2, 9), (1, 18), (3, 6)]                                                  # rows, columns, in the order of the tale
SHELF = (3, 6)
CAT = range(5, 10)                                                                 # the nests in which the cat lies
FEW, MANY = (3, 6), (6, 3)                                                         # hens, eggs of each
assert all(a * b == NESTS for a, b in [*TRAYS, FEW, MANY])
assert {(a, NESTS // a) for a in range(1, 19) if NESTS % a == 0 and a <= NESTS // a} == set(TRAYS)     # there is no fourth tray

TEXT = {
    'en': dict(label='Mina stands beside an empty shelf and holds a label with 18, and Oliver looks at it', first='Oliver holds a tray with 2 rows of 9 empty nests before the shelf; it is wider than the shelf', long='The hall from above: Oliver walks backwards round the corner of a block of crates, a tray with one long row of 18 nests comes after him, and the black cat watches',
               shelf='Six eggs lie side by side on the floor of the empty shelf, each in a chalk ring, and the six rings fill the shelf from wall to wall', fits='A tray with 3 rows of 6 nests stands in the shelf and fills it', match='Three trays with 18 nests, one with 3 rows, one with 2 rows and one with a single row, and three labels with two factors each',
               hens='Left: three hens, each with a nest of 6 eggs. Right: six hens, each with a nest of 3 eggs', home='Eighteen large beans lie scattered on a table beside three empty paper labels and a pencil', cat='The black cat sleeps in the tray with one long row of 18 nests; he covers five of them'),
    'vi': dict(label='Bà Mina đứng cạnh chiếc kệ trống, tay cầm tấm nhãn ghi số 18, Oliver nhìn tấm nhãn', first='Oliver giơ chiếc khay 2 hàng, mỗi hàng 9 ổ, trước chiếc kệ; khay rộng hơn kệ', long='Chợ nhìn từ trên xuống: Oliver đi giật lùi qua góc đống thùng gỗ, kéo theo chiếc khay chỉ có một hàng dài 18 ổ, mèo đen đứng nhìn',
               shelf='Sáu quả trứng nằm cạnh nhau trên kệ trống, mỗi quả có một vòng phấn bao quanh, sáu vòng vừa khít từ vách bên này sang vách bên kia', fits='Chiếc khay 3 hàng, mỗi hàng 6 ổ nằm vừa khít trong kệ', match='Ba chiếc khay cùng có 18 ổ: khay 3 hàng, khay 2 hàng và khay một hàng, cùng ba tấm nhãn, mỗi tấm ghi hai thừa số',
               hens='Bên trái: ba cô gà, mỗi ổ 6 quả trứng. Bên phải: sáu cô gà, mỗi ổ 3 quả trứng', home='Mười tám hạt đậu to nằm rải rác trên bàn, bên cạnh ba tấm nhãn giấy còn trống và một chiếc bút chì', cat='Mèo đen ngủ trong chiếc khay chỉ có một hàng dài 18 ổ, mình mèo che mất năm ổ'),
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

    # 3: one row of eighteen goes round a corner, from above
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, '#e8d6b4')
    for y in range(40, 420, 50):
        s.line(0, y, 700, y, '#d5bf94', 1.6)
    for i in range(6):                                                             # the crates, and their corner is at (355, 262)
        x, y = 355 + 120 * (i % 3), 262 + 84 * (i // 3)
        s.rect(x, y, 120, 84, WOOD, DARK, 3, r=3)
        for a in range(1, 4):
            s.line(x + 8, y + 21 * a, x + 112, y + 21 * a, DARK, 1.8)
        s.line(x + 16, y + 6, x + 16, y + 78, DARK, 5)
        s.line(x + 104, y + 6, x + 104, y + 78, DARK, 5)
    tray(s, 350, 225, *TRAYS[1], .68, eggs=False, turn=-.371)
    s.add(above('oliver', 622, 45, 1.1, 56.6), cat_above(120, 130, 1.1, 24))
    s.save('03', lang, t['long'])

    # 4: six eggs fill the shelf
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#e4f1f2')
    w, h = shelf(s, 350, 165, 1.35)
    for c in range(SHELF[1]):
        x, y = 350 + (c - 2.5) * w / SHELF[1], 165 + h / 2 - w / 12 - 1
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{w / 12 - 2:.1f}" fill="none" stroke="#fdf8ec" stroke-width="3.2" stroke-dasharray="11 3"/>', egg(x, y, 1.24))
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
    spots = [(64 + 110 * i, 210) for i in range(3)], [(416 + 110 * (i % 3), 146 + 142 * (i // 3)) for i in range(6)]
    for places, (hens, eggs) in zip(spots, (FEW, MANY), strict=True):
        assert len(places) == hens
        for i, (x, y) in enumerate(places):
            s.add(hen(x, y - 46, .9, 1, shades[i % 3], sit=True), nest(x, y, eggs, .84))
    s.save('07', lang, t['hens'])

    # 8: at home
    s = Sheet(700, 360)
    cloth(s, '#ecd2a8')
    r, places = random.Random(11), []
    while len(places) < NESTS:
        x, y = r.uniform(56, 440), r.uniform(50, 285)
        if all((x - a) ** 2 + (y - b) ** 2 > 56 ** 2 for a, b in places):
            places.append((x, y))
    beans(s, places, 1.3)
    for i in range(3):
        label(s, 580, 84 + 78 * i, '', 32, 150)
    s.add(f'<g transform="translate(470 318) rotate(-8)" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M0 -6 H150 L172 0 L150 6 H0 Z" fill="#e0a030"/><path d="M150 -6 L172 0 L150 6 Z" fill="{CREAM}"/><path d="M166 -2 L172 0 L166 2 Z" fill="{INK}"/></g>')
    s.save('08', lang, t['home'])

    # 9: the cat in the longest tray
    s = Sheet(700, 210)
    s.rect(0, 0, 700, 210, '#e8d6b4')
    for y in range(35, 210, 50):
        s.line(0, y, 700, y, '#d5bf94', 1.6)
    at = tray(s, 350, 105, *TRAYS[1], .82, eggs=False)
    assert len(CAT) == 5 and NESTS - len(CAT) == 13
    (x1, y), (x2, _) = at(1, CAT[0]), at(1, CAT[-1])
    s.add(cat_above((x1 + x2) / 2, y, .95, 0, (x2 - x1) / .95 + 2, True))
    s.save('09', lang, t['cat'])


both(draw, TEXT)
