"""The numbers of P1 3.3: the lamp ship, its harbour book of 200 afternoons, and its distribution function."""
from fractions import Fraction
from random import Random

START = 4 * 60 + 10  # ten past four, in minutes
BOOK = [50, 25, 25, 25, 25, 25, 25]  # exactly at 4.10, and then in each half hour, its end included
QUARTER = Fraction(1, 4)


def clock(hours):
    """0 is 4.10, 1.5 is 5.40."""
    m = round(START + 60 * hours)
    return f'{m // 60}.{m % 60:02d}'


def F(t):
    """The chance that the lamp ship is in at most t hours after 4.10."""
    t = Fraction(t)
    return Fraction(0) if t < 0 else min((1 + t) / 4, Fraction(1))


def before(t):
    """The chance that it is in earlier than t hours after 4.10: the value just to the left."""
    return Fraction(0) if t <= 0 else F(t)


BY = [sum(BOOK[:i + 1]) for i in range(7)]  # ships that are in by 4.10, 4.40, ... 7.10


if __name__ == '__main__':
    assert sum(BOOK) == 200 and BY == [50, 75, 100, 125, 150, 175, 200]
    assert [Fraction(n, 200) for n in BY] == [F(Fraction(i, 2)) for i in range(7)]
    assert [clock(i / 2) for i in range(7)] == ['4.10', '4.40', '5.10', '5.40', '6.10', '6.40', '7.10']
    # a quarter on time, and else a share t/3 of three quarters
    assert all(F(t) == QUARTER + 3 * QUARTER * Fraction(t) / 3 for t in (0, 1, 2, 3, Fraction(1, 2)))
    assert F(1) == Fraction(1, 2) and 1 - F(2) == QUARTER and F(-1) == 0 and F(5) == 1
    assert F(Fraction(3, 2)) == Fraction(5, 8) and F(Fraction(1, 2)) == Fraction(3, 8) and F(Fraction(3, 2)) - F(Fraction(1, 2)) == QUARTER
    assert F(0) - before(0) == QUARTER and F(1) - before(1) == 0
    assert F(1) - before(0) == Fraction(1, 2) and F(1) - F(0) == QUARTER
    grid = [Fraction(i, 20) for i in range(-40, 101)]
    assert all(F(a) <= F(b) for a, b in zip(grid, grid[1:], strict=False))
    assert all(abs(F(Fraction(1, n)) - F(0)) == Fraction(1, 4 * n) for n in (1, 2, 3)) and F(Fraction(-1, 1000)) == 0
    # the full dot: one hour, half an hour and one minute after 4.10
    assert [F(h) - F(0) for h in (1, Fraction(1, 2), Fraction(1, 60))] == [QUARTER, Fraction(1, 8), Fraction(1, 240)]
    # the second way: 40000 ships from a fixed start
    rng = Random(33)
    ships = [0.0 if rng.random() < .25 else 3 * rng.random() for _ in range(40000)]
    for t in (0, .5, 1, 2, 2.75):
        assert abs(sum(x <= t for x in ships) / 40000 - F(t)) < .01, t
    # Think about it, question 1: a die
    assert Fraction(sum(k <= 4.7 for k in range(1, 7)), 6) == Fraction(2, 3)
    print('ok')
