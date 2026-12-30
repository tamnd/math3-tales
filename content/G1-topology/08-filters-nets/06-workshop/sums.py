"""The numbers of the workshop: three journals and three rings, the friend with the quarters, the seven sieves, the puzzles."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, gcd

RINGS = F(1, 2), F(1, 5), F(1, 10)
JOURNALS = {
    'A': lambda m, n: F(1, m) + F(1, n),
    'B': lambda m, n: abs(F(1, m) - F(1, n)),
    'C': lambda m, n: F(m, m + n),
}


def outside(journal, ring, m, n):
    """A page later than (m, n) that is not in the ring, or None if there is no such page."""
    if journal == 'A':  # the later pages are never worse than the page itself
        return (m, n) if JOURNALS['A'](m, n) >= ring else None
    if journal == 'C':
        return (max(m, n), n)
    low = min(m, n)     # one number stays, the other one grows; the distance grows to 1/low and never gets there
    if F(1, low) <= ring:
        return None
    far = max(m, n, ceil(1 / (F(1, low) - ring)))
    return (m, far) if m <= n else (far, n)


def first(journal, ring, top=60):
    """The good pages with the smallest sum."""
    good = [(m + n, m, n) for m in range(1, top) for n in range(1, top) if outside(journal, ring, m, n) is None]
    return [(m, n) for s, m, n in good if s == min(good)[0]]


for name, entry in JOURNALS.items():
    for ring in RINGS:
        for m, n in product(range(1, 26), repeat=2):
            page = outside(name, ring, m, n)
            if page:
                assert page[0] >= m and page[1] >= n and entry(*page) >= ring
            else:
                assert all(entry(p, q) < ring for p in range(m, m + 40) for q in range(n, n + 40))
for r, page in zip(RINGS, ((4, 5), (10, 11), (20, 21)), strict=True):
    assert page in first('A', r) and sum(page) == 4 / r + 1
assert (5, 4) in first('A', RINGS[0]) and (9, 12) in first('A', RINGS[1]) and outside('B', RINGS[2], 9, 9) == (9, 90)
assert [first('B', r) for r in RINGS] == [[(2, 2)], [(5, 5)], [(10, 10)]]
assert [first('C', r) for r in RINGS] == [[], [], []]
A, B, C = JOURNALS.values()
assert B(1, 1) == 0 and outside('B', F(1, 5), 4, 4) == (4, 20) and B(4, 20) == F(1, 5)
assert outside('B', F(1, 5), 1, 1) == (1, 2) and B(1, 2) == F(1, 2)
assert A(4, 5) == F(9, 20) and A(4, 4) == F(1, 2)
assert C(1, 99) == F(1, 100) and C(99, 99) == F(1, 2) and all(C(k, k) == F(1, 2) and C(k, 2 * k) == F(1, 3) for k in range(1, 50))

# the friend: upper left and lower right in turn, on a sheet of 29.7 cm and 21 cm
SHEET, CUTS = (29.7, 21.0), []
left, size = F(0), F(1)
for k in range(5):
    size /= 2
    left += size * (k % 2)
    CUTS.append((left, size))
    assert left < F(1, 3) < left + size
assert [round(a / 32, 2) for a in SHEET] == [0.93, 0.66] and [round(a / 3, 1) for a in SHEET] == [9.9, 7.0]
assert 4 ** 5 == 1024

# the sieves
def sheets(stones):
    return [frozenset(c) for k in range(len(stones) + 1) for c in combinations(stones, k)]


def is_filter(kept, stones):
    full = frozenset(stones)
    return (full in kept and frozenset() not in kept and all(a & b in kept for a in kept for b in kept)
            and all(b in kept for a in kept for b in sheets(stones) if a <= b))


def filters(stones):
    every = sheets(stones)
    if len(stones) > 3:     # on a finite set each filter is built on its smallest sheet
        return [{b for b in every if a <= b} for a in every if a]
    return [set(k) for r in range(len(every) + 1) for k in combinations(every, r) if is_filter(k, stones)]


SEVEN = filters('abc')
assert len(SEVEN) == 7 and sum(len(k) == 4 for k in SEVEN) == 3 and 2 ** 8 == 256
assert sorted(len(k) for k in SEVEN) == [1, 2, 2, 2, 4, 4, 4]
assert all(is_filter(k, 'abcd') for k in filters('abcd')) and len(filters('abcd')) == 15
with_ab = [k for k in filters('abcd') if frozenset('ab') in k]
assert len(with_ab) == 3 and sum(len(k) == 8 for k in with_ab) == 2

# later means "is a multiple of"
assert all(12 * k % 2 == 0 for k in range(1, 9)) and 4 * 6 // gcd(4, 6) == 12
# page (1, 99) has a larger sum than page (20, 20)
assert 1 + 99 > 20 + 20 and A(1, 99) > 1

if __name__ == '__main__':
    print('ok')
