"""The numbers of P1 1.4: five signs, five small weights with the sum one, and the rules that follow from three."""
from fractions import Fraction as F
from itertools import product

fifth = dict.fromkeys('GTKOF', F(1, 5))


def P(s): return sum(fifth[k] for k in s)


assert P('GTKOF') == 1 and all(P(k) < F(1, 2) and 1 - P(k) == F(4, 5) for k in 'GTKOF')
assert sum(1 - P(k) for k in 'GTKOF') == 4                        # what is left over on the five strips

# with roof and with water
roof, water = set('TKF'), set('GF')
assert P(roof) + P(water) == 1 and P(roof & water) == F(1, 5) and P(roof | water) == F(4, 5)
assert P(roof | water) == P(roof) + P(water) - P(roof & water) and P(water - roof) == F(1, 5)

# in twentieths: all signs right needs three places at least, and one gate at most can say "probably here"


def ways(n): return [w for w in product(range(10), repeat=n) if sum(w) == 20]


assert ways(1) == [] and ways(2) == [] and len(ways(3)) > 0 and len(ways(5)) > 0
assert not [w for w in product(range(21), repeat=3) if sum(w) == 20 and sum(x > 10 for x in w) > 1]
assert [w for w in product(range(21), repeat=5) if sum(w) == 20 and w[2] > 10 and all(w[i] < 10 for i in (0, 1, 3, 4))]

# none of five, by the bound: 1 minus the sum of the five small weights
assert 1 - sum(fifth.values()) == 0

# puzzles
assert F(6, 10) + F(5, 10) - F(8, 10) == F(3, 10) and F(6, 10) - F(3, 10) == F(3, 10)
assert 50 * F(1, 1000) == F(1, 20) and abs(1 - .999**50 - .0488) < 5e-5
assert 1 - F(5, 6)**4 == F(671, 1296) and abs(671 / 1296 - .518) < 5e-4
words = list(product(range(6), repeat=4))
assert sum(5 in w for w in words) == 671


# the card: six, twelve and eighteen dice
def binom(n, k):
    c = 1
    for i in range(k): c = c * (n - i) // (i + 1)
    return c


def at_least(n, k): return 1 - sum(binom(n, j) * F(1, 6)**j * F(5, 6)**(n - j) for j in range(k))


assert [round(float(at_least(6 * k, k)), 3) for k in (1, 2, 3)] == [.665, .619, .597]
print('P1 1.4: all numbers agree')
