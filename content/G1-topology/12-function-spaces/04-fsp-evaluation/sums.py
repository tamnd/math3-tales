"""The numbers of G1 12.4: the machine with two slots, the mountain and its top, the factory of machines and the film of a rope."""
from fractions import Fraction as Q
from itertools import product
from math import cos, sin

ROWS = [1, 2, 5, 10, 20, 100]
FRAMES = [Q(k, 4) for k in range(5)]
WIDE, FLAT = Q(3, 2), Q(1, 2)          # the half axes of the last ellipse


def ev(f, x):
    return f(x)


def mountain(n, x):
    """Height 1 at 1/n, height 0 from 2/n on."""
    return max(Q(0), min(n * x, 2 - n * x))


def two(x, y):
    """The machine with two number slots."""
    return x * x + y


def factory(x):
    """Feed only the first slot: what comes out is a machine."""
    return lambda y: two(x, y)


def axes(t):
    """The half axes of the rope at the time t, on the way from the circle of radius 1 to the ellipse."""
    return (1 - t) + t * WIDE, (1 - t) + t * FLAT


def rope(t, turn):
    a, b = axes(t)
    return a * cos(turn), b * sin(turn)


if __name__ == '__main__':
    square, double = lambda x: x * x, lambda x: 2 * x
    assert ev(square, 3) == 9 and ev(double, 3) == 6
    # a small change in one slot, in the other, in both
    near = lambda x: x * x + Q(1, 100)
    assert [ev(square, Q(301, 100)), ev(near, 3), ev(near, Q(301, 100))] == [Q(90601, 10000), Q(901, 100), Q(90701, 10000)]
    # the mountain: 0 at the input 0, at 0.1 the answers settle at 0 from machine 20 on, and the answer at 1/n is always 1
    assert [mountain(n, Q(1, 10)) for n in ROWS] == [Q(1, 10), Q(1, 5), Q(1, 2), 1, 0, 0]
    assert all(mountain(n, Q(0)) == 0 and mountain(n, Q(1, n)) == 1 for n in range(1, 300))
    assert all(mountain(n, Q(1, 10)) == 0 for n in range(20, 400)) and mountain(19, Q(1, 10)) > 0
    # a gate for the square machine at 3: on the stretch from 2.9 to 3.1 the squares lie between 8 and 10
    assert Q(29, 10) ** 2 == Q(841, 100) and Q(31, 10) ** 2 == Q(961, 100) and 8 < Q(841, 100) < Q(961, 100) < 10
    # the factory: 3 gives the machine that adds 9
    assert all(factory(3)(y) == 9 + y for y in range(-20, 20)) and [factory(x)(0) for x in (0, 1, 2, 3)] == [0, 1, 4, 9]
    # counting: 2 and 3 choices in the slots and 2 answers. Both ways of filing give 64 machines
    pairs = list(product(range(2), range(3)))
    big = {tuple(answers) for answers in product(range(2), repeat=len(pairs))}
    rows = list(product(range(2), repeat=3))
    assert len(rows) == 8 and {a + b for a, b in product(rows, repeat=2)} == big and len(big) == 2 ** 6 == (2 ** 3) ** 2 == 64
    # the film: a circle, half way, and the ellipse
    assert [axes(t) for t in FRAMES] == [(1, 1), (Q(9, 8), Q(7, 8)), (Q(5, 4), Q(3, 4)), (Q(11, 8), Q(5, 8)), (Q(3, 2), Q(1, 2))]
    for t in FRAMES:
        x, y = rope(t, 1.1)
        assert abs(x - ((1 - t) * cos(1.1) + t * WIDE * cos(1.1))) < 1e-12 and abs(y - ((1 - t) * sin(1.1) + t * FLAT * sin(1.1))) < 1e-12
    # a ring of radius 1 round a post at 0 that moves 4 to the right by the same formula hits the post at the time 1/4
    assert -1 + 4 * Q(1, 4) == 0
    # t times x, on the stretch up to R: the gap between the times t and s is |t - s| R. On the whole line it has no bound
    assert abs(Q(1, 2) - Q(49, 100)) * 10 == Q(1, 10) and abs(Q(1, 2) - Q(49, 100)) * 100 == 1
    # theorems of the handbook: evaluation is continuous for X locally compact Hausdorff, and the exponential law
    print('ok')
