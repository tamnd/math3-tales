"""Every number and every claim of F1 2.6 that a reader can check. The table of the locks is the one of tale 2.3."""
from itertools import combinations, product

LOCKS = ('.3. .3. 23. 2.4 ..4 2.1 2.. 3.2 23. .12 .3. 5.. 2.4 5.. .3. 2.. ..4 2.4 2.4 2.. 3.. 23. 2.4 5.5 ..4 2.4 ..3 2.4 23. 2.. '
         '2.. 2.. 2.. .34 ..4 2.4 .34 32. 2.. .3. ..2 .3. 23. .2. 2.. 14. 23. ..4 13. ..4 1.. .34 .34 ..4 .55 ..4 2.. 2.. 23. .3.').split()
KEYS = [''.join(k) for k in product('12345', repeat=3)]
RING, SEVEN = ('234', '221', '322', '512', '143', '555', '131'), (4, 6, 10, 38, 46, 49, 55)


def fits(key, door):
    return all(w in ('.', t) for t, w in zip(key, LOCKS[door-1], strict=True))


def wins(rule):
    """The third paper: the rule names a door for every key, and the key does not open it."""
    return all(not fits(k, rule(k)) for k in KEYS)


assert len(LOCKS) == 60 and len(KEYS) == 125 and all(any(fits(k, d) for k in KEYS) for d in range(1, 61))      # first paper
assert not any(all(fits(k, d) for d in range(1, 61)) for k in KEYS)                                          # second paper: always No
assert wins(lambda k: 12 if k[0] == '2' else 7) and wins(lambda k: 7 if k[0] == '5' else 12)                 # Oliver's rule, puzzle 2
assert not wins(lambda k: 7) and not wins(lambda k: 12)                                                      # one door alone is no rule
assert [7 if k[0] != '2' else 12 for k in ('314', '222', '511', '234')] == [7, 12, 7, 12]                    # the four slips of the tale
assert LOCKS[7-1] == '2..' and LOCKS[12-1] == '5..' and fits('131', 60)                                      # the crooked key hangs on hook 60
assert 125*5/11 < 60 and 30+125*5/11 > 85                 # eleven slips from half past twelve: ready near half past one

assert all(any(fits(k, d) for k in RING) for d in range(1, 61))                                              # figure 4: no column is empty
assert [sum(fits(k, d) for d in range(1, 61)) for k in RING][0] == 45 and RING[0] == '234'
assert [LOCKS[d-1] for d in SEVEN] == ['2.4', '2.1', '.12', '32.', '14.', '13.', '.55']                      # puzzle 3
assert not any(fits(k, a) and fits(k, b) for a, b in combinations(SEVEN, 2) for k in KEYS)
assert all(sum(fits(k, d) for k in RING) == 1 for d in SEVEN)                                                # one dot in each blue column
assert all(any(p != q and '.' not in (p, q) for p, q in zip(LOCKS[a-1], LOCKS[b-1], strict=True)) for a, b in combinations(SEVEN, 2))

for table in product((False, True), repeat=9):                   # not (exists k, all d) is the same as (all k, exists d, not), on every table 3 by 3
    rows = [table[i:i+3] for i in (0, 3, 6)]
    assert (not any(all(r) for r in rows)) == all(any(not x for x in r) for r in rows)

N = range(200)                                                   # puzzle 1, tested on the numbers below 200
assert all(2*n+2 > n and (2*n+2) % 2 == 0 for n in N) and all(1*n == n for n in N) and all(m+11 != 10 for m in N)
