"""Check the numbers of tale 9.6: the bridge in the wind, the buckets, the table, the puzzles and the play."""
from cmath import sqrt as csqrt
from math import e, exp, isclose, log, pi, sqrt

WIND, BUCKET = 1.1, 0.9          # what one swing of four seconds makes of the last one
SLOW, FAST = 4, 3                # seconds for one swing, before and after the ropes are pulled tight


def grow(buckets=0, wind=WIND):
    """The number a, so that the swing changes like e^(at)."""
    return (log(wind) + buckets * log(BUCKET)) / SLOW


def roots(m):
    (p, q), (r, s) = m
    tr, det = p + s, p * s - q * r
    d = csqrt(tr * tr - 4 * det)
    return sorted([(tr + d) / 2, (tr - d) / 2], key=lambda z: z.real)


# the wind alone: 10, 11, 12.1, and more than a metre at the twenty-fifth swing
assert [round(10 * WIND**n, 1) for n in range(3)] == [10, 11, 12.1]
assert 10 * WIND**24 < 100 < 10 * WIND**25 and 25 * SLOW == 100
# the tight ropes: a smaller step in each swing, but the same after a minute
tight = exp(grow() * FAST)
assert [round(10 * tight**n, 1) for n in range(3)] == [10, 10.7, 11.5]
assert 60 // SLOW == 15 and 60 // FAST == 20
assert round(10 * WIND**15) == round(10 * tight**20) == 42
# the buckets
assert isclose(10 * WIND * BUCKET, 9.9) and round(10 * (WIND * BUCKET)**2, 1) == 9.8
three = WIND * BUCKET**3
assert [round(10 * three**n, 1) for n in range(4)] == [10, 8, 6.4, 5.2]
assert round(three, 1) == 0.8 and 10 * three**15 < 0.5
# after a quarter of an hour with one bucket the swing is still more than a centimetre
assert 10 * (WIND * BUCKET)**(15 * 15) > 1
# from sixty-one buckets on there is no swing at all: c * c > 4k
k = (2 * pi / SLOW)**2 + grow()**2
assert next(n for n in range(100) if -2 * grow(n) > 2 * sqrt(k)) == 61

# the matrix of the bridge: trace -c, determinant k, real part -c/2
for n in (0, 1, 3):
    c = -2 * grow(n)
    z = roots(((0, 1), (-k, -c)))[0]
    assert isclose(z.real, grow(n), abs_tol=1e-9) and abs(z.imag) > 1
assert all(abs(z.imag) < 1e-9 and z.real < 0 for z in roots(((0, 1), (-k, 2 * grow(70)))))

# the clock of the last morning: 11.00 and 41 minutes, and 19 minutes are left
assert 41 + 19 == 60

# puzzle 1: a wind of a fifth
assert 1.2 * 0.9 > 1 and round(1.2 * 0.9 * 0.9, 3) == 0.972
# puzzle 3: the same four numbers as a speed and as a stroke
assert [z.real for z in roots(((-2, 1), (1, -2)))] == [-3, -1]
x = (1, 0)
seen = []
for _ in range(3):
    x = (-2 * x[0] + x[1], x[0] - 2 * x[1])
    seen.append(x)
assert seen == [(-2, 1), (5, -4), (-14, 13)]
# puzzle 4: stable, and still large on the way
assert round(20 / e, 1) == 7.4 and 20 * 10 * exp(-10) < 0.01
assert max(range(1, 100), key=lambda t: 20 * t / 10 * exp(-t / 10)) == 10

# the play: the smallest number of buckets that brings 10 cm under 1 cm in a minute
need = {w: next(n for n in range(9) if 10 * (w * BUCKET**n)**15 <= 1) for w in (1.05, 1.1, 1.2)}
assert need == {1.05: 2, 1.1: 3, 1.2: 4}, need
print('fine')
