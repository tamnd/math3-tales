"""The numbers of G1 10.2: the shades of the paintings, the weight of the ruler and the pairs of rugs."""
from fractions import Fraction as F
from itertools import product

NAMES = ('river', 'square', 'hill', 'market', 'bridge', 'gate')
BAKERY = (F(2, 10), F(1), F(4, 10), F(5, 10), F(1), F(36, 100))
MILL = (F(1), F(4, 10), F(0), F(5, 10), F(0), F(1))
UPPER = (F(6, 10), F(3, 10), F(0))   # the two benches at the river on the first three paintings
LOWER = (F(6, 10), F(3, 10), F(0))

RUGS = ((0, 5), (1, 4), (2, 3), (3.2, 3.8))   # four rugs of a street


def weight(n):
    """The weight of painting n = 1, 2, 3, ... in kilograms."""
    return F(1, 2 ** n)


def rest(n):
    """The weight of all paintings after painting n."""
    return 1 - sum(weight(k) for k in range(1, n + 1))


def parts(x, y):
    return [weight(n) * abs(a - b) for n, (a, b) in enumerate(zip(x, y, strict=True), 1)]


def fade(s, small=(2, 3), big=(1, 4)):
    """Black on the closed small piece, white outside the big one, and an even fade between them."""
    (a, b), (c, d) = small, big
    if s <= c or s >= d:
        return 0
    if s < a:
        return (s - c) / (a - c)
    return 1 if s <= b else (d - s) / (d - b)


def good(small, big):
    """The piece (a, b) with its two end points lies in (c, d)."""
    return big[0] < small[0] and small[1] < big[1]


def order(count):
    """The pairs (i, j) in one list: first those with i + j = 2, then those with i + j = 3, and so on."""
    out, total = [], 2
    while len(out) < count:
        out += [(i, total - i) for i in range(1, total)]
        total += 1
    return out[:count]


if __name__ == '__main__':
    p = parts(BAKERY, MILL)
    assert [float(v) for v in p] == [.4, .15, .05, 0, .03125, .01]
    assert float(sum(p)) == .64125 and rest(6) == F(1, 64) == F('0.015625')
    assert float(sum(p) + rest(6)) == .656875
    assert abs(.65 - .64125) < .01 and abs(.65 - .656875) < .01
    assert 0 < rest(10) < F(1, 1000) and rest(10) == F(1, 1024)   # less than one gram, and painting 10 weighs the same
    assert sum(parts(UPPER, LOWER)) == 0
    # one painting is enough: black at x and white outside U gives 1/2^n; for n = 5 this is 1/32
    assert weight(5) == F(1, 32)
    # the first three paintings and the rest: each change below 1/8 gives a distance below 1/4
    assert rest(3) == F(1, 8) and (weight(1) + weight(2) + weight(3)) * F(1, 8) < F(1, 8)
    # the laws of a distance for lists of shades
    lists = list(product((F(0), F(1, 3), F(1)), repeat=3))
    d = {(x, y): sum(parts(x, y)) for x in lists for y in lists}
    assert all((d[x, y] == 0) == (x == y) and d[x, y] == d[y, x] for x in lists for y in lists)
    assert all(d[x, z] <= d[x, y] + d[y, z] for x in lists for y in lists for z in lists)
    # the painting of the pair (2, 3) in (1, 4)
    assert good((2, 3), (1, 4)) and not good((1, 3), (1, 4))
    assert [fade(s) for s in (1, 1.5, 2, 2.5, 3, 3.5, 4)] == [0, .5, 1, 1, 1, .5, 0]
    assert [(i, j) for i in range(4) for j in range(4) if good(RUGS[i], RUGS[j])] == [(1, 0), (2, 0), (2, 1), (3, 0), (3, 1)]
    # in the number line each place in each open piece has a good pair with rational ends between them: here x = 1.4142 in U = (1.41, 1.42)
    x, small, big = F('1.4142'), (F('1.413'), F('1.416')), (F('1.411'), F('1.419'))
    assert small[0] < x < small[1] and good(small, big) and F('1.41') <= big[0] and big[1] <= F('1.42')
    assert order(6) == [(1, 1), (1, 2), (2, 1), (1, 3), (2, 2), (3, 1)] and len(set(order(500))) == 500
    # if all weights together are at most 1, at most 2^n of them are 1/2^n or more: so only countably many weights are more than 0
    assert all(sum(weight(k) >= weight(n) for k in range(1, 60)) <= 2 ** n for n in range(1, 10))
    # that a ruler made in this way gives exactly the old open sets is thm:metz-urysohn, and the converse with a dense list is cor:metz-separable
    print('ok')
