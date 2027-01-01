"""The numbers of the tale "Eight Rules on One Nail": three shelves, two faulty ones, the plane over five hours, one beat of Number Eight."""
from fractions import Fraction
from itertools import product

ONES = (1,) * 8


def beat(v):
    """One beat of Number Eight: a stair of three steps, a stair of one step, a quarter turn, a third of a turn."""
    a, b, c, _, e, f, g, h = v
    return (b, c, 0, 0, -f, e, -h, g - h)


def plus(u, v):
    """The sum of two lists. For recipes the lists are the amounts of 1, x, x² and so on."""
    size = max(len(u), len(v))
    u, v = (tuple(w) + (0,) * (size - len(w)) for w in (u, v))
    return tuple(a + b for a, b in zip(u, v, strict=True))


def times(c, v):
    return tuple(c * a for a in v)


def value(recipe, x):
    return sum(a * x ** k for k, a in enumerate(recipe))


def broken(act, p=5):
    """The numbers of the rules that fail for the lists of two numbers on p hours, with the usual sum and the stretching act(c, v)."""
    points, numbers = list(product(range(p), repeat=2)), range(p)
    add = lambda u, v: tuple((a + b) % p for a, b in zip(u, v, strict=True))  # noqa: E731
    do = lambda c, v: tuple(a % p for a in act(c, v))  # noqa: E731
    bad = set()
    for u, v in product(points, repeat=2):
        bad |= {1} if add(u, v) != add(v, u) else set()
        bad |= {5} if any(do(a, add(u, v)) != add(do(a, u), do(a, v)) for a in numbers) else set()
    for v in points:
        bad |= {8} if do(1, v) != v else set()
        for a, b in product(numbers, repeat=2):
            bad |= {6} if do((a + b) % p, v) != add(do(a, v), do(b, v)) else set()
            bad |= {7} if do(a * b % p, v) != do(a, do(b, v)) else set()
    return sorted(bad)


def line(v, p=5):
    return [tuple(c * a % p for a in v) for c in range(p)]


if __name__ == '__main__':
    assert beat(ONES) == (1, 1, 0, 0, -1, 1, -1, 0) and beat(beat(ONES)) == (1, 0, 0, 0, -1, -1, 0, -1)
    assert plus((1, 2), (3, 1)) == (4, 3) and times(2, (1, 2)) == (2, 4)
    assert plus((2, 3), (1, -3, 1)) == (3, 0, 1) and times(2, (2, 3)) == (4, 6)
    assert plus(ONES, beat(ONES)) == (2, 2, 1, 1, 0, 2, 0, 1)
    for x in range(-3, 4):
        assert value((2, 3), x) + value((1, -3, 1), x) == value((3, 0, 1), x)
        assert value((0, 1, 1), x) + value((1, 0, -1), x) == value((1, 1), x)
    assert broken(times) == [] and broken(lambda c, v: (c * v[0], 0)) == [8] and broken(lambda c, v: (c * v[0], v[1])) == [6]
    assert times(Fraction(1, 2), (1, 0)) == (Fraction(1, 2), 0)
    assert line((1, 2)) == [(0, 0), (1, 2), (2, 4), (3, 1), (4, 3)] and times(3, (1, 2)) == (3, 6)
    lines = {frozenset(line(v)) for v in product(range(5), repeat=2) if any(v)}
    assert len(lines) == 6 == 24 // 4
    # the questions at the end
    assert [value((0, 1, 1), x) % 2 for x in (0, 1)] == [0, 0]
    assert [(x, y) for x, y in product(range(5), repeat=2) if (x + 2 * y) % 5 == 1 and (2 * x + y) % 5 == 1] == [(2, 2)]
    print('ok')
