"""Every number of N1 14.3 that a reader can check: Oliver's ramps, the three steps at the scraped board, and the models of the square root."""
from fractions import Fraction as F
from math import sqrt


def ramp(n, x):
    """Oliver's model in centimetres: 0 up to the place 50, then a ramp of length 20/n up to height 30."""
    return min(max(F(3, 2) * n * (F(x) - 50), F(0)), F(30))


def plan(x):
    return 0 if x <= 50 else 30


def root(n, x):
    """The model of the square root on day n: from p to p + (x - p*p)/2, starting with 0."""
    p = 0
    for _ in range(n):
        p += (x - p * p) / 2
    return p


def worst(n):
    """The largest gap between root(n, x) and sqrt(x) on a fine grid of [0, 1]."""
    return max(sqrt(k / 20000) - root(n, k / 20000) for k in range(20001))


if __name__ == '__main__':
    days = (1, 4, 20)
    assert [[float(plan(x) - ramp(n, x)) for x in (50, 51, 52, 60)] for n in days] == [[0, 28.5, 27, 15], [0, 24, 18, 0], [0, 0, 0, 0]]
    assert all(ramp(n, 50 + F(10, n)) == 15 for n in range(1, 99))
    # three steps at the end of the scraped board, day 22
    x = F(999, 1000)
    assert round(float(x**22), 3) == .978 and x**22 > F(1, 2)
    assert round(.999**5000, 3) == .007 and round(.99999**5000, 3) == .951
    # models with a jump: 1 for 0 < x < 1/n, else 0; each place sinks to 0, but the place 1/(2n) is 1 high on day n
    assert all([int(0 < x < F(1, n)) for n in range(1, 9)] == sorted((int(0 < x < F(1, n)) for n in range(1, 9)), reverse=True) for x in (F(0), F(1, 7), F(1)))
    # the root: the gap is multiplied by 1 - (sqrt(x) + p)/2
    for k in range(101):
        r = F(k, 100)
        p = F(0)
        for _ in range(4):
            q = p + (r * r - p * p) / 2
            assert r - q == (r - p) * (1 - (r + p) / 2) and 0 <= p <= q <= r
            p = q
    assert [[round(root(n, x), 3) for x in (.04, .25, 1)] for n in (1, 2, 4, 8, 16)] == [
        [.02, .125, .5], [.04, .242, .875], [.077, .406, 1], [.136, .493, 1], [.187, .5, 1]]
    assert [round(worst(n), 3) for n in (1, 2, 4, 8, 16)] == [.5, .259, .134, .068, .034]
    print('ok')
