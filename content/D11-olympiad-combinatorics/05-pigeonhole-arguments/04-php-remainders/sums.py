"""The numbers of D11 5.4. Each number in the text and in the pictures comes from here."""
from itertools import combinations, product

MAN = [25, 47, 64, 82, 104]  # the tickets of the gentleman: one saucer stays empty
LADY = [16, 30, 47, 59, 82]  # the tickets of the lady: no saucer stays empty
FOUR = [30, 51, 64, 82]  # four tickets without a good three
SEVEN = [5, 8, 11, 14, 17, 26, 33]  # seven tickets, and four of them have a sum that 4 divides


def good(tickets, n):
    """The choices of n tickets whose sum n divides."""
    return [t for t in combinations(tickets, n) if sum(t) % n == 0]


def saucers(tickets):
    return [[x for x in tickets if x % 3 == r] for r in range(3)]


def pairs(tickets):
    """Three times two tickets with an even sum out of the first three that are left."""
    left, out = list(tickets), []
    while len(left) >= 3:
        a, b = good(left[:3], 2)[0]
        out.append((a, b))
        left = [x for x in left if x not in (a, b)]
    return out


if __name__ == '__main__':
    triples = list(combinations(MAN, 3))
    assert len(triples) == 10 == 5 * 4 * 3 // (3 * 2 * 1)
    assert good(MAN, 3) == [(25, 64, 82)] and 25 + 64 + 82 == 171 == 3 * 57
    assert [sum(sum(t) % 3 == r for t in triples) for r in range(3)] == [1, 6, 3]
    assert saucers(MAN) == [[], [25, 64, 82], [47, 104]]
    assert [(x // 3, x % 3) for x in MAN] == [(8, 1), (15, 2), (21, 1), (27, 1), (34, 2)] and 8 + 21 + 27 + 1 == 57
    assert saucers(LADY) == [[30], [16, 82], [47, 59]] and 30 + 16 + 47 == 93 == 3 * 31
    # the four tickets that fail
    assert saucers(FOUR) == [[30, 51], [64, 82], []] and good(FOUR, 3) == []
    assert [sum(t) for t in combinations(FOUR, 3)] == [145, 163, 176, 197] and [s % 3 for s in (145, 163, 176, 197)] == [1, 1, 2, 2]
    # all choices of remainders: 2n - 1 tickets are enough and 2n - 2 are not
    for n in (2, 3, 4):
        assert all(good(t, n) for t in product(range(n), repeat=2 * n - 1))
        assert good([0] * (n - 1) + [1] * (n - 1), n) == []
    assert good([0] * 4 + [1] * 4, 5) == []
    bad = {tuple(sorted(t)) for t in product(range(3), repeat=4) if not good(t, 3)}
    assert bad == {(0, 0, 1, 1), (0, 0, 2, 2), (1, 1, 2, 2)}
    # seven tickets in pairs
    assert pairs(SEVEN) == [(5, 11), (8, 14), (17, 33)] and [sum(p) // 2 for p in pairs(SEVEN)] == [8, 11, 25]
    assert 11 + 25 == 36 == 2 * 18 and 8 + 14 + 17 + 33 == 72 == 4 * 18
    print('ok')
