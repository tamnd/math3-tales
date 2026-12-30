"""The numbers of A1 4.1: changes of temperature, a shelf, a false way to multiply, and magnifying glasses."""
from fractions import Fraction as F
from itertools import product

# how much warmer or colder than the day before: in the morning, at noon, in the evening
TUESDAY, WEDNESDAY = (2, -1, 0), (1, 3, -2)
SHELF = [(2, 1), (1, 1)]  # two arrows from the corner of the floor to the shelf at height 1
ARROW = (3, 2)  # the arrow that Oliver multiplies
GLASSES = (2, 3)


def add(u, v):
    return tuple(a + b for a, b in zip(u, v, strict=True))


def times(c, v):
    return tuple(c * a for a in v)


def lazy(c, v):
    """Oliver multiplies the first number only, and writes 0 for the second."""
    return (c * v[0], 0)


def broken(multiply, vectors, numbers):
    """The laws among 7 to 10 that fail for a way to multiply, with the usual sum."""
    laws = {7: lambda a, b, u, v: multiply(a, multiply(b, u)) == multiply(a * b, u),
            8: lambda a, b, u, v: multiply(1, u) == u,
            9: lambda a, b, u, v: multiply(a, add(u, v)) == add(multiply(a, u), multiply(a, v)),
            10: lambda a, b, u, v: multiply(a + b, u) == add(multiply(a, u), multiply(b, u))}
    return [n for n, law in laws.items() if not all(law(a, b, u, v) for a, b in product(numbers, repeat=2) for u, v in product(vectors, repeat=2))]


if __name__ == '__main__':
    assert add(TUESDAY, WEDNESDAY) == (3, 2, -2)
    assert times(3, TUESDAY) == (6, -3, 0) and times(-1, TUESDAY) == (-2, 1, 0) and times(F(1, 2), TUESDAY) == (1, F(-1, 2), 0)
    assert add(TUESDAY, times(-1, TUESDAY)) == (0, 0, 0)
    # the shelf: the sum and the double are one shelf higher, the opposite is under the floor, and half of a whole number is not whole
    assert add(*SHELF) == (3, 2) and times(2, SHELF[1]) == (2, 2) and times(-1, SHELF[1])[1] < 0
    assert times(F(1, 2), (1, 0)) == (F(1, 2), 0)
    # the lazy way breaks the eighth law and no other
    some, numbers = list(product((-2, 0, 1, 3), repeat=2)), (-1, 0, F(1, 2), 1, 2, 5)
    assert broken(times, some, numbers) == [] and broken(lazy, some, numbers) == [8]
    assert lazy(5, ARROW) == (15, 0) and lazy(2, lazy(5, ARROW)) == lazy(10, ARROW) == (30, 0) and lazy(1, ARROW) == (3, 0)
    # writing 0 for both numbers breaks the same law
    assert broken(lambda c, v: (0, 0), some, numbers) == [8]
    # the glasses: adding is multiplying, and multiplying by c is the power c
    a, b = GLASSES
    assert round(a ** .5, 2) == 1.41 and round(a ** .5 * a ** .5, 9) == 2
    assert a * b == 6 and a ** 3 == 8 and F(a) * F(1, a) == 1 and 9 ** .5 == 3 and a ** 0 == 1 and F(a) ** -1 == F(1, 2)
    for x, y, c, d in product((F(1, 3), F(1), F(2), F(5)), (F(1, 2), F(3)), (-2, 0, 1, 3), (-1, 2)):
        assert (x ** c) ** d == x ** (c * d) and (x * y) ** c == x ** c * y ** c and x ** (c + d) == x ** c * x ** d and x ** 1 == x
    print('ok')
