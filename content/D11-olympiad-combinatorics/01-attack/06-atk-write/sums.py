"""The numbers of D11 1.6: the weights 1 to n on two pans, all ways for small n, and the blocks of four."""
from itertools import product


def ways(weights):
    """All ways to put the weights on two pans. The heaviest one is always on the first pan, so no way comes twice."""
    *rest, top = sorted(weights)
    out = []
    for side in product((0, 1), repeat=len(rest)):
        first = [w for w, s in zip(rest, side, strict=True) if s] + [top]
        out.append((first, [w for w, s in zip(rest, side, strict=True) if not s]))
    return out


def works(weights):
    return any(sum(a) == sum(b) for a, b in ways(weights))


def blocks(n):
    """The division of the tale: 1 + 2 = 3 first if n leaves the remainder 3, then from each four the outer two against the inner two."""
    one, two = ([1, 2], [3]) if n % 4 == 3 else ([], [])
    for a in range(len(one + two) + 1, n + 1, 4):
        one += [a, a + 3]
        two += [a + 1, a + 2]
    return one, two


FIVE = ways(range(1, 6))

if __name__ == '__main__':
    good = [n for n in range(1, 17) if works(range(1, n + 1))]
    assert good == [3, 4, 7, 8, 11, 12, 15, 16]
    for n in range(1, 401):
        total = n * (n + 1) // 2
        assert (total % 2 == 0) == (n % 4 in (0, 3))
        if n % 4 in (0, 3):
            one, two = blocks(n)
            assert sorted(one + two) == list(range(1, n + 1)) and sum(one) == sum(two)
    assert [n * (n + 1) // 2 for n in range(1, 11)] == [1, 3, 6, 10, 15, 21, 28, 36, 45, 55]
    assert 1 + 2 + 4 + 7 == 3 + 5 + 6 and 1 + 4 + 5 + 8 == 2 + 3 + 6 + 7 and blocks(7) == ([1, 2, 4, 7], [3, 5, 6])
    assert len(FIVE) == 16 and all(sum(a) != sum(b) for a, b in FIVE) and len(ways(range(1, 7))) == 32
    assert 2 ** 49 == 562_949_953_421_312 and 17e6 < 2 ** 49 / (365.25 * 86400) < 18e6
    assert blocks(15) == ([1, 2, 4, 7, 8, 11, 12, 15], [3, 5, 6, 9, 10, 13, 14]) and sum(blocks(15)[0]) == 60
    assert blocks(8)[0][2:] == [5, 8] and 5 + 8 == 6 + 7 == 13 and 100 // 4 == 25 and 91 % 4 == 3
    assert not works([1, 1, 4]) and min(abs(sum(a) - sum(b)) for a, b in ways([1, 1, 4])) == 2
    three = {}
    for n in range(1, 9):
        loads = ([sum(w for w, p in zip(range(1, n + 1), pan, strict=True) if p == k) for k in range(3)] for pan in product(range(3), repeat=n))
        three[n] = any(a == b == c for a, b, c in loads)
    assert three == {1: False, 2: False, 3: False, 4: False, 5: True, 6: True, 7: False, 8: True}
    print('ok')
