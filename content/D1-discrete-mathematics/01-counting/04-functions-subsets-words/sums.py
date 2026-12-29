"""Every number of D1 1.4 that a reader can check. A handful is a set of nails, and the list of the afternoon is made by doubling."""
from datetime import date, timedelta
from itertools import permutations, product
from math import comb

NAILS = ('long', 'tack', 'bent', 'rusty', 'brass', 'square', 'headless', 'ring', 'twisted', 'fat')
assert len(set(NAILS)) == 10

tries = len(list(product(range(10), repeat=3)))              # the lock: 000 to 999, one number in each second
assert tries == 10**3 == 1000 and divmod(tries, 60) == (16, 40) and 3**10 == 59049

# the morning: from nine to twelve, 20 seconds for each line
lines = 3 * 3600 // 20
assert lines == 540
ones, twos, threes = (list(permutations(range(10), k)) for k in (1, 2, 3))
written = (ones + twos + threes)[:lines]
assert (len(ones), len(twos), len(threes)) == (10, 90, 720) and lines - 100 == 440
assert len({frozenset(p) for p in twos}) == 45 and all(sum(set(q) == set(p) for q in threes) == 6 for p in threes[:20])
assert len({frozenset(p) for p in written}) == 171 == 10 + 45 + 116

# the afternoon: each new nail doubles the list
the_list = [frozenset()]
sizes = []
for nail in NAILS:
    the_list += [old | {nail} for old in the_list]
    sizes.append(len(the_list))
assert sizes == [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024] and len(set(the_list)) == 2**10 == sum(comb(10, k) for k in range(11))
start, ten_to_five, supper = 14 * 3600, 14 * 3600 + 512 * 20, 18 * 3600
assert divmod(ten_to_five - 16 * 3600, 60) == (50, 40)       # nine nails are done at ten to five
done = (supper - start) // 20
assert done == 720 and 1024 - done == 304 and 1024 / 32 == 32 and done / 32 == 22.5
end = start + 1024 * 20
assert divmod(end - 19 * 3600, 60) == (41, 20)               # the last line would come at 19:41
assert sum(sizes[:9]) == 1022 and 512 == 1 + sum(2**k for k in range(9))

shelf = frozenset(('long', 'brass', 'twisted', 'fat'))       # what Brennisk takes for the shelf
assert the_list.index(shelf) + 1 == 786 > done
assert [n in shelf for n in NAILS] == [True, False, False, False, True, False, False, False, True, True]

both = 2**20
assert both == 1024 * 1024 == 1_048_576
days = both * 20 / 86400
assert 242 < days < 243 and date(2026, 8, 6) + timedelta(days=int(days)) == date(2027, 4, 5)       # from August to April

assert 6**4 == 1296 and 6**3 == 216                          # puzzle 1
assert 2**9 == 512 and 1024 - 1 - 10 == 1013                 # puzzle 2
assert 3**6 == 729 != 6**3                                   # puzzle 3: six letters, three boxes

CARDS = [[n for n in range(32) if n >> k & 1] for k in range(5)]                                   # the play and the experiment
assert all(len(c) == 16 for c in CARDS) and [min(c) for c in CARDS] == [1, 2, 4, 8, 16]
assert len({tuple(n in c for c in CARDS) for n in range(32)}) == 32
assert [n in c for c in CARDS for n in (19,)] == [True, True, False, False, True] and 1 + 2 + 16 == 19
assert sum(2**k for k in range(10)) == 1023                  # ten fingers

assert 2**6 == 64 == 1 + 63                                  # card: Braille
toppings = sum(comb(11, k) for k in range(6))                # card: a pizza with up to five of eleven toppings
assert toppings == 1024 and toppings**2 == 1_048_576 and comb(1024, 2) + 1024 == 524_800
