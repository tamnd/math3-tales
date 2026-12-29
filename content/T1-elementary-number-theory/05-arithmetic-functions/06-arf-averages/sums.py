"""The sums of T1 5.6: how many lines the book of a hundred pages needs."""
from math import isqrt, log


def tau(n): return sum(1 for d in range(1, n+1) if n % d == 0)


def total(n): return sum(tau(k) for k in range(1, n+1))


def rows(n, k): return [n//d for d in range(1, k+1)]


# Alice, page by page
assert [tau(n) for n in range(1, 13)] == [1, 2, 2, 3, 2, 4, 2, 4, 3, 4, 2, 6] and total(12) == 35 and total(20) == 66 and total(30) == 111
# the sugar on the floor: 30 columns, a lump in row d under each multiple of d; pushed to the left it is its own mirror
floor = {(d, e) for d in range(1, 31) for e in range(1, 31) if d*e <= 30}
assert len(floor) == 111 and floor == {(e, d) for d, e in floor} and [(d, d) for d in range(1, 31) if (d, d) in floor] == [(d, d) for d in range(1, 6)]
assert (4, 7) in floor and (7, 4) in floor and rows(30, 5) == [30, 15, 10, 7, 6] and sum(rows(30, 5)) == 68 and 2*68-25 == 111 and rows(30, 30)[15:] == [1]*15
# a hundred pages
assert rows(100, 10) == [100, 50, 33, 25, 20, 16, 14, 12, 11, 10] and sum(rows(100, 10)) == 291 and 2*291-100 == 482 == total(100) == sum(rows(100, 100))
assert 12*100 == 1200 and 500-482 == 18 and 4.8 < 482/100 < 4.9
for n in (30, 100, 1000, 10**6):
    s = isqrt(n); D = 2*sum(rows(n, s))-s*s
    assert n*log(n)-n < D <= n*log(n)+n
assert 2*sum(rows(10**6, 1000))-10**6 == 13970034 and 4.60 < log(100) < 4.61
# puzzles, and the lines without a nought
assert total(50) == 207 == 2*128-49 and rows(50, 7) == [50, 25, 16, 12, 10, 8, 7] and sum(rows(50, 7)) == 128
assert max(tau(n) for n in range(1, 101)) == 12 and [n for n in range(1, 101) if tau(n) == 12] == [60, 72, 84, 90, 96]
assert all(total(n) % 2 == isqrt(n) % 2 for n in range(1, 201))
assert sum(1 for n in range(1, 101) for d in range(1, n+1) if n % d == 0 and all(d % (p*p) for p in range(2, 11))) == 359
assert sum(1 for a in range(1, 11) for b in range(1, 11) if a*b <= 10) == 27 == total(10)
print('T1 5.6 ok')
