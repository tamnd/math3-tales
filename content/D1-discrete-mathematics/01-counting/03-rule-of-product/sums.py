"""Every number of D1 1.3 that a reader can check. An outfit is a pair (coat, head)."""
from itertools import product
from math import prod

COATS, HATS = ('red', 'blue', 'hooded'), ('cap', 'straw', 'fur', 'tall')
assert len(COATS) + len(HATS) == 7
pairs = list(product(COATS, HATS))
assert len(pairs) == 3 * 4 == 4 + 4 + 4 == 12
possible = [p for p in pairs if p != ('hooded', 'tall')]
assert len(possible) == 11
night = [*possible, ('hooded', 'hood only')]
options = {c: [h for k, h in night if k == c] for c in COATS}
assert [len(v) for v in options.values()] == [4, 4, 4] and len(set(night)) == 12
assert options['hooded'] != options['red']                   # other hats, but as many of them

hours = [(h - 1) % 12 + 1 for h in range(18, 30)]            # from six in the evening to five in the morning
assert hours == [6, 7, 8, 9, 10, 11, 12, 1, 2, 3, 4, 5]
card = dict(zip(hours, pairs, strict=True))
assert card[6] == ('red', 'cap') and card[10] == ('blue', 'cap') and card[1] == ('blue', 'tall') and card[5] == ('hooded', 'tall')
assert hours[7] == 1 and 6 + 7 - 12 == 1                     # with seven things there is nothing left at one o'clock
assert all(hours.index(h) == 4 * COATS.index(c) + HATS.index(k) for h, (c, k) in card.items())
assert 3 * 4 * 2 == 24

digits = [n for n in range(1000, 10000) if len(set(str(n))) == 4]
assert len(digits) == 9 * 9 * 8 * 7 == 4536                  # puzzle 2
assert 5 + 5 + 4 == 14                                       # puzzle 3, with a bare head for the red and the blue coat
assert 4 * 3 * 2 == 24 and 6 * 4 * 3 == 72                   # puzzle 1: soups, dishes, puddings

divisors = [d for d in range(1, 361) if 360 % d == 0]        # postcard: 360 = 2^3 * 3^2 * 5
assert len(divisors) == 4 * 3 * 2 == 24 and 2**3 * 3**2 * 5 == 360

LOOKS = {}                                                   # the play: the largest product for a number of things of four kinds
for n in range(4, 13):
    LOOKS[n] = max(prod(p) for p in product(range(1, 10), repeat=4) if sum(p) == n)
assert (LOOKS[8], LOOKS[9], LOOKS[10], LOOKS[12]) == (16, 24, 36, 81)
assert max(prod(p) for p in product(range(1, 8), repeat=2) if sum(p) == 7) == 12

assert [7**k for k in range(1, 6)] == [7, 49, 343, 2401, 16807] and sum(7**k for k in range(1, 6)) == 19607 == 7 * 2801
assert 2801 + 5602 + 11204 == 19607 and 5602 == 2 * 2801 and 11204 == 4 * 2801                # card: the papyrus of Ahmes
assert 10**14 == 100_000_000_000_000                         # card: ten sonnets of fourteen lines
