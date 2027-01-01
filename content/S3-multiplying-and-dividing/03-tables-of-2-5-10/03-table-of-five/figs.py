"""The pictures of S3 3.3: seven prints with five toes each, grains on the toes, and four hens.

PRINTS holds the place of each print in the sand. Two prints with the same letter belong to one hen, and the grains lie on the tips that store.toes returns.
"""
import sys
from pathlib import Path

import kit
from landing import rope_ring
from market import INK, guest, hand, hen, yard
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from store import TOES, footprint, open_hand, sand, toes  # noqa: E402

PRINTS = [('a', 102, 112, -6, -1), ('a', 184, 108, 8, 1), ('b', 372, 104, 4, -1), ('b', 454, 112, 14, 1), ('c', 196, 292, -12, -1), ('c', 278, 286, 2, 1), ('d', 506, 288, 5, 1)]
NEW = ('d', 424, 292, -4, -1)                                      # the other foot of the fourth hen
WRONG, RIGHT = len(PRINTS) + len(TOES), len(PRINTS) * len(TOES)
assert (len(PRINTS), WRONG, RIGHT) == (7, 12, 35) and divmod(WRONG, 5) == (2, 2)
HENS = [('brown', 2), ('white', 2), ('grey', 2), ('brown', 1)]
assert sum(feet for _, feet in HENS) == len(PRINTS)
HOME = 5

TEXT = {
    'en': dict(one='One large print of a foot in wet sand, with three toes in front and two behind', seven='Seven prints with the same toes in the wet sand', twelve='The seven prints with a grain on each toe of the first two and on two toes of the third',
               rings='A rope lies round three pairs of prints, and the seventh print has no rope', full='A grain lies on each toe of the seven prints', hens='Four hens in the yard, and the last of them stands on one leg; Rufus stands beside them with a bag',
               new='The seven prints with a grain on each toe, and an eighth print without grains', home='Five open hands on a table, two and two beside each other, and one alone'),
    'vi': dict(one='Một dấu chân to trên cát ướt, ba ngón phía trước, hai ngón phía sau', seven='Bảy dấu chân giống nhau trên cát ướt', twelve='Bảy dấu chân; hai dấu đầu có hạt ngô trên mọi ngón, dấu thứ ba chỉ có hai hạt',
               rings='Dây thừng quây quanh ba đôi dấu chân, dấu thứ bảy không có dây', full='Bảy dấu chân, trên ngón nào cũng có một hạt ngô', hens='Bốn con gà ngoài sân, con cuối cùng đứng một chân; chú Rufus đứng bên cạnh, tay cầm túi',
               new='Bảy dấu chân đầy hạt ngô và một dấu chân thứ tám chưa có hạt nào', home='Năm bàn tay xòe trên bàn, hai bàn tay một đôi, một bàn tay đứng riêng'),
}


def grain(x, y, k=1.0):
    return f'<path d="M0 -11 Q11 -4 8 6 Q0 13 -8 6 Q-11 -4 0 -11 Z" fill="#ffd23c" stroke="#7a4a00" stroke-width="2" transform="translate({x:.1f} {y:.1f}) scale({k})"/>'


def prints(s, grains=0, more=()):
    """The seven prints, with so many grains on their toes, from the first toe of the first print."""
    sand(s)
    left, lying = grains, 0
    for _, x, y, turn, side in [*PRINTS, *more]:
        s.add(footprint(x, y, 1, turn, side))
        for a, b in toes(x, y, 1, turn, side)[:left]:
            s.add(grain(a, b))
            lying += 1
        left = max(0, left - 5)
    assert lying == grains


def draw(lang, t, num):
    # 1: one print
    s = Sheet(700, 330)
    sand(s)
    s.add(footprint(350, 200, 3.1))
    s.save('01', lang, t['one'])

    # 2, 3: seven prints, and twelve grains
    for name, grains, words in (('02', 0, 'seven'), ('03', WRONG, 'twelve')):
        s = Sheet(700, 380)
        prints(s, grains)
        s.save(name, lang, t[words])

    # 4: two and two
    s = Sheet(700, 380)
    prints(s)
    for name in 'abc':
        two = [p for p in PRINTS if p[0] == name]
        assert len(two) == 2
        rope_ring(s, sum(p[1] for p in two) / 2, sum(p[2] for p in two) / 2 - 4, 98, 78)
    s.save('04', lang, t['rings'])

    # 5: a grain for each toe
    s = Sheet(700, 380)
    prints(s, RIGHT)
    s.save('05', lang, t['full'])

    # 6: the hens
    s = Sheet(700, 400)
    yard(s, 220)
    s.add(guest('rufus', 622, 380, 1.45, -1, -30))
    hx, hy = hand('rufus', 622, 380, 1.45, -1, -30)
    s.add(f'<path d="M{hx - 24} {hy + 8} Q{hx - 40} {hy + 66} {hx - 20} {hy + 70} H{hx + 20} Q{hx + 40} {hy + 66} {hx + 24} {hy + 8} Q{hx} {hy - 8} {hx - 24} {hy + 8} Z" fill="#d9bd86" stroke="{INK}" stroke-width="2.4"/>', grain(hx, hy + 44, 1.5))
    for (colour, feet), x in zip(HENS, (66, 196, 326, 456), strict=True):
        bird = hen(x, 366, 1.18, 1, colour)
        if feet == 1:
            legs = 'M-5 -13 V0 m-5 0 h12 M10 -13 V0 m-5 0 h12'
            assert legs in bird
            bird = bird.replace(legs, 'M3 -13 V0 m-6 0 h14')
        s.add(bird)
    s.save('06', lang, t['hens'])

    # 7: one print more
    s = Sheet(700, 380)
    prints(s, RIGHT, [NEW])
    s.save('07', lang, t['new'])

    # 8: at home
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#d6e3cf')
    s.rect(9, 9, 682, 232, 'none', '#fff', 3, r=10)
    for i in range(HOME):
        x = 76 + 126 * i + 24 * (i // 2)
        s.add(open_hand(x, 128, .98, (-5, 5)[i % 2], (-1, 1)[i % 2], ('#f0cba8', '#c98f63', '#f6d9bf')[i // 2], ('#2f6f8f', '#d9a41c', '#8b3a68')[i // 2]))
    s.save('08', lang, t['home'])


if __name__ == '__main__':
    both(draw, TEXT)
