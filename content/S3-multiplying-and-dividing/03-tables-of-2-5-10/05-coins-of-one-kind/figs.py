"""The pictures of S3 3.5: twelve coins in the dark, as fingers feel them, and three heaps with three steps.

The coins are drawn from the numbers of each kind. In the dark they have no colour, only an edge.
"""
import sys
from math import hypot
from pathlib import Path

import kit
from market import cloth, guest, label, table
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from store import NIGHT, SIZE, big_hand, coin, open_hand, store  # noqa: E402

PAID = {2: 6, 5: 4, 10: 2}                                         # the value of a coin, and how many of them the baker puts down
HOME = {2: 5, 5: 3, 10: 2}
TABLE, SEAM = '#37344f', '#2b2940'

TEXT = {
    'en': dict(kinds='Three coins in the light: a coin with a hole is worth 2, a silver coin with a wavy edge is worth 5, a tiny golden coin is worth 10',
               dark='The dark store: the baker, Rufus, Alice and Oliver feel for the coins on the table, and two bright eyes look down from the shelf', mixed='Twelve coins lie mixed up in the dark; one sees only their edges: some have a hole, some a wavy edge, some are tiny',
               two='An open hand in the dark with two tiny coins in it', heaps='Three heaps of coins in the dark: coins with a hole, coins with a wavy edge, tiny coins',
               nose='A finger in the dark touches the nose of a black cat', rows='A row of four silver coins with a wavy edge and a row of two tiny golden coins', home='Coins of cardboard on a table: some with a hole, some with a wavy edge, some small; a hand feels one of them'),
    'vi': dict(kinds='Ba đồng xu dưới ánh đèn: đồng có lỗ đáng giá 2, đồng bạc viền lượn sóng đáng giá 5, đồng vàng bé xíu đáng giá 10',
               dark='Trong kho tối om: bác thợ làm bánh, chú Rufus, Alice và Oliver lần tìm xu trên bàn, trên kệ có hai con mắt sáng nhìn xuống', mixed='Mười hai đồng xu nằm lẫn lộn trong bóng tối, chỉ thấy đường viền: có đồng có lỗ, có đồng viền lượn sóng, có đồng bé xíu',
               two='Một bàn tay xoè trong bóng tối, trên đó có hai đồng xu bé xíu', heaps='Ba chồng xu trong bóng tối: xu có lỗ, xu viền lượn sóng, xu bé xíu',
               nose='Trong bóng tối, một ngón tay chạm vào mũi con mèo đen', rows='Một hàng bốn đồng bạc viền lượn sóng và một hàng hai đồng vàng bé xíu', home='Những đồng xu bằng bìa trên bàn: đồng có lỗ, đồng viền lượn sóng, đồng nhỏ; một bàn tay đang sờ một đồng'),
}


def dark_table(s):
    s.rect(0, 0, s.w, s.h, TABLE)
    for y in range(64, s.h, 74):
        s.line(0, y, s.w, y, SEAM, 2.4)


def lay(s, places, k, **how):
    """Coins at their places: (value, x, y). None touches another one or the edge of the picture."""
    for i, (v, x, y) in enumerate(places):
        r = (SIZE[v] + 4) * k
        assert r < x < s.w - r and r < y < s.h - r, (v, x, y)
        assert all(hypot(x - a, y - b) > r + (SIZE[w] + 4) * k for w, a, b in places[:i]), (v, x, y)
        s.add(coin(x, y, v, k, **how))


def baker(x, y, k):
    """The baker: a white coat, an apron and a high white cap. He is kit's edmund in other clothes."""
    return (kit.person(('edmund', dict(coat='#f4efe2', hair='#8d8a86', legs='#6b6a72')), x, y, k, 1, -4)
            + f'<path d="M-15 -122 L-17 -140 Q-25 -158 -9 -158 Q0 -168 10 -158 Q25 -158 17 -140 L15 -122 Z" fill="#fff" stroke="#2b2b2b" stroke-width="1.8" stroke-linejoin="round" transform="translate({x} {y}) scale({k})"/>')


def count(places):
    return {v: sum(w == v for w, _, _ in places) for v in PAID}


def draw(lang, t, num):
    # 1: the three kinds in the light
    s = Sheet(700, 270)
    cloth(s)
    for x, v in ((130, 2), (350, 5), (570, 10)):
        s.add(coin(x, 110, v, 2.6))
        label(s, x, 226, v, 32)
    s.save('01', lang, t['kinds'])

    # 2: the lamp is out
    s = Sheet(700, 400)
    store(s, 350, 120, night=True, posts=(60, 640))
    s.add(kit.cat(470, 120, 1.25, '#1b1a28', -1))
    s.add(baker(76, 384, 1.5), guest('rufus', 196, 384, 1.5, 1, -12, holds=False), kit.person('alice', 508, 384, 1.45, -1, -10), kit.person('oliver', 628, 384, 1.45, -1, 4))
    table(s, 352, 384, 440, 92)
    for i in range(sum(PAID.values())):
        s.add(f'<ellipse cx="{214 + 25 * i}" cy="{289 - 4 * (i % 3 == 1)}" rx="{6 if i in (3, 9) else 9}" ry="3.4" fill="#e6cf7a" stroke="#2b2b2b" stroke-width="1.4"/>')
    s.add(f'<rect width="{s.w}" height="{s.h}" fill="#25233c" opacity=".66"/>')
    for x in (459, 472):
        s.add(f'<ellipse cx="{x}" cy="66" rx="5.5" ry="6.5" fill="#f6e27a"/><ellipse cx="{x}" cy="66" rx="1.7" ry="5.5" fill="#1b1a28"/>')
    s.save('02', lang, t['dark'])

    # 3: mixed up
    s = Sheet(700, 360)
    dark_table(s)
    mixed = [(2, 84, 86), (5, 214, 62), (10, 316, 110), (2, 420, 72), (2, 548, 96), (5, 636, 190), (5, 108, 222), (2, 232, 190), (2, 388, 222), (10, 510, 226), (5, 306, 300), (2, 590, 300)]
    assert count(mixed) == PAID
    lay(s, mixed, 1.55, felt=True)
    s.save('03', lang, t['mixed'])

    # 4: two coins in a hand
    s = Sheet(700, 360)
    dark_table(s)
    s.add(open_hand(350, 196, 2.1, 0, -1, '#77718f', '#2b4257'))
    held = [(10, 330, 176), (10, 376, 226)]
    assert count(held)[10] == PAID[10]
    lay(s, held, 1.3, felt=True)
    s.save('04', lang, t['two'])

    # 5: three heaps
    s = Sheet(700, 300)
    dark_table(s)
    heaps = [(2, 76 + 92 * (i % 3) + 14 * (i // 3), 104 + 94 * (i // 3)) for i in range(PAID[2])] + [(5, 400 + 92 * (i % 2), 104 + 94 * (i // 2)) for i in range(PAID[5])] + [(10, 622, 112 + 74 * i) for i in range(PAID[10])]
    assert count(heaps) == PAID
    lay(s, heaps, 1.45, felt=True)
    s.save('05', lang, t['heaps'])

    # 6: round, cold and wet
    s = Sheet(700, 380)
    s.rect(0, 0, s.w, s.h, NIGHT)
    black, eye = '#1b1a28', '#f6e27a'
    s.add(f'<g fill="{black}"><path d="M214 176 L222 24 L318 92 Z M486 176 L478 24 L382 92 Z"/><ellipse cx="350" cy="206" rx="152" ry="132"/><path d="M230 300 Q350 400 470 300 L500 380 H200 Z"/></g>')
    for x in (288, 412):
        s.add(f'<ellipse cx="{x}" cy="172" rx="31" ry="34" fill="{eye}"/><ellipse cx="{x + (350 - x) * .12:.0f}" cy="182" rx="10" ry="24" fill="{black}"/>')
    for side in (-1, 1):
        for dy in (-16, 4, 24):
            s.path(f'M{350 + side * 56} {250 + dy * .4:.0f} L{350 + side * 196} {250 + dy * 1.7:.0f}', stroke='#b9b4cf', width=2.4, opacity=0)
    s.add('<path d="M330 226 Q350 216 370 226 Q366 244 350 250 Q334 244 330 226 Z" fill="#d98a94"/><path d="M350 250 V266 M350 266 Q334 282 316 272 M350 266 Q366 282 384 272" fill="none" stroke="#b9b4cf" stroke-width="2.4" stroke-linecap="round"/>')
    s.add(big_hand(360, 240, 1.75, -48, '#a89a9c', '#8a713a'))
    s.save('06', lang, t['nose'])

    # 7: two rows in the light
    s = Sheet(700, 250)
    cloth(s)
    lay(s, [(5, 170 + 120 * i, 78) for i in range(PAID[5])] + [(10, 170 + 120 * i, 182) for i in range(PAID[10])], 1.5)
    s.save('07', lang, t['rows'])

    # 8: at home
    s = Sheet(700, 360)
    cloth(s, '#d6e3cf')
    card = [(2, 82, 90), (5, 206, 72), (10, 306, 124), (2, 404, 74), (5, 530, 88), (2, 634, 160), (2, 150, 208), (10, 62, 286), (2, 268, 250), (5, 398, 226)]
    assert count(card) == HOME
    for v, x, y in card:
        s.add(coin(x, y, v, 1.65, felt=True).replace('#5d5a7c', '#e3c594').replace('#f3e6c4', '#7a5a30'))
    s.add(big_hand(424, 246, 1.5, -46, sleeve='#4d7c5a'))
    s.save('08', lang, t['home'])


if __name__ == '__main__':
    both(draw, TEXT)
