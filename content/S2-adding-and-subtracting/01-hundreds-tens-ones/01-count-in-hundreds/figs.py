"""The pictures of S2 1.1: a pile of 300 rods, thirty red bundles and three big bundles.

The pile is drawn rod by rod: 24 rows, from 24 rods down to one, are exactly 300. Oliver lays 47 of them in the sand, and then the cat makes 22 more roll down to them. So 21 rows are left.
"""
import sys
from pathlib import Path
from random import Random

import kit
from lane import band, bundle, cottage, guest, lane, raft, rod, willow
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from door import bud, buds, cloth, pile, slate  # noqa: E402

RODS, COUNTED, ROLLED, SNEEZE = 300, 47, 22, 62
ROWS = [10, 10, 10]                                        # the red bundles in the sand
HOME = (4, 7)                                              # finished bundles of cotton buds, and buds that are still loose
assert sum(ROWS) * 10 == RODS == 3 * 100
assert 24 * 25 // 2 == RODS and 21 * 22 // 2 == RODS - COUNTED - ROLLED
assert COUNTED < SNEEZE < RODS

TEXT = {
    'en': dict(pile='A pile of willow rods beside the door of a small house is as high as Oliver. Greta sits on a high stool and weaves', cat='A black cat stands on top of the pile. Below it very many rods lie all over the sand',
               ten='Ten willow rods lie side by side, five and five, with an open red band under them', rows='Three rows of bundles with red bands stand in the sand, ten in each row',
               one='A big bundle with a blue band stands in the first row beside a slate with 100, and two rows of ten red bundles are left', wrong='Three big bundles with blue bands. Alice holds a slate with 3100',
               slates='Three pictures beside each other: one big bundle over the slate 100, two over the slate 200, three over an empty slate', walk='The black cat is on top of three big bundles, and the slate says 300',
               home='Four bundles of cotton buds with red rubber bands, seven loose cotton buds, and a blue string'),
    'vi': dict(pile='Đống que liễu cao bằng Oliver nằm cạnh cửa một ngôi nhà nhỏ. Bà Greta ngồi đan trên chiếc ghế cao', cat='Mèo đen đứng trên đỉnh đống que, phía dưới rất nhiều que nằm ngổn ngang trên cát',
               ten='Mười que liễu nằm cạnh nhau, năm que rồi năm que, bên dưới là sợi dây đỏ đang mở', rows='Ba dãy bó que buộc dây đỏ dựng trên cát, mỗi dãy mười bó',
               one='Dãy đầu còn một bó to buộc dây xanh, cạnh tấm bảng ghi 100, phía dưới vẫn còn hai dãy, mỗi dãy mười bó đỏ', wrong='Ba bó to buộc dây xanh. Alice cầm bảng đen ghi 3100',
               slates='Ba khung tranh cạnh nhau: một bó to với bảng 100, hai bó to với bảng 200, ba bó to với tấm bảng chưa viết', walk='Mèo đen ở trên ba bó to, tấm bảng ghi 300',
               home='Bốn bó tăm bông buộc dây chun đỏ, bảy que tăm bông lẻ và một sợi dây xanh'),
}


def sand(s):
    s.rect(0, 0, s.w, s.h, '#ecdcb4')
    dust = Random(4)
    for _ in range(26):
        s.add(f'<ellipse cx="{dust.uniform(10, s.w - 10):.0f}" cy="{dust.uniform(10, s.h - 10):.0f}" rx="8" ry="3" fill="#dcc793"/>')


def draw(lang, t, num):
    # 1: the pile by the door
    s = Sheet(700, 420)
    lane(s, 170, sign_at=40, houses=False)
    s.add(willow(190, 200, .8), willow(668, 190, .9), cottage(530, 300, 1.75))
    heap, n = pile(270, 372, 24)
    assert n == RODS
    s.add(heap, kit.person('oliver', 118, 374, 1.42, 1, 20), guest('greta', 580, 384, 1.1, -1))
    s.save('01', lang, t['pile'])

    # 2: the cat walks over it
    s = Sheet(700, 482)
    lane(s, 110, houses=False)
    rest, n = pile(540, 256, 21)
    assert n == RODS - COUNTED - ROLLED
    s.add(rest, kit.person('oliver', 70, 236, 1.3, 1, 60))
    chance, places = Random(47), []
    for i in range(COUNTED + ROLLED):
        row, column = divmod(i, 12)
        places.append((150 + 45 * column + chance.uniform(-12, 12), 303 + 25 * row + chance.uniform(-7, 7), chance.uniform(35, 145)))
    assert len(places) == COUNTED + ROLLED
    for x, y, turn in places:
        s.add(rod(x - 33, y, .55, turn))
    s.add(kit.cat(540, 122, 1.35, look=-1))
    s.save('02', lang, t['cat'])

    # 3: ten rods and a red band
    s = Sheet(700, 330)
    sand(s)
    places = [117 + 48 * i + (34 if i >= 5 else 0) for i in range(10)]
    assert len(places) == 10
    s.add(band(350, 268, 1.9, 'red', 'open'))
    for x in places:
        s.add(rod(x, 214, 1.5))
    s.save('03', lang, t['ten'])

    # 4: thirty red bundles
    s = Sheet(700, 482)
    sand(s)
    for row, n in enumerate(ROWS):
        for i in range(n):
            s.add(bundle(58 + 64 * i + (8 if i >= 5 else 0), 150 + 148 * row, .96))
    s.save('04', lang, t['rows'])

    # 5: the first row has a blue band
    s = Sheet(700, 482)
    sand(s)
    s.add(raft(98, 150, 1.06), slate(252, 150, '100', .92))
    for row, n in enumerate(ROWS[1:], 1):
        for i in range(n):
            s.add(bundle(58 + 64 * i + (8 if i >= 5 else 0), 150 + 148 * row, .96))
    s.add(kit.person('alice', 400, 152, 1.15, -1, -10), kit.person('oliver', 560, 152, 1.15, -1))
    s.save('05', lang, t['one'])

    # 6: 3100
    s = Sheet(700, 360)
    lane(s, 110, houses=False)
    for i in range(3):
        s.add(raft(92 + 150 * i, 316, 1.05))
    s.add(kit.person('alice', 618, 322, 1.5, -1, 20), slate(604, 306, '3100', .92, 158))
    s.save('06', lang, t['wrong'])

    # 7: which number comes?
    s = Sheet(700, 380)
    s.rect(0, 0, 700, 380, '#fbf3e2')
    for n, x in ((1, 119), (2, 350), (3, 581)):
        s.rect(x - 109, 10, 218, 360, '#ecdcb4', '#a8895a', 3, r=12)
        places = {1: [(0, 0)], 2: [(-50, 0), (50, 0)], 3: [(-50, 0), (50, 0), (0, -84)]}[n]
        assert len(places) == n
        for a, b in places:
            s.add(raft(x + a, 250 + b, .7))
        s.add(slate(x, 356, str(100 * n) if n < 3 else '', .94))
    s.save('07', lang, t['slates'])

    # 8: nothing rolls
    s = Sheet(700, 380)
    lane(s, 120, houses=False)
    for i in range(3):
        s.add(raft(196 + 144 * i, 322, 1.05))
    s.add(kit.cat(340, 198, 1.4), kit.person('oliver', 70, 330, 1.35, 1, -30), slate(340, 372, '300', .72), guest('greta', 632, 348, 1.15, -1))
    s.save('08', lang, t['walk'])

    # 9: now you
    s = Sheet(700, 290)
    cloth(s)
    for i in range(HOME[0]):
        s.add(buds(80 + 88 * i, 110, 1.25))
    for i in range(HOME[1]):
        s.add(bud(430 + 36 * i, 110, 1.25, (-5, 4, 0, 7, -6, 3, -3)[i]))
    s.add(band(350, 218, 1.35, 'blue', 'open'))
    s.save('09', lang, t['home'])


both(draw, TEXT)
