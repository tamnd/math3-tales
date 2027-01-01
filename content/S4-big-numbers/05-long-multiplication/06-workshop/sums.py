"""Each number of the workshop of S4 Chapter 5, recomputed."""
from itertools import permutations


def parts(a, b, x, y):
    return [x * y, (a - x) * y, x * (b - y), (a - x) * (b - y)]


def floors(digits):
    """All floors that four digit cards can make, each floor once."""
    return {tuple(sorted((10 * a + b, 10 * c + d))) for a, b, c, d in permutations(digits)}


if __name__ == '__main__':
    assert parts(24, 15, 20, 10) == [200, 40, 100, 20] and parts(24, 15, 12, 10) == [120, 120, 60, 60] and parts(24, 15, 14, 5) == [70, 50, 140, 100]
    assert all(sum(parts(a, b, x, y)) == a * b for a, b in ((24, 15), (37, 24), (46, 25)) for x in range(1, a) for y in range(1, b))
    assert 72 * 53 == 3816 and 73 * 52 == 3796 and max(a * b for a, b in floors((2, 3, 5, 7))) == 3816
    # the greatest floor has the two largest digits as tens, and the larger one of them stands beside the smallest digit
    for cards in {tuple(sorted(p)) for p in permutations(range(1, 10), 4)}:
        d, c, b, a = cards
        best = max(x * y for x, y in floors(cards))
        assert best == (10 * a + d) * (10 * b + c) and best > (10 * a + c) * (10 * b + d)
    assert (20 + 3) * (10 + 4) == 200 + 3 * 10 + 4 * 2 * 10 + 3 * 4 == 200 + 110 + 12 == 322 and 24 * 15 == 200 + 4 * 10 + 5 * 2 * 10 + 20 == 360
    arm, inside, sheet = 5, 31, 30                                                 # the corner of card closes each floor up to 30 by 30
    assert all(inside >= side for side in range(1, sheet + 1)) and inside + arm == 36 and 36 * 5 == 180 and sheet * 5 == 150
    assert 70 * 3 + 50 * 2 == 310 and 70 * 2 + 50 * 3 == 290 and 2 * 3 == 6 and 3500 + 310 + 6 == 3816 and 3500 + 290 + 6 == 3796
    assert sorted(parts(12, 42, 10, 40)) == sorted(parts(21, 24, 20, 20)) == [4, 20, 80, 400] and 1976 * 10 == 19760
    assert 300 + 20 + 6 == 326 and 30 * 3 == 90 and 326 + 90 == 32 * 13 == 416                                          # puzzle 1
    assert 3 * 415 == 1245 and 1245 - 10 == 1235 and 1000 + 200 + 10 * (1 + 1) * 3 + 5 == 1265                           # puzzle 2
    assert [a for a in range(30, 40) if 200 < a * 6 < 300 and a * 6 % 10 == 2] == [37]  # puzzle 3
    assert 37 * 6 == 222 and 37 * 40 == 1480 and 37 * 46 == 1702
    assert 52 * 8 + 52 * 3 == 572 and 52 * 38 == 1976 == 76 + 1900 and 50 * 30 == 1500 and 60 * 40 == 2400               # puzzle 4
    assert 204 * 13 == 2652 and 24 * 13 == 312 and 240 * 13 == 3120                                                      # puzzle 5
    assert 43 * 2 == 86 == 80 + 6 and 43 * 10 == 430 == 400 + 30 and 12 * 3 == 36 == 30 + 6 and 12 * 40 == 480 == 400 + 80 and 86 + 430 == 36 + 480 == 516
    assert 12 * 42 == 21 * 24 == 504 and 13 * 42 == 546 and 31 * 24 == 744 and 12 * 63 == 21 * 36 == 756                 # puzzle 7
    for a, b, c, d in ((a, b, c, d) for a in range(1, 10) for b in range(1, 10) for c in range(1, 10) for d in range(1, 10)):
        assert ((10 * a + b) * (10 * c + d) == (10 * b + a) * (10 * d + c)) == (a * c == b * d)
