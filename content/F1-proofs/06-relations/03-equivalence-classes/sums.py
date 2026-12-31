"""The numbers of F1 6.3: thirteen houses, walks in steps of four, and the classes that come from them."""
from fractions import Fraction

HOUSES = range(13)  # 0 is the house that the town forgot
STEP = 4


def same(a, b, n=STEP):
    return (b - a) % n == 0


def guild(a, houses=HOUSES, n=STEP):
    return frozenset(x for x in houses if same(a, x, n))


def near(a, houses=HOUSES):
    return frozenset(x for x in houses if abs(x - a) <= 1)


GUILDS = sorted({guild(a) for a in HOUSES}, key=min)

if __name__ == '__main__':
    assert [sorted(g) for g in GUILDS] == [[0, 4, 8, 12], [1, 5, 9], [2, 6, 10], [3, 7, 11]]
    for a in HOUSES:
        assert a in guild(a) and all(same(a, a, n) for n in range(1, 9))
        for b in HOUSES:
            assert same(a, b) == same(b, a) == (guild(a) == guild(b)) == (a % 4 == b % 4)
            assert guild(a) == guild(b) or not guild(a) & guild(b)
            assert all(same(a, c) for c in HOUSES if same(a, b) and same(b, c))
    assert (9 - 1, 5 - 9, 7 - 7, 5 - 1, 5 - 2) == (8, -4, 0, 4, 3) and not same(2, 5)
    assert guild(4) == guild(12) and 0 in guild(4) and near(1) == {0, 1, 2} and near(2) == {1, 2, 3} and near(1) & near(2)
    assert len({guild(a, n=3) for a in HOUSES}) == 3
    assert guild(13, range(17)) == guild(1, range(17)) == {1, 5, 9, 13} and guild(16, range(17)) == {0, 4, 8, 12, 16}
    pairs = [(1, 2), (2, 4), (3, 6), (2, 3), (4, 6)]
    assert [p for p in pairs if p[0] * 2 == p[1] * 1] == [(1, 2), (2, 4), (3, 6)] and Fraction(2, 3) == Fraction(4, 6)
    print('ok')
