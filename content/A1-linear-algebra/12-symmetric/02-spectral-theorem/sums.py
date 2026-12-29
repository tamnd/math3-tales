"""Every number of A1 12.2 that a reader can check."""
from math import cos, isclose, sqrt

K = ((2, -1), (-1, 2))


def times(m, v): return tuple(sum(a * b for a, b in zip(r, v, strict=True)) for r in m)
def dot(u, v): return sum(a * b for a, b in zip(u, v, strict=True))


# the split of the start: half the sum and half the difference
for (x, y), (s, d) in {(3, 1): (2, 1), (1, 5): (3, -2), (2, 0): (1, 1)}.items():
    assert ((x + y) / 2, (x - y) / 2) == (s, d) and (s + d, s - d) == (x, y)
assert times(K, (3, 1)) == (5, -1) == (2 * 1 + 1 * 3, 2 * 1 - 1 * 3)

# the scribble stays in the frame, starts in its corner, and comes close to every side
P = [(2 * cos(t / 50), cos(sqrt(3) * t / 50)) for t in range(20000)]
assert P[0] == (2, 1) and max(abs(p) for p, _ in P) <= 2 and max(abs(q) for _, q in P) <= 1
assert min(p for p, _ in P) < -1.99 and min(q for _, q in P) < -.99
assert max(p + q for p, q in P) <= 3
# the two boards really move like this: the pull back is K times the place
h = 1e-4
for t in (0.3, 1.7, 4.0):
    f = [lambda t, s=s: 2 * cos(t) + s * cos(sqrt(3) * t) for s in (1, -1)]
    back = [-(g(t + h) - 2 * g(t) + g(t - h)) / h ** 2 for g in f]
    assert all(abs(a - b) < 1e-5 for a, b in zip(back, times(K, [g(t) for g in f]), strict=True))

# the beats: 30 and 52 in a minute
assert round(30 * sqrt(3)) == 52 and round(52 / 30, 2) == 1.73 and round((52 / 30) ** 2, 2) == 3.0 and 30 < 40 < 52

# three boards
T = ((2, -1, 0), (-1, 2, -1), (0, -1, 2))
R = [((1, sqrt(2), 1), 2 - sqrt(2)), ((1, 0, -1), 2), ((1, -sqrt(2), 1), 2 + sqrt(2))]
for v, n in R: assert all(isclose(a, n * b, abs_tol=1e-12) for a, b in zip(times(T, v), v, strict=True))
assert all(abs(dot(R[i][0], R[j][0])) < 1e-12 for i in range(3) for j in range(i))
assert [round(30 * sqrt(n), 1) for _, n in R] == [23.0, 42.4, 55.4]

# K is the sum of its two pieces
assert K == tuple(tuple(int(1 * .5 + 3 * (.5 if i == j else -.5)) for j in range(2)) for i in range(2))

# puzzle 2: ten rounds of the machine with 4 and -2
v = (2, 0)
for _ in range(10): v = times(((1, 3), (3, 1)), v)
assert v == (4 ** 10 + 2 ** 10, 4 ** 10 - 2 ** 10) == (1049600, 1047552)
# puzzle 3
A = ((-1, 2), (2, 2))
assert times(A, (1, 2)) == (3, 6) and times(A, (2, -1)) == (-4, 2)
