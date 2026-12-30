"""The numbers of G1 6.1: the first district that fits, the numbered pages of Long Street, and the slots."""
from fractions import Fraction as F
from math import sqrt

HOUSE = sqrt(2)
V = (F(14, 10), F(142, 100))         # the district of the sender
PAGE = (F(141, 100), F(1415, 1000))  # a page with rational ends


def own(n):
    """District number n on the list of the house √2."""
    return HOUSE - 1 / n, HOUSE + 1 / n


def fits(small, big):
    return big[0] <= small[0] and small[1] <= big[1]


def first():
    """The first district on the list of √2 that fits in V."""
    return next(n for n in range(1, 10_000) if fits(own(n), V))


def ends(k):
    """The fractions between −k and k with a denominator of at most k, in order. The pages of round k have their two ends here."""
    return sorted({F(p, q) for q in range(1, k + 1) for p in range(-k * q, k * q + 1)})


def pages(k):
    """How many pages (a, b) with a < b have both ends in round k."""
    n = len(ends(k))
    return n * (n - 1) // 2


# The table of the four towns. y = yes, n = no, in the order: own lists, one book, representatives, lamps.
# Long Street is the line, the slots are the Sorgenfrey line, the Hermits are an uncountable discrete space,
# and Upper Topolia is an uncountable set with the cocountable topology. The proofs are in section 6.1 of the handbook.
TOWNS = {'long': 'yyyy', 'slots': 'ynyy', 'hermits': 'ynnn', 'upper': 'nnny'}

if __name__ == '__main__':
    assert first() == 173 and not fits(own(172), V)
    assert [round(x, 3) for x in own(1)] == [0.414, 2.414] and [round(x, 3) for x in own(10)] == [1.314, 1.514]
    assert [round(x, 4) for x in own(100)] == [1.4042, 1.4242] and round(own(100)[1] - 1.42, 4) == .0042
    assert round(own(173)[0], 4) == 1.4084 and round(own(173)[1], 5) == 1.41999
    assert PAGE[0] ** 2 < 2 < PAGE[1] ** 2 and fits(PAGE, V)  # the squares prove 1.41 < √2 < 1.415 without a decimal of √2
    assert [str(x) for x in ends(1)] == ['-1', '0', '1'] and pages(1) == 3 and pages(2) == 36
    assert [str(x) for x in ends(2)] == ['-2', '-3/2', '-1', '-1/2', '0', '1/2', '1', '3/2', '2']
    assert (PAGE[0].denominator, PAGE[1].denominator) == (100, 200)  # so the page has a number at the latest in round 200

    # The slots [a, b) on a grid of quarters: a page that holds the moment x and stays inside [x, x + 1) begins with x.
    grid = [F(i, 4) for i in range(17)]
    slots = [(a, b) for a in grid for b in grid if a < b]
    for x in grid[:-4]:
        good = [(a, b) for a, b in slots if a <= x < b and x <= a and b <= x + 1]
        assert good and all(a == x for a, b in good)
    # Second countable gives the other three, and for no town of the table does the other direction help the slots.
    for row in TOWNS.values():
        assert row[1] == 'n' or row == 'yyyy'
    assert len(set(TOWNS.values())) == 4
    print('ok')
