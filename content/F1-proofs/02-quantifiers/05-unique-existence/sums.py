"""Every number and every claim of F1 2.5 that a reader can check. The table of the locks is the one of tale 2.3."""
from itertools import product

LOCKS = ('.3. .3. 23. 2.4 ..4 2.1 2.. 3.2 23. .12 .3. 5.. 2.4 5.. .3. 2.. ..4 2.4 2.4 2.. 3.. 23. 2.4 5.5 ..4 2.4 ..3 2.4 23. 2.. '
         '2.. 2.. 2.. .34 ..4 2.4 .34 32. 2.. .3. ..2 .3. 23. .2. 2.. 14. 23. ..4 13. ..4 1.. .34 .34 ..4 .55 ..4 2.. 2.. 23. .3.').split()
KEYS = [''.join(k) for k in product('12345', repeat=3)]
GATE = '413'


def fits(key, lock):
    return all(w in ('.', t) for t, w in zip(key, lock, strict=True))


def number(lock):
    return sum(fits(k, lock) for k in KEYS)


assert len(KEYS) == 125 and 125-40 == 85
assert number(GATE) == 1 and GATE not in LOCKS and not any(all(w != '.' for w in x) for x in LOCKS)     # no door asks for all three teeth
assert (number(LOCKS[7-1]), number(LOCKS[1-1]), number(LOCKS[4-1])) == (25, 25, 5) and LOCKS[4-1] == '2.4'
assert sum(fits(k, LOCKS[0]) and fits(k, LOCKS[6]) for k in KEYS) == 5                                   # puzzle 2

for lock in product('12345', repeat=3):                          # a lock that asks for three heights: two keys that open are equal
    good = [k for k in KEYS if fits(k, lock)]
    assert all(a == b for a in good for b in good) and len(good) == 1
assert fits('214', '2..') and fits('252', '2..')                 # figure 2, below: two different keys for door 7

assert {number(''.join(x)) for x in product('.123456', repeat=3)} == {0, 1, 5, 25, 125}                  # the play: 6 is a tooth that no key has

R = range(-50, 51)                                               # the sums, tested on the whole numbers from -50 to 50
assert [x for x in R if 2*x+1 == 7] == [3] and [x for x in R if x*x == 4] == [-2, 2] and not [x for x in R if x*x == -1]
assert [x for x in R if 3*x+2 == 14] == [4] and [n for n in range(200) if n*n == n] == [0, 1]
assert [p for p in range(2, 500, 2) if all(p % d for d in range(2, p))] == [2]
assert [n for n in range(200) if n*n <= n] == [0, 1]             # puzzle 3
