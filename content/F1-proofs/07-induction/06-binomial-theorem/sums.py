"""Every number and every claim of F1 7.6 that a reader can check."""
from collections import Counter
from itertools import product
from math import comb


def words(n): return [''.join(w) for w in product('ab', repeat=n)]


def count(ws): return [Counter(w.count('b') for w in ws)[k] for k in range(len(ws[0])+1)]


# the block: 10 = 6 + 4, three cuts, eight pieces
a, b = 6, 4
vol = {w: a**w.count('a')*b**w.count('b') for w in words(3)}
assert len(vol) == 8 and sum(vol.values()) == 10**3 == 1000 and count(words(3)) == [1, 3, 3, 1]
assert (vol['aaa'], vol['aab'], vol['abb'], vol['bbb']) == (216, 144, 96, 64) and 216+64 == 280 and 1000-280 == 720 == 3*144+3*96
assert 720 > 2*280
# each small cube of the block lies in exactly one piece, and the piece has the size that its word says
where = Counter(''.join('a' if c < a else 'b' for c in p) for p in product(range(10), repeat=3))
assert where == Counter(vol)

# four cuts in four directions: from row three to row four
assert count(words(4)) == [1, 4, 6, 4, 1] and sum(count(words(4))) == 16 == 2**4
four = [w for w in words(4) if w.count('b') == 2]
assert sorted(four) == ['aabb', 'abab', 'abba', 'baab', 'baba', 'bbaa'] and sum(w[-1] == 'a' for w in four) == 3 == sum(w[-1] == 'b' for w in four)
for n in range(1, 11):
    row = count(words(n))
    assert row == [comb(n, k) for k in range(n+1)] and sum(row) == 2**n and sum(row[::2]) == sum(row[1::2])
    up = count(words(n-1)) if n > 1 else [1]
    assert row == [x+y for x, y in zip([*up, 0], [0, *up], strict=True)]
for x, y in product(range(-6, 7), repeat=2):
    for n in range(7): assert (x+y)**n == sum(comb(n, k)*x**(n-k)*y**k for k in range(n+1))
    assert ((x+y)**2 == x*x+y*y) == (x == 0 or y == 0)

# puzzles: powers of eleven, row five
assert [11**k for k in range(6)] == [1, 11, 121, 1331, 14641, 161051] and count(words(5)) == [1, 5, 10, 10, 5, 1]
assert 1*10**5+5*10**4+10*10**3+10*10**2+5*10+1 == 161051
# puzzle 3: changing the last letter pairs even with odd
for n in range(1, 9):
    for w in words(n):
        v = w[:-1]+('a' if w[-1] == 'b' else 'b')
        assert (w.count('b')+v.count('b')) % 2 == 1
# the weight of the block: ten spans of 20 cm, ice of 917 kg per cubic metre
assert 7000 < 2**3*917 < 7500
# at home: a block of 5 = 3 + 2
assert [27, 18, 12, 8] == [27, 3*3*2, 3*2*2, 8] and 27+3*18+3*12+8 == 125
# the card: 6 cm and 4 cm, three prisms 4*4*6 and three prisms 6*6*4
assert 6**3+4**3+3*(4*4*6)+3*(6*6*4) == 10**3
print('sums of 7.6 ok')
