"""N1 17.3: the southern heap, the snowball that ends at midnight, and the rumour in the village."""
from math import exp, log

HEAP = 1000
VILLAGE = 500                  # people, of whom 50 have read the door


def snow(t):
    """The southern heap: y' = -(t/50) y."""
    return HEAP * exp(-t * t / 100)


def wrong(t):
    """Oliver's guess: the part that goes today, as if it had gone each day."""
    return HEAP * exp(-t * t / 50)


def ball(t, start=1):
    """The snowball y' = y*y, with t in days."""
    return start / (1 - start * t)


def rumour(t, start=.1):
    """The part of the village that knows, after t hours: y' = y (1 - y)."""
    return 1 / (1 + (1 / start - 1) * exp(-t))


def ratio(t):
    """Knowers for each person who does not know."""
    return exp(t) / 9


if __name__ == '__main__':
    def slope(f, x, h=1e-5):
        return (f(x + h) - f(x - h)) / (2 * h)
    assert [round(snow(t)) for t in (0, 5, 10, 15)] == [1000, 779, 368, 105] and [round(wrong(t)) for t in (0, 5, 10, 15)] == [1000, 607, 135, 11]
    assert [t / 50 for t in (0, 5, 10, 15)] == [0, .1, .2, .3]
    assert all(abs(slope(snow, t) + t / 50 * snow(t)) < 1e-5 and abs(slope(lambda u: log(snow(u)), t) + t / 50) < 1e-6 for t in range(1, 16))
    assert not any(abs(slope(wrong, t) + t / 50 * wrong(t)) < 1 for t in range(3, 12))
    # both lists on day 10: ln(1000/368) and the area under t/50 are 1
    assert abs(log(HEAP / snow(10)) - 1) < 1e-12 and 10 * .2 / 2 == 1
    # the snowball
    assert [round(ball(h / 24), 6) for h in (0, 12, 18, 21.6)] == [1, 2, 4, 10] and abs(ball(1 - .01) - 100) < 1e-9 and abs(.01 * 24 * 60 - 14.4) < 1e-9
    assert all(abs(slope(ball, k / 10) - ball(k / 10)**2) < 1e-4 for k in range(9)) and round(exp(1), 1) == 2.7
    assert ball(.4, 2) == 10 or abs(ball(.4, 2) - 10) < 1e-9
    # the rumour
    assert [round(VILLAGE * rumour(t)) for t in (0, 1, 2, 3, 4, 6)] == [50, 116, 225, 345, 429, 489]
    assert [round(50 * exp(t)) for t in (0, 1, 2, 3, 4)] == [50, 136, 369, 1004, 2730]
    assert round(rumour(4), 6) == .858486 and round(log(9), 2) == 2.20 and abs(rumour(log(9)) - .5) < 1e-12
    assert all(abs(slope(rumour, t) - rumour(t) * (1 - rumour(t))) < 1e-8 and abs(rumour(t) / (1 - rumour(t)) - ratio(t)) < 1e-9 for t in range(9))
    last = log(9 * 499)
    assert round(last, 1) == 8.4 and abs(VILLAGE * (1 - rumour(last)) - 1) < 1e-9
    # questions: ln(1 + x), sqrt(1 + x*x), and 10 of 100 fish with r = 0.5
    assert abs(slope(lambda x: log(1 + x), 2) - exp(-log(3))) < 1e-8 and abs(slope(lambda x: (1 + x * x)**.5, 2) - 2 / 5**.5) < 1e-8
    assert round(2 * log(9), 1) == 4.4 and .5 * 50 * (1 - .5) == 12.5
    print('ok')
