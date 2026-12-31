"""The numbers of F1 8.5. A test of many cases is not a proof. The proof stands in the tale."""
from itertools import accumulate
from math import gcd, lcm

SMALL, LARGE = 3, 5
RECIPES = {1: (2, -1), 2: (-1, 1), 3: (1, 0), 4: (3, -1), 5: (0, 1), 6: (2, 0), 7: (4, -1), 8: (1, 1)}  # jugs of 3 and jugs of 5
STEPS = [3, 3, 3, -5]  # what goes into the tub, and what comes out
LEVELS = list(accumulate(STEPS))
WET = [6, 6, 6, -15, 6, 15, -6, -15, 6]  # the start of Oliver's list with jugs of 6 and 15
WET_LEVELS = list(accumulate(WET))
CORDS = [(54, 1, -1), (36, -3, 4), (18, 4, -5)]  # cord, times 252, times 198


def amounts(a, b, reach=40):
    """All combinations a * x + b * y with x and y from -reach to reach."""
    return {a * x + b * y for x in range(-reach, reach + 1) for y in range(-reach, reach + 1)}


if __name__ == '__main__':
    assert all(SMALL * x + LARGE * y == c for c, (x, y) in RECIPES.items())
    assert LEVELS == [3, 6, 9, 4]
    assert SMALL * -2 + LARGE * 2 == 4 and 3 * 5 - 5 * 3 == 0 and (3 - 5, -1 + 3) == (-2, 2)
    assert 1 == 2 * 3 - 5 and all((2 * c) * 3 - c * 5 == c for c in range(200)) and 3 - 5 == -2
    assert WET_LEVELS == [6, 12, 18, 3, 9, 24, 18, 3, 9] and all(x % 3 == 0 for x in WET_LEVELS)
    assert 15 - 2 * 6 == 3 and 5 == 2 * 2 + 1 and 5 - 2 * (5 - 3) == 1 and 15 == 2 * 6 + 3
    assert all(252 * x + 198 * y == c for c, x, y in CORDS) and 4 * 252 == 1008 and 5 * 198 == 990
    assert 36 == 198 - 3 * 54 and 18 == 54 - 36
    # the recipe for 18 in short lines, and five small jugs out with three large ones in
    assert 36 == 198 - 3 * 252 + 3 * 198 == 4 * 198 - 3 * 252 and 18 == (252 - 198) - (4 * 198 - 3 * 252) == 4 * 252 - 5 * 198
    assert 3 * 5 - 5 * 3 == 0 and (3 * 3 - 5) + (3 * 5 - 5 * 3) == 2 * 5 - 2 * 3 == 4
    assert 9 - 2 * 4 == 1 == gcd(4, 9) and lcm(4, 6) == 12 and gcd(4, 6) * 12 == 24 == 4 * 6 and 6 % 4
    for a in range(1, 16):
        for b in range(1, 16):
            made = amounts(a, b)
            least = min(c for c in made if c > 0)
            assert least == gcd(a, b) and all(c % least == 0 for c in made)
            assert set(range(-30, 31)) & made == {c for c in range(-30, 31) if c % least == 0}
            assert a * b == gcd(a, b) * lcm(a, b)
            for c in range(1, 40):
                if gcd(a, b) == 1 and b * c % a == 0:
                    assert c % a == 0
                assert (a * c % lcm(a, b) == 0) == (a * c % b == 0)
    assert 12 == 4 * 3 == 6 * 2 and 12 % 24 and gcd(4, 6) == 2 and 6 * 4 % 4 == 0  # not coprime
    assert lcm(6, 15) == 30 and gcd(6, 15) * 30 == 90 == 6 * 15 and gcd(252, 198) * lcm(252, 198) == 252 * 198 and lcm(252, 198) == 2772
    assert 6 * 4 == 24 and 24 % 8 == 0 and 6 % 8 and 4 % 8  # 8 divides 6 * 4 and neither of them
    assert 3 * 2 - 4 == 2 and gcd(3, 4) == 1
    assert 21 * 1 - 10 * 2 == 1 and gcd(10, 21) == 1 and gcd(9, 12) == 3
