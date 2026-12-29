"""The numbers of P1 2.4: the stairs, the game of Corlod, the puzzles, the orders of the play and the card."""
from fractions import Fraction as F
from math import comb


def stairs(n):
    """Solve h(0) = 0, h(n) = 1, h(k) = (h(k-1) + h(k+1)) / 2 without guessing: start with h(1) = 1 and scale."""
    h = [F(0), F(1)]
    while len(h) <= n: h.append(2 * h[-1] - h[-2])
    return [x / h[-1] for x in h]


def bent(p, k, n):
    r = (1 - p) / p
    return (r**k - 1) / (r**n - 1)


if __name__ == '__main__':
    assert stairs(10) == [F(k, 10) for k in range(11)] and stairs(5)[4] == F(4, 5) and stairs(100)[4] == F(4, 100)
    assert stairs(8)[4] == F(1, 2) and stairs(20)[4] == F(1, 5)
    walk, k = [4], 4
    for c in 'HHTHHHTTTTTHTTTT':
        k += 1 if c == 'H' else -1; walk.append(k)
    assert max(walk) == 8 and walk[-1] == 0 and 0 not in walk[:-1] and walk[6] == 8 and walk[11] == 3 and walk[12] == 4 and len(walk) == 17
    # the end is never far: the mean number of rounds is k (n - k), checked with its own equation
    for n in (5, 10):
        t = [F(j * (n - j)) for j in range(n + 1)]
        assert all(t[j] == 1 + (t[j - 1] + t[j + 1]) / 2 for j in range(1, n))
    assert 4 * 6 == 24 and 2 * 3 == 6 and stairs(5)[2] * 20 == 8
    # the first tree: after three throws from 4 nothing has ended, after four throws one way of sixteen
    ways = {4: 1}
    for _ in range(4): ways = {j: ways.get(j - 1, 0) + ways.get(j + 1, 0) for j in range(9)}
    assert ways[0] == 1 and sum(ways.values()) == 2**4 and ways[4] == comb(4, 2)
    assert 10 * stairs(10)[4] == 4  # on average she goes home with what she brought
    # not quite fair: 49 of 100, and a wheel with 18 red places of 37
    assert round(bent(.49, 4, 10), 2) == .35 and round(bent(.49, 4, 100), 4) == .0032 and 1 / bent(.49, 4, 100) > 300
    assert abs(bent(F(49, 100), 4, 10) - (F(49, 100) * bent(F(49, 100), 5, 10) + F(51, 100) * bent(F(49, 100), 3, 10))) == 0
    # puzzles
    assert stairs(12)[3] == F(1, 4) and stairs(12)[9] == F(3, 4)
    x = F(1, 2) / (1 - F(1, 4))  # first head at 1, 3, 5, ...
    assert x == F(2, 3) and x == F(1, 2) + F(1, 4) * x
    assert (35 / 36)**24 > .5 > (35 / 36)**25 and round((35 / 36)**24, 3) == .509 and round((35 / 36)**25, 3) == .494
    # orders of the play
    assert stairs(20)[1] == F(5, 100) and max(n for n in range(5, 21) if F(4, n) >= F(4, 5)) == 5 and min(k for k in range(10) if F(k, 10) >= F(3, 4)) == 8
    # the card
    assert round(178079 / 350757, 3) == .508
    print('P1 2.4: all numbers agree')
