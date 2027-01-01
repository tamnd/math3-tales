"""The numbers of A2 6.7: the noise of a stair with two steps and the number 0.9, of a stair with three, and of stairs with the number 1."""
import sys
from fractions import Fraction as F
from itertools import combinations
from math import comb, e, exp, isclose
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from stairs import at, block, mul, power

R = F(9, 10)


def noise(m, falls=1, r=R):
    """What a 1 on step falls + 1 has brought to step 1 after m beats: choose the beats of the falls, and the other beats each cost the factor r."""
    return comb(m, falls) * r ** (m - falls) if m >= falls else 0 * r


def near(x, digits):
    """The decimal number with so many digits that lies nearest to x."""
    return F(round(x * 10 ** digits), 10 ** digits)


if __name__ == '__main__':
    j2, j3 = block(2, R), block(3, R)
    v, w = (0, 1), (0, 0, 1)
    for m in range(1, 61):
        v, w = at(j2, v), at(j3, w)
        assert v == (noise(m), R ** m) and w == (noise(m, 2), noise(m), R ** m)
    # the notes of the neighbour
    assert [noise(m) for m in (1, 2, 3)] == [1, F('1.8'), F('2.43')] and F('0.9') * 1 + F('0.9') == F('1.8') and R * F('1.8') + F('0.81') == F('2.43')
    for m, word in ((4, '2.92'), (5, '3.28'), (9, '3.87'), (10, '3.87'), (20, '2.70'), (35, '0.97'), (50, '0.29')):
        assert near(noise(m), 2) == F(word), m
    assert noise(9) == noise(10) == max(noise(m) for m in range(1, 300)) and near(noise(34), 2) == F('1.05')
    assert all(noise(m) > 1 for m in range(2, 35)) and all(noise(m) < 1 for m in range(35, 300)) and noise(87) > F(1, 100) > noise(88)
    # one beat more: 0.9 (m + 1) / m
    for m in range(1, 200):
        q = noise(m + 1) / noise(m)
        assert q == R * F(m + 1, m) and (q > 1) == (m < 9) and (q == 1) == (m == 9) and (m < 18 or q <= F(95, 100))
    # four beats, four ways
    assert noise(4) == 4 * F('0.729') == F('2.916') and len(list(combinations(range(4), 1))) == 4
    # three steps
    assert comb(19, 2) == 171 and noise(19, 2) == noise(20, 2) == max(noise(m, 2) for m in range(2, 300)) and near(noise(19, 2), 1) == F('28.5')
    assert noise(77, 2) > 1 > noise(78, 2)
    # the block with a letter in it: the formula for other numbers
    for r in (F(1), F(-1), F(1, 2), F(3)):
        for m in range(8):
            a = power(block(3, r), m)
            assert a == tuple(tuple(noise(m, j - i, r) if j >= i else 0 for j in range(3)) for i in range(3))
    assert power(block(2, 1), 7) == ((1, 7), (0, 1)) and [at(power(block(2, -1), m), (0, 1))[0] for m in (1, 2, 3, 4)] == [1, -2, 3, -4]
    # a machine without beats: t times e to the power -t/10 is largest at t = 10
    f = [(t / 100) * exp(-t / 1000) for t in range(6000)]
    assert f.index(max(f)) == 1000 and isclose(max(f), 10 / e) and round(10 / e, 2) == 3.68
    # the questions
    a = block(2, F(1, 2))
    assert [at(power(a, m), (0, 1))[0] for m in (1, 2, 3, 4)] == [1, 1, F(3, 4), F(1, 2)]
    assert power(block(2, 2), 5) == ((32, 80), (0, 32)) and mul(power(block(2, 2), 2), power(block(2, 2), 3)) == power(block(2, 2), 5)
    print('ok')
