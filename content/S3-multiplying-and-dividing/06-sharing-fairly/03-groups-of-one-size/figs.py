"""The pictures of S3 6.3: fifteen eggs twice, shared among three baskets and packed in threes.

The bubble of Rufus has only the two numbers that one could hear, 15 and 3, and later 18 and 3. Numbers need no language.
"""
import kit
from landing import CREAM, DARK, INK, RUST
from market import RIBBONS, STRAW, basket, cloth, egg, guest, hall, hen, market_goose, table
from sheet import Sheet, both

EGGS, THREE = 15, 3
FIVE = EGGS // THREE
NEXT = 18   # the next order, in picture 6: again one does not know what the three is
NAMES = list(RIBBONS)
assert NEXT % THREE == 0 and NEXT != EGGS
assert THREE * FIVE == EGGS and FIVE == 5 and len(NAMES) - THREE == 3 and FIVE - 3 == 2   # Oliver has three baskets with a ribbon and two without


def plain(x, y, eggs, k):
    """A basket without a ribbon: the same basket, and its band has the colour of the willow."""
    g = basket(x, y, 'red', eggs, k).replace(RIBBONS['red'], '#cf9a58')
    return g.split('<g transform="translate(35 -93)"')[0] + '</g>'


def straw(s, x, y, w, h):
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="{h / 2}" fill="{STRAW}" stroke="#8d6f26" stroke-width="2.4"/>')
    for i in range(44):
        a, b = ((i * 37) % 100 / 50 - 1) * .8, ((i * 61) % 100 / 50 - 1) * .8
        if a * a + b * b < .8:
            s.add(f'<path d="M-12 0 H12" transform="translate({x + a * w / 2:.1f} {y + b * h / 2:.1f}) rotate({(i * 53) % 90 - 45})" stroke="{"#c29a3a" if i % 2 else "#f2dc94"}" stroke-width="2.6" stroke-linecap="round"/>')


def heap(s, x, y, k, step):
    for j, m in enumerate((4, 3, 4, 4)):
        for i in range(m):
            s.add(egg(x + (i - (m - 1) / 2 + (.3 if j == 3 else 0)) * step, y + (j - 1.5) * step * .86, k, 'plain', (17 * i + 31 * j) % 50 - 25))


def call(s, x, y, tail, eggs=EGGS):
    """What one hears of an order: the eggs and a three. The cackling of the hen lies over all the rest."""
    s.path(f'M{x - 130} {y - 38} H{x + 130} Q{x + 148} {y - 38} {x + 148} {y} Q{x + 148} {y + 38} {x + 130} {y + 38} H{x + tail + 26} L{x + tail} {y + 66} L{x + tail - 6} {y + 38} H{x - 130} Q{x - 148} {y + 38} {x - 148} {y} Q{x - 148} {y - 38} {x - 130} {y - 38} Z', fill='#fffdf6', stroke=INK, width=2.4)
    zig = lambda a, n: f'M{a} {y + 4} ' + ' '.join(f'l9 {-16 if i % 2 == 0 else 16}' for i in range(n))
    s.text(x - 102, y + 13, eggs, size=38, bold=True)
    s.path(zig(x - 66, 9), stroke='#b98a55', width=5, opacity=0, extra='stroke-linecap="round" stroke-linejoin="round"')
    s.text(x + 42, y + 13, THREE, size=38, bold=True)
    s.path(zig(x + 64, 7), stroke='#b98a55', width=5, opacity=0, extra='stroke-linecap="round" stroke-linejoin="round"')


def cackle(s, x, y):
    """Three short lines before the beak, which is at (x, y) and looks to the left."""
    for a, b in ((-12, -12), (-16, 0), (-12, 12)):
        s.path(f'M{x + a} {y + b} l{a} {b}', stroke=RUST, width=3.6, opacity=0, extra='stroke-linecap="round"')


def oliver_row(s, x0, y, k, step, eggs=THREE):
    for i in range(FIVE):
        x = x0 + step * i
        s.add(basket(x, y, NAMES[3 + i], eggs, k) if i < 3 else plain(x, y, eggs, k))


def bean(x, y, turn=0):
    return f'<g transform="translate({x} {y}) rotate({turn})"><path d="M-13 2 C-14 -9 -4 -11 1 -7 C6 -11 15 -7 13 3 C11 11 -11 12 -13 2 Z" fill="#8a3b2c" stroke="#4d1d14" stroke-width="2"/></g>'


def cup(x, y, beans=0):
    """A wide cup that one looks into, 84 wide; it stands at (x, y)."""
    o = f'stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"'
    return (f'<path d="M{x - 42} {y - 56} Q{x - 38} {y} {x - 18} {y} H{x + 18} Q{x + 38} {y} {x + 42} {y - 56} Z" fill="#f6f1e4" {o}/><path d="M{x - 39} {y - 32} Q{x} {y - 12} {x + 39} {y - 32}" fill="none" stroke="#2f6fb3" stroke-width="5"/>'
            f'<ellipse cx="{x}" cy="{y - 56}" rx="42" ry="24" fill="#f6f1e4" {o}/><ellipse cx="{x}" cy="{y - 55}" rx="36" ry="19" fill="#b9ab8c"/>'
            + ''.join(f'<g transform="translate({x + a} {y + b}) scale(.8)">{bean(0, 0, c)}</g>' for a, b, c in ((-20, -56, 20), (1, -63, -30), (19, -52, 10))[:beans]))


TEXT = {
    'en': dict(call='Rufus calls an order from the yard. In his bubble are the numbers 15 and 3, and the cackling of a hen covers the rest. Alice and Oliver stand at two heaps of eggs', alice='Alice stands behind three baskets with five eggs in each',
               oliver='Oliver stands behind five baskets with three eggs in each. Two of the baskets have no ribbon', goose='The goose stands between the two rows: three baskets with five eggs above, and five baskets with three eggs below',
               block='Fifteen eggs in three rows and five columns. Each row has the ribbon of one basket of Alice, and each column has a line round it', again='Rufus calls again, and now the numbers are 18 and 3. Alice and Oliver lean forward, and the hen cackles over the order', home='On the left three cups and fifteen beans, on the right fifteen beans, and three of them lie in a cup'),
    'vi': dict(call='Rufus đứng ngoài sân gọi đơn hàng. Trong bóng nói có số 15 và số 3, phần còn lại bị tiếng gà cục tác che mất. Alice và Oliver đứng cạnh hai đống trứng', alice='Alice đứng sau ba chiếc giỏ, mỗi giỏ năm quả trứng',
               oliver='Oliver đứng sau năm chiếc giỏ, mỗi giỏ ba quả trứng. Hai chiếc không có nơ', goose='Cô ngỗng đứng giữa hai dãy giỏ: dãy trên ba giỏ, mỗi giỏ năm quả, dãy dưới năm giỏ, mỗi giỏ ba quả',
               block='Mười lăm quả trứng xếp thành ba hàng ngang, năm cột dọc. Mỗi hàng mang nơ của một chiếc giỏ của Alice, mỗi cột có một đường khoanh', again='Rufus lại gọi, lần này nghe được số 18 và số 3. Alice và Oliver nhoài người ra nghe, chị gà mái cục tác át mất đơn hàng', home='Bên trái có ba chiếc cốc và mười lăm hạt đậu, bên phải có mười lăm hạt đậu, trong đó ba hạt nằm trong một chiếc cốc'),
}


def draw(lang, t, num):
    # 1: what one hears of the order
    s = Sheet(700, 480)
    hall(s, 290, posts=(24,), behind=False)
    s.add(guest('rufus', 128, 312, 1.1, 1, 30), hen(330, 312, 1.05, -1, 'white'))
    cackle(s, 276, 252)
    call(s, 250, 108, -76)
    for x in (160, 470):
        table(s, x, 462, 210, 56)
        straw(s, x, 372, 190, 112)
        heap(s, x, 372, .56, 25)
    s.add(kit.person('alice', 292, 466, 1.15, -1), kit.person('oliver', 612, 466, 1.15, -1))
    s.save('01', lang, t['call'])

    # 2: three baskets, shared in rounds
    s = Sheet(700, 370)
    hall(s, 250, posts=(24,), behind=False)
    s.add(kit.person('alice', 590, 290, 1.25, -1, 0))
    table(s, 290, 350, 480, 84)
    for i in range(THREE):
        s.add(basket(140 + 150 * i, 274, NAMES[i], FIVE, 1.2))
    s.save('02', lang, t['alice'])

    # 3: three in each basket, until nothing is left
    s = Sheet(700, 370)
    hall(s, 250, posts=(24,), behind=False)
    s.add(kit.person('oliver', 646, 290, 1.25, -1, 0))
    table(s, 306, 350, 600, 84)
    oliver_row(s, 74, 274, 1.08, 116)
    s.save('03', lang, t['oliver'])

    # 4: the goose at both tables
    s = Sheet(700, 520)
    hall(s, 180, posts=(24,), behind=False)
    s.add(kit.person('alice', 590, 236, 1.1, -1))
    table(s, 290, 262, 460, 66)
    for i in range(THREE):
        s.add(basket(150 + 140 * i, 204, NAMES[i], FIVE, 1))
    s.add(kit.person('oliver', 648, 470, 1.1, -1))
    table(s, 375, 500, 460, 66)
    oliver_row(s, 196, 442, .84, 90)
    s.add(market_goose(74, 500, 1.35, 1))
    s.save('04', lang, t['goose'])

    # 5: why both are five
    s = Sheet(700, 380)
    cloth(s)
    x = lambda i: 236 + 92 * i
    y = lambda j: 78 + 112 * j
    for j in range(THREE):
        s.rect(48, y(j) - 42, 612, 84, '#fdf6e6', r=14)
        s.rect(48, y(j) - 42, 124, 84, '#efdcb4', r=14)
        s.add(basket(110, y(j) + 36, NAMES[j], 0, .66))
    for i in range(FIVE):
        s.add(*[egg(x(i), y(j), 1.35) for j in range(THREE)])
        s.rect(x(i) - 36, 24, 72, 332, 'none', CREAM, 9, r=34)
        s.rect(x(i) - 36, 24, 72, 332, 'none', RUST, 4.5, r=34)
    s.save('05', lang, t['block'])

    # 6: the next order
    s = Sheet(700, 400)
    hall(s, 290, posts=(24,), behind=False)
    s.add(guest('rufus', 128, 350, 1.25, 1, 30), hen(330, 352, 1.25, -1, 'white'))
    cackle(s, 266, 281)
    call(s, 262, 112, -88, NEXT)
    s.add(kit.person('alice', 520, 356, 1.3, -1, 25), kit.person('oliver', 626, 356, 1.3, -1, 25))
    s.save('06', lang, t['again'])

    # 7: at home
    s = Sheet(700, 320)
    cloth(s)
    s.line(350, 24, 350, 296, '#fff', 4)
    left = [(50, 48), (98, 62), (146, 44), (196, 60), (246, 42), (300, 58), (74, 108), (130, 100), (190, 112), (256, 98), (48, 156), (108, 166), (168, 152), (232, 168), (296, 150)]
    assert len(left) == EGGS
    for i, (a, b) in enumerate(left):
        s.add(bean(a, b, (i * 47) % 90 - 45))
    for i in range(THREE):
        s.add(cup(78 + 98 * i, 292))
    for i, (a, b) in enumerate(left[:EGGS - THREE]):
        s.add(bean(a + 340, b, (i * 53) % 90 - 45))
    s.add(cup(430, 292, THREE))
    s.save('07', lang, t['home'])


both(draw, TEXT)
