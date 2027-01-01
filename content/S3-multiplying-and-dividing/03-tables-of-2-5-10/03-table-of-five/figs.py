"""The pictures of S3 3.3: seven prints with five toes each, pebbles beside them, grains on the toes, and four hens.

PRINTS holds the place of each print in the sand. Two prints with the same letter belong to one hen, and the grains lie on the tips that store.toes returns.
"""
import sys
from pathlib import Path

from landing import rope_ring
from market import HENS as COLOURS
from market import INK, guest, hand, hen, yard
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from store import TOES, footprint, open_hand, sand, toes  # noqa: E402

PRINTS = [('a', 102, 112, -6, -1), ('a', 184, 108, 8, 1), ('b', 372, 104, 4, -1), ('b', 454, 112, 14, 1), ('c', 196, 292, -12, -1), ('c', 278, 286, 2, 1), ('d', 506, 288, 5, 1)]
LEGS = 'M-5 -13 V0 m-5 0 h12 M10 -13 V0 m-5 0 h12'                  # the legs in the drawing of market.hen
PEBBLES = [(50, 146), (236, 142), (322, 142), (508, 142), (142, 308), (136, 272), (330, 314), (560, 316)]      # Oliver's pebbles; the left foot of the hen c has two
RIGHT = len(PRINTS) * len(TOES)
WRONG = len(PEBBLES) * len(TOES)
assert (len(PRINTS), RIGHT, WRONG) == (7, 35, 40)
HENS = [('brown', 2), ('white', 2), ('grey', 2), ('black', 1)]
assert sum(feet for _, feet in HENS) == len(PRINTS)
HOME = 5

TEXT = {
    'en': dict(one='One large print of a foot in wet sand, with three toes in front and two behind', seven='Seven prints with the same toes in the wet sand', twice='The seven prints with pebbles beside them; one print has two pebbles',
               rings='A rope lies round three pairs of prints, and the seventh print has no rope', full='A grain lies on each toe of the seven prints, and an open hand still holds five grains', hens='Four hens in the yard, and the last of them stands on one leg; Rufus stands beside them with a bag',
               new='The fourth hen puts down her other foot; her old print has five grains, the new one has none, and the hen beside her has ten grains', home='Five open hands on a table, two and two beside each other, and one alone'),
    'vi': dict(one='Một dấu chân to trên cát ướt, ba ngón phía trước, hai ngón phía sau', seven='Bảy dấu chân giống nhau trên cát ướt', twice='Bảy dấu chân, bên cạnh có các hòn sỏi; một dấu chân có hai hòn',
               rings='Dây thừng quây quanh ba đôi dấu chân, dấu thứ bảy không có dây', full='Bảy dấu chân, trên ngón nào cũng có một hạt ngô; một bàn tay xòe còn năm hạt', hens='Bốn con gà ngoài sân, con cuối cùng đứng một chân; chú Rufus đứng bên cạnh, tay cầm túi',
               new='Con gà thứ tư đặt nốt chân kia xuống; dấu cũ có năm hạt ngô, dấu mới chưa có hạt nào, con gà bên cạnh có mười hạt', home='Năm bàn tay xòe trên bàn, hai bàn tay một đôi, một bàn tay đứng riêng'),
}


def grain(x, y, k=1.0):
    return f'<path d="M0 -11 Q11 -4 8 6 Q0 13 -8 6 Q-11 -4 0 -11 Z" fill="#ffd23c" stroke="#7a4a00" stroke-width="2" transform="translate({x:.1f} {y:.1f}) scale({k})"/>'


def bird_of(x, y, k, colour):
    """market.hen in one of its colours, or the black hen."""
    return hen(x, y, k, 1, colour) if colour != 'black' else hen(x, y, k, 1, 'brown').replace(COLOURS['brown'], '#57504d')


def pebble(x, y):
    return (f'<g transform="translate({x} {y})"><path d="M-13 4 Q-14 -9 0 -10 Q14 -9 13 3 Q10 10 -1 10 Q-11 10 -13 4 Z" fill="#8a9297" stroke="{INK}" stroke-width="2"/>'
            '<path d="M-6 -3 Q-2 -6 4 -5" fill="none" stroke="#dfe4e6" stroke-width="2.4" stroke-linecap="round"/></g>')


def flat_print(s, x, y, side, grains, k=1.0):
    """A print under the foot of a hen that one sees from the side: it is as wide as store.footprint and half as deep."""
    s.add(f'<g transform="translate({x} {y}) scale(1 .55)">{footprint(0, 0, k, 0, side)}</g>')
    for a, b in toes(0, 0, k, 0, side)[:grains]:
        s.add(grain(x + a, y + .55 * b, .9))


def prints(s, grains=0):
    """The seven prints, with so many grains on their toes, from the first toe of the first print."""
    sand(s)
    left, lying = grains, 0
    for _, x, y, turn, side in PRINTS:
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

    # 2, 3: seven prints, and the pebbles
    for name, stones, words in (('02', (), 'seven'), ('03', PEBBLES, 'twice')):
        s = Sheet(700, 380)
        prints(s)
        for x, y in stones:
            s.add(pebble(x, y))
        s.save(name, lang, t[words])

    # 4: two and two
    s = Sheet(700, 380)
    prints(s)
    for name in 'abc':
        two = [p for p in PRINTS if p[0] == name]
        assert len(two) == 2
        rope_ring(s, sum(p[1] for p in two) / 2, sum(p[2] for p in two) / 2 - 4, 98, 78)
    s.save('04', lang, t['rings'])

    # 5: a grain for each toe, and what is left in the hand of Rufus
    s = Sheet(700, 380)
    prints(s, RIGHT)
    s.add(open_hand(622, 208, 1.1, -8, -1, '#eabf98', '#7fb0cf'))
    left = [(604, 194), (636, 192), (620, 212), (606, 232), (638, 230)]
    assert len(left) == WRONG - RIGHT
    for x, y in left:
        s.add(grain(x, y, .9))
    s.save('05', lang, t['full'])

    # 6: the hens
    s = Sheet(700, 400)
    yard(s, 220)
    s.add(guest('rufus', 622, 380, 1.45, -1, -30))
    hx, hy = hand('rufus', 622, 380, 1.45, -1, -30)
    s.add(f'<path d="M{hx - 24} {hy + 8} Q{hx - 40} {hy + 66} {hx - 20} {hy + 70} H{hx + 20} Q{hx + 40} {hy + 66} {hx + 24} {hy + 8} Q{hx} {hy - 8} {hx - 24} {hy + 8} Z" fill="#d9bd86" stroke="{INK}" stroke-width="2.4"/>', grain(hx, hy + 44, 1.5))
    for (colour, feet), x in zip(HENS, (66, 196, 326, 456), strict=True):
        bird = bird_of(x, 366, 1.18, colour)
        if feet == 1:
            assert LEGS in bird
            bird = bird.replace(LEGS, 'M3 -13 V0 m-6 0 h14')
        s.add(bird)
    s.save('06', lang, t['hens'])

    # 7: the other foot of the fourth hen
    s = Sheet(700, 400)
    sand(s)
    for x, name, grains in ((190, 'grey', (5, 5)), (500, 'black', (0, 5))):
        bird = bird_of(x, 300, 2.7, name)
        assert LEGS in bird
        s.add(bird.replace(LEGS, 'M-16 -13 V3 M16 -13 V3'))
        for foot, side, n in zip((x - 43, x + 43), (-1, 1), grains, strict=True):
            flat_print(s, foot, 310, side, n)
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
