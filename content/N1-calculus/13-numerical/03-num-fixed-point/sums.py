"""The numbers of N1 13.3. An open gate lowers the pool: x metres open, the level is 1/(1 + x*x) metres. When do both agree?"""
from decimal import ROUND_HALF_EVEN, Context, Decimal
from fractions import Fraction as F
from math import sqrt


def level(x):
    """The level of the pool when the gate has been x metres open for an hour."""
    return 1 / (1 + x * x)


def cube(x):
    """Oliver's form of the same equation."""
    return 1 - x**3


def windows(x):
    """The keeper's rule on the machine with four digits."""
    c = Context(prec=4, rounding=ROUND_HALF_EVEN)
    return c.divide(1, c.add(1, c.multiply(x, x)))


def cube_windows(x):
    c = Context(prec=4, rounding=ROUND_HALF_EVEN)
    return c.subtract(1, c.multiply(c.multiply(x, x), x))


def run(rule, x, n):
    out = [x]
    for _ in range(n):
        out.append(rule(out[-1]))
    return out


FIXED = run(level, .5, 200)[-1]
STEEP = 3 * sqrt(3) / 8     # the steepest slope of level, at 1/sqrt(3)
ALICE, OLIVER = run(windows, Decimal('0.5'), 12), run(windows, Decimal('0.9'), 12)   # the table
KEEPER = run(level, .5, 12)
OTHER = run(level, 1.0, 12)
WILD = run(cube, .5, 9)


def slope(x):
    return -2 * x / (1 + x * x)**2


if __name__ == '__main__':
    for k, (a, b) in enumerate(zip(ALICE, OLIVER, strict=False)):
        print(k, a, b, abs(a - b))
    for (a, b), (c, d) in zip(zip(ALICE, OLIVER, strict=False), zip(ALICE[1:8], OLIVER[1:8], strict=False), strict=False):
        assert abs(c - d) <= Decimal('0.65') * abs(a - b)
    print([str(x) for x in run(cube_windows, Decimal('0.5'), 10)])
    assert abs(FIXED - .6823278038280193) < 1e-15 and abs(cube(FIXED) - FIXED) < 1e-15
    assert abs(slope(FIXED) + .635) < .001 and abs(-3 * FIXED**2 + 1.397) < .001
    assert .6495 < STEEP < .65 and max(abs(slope(k / 1000)) for k in range(5000)) <= STEEP + 1e-12
    # a short piece near the fixed point: 0.02 long before, 0.0127 after
    ends = level(.67), level(.69)
    assert [round(v, 4) for v in ends] == [.6902, .6775] and round(ends[0] - ends[1], 4) == .0127 and round((ends[0] - ends[1]) / .02, 2) == .64
    assert round(slope(FIXED), 2) == -.64 and round(-3 * FIXED**2, 2) == -1.40
    assert round(level(.68), 2) == .68      # the gate set at eleven, the water at noon
    print('keeper', [round(x, 4) for x in KEEPER])
    print('errors', [round(abs(x - FIXED), 4) for x in KEEPER])
    print('moves ', [round(abs(a - b), 4) for a, b in zip(KEEPER, KEEPER[1:], strict=False)])
    print('other ', [round(x, 4) for x in OTHER])
    print('apart ', [round(abs(a - b), 4) for a, b in zip(KEEPER, OTHER, strict=False)])
    print('wild  ', [round(x, 4) for x in WILD])
    for a, b, c, d in zip(KEEPER, OTHER, KEEPER[1:], OTHER[1:], strict=False):
        assert abs(c - d) <= .65 * abs(a - b)
    # the last move bounds the rest: 0.65/0.35 < 1.86
    for a, b in zip(KEEPER, KEEPER[1:], strict=False):
        assert abs(b - FIXED) <= 1.86 * abs(b - a)
    assert F(65, 35) < F(186, 100)
