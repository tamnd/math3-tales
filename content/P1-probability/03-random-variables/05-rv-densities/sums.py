"""The numbers of P1 3.5: the mail boat, its harbour book of 320 arrivals, and its density."""
from fractions import Fraction
from random import Random

Q = Fraction(1, 4)
BOOK = [50, 110, 110, 50]  # mail boats in the four quarters of an hour from 3.40 to 4.40


def f(x):
    """The density of the delay in hours: 6(1/4 - x^2) from -1/2 to 1/2."""
    x = Fraction(x)
    return Fraction(3, 2) - 6 * x * x if abs(x) <= Fraction(1, 2) else Fraction(0)


def F(x):
    """The chance that the mail boat is in at most x hours after 4.10."""
    x = min(max(Fraction(x), Fraction(-1, 2)), Fraction(1, 2))
    return Fraction(1, 2) + Fraction(3, 2) * x - 2 * x ** 3


def middle(minutes):
    """The chance of the piece of this length with 4.10 in its middle."""
    a = Fraction(minutes, 120)
    return F(a) - F(-a)


def cantor(x, depth=30):
    """Cantor's curve, by the thirds of the thirds."""
    y, step = 0.0, .5
    for _ in range(depth):
        x *= 3
        if x < 1:
            pass
        elif x <= 2:
            return y + step
        else:
            x -= 2
            y += step
        step /= 2
    return y


if __name__ == '__main__':
    assert sum(BOOK) == 320 and [F((k + 1) * Q - 2 * Q) - F(k * Q - 2 * Q) for k in range(4)] == [Fraction(n, 320) for n in BOOK]
    assert [Fraction(n, 320) / Q for n in BOOK] == [Fraction(5, 8), Fraction(11, 8), Fraction(11, 8), Fraction(5, 8)]
    # the constant: the boards under 1/4 - x^2 have the area 1/6
    n = 20000
    area = sum(.25 - (-.5 + (i + .5) / n) ** 2 for i in range(n)) / n
    assert abs(area - 1 / 6) < 1e-8 and 2 * Fraction(1, 8) / 3 == Fraction(1, 12) and Q - Fraction(1, 12) == Fraction(1, 6)
    assert f(0) == Fraction(3, 2) and f(Fraction(1, 2)) == 0 and f(Q) == Fraction(9, 8) and F(Fraction(1, 2)) == 1 and F(Fraction(-1, 2)) == 0
    assert F(Q) - F(0) == Fraction(3, 8) - Fraction(1, 32) == Fraction(11, 32) == Fraction(110, 320) and round(11 / 32, 2) == .34
    # smaller and smaller pieces around 4.10
    table = [(m, middle(m), middle(m) / Fraction(m, 60)) for m in (60, 30, 12, 6, 2)]
    assert [float(c) for _, c, _ in table[:4]] == [1, .6875, .296, .1495] and round(float(table[4][1]), 4) == .05
    assert [round(float(t), 4) for *_, t in table] == [1, 1.375, 1.48, 1.495, 1.4994]
    # the units
    assert Fraction(3, 2) / 60 == Fraction(25, 1000) and Fraction(3, 2) * 24 == 36 and 2 * .025 == .05
    # the slope of F is f
    for x in (-.4, -.1, 0, .3):
        h = Fraction(1, 10 ** 6)
        assert abs((F(Fraction(x) + h) - F(Fraction(x) - h)) / (2 * h) - f(x)) < 1e-9
    # the second way: 40000 mail boats, by keeping points under the curve
    rng = Random(35)
    boats = []
    while len(boats) < 40000:
        x, y = rng.uniform(-.5, .5), rng.uniform(0, 1.5)
        if y <= 1.5 - 6 * x * x:
            boats.append(x)
    assert abs(sum(0 < x <= .25 for x in boats) / 40000 - 11 / 32) < .01 and abs(sum(abs(x) <= .1 for x in boats) / 40000 - .296) < .01
    # the lamp ship: a quarter in a lump, and 1/4 for each hour after it
    assert Fraction(3, 4) / 3 == Q
    # Cantor's curve: flat pieces of the total length 1
    assert sum(Fraction(2 ** k, 3 ** (k + 1)) for k in range(40)) == 1 - Fraction(2, 3) ** 40
    assert Fraction(2, 3) ** 10 < Fraction(1, 50) < Fraction(2, 3) ** 9
    assert cantor(.5) == .5 and cantor(.2) == .25 and cantor(.8) == .75 and abs(cantor(1 - 1e-15) - 1) < 1e-8
    # Think about it
    assert 2 * Fraction(1, 2) == 1 and Fraction(3, 8) * Fraction(8, 3) == 1
    disc = sum((x * x + y * y) <= .25 for x, y in ((rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(60000)) if x * x + y * y <= 1)
    assert abs(disc / (60000 * 3.14159265 / 4) - .25) < .01
    print('ok')
