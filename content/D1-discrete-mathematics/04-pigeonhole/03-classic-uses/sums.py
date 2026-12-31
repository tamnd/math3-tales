"""The numbers of D1 4.3: ten crumbs on a stamp, twenty sorts of stamps, days of letters, and ten parcels on a scale."""
from itertools import combinations, product
from math import dist, floor, sqrt

# the stamp is a square of 3 cm. Places in cm, from the upper left corner
CRUMBS = [(.29, 1.17), (.88, .38), (1.41, .89), (2.17, .41), (2.82, .88), (.33, 2.41), (.73, 1.82), (1.45, 1.79), (2.0, 2.71), (2.65, 2.53)]
TONGS = 1.5
CHAINS = [[m * 2 ** k for k in range(5) if m * 2 ** k <= 20] for m in range(1, 20, 2)]
DAYS = [3, 4, 3, 1, 2]
TOTALS = [sum(DAYS[:k]) for k in range(6)]
LEFT = [t % 5 for t in TOTALS]
ONE, TWO = [7, 20, 31], [20, 38]


def share(place):
    """The groups of two or more crumbs that are in one piece. place says which piece a crumb is in."""
    holes = {}
    for c in CRUMBS:
        holes.setdefault(place(c), []).append(c)
    return [v for v in holes.values() if len(v) > 1]


def runs(row, n):
    return any(sum(row[i:j]) % n == 0 for i, j in combinations(range(len(row) + 1), 2))


def no_pair(numbers):
    return all(b % a for a, b in combinations(sorted(numbers), 2))


if __name__ == '__main__':
    assert len(CRUMBS) == 10 and all(0 < x < 3 and 0 < y < 3 for x, y in CRUMBS)
    # ten pieces of 0.6 by 1.5: nobody shares. Nine strips: two share and are 2.3 cm apart. Nine squares: at most 1.42
    assert share(lambda c: (floor(c[0] / .6), floor(c[1] / 1.5))) == []
    strips = share(lambda c: floor(c[1] * 3))
    assert round(max(dist(*v) for v in strips), 1) == 2.3 and round(sqrt(9 + 1 / 9), 2) == 3.02
    squares = share(lambda c: (floor(c[0]), floor(c[1])))
    assert squares and all(dist(a, b) <= sqrt(2) for v in squares for a, b in combinations(v, 2)) and 1.41 < sqrt(2) < 1.42 < TONGS
    assert [c for c in CRUMBS if c[0] == 2] == [(2.0, 2.71)] and share(lambda c: (floor(c[0] - .001), floor(c[1])))
    # the stamps from 1 to 20 pennies
    assert len(CHAINS) == 10 and sorted(x for c in CHAINS for x in c) == list(range(1, 21))
    assert all(b % a == 0 for c in CHAINS for a, b in combinations(c, 2)) and no_pair(range(11, 21))
    for n in (3, 4, 5, 6):  # the rule for small cases, all choices: n + 1 numbers from 1 to 2n
        assert not any(no_pair(c) for c in combinations(range(1, 2 * n + 1), n + 1)) and no_pair(range(n + 1, 2 * n + 1))
    # the days
    assert TOTALS == [0, 3, 7, 10, 11, 13] and LEFT == [0, 3, 2, 0, 1, 3]
    assert sum(DAYS[:3]) == 10 and sum(DAYS[1:]) == 10
    assert all(runs(r, n) for n in (2, 3, 4, 5) for r in product(range(n), repeat=n))
    assert not runs([1] * 4, 5) and not runs([1] * 8, 9)
    # the parcels
    assert 2 ** 10 - 1 == 1023 and sum(range(91, 101)) == 955 and sum(ONE) == sum(TWO) == 58 and 7 + 31 == 38
    # the questions
    assert no_pair([6, 7, 8, 9, 10, 11, 13, 15, 17, 19]) and sqrt(2) / 2 < .71
    print('ok')
