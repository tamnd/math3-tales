"""The pictures of S2 8.4: a thread of 400 steps, 125 used in the morning and 168 in the afternoon, and a kite that gets the rest.

The strip has the unit 1.5 in each picture, so the folds stay at their places.
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit
from floor import biscuit, hand, kite, paper_sheet, spool, studio, table_top
from lane import BLUE, CREAM, INK, cloud, cottage, guest, lane, strips
from sheet import Sheet, both

ALL, MORNING, AFTERNOON, U, X = 400, 125, 168, 1.5, 50
NOON, USED = ALL - MORNING, MORNING + AFTERNOON
LEFT = NOON - AFTERNOON
assert NOON == 275 and USED == 293 and LEFT == ALL - USED == 107 and 275 - 100 == 175 and 175 - 60 == 115 and 115 - 8 == LEFT
assert 293 + 7 == 300 and 300 + 100 == ALL and 7 + 100 == LEFT
PLATE, FIRST, SECOND = 20, 5, 8
REST = PLATE - FIRST - SECOND
assert REST == 7 and len({PLATE, FIRST, SECOND, REST}) == 4

TEXT = {
    'en': dict(kite='Nell stands beside a large spool of thread, and Oliver holds a kite without a string', one='A strip with its left end folded under. The folded part says 125, and the other part says 275. Euclid the cat sits at the right end',
               low='Oliver and Alice stand beside a house, the spool on the grass is empty, and the kite flies just above the chimney', two='The strip is folded under at both ends, 125 at the left and 168 at the right, and the middle has a question mark',
               once='The strips 125 and 168 lie end to end and make 293. Below them the strip for the whole thread has one fold that is just as long, and the rest has a question mark', home='A strip with both ends folded under. Seven biscuits are drawn on the middle part, and the folded ends say 5 and 8'),
    'vi': dict(kite='Cô Nell đứng cạnh một cuộn chỉ lớn, Oliver cầm một con diều chưa có dây', one='Một băng giấy gập đầu bên trái. Phần bị gập ghi 125, phần kia ghi 275. Mèo Euclid ngồi ở đầu bên phải',
               low='Oliver và Alice đứng cạnh một ngôi nhà, lõi chỉ trên cỏ đã hết, con diều chỉ bay trên ống khói một chút', two='Băng giấy gập cả hai đầu, bên trái 125, bên phải 168, khúc giữa có dấu hỏi',
               once='Hai băng 125 và 168 nối đầu nhau thành 293. Bên dưới, băng giấy của cả cuộn chỉ gập một lần, dài đúng bằng thế, phần còn lại có dấu hỏi', home='Một băng giấy gập cả hai đầu. Khúc giữa có vẽ bảy chiếc bánh, hai đầu bị gập ghi 5 và 8'),
}


def draw(lang, t, num):
    # 1: a kite without a string
    s = studio(360, 170, window=120, sail=330, scraps=((60, 330), (668, 342)))
    s.add(guest('nell', 200, 306, 1.3, 1, -8, holding=False), spool(306, 322, 1.55))
    s.add(kit.person('alice', 622, 308, 1.3, -1), kit.person('oliver', 536, 312, 1.3, -1, 12), kite(458, 200, .95, -14))
    s.save('01', lang, t['kite'])

    # 2: the morning is folded away
    s = studio(300, 50, scraps=((640, 90), (200, 268)))
    strips(s, X, 112, [MORNING, NOON], U, h=66, folded=(0,), size=30, colours=(0, 0))
    s.add(kit.cat(604, 262, 1.25, '#26241f', -1))
    s.save('02', lang, t['one'])

    # 3: no more thread
    s = Sheet(700, 400)
    lane(s, 250, houses=False)
    s.add(cloud(520, 60, 1.1), cloud(330, 44, .8), cottage(150, 300, 1.15), kite(262, 96, .8, 16))
    s.path('M262 96 Q372 214 484 260', stroke=BLUE, width=3, opacity=0)
    s.add(kit.person('alice', 622, 372, 1.25, -1), kit.person('oliver', 532, 374, 1.25, -1, 28))
    s.add(f'<g transform="translate(410 384)" stroke="{INK}" stroke-width="2"><rect x="-13" y="-62" width="26" height="50" fill="{CREAM}"/><rect x="-30" y="-12" width="60" height="12" rx="4" fill="#b98f5e"/><rect x="-30" y="-74" width="60" height="12" rx="4" fill="#b98f5e"/></g>')
    s.save('03', lang, t['low'])

    # 4: folded from both ends
    s = studio(300, 50, scraps=((640, 90), (40, 270)))
    a, b, c, d = strips(s, X, 112, [MORNING, LEFT, AFTERNOON], U, labels=[str(MORNING), '?', str(AFTERNOON)], h=66, folded=(0, 2), size=30, colours=(0, 0, 0))
    assert d - a == ALL * U
    hand(s, c - 40, 168, 'nell', -6, 1.15)
    s.save('04', lang, t['two'])

    # 5: both parts together, and one fold
    s = paper_sheet(300)
    _, _, end = strips(s, X, 92, [MORNING, AFTERNOON], U, h=58, whole=USED, size=28, colours=(1, 2))
    edges = strips(s, X, 206, [USED, LEFT], U, labels=['', '?'], h=58, folded=(0,), size=30, colours=(0, 0))
    assert edges[1] == end
    s.save('05', lang, t['once'])

    # 6: twenty biscuits
    s = table_top(180)
    _, b, _, _ = strips(s, X, 54, [FIRST, REST, SECOND], 30, labels=[str(FIRST), '', str(SECOND)], h=62, folded=(0, 2), size=28, colours=(0, 0, 0))
    for i in range(REST):
        s.add(biscuit(b + 30 + 25 * i, 85, 10.5))
    s.save('06', lang, t['home'])


both(draw, TEXT)
