"""Sums of T1 4.4: the walk around the ring, and the thirty-six pegs."""
from cmath import exp, pi


def sign(a, p): return 0 if a % p == 0 else 1 if a % p in {x*x % p for x in range(1, p)} else -1


def walk(p, b=1): return sum(sign(a, p)*exp(2j*pi*a*b/p) for a in range(1, p))


def basket(m, p): return [sign(a, p)*sign(m-a, p) for a in range(1, p) if (m-a) % p]


def near(z, w, e=1e-9): return abs(z-w) < e


# the walks, ahead is the real axis and the right is the imaginary axis
assert near(walk(5), 5**.5) and round(5**.5, 3) == 2.236 and near(walk(17), 17**.5) and round(17**.5, 3) == 4.123
assert near(walk(7), 1j*7**.5) and round(7**.5, 3) == 2.646 and near(walk(3), 1j*3**.5) and round(3**.5, 3) == 1.732
assert near(walk(13), 13**.5) and round(13**.5, 3) == 3.606
assert [round(x*x, 1) for x in (2.236, 2.646, 4.123)] == [5.0, 7.0, 17.0]
for p in (3, 5, 7, 11, 13, 17, 19, 23):
    assert near(walk(p), p**.5 if p % 4 == 1 else 1j*p**.5) and near(sum(exp(2j*pi*a/p) for a in range(p)), 0)
    assert near(walk(p)**2, sign(-1, p)*p) and all(near(walk(p, b), sign(b, p)*walk(p)) for b in range(1, p))
    assert sum(basket(0, p)) == sign(-1, p)*(p-1) and all(sum(basket(m, p)) == -sign(-1, p) for m in range(1, p))
# doors of five and seven
assert [a for a in range(1, 5) if sign(a, 5) == 1] == [1, 4] and [a for a in range(1, 7) if sign(a, 7) == 1] == [1, 2, 4]
assert sum(sign(a, 17) == 1 for a in range(1, 17)) == 8
# the pegs of seven: 36, six blue in nought, three plain and two blue everywhere else; the pegs of five: 16
assert basket(0, 7) == [-1]*6 and basket(1, 7) == [-1, 1, 1, 1, -1] and sum(len(basket(m, 7)) for m in range(7)) == 36
assert [(a, (1-a) % 7) for a in range(2, 7)] == [(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)]
assert basket(0, 5) == [1]*4 and [sum(basket(m, 5)) for m in range(1, 5)] == [-1]*4 and sum(len(basket(m, 5)) for m in range(5)) == 16
assert -6-1 == -7 and 4+1 == 5 and near(walk(5, 2), -5**.5) and [2*a % 5 for a in (1, 2, 3, 4)] == [2, 4, 1, 3]
print('T1 4.4 ok')
