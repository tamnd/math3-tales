"""The numbers of F1 8.4. A test of many cases is not a proof. The proof stands in the tale."""
from math import gcd

LEFT, RIGHT = 252, 198


def cuts(a, b):
    """The scissors: (long cord, short cord, what sticks out) for each cut, until both cords have the same length."""
    out = []
    while a != b:
        a, b = max(a, b), min(a, b)
        out.append((a, b, a - b))
        a = a - b
    return out


def divisions(a, b):
    """Euclid's algorithm: the lines a = q * b + r until the rest is 0."""
    out = []
    while b:
        out.append((a, b, a // b, a % b))
        a, b = b, a % b
    return out


def rods(*lengths):
    """All rods that fit each of the lengths, the largest of which is not 0."""
    return [d for d in range(1, max(lengths) + 1) if all(n % d == 0 for n in lengths)]


CUTS = cuts(LEFT, RIGHT)
LINES = divisions(LEFT, RIGHT)
ROD = 18

if __name__ == '__main__':
    assert CUTS == [(252, 198, 54), (198, 54, 144), (144, 54, 90), (90, 54, 36), (54, 36, 18), (36, 18, 18)]
    assert LINES == [(252, 198, 1, 54), (198, 54, 3, 36), (54, 36, 1, 18), (36, 18, 2, 0)]
    assert rods(LEFT, RIGHT) == [1, 2, 3, 6, 9, 18] == rods(ROD)
    assert all(rods(a, b) == rods(b, c) == rods(ROD) for a, b, c in CUTS)
    cat = [b for _, b, _ in CUTS]
    assert cat == [198, 54, 54, 54, 36, 18] and sum(cat) == 414 and all(x % ROD == 0 for x in cat) and sum(cat) + 2 * ROD == LEFT + RIGHT
    assert LEFT == 14 * ROD and RIGHT == 11 * ROD and 14 + 11 == 25 and gcd(14, 11) == 1
    assert 2 * RIGHT == 396 and RIGHT - ROD + 1 == 181 and 99 + 99 == RIGHT
    # the wrong pair
    assert divisions(8, 3) == [(8, 3, 2, 2), (3, 2, 1, 1), (2, 1, 2, 0)] and gcd(8, 3) == 1 and gcd(8, 2) == 2
    assert [r for *_, r in divisions(21, 13)] == [8, 5, 3, 2, 1, 0]
    assert divisions(RIGHT, LEFT)[0] == (198, 252, 0, 198)
    assert gcd(LEFT, RIGHT, 120) == 6 and divisions(18, 120)[1:] == [(120, 18, 6, 12), (18, 12, 1, 6), (12, 6, 2, 0)]
    for a in range(1, 121):
        for b in range(1, 121):
            lines = divisions(a, b)
            assert lines[-1][1] == gcd(a, b) == max(rods(a, b)) and len(lines) <= b
            assert a < b or a % b < a / 2
            assert rods(a, b) == rods(gcd(a, b))
            if a > b:
                assert len(lines) <= 5 * len(str(b))
    assert 10 < 2**4 and 10**50 < 2 ** (4 * 50) == 2**200 and 2 * 200 == 400
