"""The pictures of S2 8.4: a thread of 400 steps, 85 used in the morning and 108 in the afternoon, and a kite that gets the rest.

The strip has the unit 1.5 in each picture, so the folds stay at their places. No fold is longer than what remains, or its end would stick out on the other side.
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit
from floor import biscuit, hand, kite, paper_sheet, spool, studio, table_top
from lane import BLUE, CREAM, INK, WOOD, cottage, guest, lane, strips
from sheet import Sheet, both

ALL, MORNING, AFTERNOON, U, X = 400, 85, 108, 1.5, 50
NOON, USED = ALL - MORNING, MORNING + AFTERNOON
LEFT = NOON - AFTERNOON
assert NOON == 315 and USED == 193 and LEFT == ALL - USED == 207 and 315 - 100 == 215 and 215 - 8 == LEFT
assert 193 + 7 == 200 and 200 + 200 == ALL and 7 + 200 == LEFT and USED < LEFT and MORNING < NOON
PLATE, FIRST, SECOND = 20, 5, 4
REST = PLATE - FIRST - SECOND
assert REST == 11 and FIRST + SECOND < REST and len({PLATE, FIRST, SECOND, REST}) == 4

TEXT = {
    'en': dict(kite='Nell stands beside a large spool of thread, and Oliver holds a kite without a string', one='A strip with its left end folded under. A small sail stands over the folded part, which says 85, and a small tent over the right end. The open part says 315, and Euclid the cat sits below it',
               low='Oliver and Alice stand small beside a fence, an empty spool lies in the grass, and a long thread goes up to the kite, which flies high above the house among the gulls', two='The strip is folded under at both ends, 85 with a sail at the left and 108 with a tent at the right, and the middle has a question mark',
               once='The strips 85 and 108 lie end to end and make 193. Below them the strip for the whole thread has one fold that is just as long, and the rest has a question mark', home='A strip of paper with twenty biscuits in a row'),
    'vi': dict(kite='Cô Nell đứng cạnh một cuộn chỉ lớn, Oliver cầm một con diều chưa có dây', one='Một băng giấy gập đầu bên trái. Trên phần bị gập ghi 85 có một tấm buồm nhỏ, trên đầu bên phải có một cái lều nhỏ. Phần chưa gập ghi 315, mèo Euclid ngồi ở dưới',
               low='Oliver và Alice đứng bé xíu cạnh hàng rào, lõi chỉ đã hết nằm trong cỏ, sợi chỉ dài nối lên con diều đang bay cao trên mái nhà, giữa lũ hải âu', two='Băng giấy gập cả hai đầu, bên trái 85 có tấm buồm, bên phải 108 có cái lều, khúc giữa có dấu hỏi',
               once='Hai băng 85 và 108 nối đầu nhau thành 193. Bên dưới, băng giấy của cả cuộn chỉ gập một lần, dài đúng bằng thế, phần còn lại có dấu hỏi', home='Một băng giấy có vẽ hai mươi chiếc bánh thành một hàng'),
}


def small_sail(x, y):
    """The work of the morning, 50 wide and 54 high; (x, y) is the middle of its foot."""
    return f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"><path d="M-8 0 V-54" stroke-width="4" stroke-linecap="round"/><path d="M-4 -52 Q24 -30 26 -7 H-4 Z M-12 -44 Q-24 -24 -26 -7 H-12 Z" fill="{CREAM}"/></g>'


def small_tent(x, y):
    """The work of the afternoon, 74 wide and 50 high; (x, y) is the middle of its foot."""
    return f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"><path d="M-37 0 L0 -50 L37 0 Z" fill="#c9dfae"/><path d="M-11 0 L0 -50 L11 0 Z" fill="#4a3322"/></g>'


def gull(x, y, k=1.0):
    return f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"><path d="M-30 -10 Q-14 -18 0 -2 Q14 -18 30 -10 Q14 -8 4 5 H-4 Q-14 -8 -30 -10 Z" fill="#fff"/><path d="M0 -2 L3 3 L0 10 L-3 3 Z" fill="#edc03e"/></g>'


def draw(lang, t, num):
    # 1: a kite without a string
    s = studio(360, 170, window=120, sail=330, scraps=((60, 330), (668, 342)))
    s.add(guest('nell', 200, 306, 1.3, 1, -8, holding=False), spool(306, 322, 1.55))
    s.add(kit.person('alice', 622, 308, 1.3, -1), kit.person('oliver', 536, 312, 1.3, -1, 12), kite(458, 200, .95, -14))
    s.save('01', lang, t['kite'])

    # 2: the morning is folded away
    s = studio(330, 34, scraps=((40, 300), (230, 292)))
    strips(s, X, 142, [MORNING, NOON], U, h=66, folded=(0,), size=30, colours=(0, 0))
    s.add(small_sail(X + MORNING * U / 2, 128), small_tent(X + (ALL - AFTERNOON / 2) * U, 128), kit.cat(470, 300, 1.25, '#26241f', -1))
    s.save('02', lang, t['one'])

    # 3: no more thread
    s = Sheet(700, 520)
    lane(s, 390, houses=False)
    s.add(cottage(96, 424, .6))
    s.path('M150 128 Q300 330 560 436', stroke=BLUE, width=2.6, opacity=0)
    s.add(kite(150, 128, .62, 16), gull(66, 92, .8), gull(238, 78, .9), gull(262, 176, .7), gull(60, 190, .7))
    for x in range(300, 700, 44):                                                 # the fence; the thread ends in the hand of Oliver
        s.rect(x, 424, 9, 46, WOOD, INK, 1.6, r=3)
    s.rect(290, 434, 410, 7, WOOD, INK, 1.6)
    s.rect(290, 452, 410, 7, WOOD, INK, 1.6)
    s.add(kit.person('alice', 648, 500, .62, -1), kit.person('oliver', 582, 502, .62, -1, 28))
    for i in range(34):
        x, y = 24 + 20 * i, 506 - 9 * (i * 5 % 4) % 20
        s.path(f'M{x} {y} q-3 -9 -7 -13 M{x} {y} q0 -10 1 -16 M{x} {y} q4 -8 8 -11', stroke='#5d8a4c', width=2.4, opacity=0, extra='stroke-linecap="round"')
    s.add(f'<g transform="translate(470 488) rotate(-82) scale(.62)" stroke="{INK}" stroke-width="2"><rect x="-13" y="-62" width="26" height="50" fill="{CREAM}"/><rect x="-30" y="-12" width="60" height="12" rx="4" fill="#b98f5e"/><rect x="-30" y="-74" width="60" height="12" rx="4" fill="#b98f5e"/></g>')
    s.save('03', lang, t['low'])

    # 4: folded from both ends
    s = studio(330, 34, scraps=((640, 306), (40, 300)))
    a, b, c, d = strips(s, X, 142, [MORNING, LEFT, AFTERNOON], U, labels=[str(MORNING), '?', str(AFTERNOON)], h=66, folded=(0, 2), size=30, colours=(0, 0, 0))
    assert d - a == ALL * U
    s.add(small_sail((a + b) / 2, 128), small_tent((c + d) / 2, 128))
    hand(s, c - 40, 198, 'nell', -6, 1.15)
    s.save('04', lang, t['two'])

    # 5: both parts together, and one fold
    s = paper_sheet(300)
    _, _, end = strips(s, X, 92, [MORNING, AFTERNOON], U, h=58, whole=USED, size=28, colours=(1, 2))
    edges = strips(s, X, 206, [USED, LEFT], U, labels=['', '?'], h=58, folded=(0,), size=30, colours=(0, 0))
    assert edges[1] == end
    s.save('05', lang, t['once'])

    # 6: twenty biscuits
    s = table_top(180)
    strips(s, X, 54, [PLATE], 30, labels=[''], h=62)
    for i in range(PLATE):
        s.add(biscuit(X + 15 + 30 * i, 85, 11.5))
    s.save('06', lang, t['home'])


both(draw, TEXT)
