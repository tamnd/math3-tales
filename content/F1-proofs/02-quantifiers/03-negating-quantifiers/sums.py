"""The 60 locks of the town and every number of F1 2.3 that a reader can check. The later tales of the chapter copy the table."""
from itertools import product

# What each lock wants: three places, heights 1 to 5, and a dot where the lock does not mind. Doors 1 to 60.
LOCKS = ('.3. .3. 23. 2.4 ..4 2.1 2.. 3.2 23. .12 .3. 5.. 2.4 5.. .3. 2.. ..4 2.4 2.4 2.. 3.. 23. 2.4 5.5 ..4 2.4 ..3 2.4 23. 2.. '
         '2.. 2.. 2.. .34 ..4 2.4 .34 32. 2.. .3. ..2 .3. 23. .2. 2.. 14. 23. ..4 13. ..4 1.. .34 .34 ..4 .55 ..4 2.. 2.. 23. .3.').split()
KEYS = [''.join(k) for k in product('12345', repeat=3)]


def opens(key, lock):
    return all(w in ('.', t) for t, w in zip(key, lock, strict=True))


assert len(LOCKS) == 60 and len(KEYS) == 125
PEDLAR = '234'
good = [d for d in range(1, 61) if opens(PEDLAR, LOCKS[d-1])]
bad = [d for d in range(1, 61) if d not in good]
assert len(good) == 45 and bad == [6, 8, 10, 12, 14, 21, 24, 27, 38, 41, 44, 46, 49, 51, 55]
SHOWN = [1, 2, 3, 4, 5, 7, 9, 11, 13, 15, 16, 17, 18, 19, 20, 22, 23, 25, 26]
assert len(SHOWN) == 19 and set(SHOWN) <= set(good)          # the pedlar has shown nineteen doors, and all of them open
assert set(range(1, 27))-set(SHOWN) == {6, 8, 10, 12, 14, 21, 24}
assert LOCKS[12-1] == '5..' and LOCKS[7-1] == '2..'
assert max(sum(opens(k, w) for w in LOCKS) for k in KEYS) == 45      # no key opens more, so no key opens every door
assert sum(sum(opens(k, w) for w in LOCKS) == 45 for k in KEYS) == 1
assert len(good)+1 == 46                                     # puzzle 3: in the worst case the 46th door catches him

# "Every" and "none" can both be false; "every" and "some door not" never are, and never are both true.
for row in product((0, 1), repeat=5):
    assert (not all(row)) == any(not r for r in row) and (not any(row)) == all(not r for r in row)
    assert not (all(row) and not any(row))
assert any(not all(r) and any(r) for r in product((0, 1), repeat=5))


def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**.5)+1))


assert [n for n in range(3, 20, 2) if prime(n)] == [3, 5, 7, 11, 13, 17, 19] and 9 == 3*3     # the odd numbers
assert next(n for n in range(3, 100, 2) if not prime(n)) == 9
P = [n for n in range(2, 20001) if prime(n)]; S = set(P)     # the postcard: Goldbach, for the even numbers up to 20 000
assert all(any(n-p in S for p in P) for n in range(4, 20001, 2))

# the play: five doors, the last two are blue. Which sentence is on exactly when the boast is off?
rows = list(product((0, 1), repeat=5))
S1 = [lambda r: not any(r), lambda r: not all(r), lambda r: any(r), lambda r: sum(r) == 1]
assert [all(f(r) == (not all(r)) for r in rows) for f in S1] == [False, True, False, False]
S2 = [lambda r: not all(r), lambda r: all(r), lambda r: not any(r), lambda r: r[0] == 0]
assert [all(f(r) == (not any(r)) for r in rows) for f in S2] == [False, False, True, False]
S3 = [lambda r: not all(r[3:]), lambda r: not any(r[:3]), lambda r: not all(r[:3]), lambda r: all(r[3:])]
assert [all(f(r) == (not all(r[:3])) for r in rows) for f in S3] == [False, False, True, False]
