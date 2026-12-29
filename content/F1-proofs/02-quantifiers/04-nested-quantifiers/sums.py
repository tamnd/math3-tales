"""Every number and every claim of F1 2.4 that a reader can check. The table of the locks is the one of tale 2.3."""
from itertools import combinations, product

LOCKS = ('.3. .3. 23. 2.4 ..4 2.1 2.. 3.2 23. .12 .3. 5.. 2.4 5.. .3. 2.. ..4 2.4 2.4 2.. 3.. 23. 2.4 5.5 ..4 2.4 ..3 2.4 23. 2.. '
         '2.. 2.. 2.. .34 ..4 2.4 .34 32. 2.. .3. ..2 .3. 23. .2. 2.. 14. 23. ..4 13. ..4 1.. .34 .34 ..4 .55 ..4 2.. 2.. 23. .3.').split()
KEYS = [''.join(k) for k in product('12345', repeat=3)]


def opens(key, door):
    return all(w in ('.', t) for t, w in zip(key, LOCKS[door-1], strict=True))


A, B = 'For every door there is a key', 'There is a key for every door'
assert sorted(A.lower().split()) == sorted(B.lower().split()) and len(A.split()) == 7
V, W = 'Cho mọi cánh cửa, có một chiếc chìa', 'Có một chiếc chìa cho mọi cánh cửa'
assert sorted(V.lower().replace(',', '').split()) == sorted(W.lower().split()) and len(W.split()) == 8

TOWN = range(1, 61)
assert all(any(opens(k, d) for k in KEYS) for d in TOWN)                 # the paper of the locksmith
assert not any(all(opens(k, d) for d in TOWN) for k in KEYS)             # the paper of the town
for k in KEYS:                                                           # Oliver looks at the first tooth only, and wins each time
    assert not opens(k, 12 if k[0] == '2' else 7)
assert LOCKS[24-1] == '5.5' and opens('234', 7) and not opens('234', 12)

DOORS, ROWS = (4, 5, 7, 8, 12), ('234', '312', '514', '231', '432')      # figure 3 and the play
GRID = [[opens(k, d) for d in DOORS] for k in ROWS]
assert [''.join('01'[x] for x in r) for r in GRID] == ['11100', '00010', '01001', '00100', '00000']
assert all(any(r[c] for r in GRID) for c in range(5)) and not any(all(r) for r in GRID)

for bits in range(2**12):                                                # a full row gives a dot in each column: all tables of 3 rows and 4 columns
    t = [[bits >> (4*r+c) & 1 for c in range(4)] for r in range(3)]
    assert not any(all(r) for r in t) or all(any(r[c] for r in t) for c in range(4))

N = range(1, 200)                                                        # puzzle 2, tested on the numbers below 200
assert all(n < n+1 for n in N) and all(1 <= n for n in N) and not any(m < 1 for m in N) and not any(all(n < m for n in N) for m in N)
assert not any(all(any(opens(k, d) for k in ks) for d in DOORS) for ks in combinations(KEYS, 2))     # puzzle 3: two are not enough
assert all(any(opens(k, d) for k in ('214', '312', '511')) for d in DOORS)
assert [d for d in DOORS if opens('214', d)] == [4, 5, 7]
