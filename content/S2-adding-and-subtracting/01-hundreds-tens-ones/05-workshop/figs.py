"""The pictures of the workshop of S2 Chapter 1: the table of the play, the nine sliding cards, the plates of the game, and the puzzles.

The numbers of the puzzles are data. The chances of the game are counted here over all draws from the ten slips.
"""
import sys
from functools import cache
from pathlib import Path

from lane import CREAM, GOLD, INK, TRAY, cart, euclid_asleep, heap, heap_width, rod, table, table_width
from lane import lane as street
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from door import card, cloth, label, plate, slip, yard  # noqa: E402

PLAY = (2, 4, 9)                                          # 249, and one more rod comes
CHOICE = (240, 250, 2410)
TABLES = dict(a=(4, 1, 7), b=(2, 3, 0), c=(5, 0, 8))
HEAP, SLIPS = (2, 0, 4), (24, 204, 240)
UNTIED = (1, 2, 13)
TAKEN = (600, 20, 7)
assert PLAY[0] * 100 + PLAY[1] * 10 + PLAY[2] + 1 == 250 in CHOICE
assert UNTIED[0] * 100 + UNTIED[1] * 10 + UNTIED[2] == 133 and sum(TAKEN) == 627 and HEAP[0] * 100 + HEAP[2] == 204 in SLIPS
assert [int(''.join(map(str, d))) for d in TABLES.values()] == [417, 230, 508]
CARDS = [[d * p for d in (1, 2, 3)] for p in (100, 10, 1)]
assert len({a + b + c for a in (0, *CARDS[0]) for b in (0, *CARDS[1]) for c in (0, *CARDS[2])} - {0}) == 63


@cache
def chances(free, clever):
    """How likely each number is in the game, as a dict. A 0 never goes into the blue tray. clever: the place that gives the most on average, or any place."""
    if not free:
        return {0: 1.0}
    out, digits = {}, range(1, 10) if free == (100,) else range(10)
    for d in digits:
        places = [p for p in free if d or p != 100]
        rest = {p: chances(tuple(q for q in free if q != p), clever) for p in places}
        if clever:
            places = [max(places, key=lambda p: d * p + sum(n * w for n, w in rest[p].items()))]       # noqa: B023
        for p in places:
            for n, w in rest[p].items():
                out[n + d * p] = out.get(n + d * p, 0) + w / len(digits) / len(places)
    return out


def place(d, free):
    """Where a player who thinks puts the digit d."""
    return max((p for p in free if d or p != 100), key=lambda p: d * p + sum(n * w for n, w in chances(tuple(q for q in free if q != p), True).items()))


def game(clever_first):
    """How often the player who thinks has the greater number, and how often both are the same: ten slips, one each in turn, and no slip goes back before the end."""
    states = {(tuple(range(10)), ((100, 10, 1), 0), ((100, 10, 1), 0)): 1.0}        # the slips in the bowl; free plates and number of the one who thinks, and of the other
    for turn in range(6):
        after = {}
        for (bowl, *players), w in states.items():
            who = turn % 2 if clever_first else 1 - turn % 2
            free, number = players[who]
            slips = [d for d in bowl if d] if free == (100,) else bowl              # there a 0 is folded up again
            for d in slips:
                spots = [place(d, free)] if who == 0 else [p for p in free if d or p != 100]
                for p in spots:
                    new = list(players)
                    new[who] = (tuple(q for q in free if q != p), number + d * p)
                    key = (tuple(q for q in bowl if q != d), *new)
                    after[key] = after.get(key, 0) + w / len(slips) / len(spots)
        states = after
    return tuple(sum(w for (_, a, b), w in states.items() if test(a[1], b[1])) for test in (lambda m, n: m > n, lambda m, n: m == n))


BEST = [max((p for p in (100, 10, 1) if d or p != 100), key=lambda p: d * p + sum(n * w for n, w in chances(tuple(q for q in (100, 10, 1) if q != p), True).items())) for d in range(10)]       # noqa: B023
assert BEST == [1] * 4 + [10] * 3 + [100] * 3              # the rule for the first slip
for start in (True, False):
    won, same = game(start)
    assert .68 < won < .72 and same == 0                   # seven rounds of ten, and never a draw

TEXT = {
    'en': dict(play='The counting table with two big bundles, four bundles and nine rods. A tenth rod lies in front of the full plain tray, and three slips say 240, 250 and 2410', cards='Nine paper cards: 100, 200 and 300 are long, 10, 20 and 30 are shorter, and 1, 2 and 3 are short',
               game='Two rows of three plates. In the upper row only the middle plate has a digit, a 4. In the lower row there is a 6 on the left and a 1 on the right. The slip 8 has just come out of the bowl', tables='Three tables a, b and c with different things in the trays',
               heap='Two big bundles and four loose rods, and under them three slips: 24, 204 and 240', untied='One big bundle, two red bundles and many loose rods', four='a is the slip 320. b is the cards 300 and 20. c is three big bundles and two bundles. d is three big bundles and two loose rods',
               taken='The cards 600 and 7 lie over each other. Another card with two fields lies beside them. Its first digit is 2, and the cat sleeps on the other half',
               cart='Evening. On the counting table each groove is full. Beside it stands a grey donkey with an empty cart'),
    'vi': dict(play='Bàn đếm que có hai bó to, bốn bó và chín que lẻ. Que thứ mười nằm trước khay gỗ đã đầy, bên dưới có ba tờ giấy ghi 240, 250 và 2410', cards='Chín tấm thẻ giấy: 100, 200, 300 thì dài, 10, 20, 30 ngắn hơn, còn 1, 2, 3 ngắn nhất',
               game='Hai dãy, mỗi dãy ba cái đĩa. Dãy trên chỉ đĩa giữa có số 4. Dãy dưới có số 6 ở đĩa trái và số 1 ở đĩa phải. Tờ giấy số 8 vừa được bốc ra khỏi bát', tables='Ba cái bàn a, b, c, mỗi bàn đựng que một kiểu',
               heap='Hai bó to và bốn que lẻ, bên dưới là ba tờ giấy: 24, 204 và 240', untied='Một bó to, hai bó đỏ và nhiều que lẻ', four='a là tờ giấy ghi 320. b là hai thẻ 300 và 20. c là ba bó to với hai bó đỏ. d là ba bó to với hai que lẻ',
               taken='Thẻ 600 và thẻ 7 nằm chồng lên nhau. Bên cạnh có một thẻ hai ô, chữ số đầu là 2, mèo Euclid ngủ đè lên nửa còn lại',
               cart='Trời chập tối. Trên bàn đếm que, rãnh nào cũng đầy. Bên cạnh là con lừa xám với chiếc xe trống'),
}


def bowl(x, y, k=1.0):
    """A bowl full of folded slips."""
    notes = ''.join(f'<rect x="{a}" y="{b}" width="30" height="20" rx="2" transform="rotate({r} {a + 15} {b + 10})" fill="{CREAM}"/>' for a, b, r in ((-46, -70, -14), (-18, -80, 9), (12, -74, -8), (-30, -62, 20), (0, -62, 4)))
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round">{notes}<path d="M-62 -52 H62 Q58 0 22 0 H-22 Q-58 0 -62 -52 Z" fill="#8fb4cf"/></g>'


def draw(lang, t, num):
    # 1: the play
    s = Sheet(700, 570)
    yard(s)
    top = table(s, 22, 32, .94, *PLAY)
    x, y = top.edge('plain')
    s.add(f'<ellipse cx="{x:.0f}" cy="{top.bottom - 52:.0f}" rx="74" ry="27" fill="#fff6df" stroke="{GOLD}" stroke-width="5"/>', rod(x - 56, top.bottom - 52, .94, 90))
    for x, n in zip((150, 350, 550), CHOICE, strict=True):
        s.add(slip(x, 520, str(n), .96, 0, 150))
    s.save('01', lang, t['play'])

    # 2: nine cards
    s = Sheet(700, 400)
    cloth(s)
    for right, row, k in zip((268, 478, 610), CARDS, (1.1, 1.1, 1.1), strict=True):
        for y, value in zip((132, 250, 368), row, strict=True):
            s.add(card(right, y, value, k))
    s.save('02', lang, t['cards'])

    # 3: the game
    s = Sheet(700, 470)
    cloth(s)
    for y, digits in ((130, (None, 4, None)), (340, (6, None, 1))):
        for x, name, digit in zip((120, 290, 460), TRAY, digits, strict=True):
            s.add(plate(x, y, name, .8))
            if digit is not None:
                s.add(slip(x, y, str(digit), .84, 0, 76))
    s.add(slip(612, 130, '8', 1, 7, 84), bowl(612, 388, .95))
    s.save('03', lang, t['game'])

    # 4: three tables
    s = Sheet(700, 800)
    yard(s)
    for y, (name, things) in zip((16, 278, 540), TABLES.items(), strict=True):
        s.text(66, y + 120, name, size=36, bold=True)
        table(s, 124, y, .7, *things, legs=12)
        assert 124 + table_width(k=.7) < 690
    s.save('04', lang, t['tables'])

    # 5: which slip?
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#fbf3e2')
    wide = heap_width(*HEAP)
    s.add(heap((700 - wide) / 2, 170, *HEAP))
    for x, n in zip((150, 350, 550), SLIPS, strict=True):
        s.add(slip(x, 264, str(n), 1.05))
    s.save('05', lang, t['heap'])

    # 6: not everything is tied
    s = Sheet(700, 210)
    s.rect(0, 0, 700, 210, '#fbf3e2')
    wide = heap_width(*UNTIED, .98)
    assert wide < 680
    s.add(heap((700 - wide) / 2, 168, *UNTIED, .98))
    s.save('06', lang, t['untied'])

    # 7: which one is different?
    s = Sheet(700, 470)
    s.rect(0, 0, 700, 470, '#fbf3e2')
    s.line(350, 20, 350, 450, '#c9b68c', 3, '4 9')
    s.line(20, 235, 680, 235, '#c9b68c', 3, '4 9')
    for x, y, name in ((34, 50, 'a'), (384, 50, 'b'), (34, 282, 'c'), (384, 282, 'd')):
        s.text(x, y, name, size=32, bold=True)
    s.add(slip(184, 128, '320', 1.5), label(620, 176, 320, 1.15))
    for x, things in ((175, (3, 2, 0)), (525, (3, 0, 2))):
        k = .55
        s.add(heap(x - heap_width(*things, k) / 2, 400, *things, k))
    s.save('07', lang, t['four'])

    # 8: the cat has taken a card
    s = Sheet(700, 290)
    yard(s)
    s.add(label(330, 236, TAKEN[0] + TAKEN[2], 1.45), card(600, 236, TAKEN[1], 1.45), euclid_asleep(560, 168, 1.72))
    s.save('08', lang, t['taken'])

    # 9: who is at the corner?
    s = Sheet(700, 340)
    street(s, 120)
    table(s, 14, 128, .42, 9, 9, 9, legs=20)
    s.add(cart(440, 306, .6), '<rect width="700" height="340" fill="#27365c" fill-opacity=".28"/>')
    s.save('09', lang, t['cart'])


both(draw, TEXT)
