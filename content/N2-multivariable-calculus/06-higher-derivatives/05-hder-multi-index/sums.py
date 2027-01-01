"""The numbers of N2 6.5: lists and labels, the drawers of the warden's slope, and the boards of higher degree."""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, cos, exp, factorial


def labels(order, directions=2):
    return sorted({tuple(w.count(i) for i in range(directions)) for w in product(range(directions), repeat=order)}, reverse=True)


def label_factorial(label):
    out = 1
    for a in label:
        out *= factorial(a)
    return out


def derive(p, letter):
    """One partial derivative of a polynomial {(a, b): number}."""
    out = {}
    for (a, b), c in p.items():
        if letter == 'E' and a:
            out[a - 1, b] = c * a
        if letter == 'N' and b:
            out[a, b - 1] = c * b
    return out


def value(p, x, y):
    return sum(c * x**a * y**b for (a, b), c in p.items())


SLOPE = {(3, 1): 1, (0, 2): 1}  # x^3 y + y^2, the slope of the warden
POST = (1, 2)


def drawer(word, p=SLOPE, at=POST):
    """The derivative of the slope at the post. The first letter is the first derivative."""
    for letter in word:
        p = derive(p, letter)
    return value(p, *at)


LISTS = [''.join(w) for w in product('EN', repeat=3)]


def part(numbers, order, h, k):
    """The terms of one order. numbers(a, b) is the derivative with the label (a, b)."""
    return sum(F(numbers(a, b), label_factorial((a, b))) * h**a * k**b for a, b in labels(order))


def post(a, b):
    return drawer('E' * a + 'N' * b)


def wave(a, b):
    """The derivatives of e^x cos y at (0, 0)."""
    return (1, 0, -1, 0)[b % 4]


def boards(numbers, top, h, k):
    out, total = [], F(0)
    for m in range(top + 1):
        total += part(numbers, m, h, k)
        out.append(total)
    return out


STEP = (F(1, 10), F(1, 5))

if __name__ == '__main__':
    assert LISTS == ['EEE', 'EEN', 'ENE', 'ENN', 'NEE', 'NEN', 'NNE', 'NNN']
    assert [drawer(w) for w in LISTS] == [12, 6, 6, 0, 6, 0, 0, 0]
    assert [(2**m, len(labels(m))) for m in (1, 2, 3, 10)] == [(2, 2), (4, 3), (8, 4), (1024, 11)]
    assert sum(len(labels(m)) for m in range(11)) == 66 and 1024 - 66 == 958
    assert labels(3) == [(3, 0), (2, 1), (1, 2), (0, 3)]
    assert len(list(permutations('EeN'))) == 6 and len(set(permutations('EEN'))) == 3
    for m in range(1, 7):
        for n in (2, 3):
            for a in labels(m, n):
                assert sum(1 for w in product(range(n), repeat=m) if tuple(w.count(i) for i in range(n)) == a) == factorial(m) // label_factorial(a)
            assert len(labels(m, n)) == comb(m + n - 1, n - 1)
    assert len(labels(2, 3)) == 6 and len(labels(3, 3)) == 10 and 3**3 == 27
    # the post: the climb after the step (0.1, 0.2)
    assert [float(v) for v in boards(post, 5, *STEP)] == [6, 7.6, 7.76, 7.768, 7.7682, 7.7682]
    assert value(SLOPE, 1 + STEP[0], 2 + STEP[1]) == F(77682, 10000)
    # e^x cos y
    t = [float(v) for v in boards(wave, 4, *STEP)]
    true = exp(.1) * cos(.2)
    assert t[1:3] == [1.1, 1.085] and abs(t[3] - 1.0831667) < 1e-7 and abs(t[4] - 1.0831375) < 1e-9
    assert [f'{abs(v - true):.1e}' for v in t[1:]] == ['1.7e-02', '1.9e-03', '2.6e-05', '3.6e-06']
    # 1 / (1 - x - y): each number of order m is m!
    one = boards(lambda a, b: factorial(a + b), 3, *STEP)
    assert one == [1, F(13, 10), F(139, 100), F(1417, 1000)] and abs(1 / .7 - 1.428571) < 1e-6
    assert boards(lambda a, b: factorial(a + b), 3, 1, 1) == [1, 3, 7, 15]
    assert boards(lambda a, b: factorial(a + b), 3, -1, -1) == [1, -1, 3, -5]
