"""The numbers of N1 13.2. A wooden ball of radius 1 dm, 0.6 times as heavy as water, sinks to the depth d with d*d*(3 - d) = 2.4."""
from fractions import Fraction as F
from math import pi


def f(d):
    """More than 0: the water that gives way is heavier than the ball, so the ball would rise. Less than 0: it would sink."""
    return d * d * (3 - d) - F(12, 5)


def halve(low, high, n):
    """n steps: (left end, right end, middle, value there)."""
    rows = []
    for _ in range(n):
        mid = (low + high) / 2
        rows.append((low, high, mid, f(mid)))
        if f(mid) > 0:
            high = mid
        else:
            low = mid
    return rows


ROWS = halve(F(1), F(2), 11)
DEEP = float(halve(F(1), F(2), 60)[-1][2])
ERRORS = [abs(float(r[2]) - DEEP) for r in ROWS]

if __name__ == '__main__':
    assert abs(DEEP - 1.1341378457045365) < 1e-15
    assert f(F(1)) == F(-2, 5) and f(F(2)) == F(8, 5)
    # the whole ball: d = 2 gives 4, times pi/3 the volume 4/3 pi; 0.6 of it is 2.4
    assert F(4) * F(3, 5) == F(12, 5)
    # the cap formula against thin slices
    n = 20000
    for d in (.5, 1.0, 1.5, 2.0):
        slices = sum(pi * (2 * z - z * z) for z in ((k + .5) * d / n for k in range(n))) * d / n
        assert abs(slices - pi * d * d * (3 - d) / 3) < 1e-6
    # what the machine shows: middle, side
    assert [float(r[2]) for r in ROWS[:6]] == [1.5, 1.25, 1.125, 1.1875, 1.15625, 1.140625]
    assert [r[3] > 0 for r in ROWS] == [True, True, False, True, True, True, False, True, True, False, True]
    for row in ROWS:
        print(*(f'{float(v):.7f}' for v in row))
    print([round(e, 5) for e in ERRORS])
    # the third middle is nearer than the two after it
    assert ERRORS[2] < ERRORS[4] < ERRORS[3]
    for k, e in enumerate(ERRORS, 1):
        assert e <= .5**(k + 1) * 2 and e <= .5**k
    # ten pieces: length 1/1024
    low, high = ROWS[10][0], ROWS[10][1]
    assert high - low == F(1, 1024) and abs(float((low + high) / 2) - DEEP) < 1 / 2048
    # the tenth middle: the machine rounds it to 1.134, and only then is the side nearer to 2.400 than to 2.399
    side = [float(d * d * (3 - d)) for d in (ROWS[9][2], F(1134, 1000))]
    assert float(ROWS[9][2]) == 1.1337890625 and [round(v, 5) for v in side] == [2.39897, 2.39959]
    assert 2.4 - side[0] > .001 and 2.4 - side[1] < .0005
    # the sixth middle is promised 1/64, the middle after six cuts 1/128
    assert ROWS[5][1] - ROWS[5][0] == F(1, 32) and ROWS[6][1] - ROWS[6][0] == F(1, 64)
    print('after ten:', float(low), float(high), float((low + high) / 2))
