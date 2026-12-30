"""The numbers of A1 4.7: the field with two numbers, boxes of switches and one repaired telegram. figs.py draws from them."""
from itertools import product

FIRST, SECOND, BOTH = (1, 0, 1, 1), (0, 1, 1, 0), (1, 1, 0, 1)
EVEN = [(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
WORD = (1, 0, 1, 1)
SENT = (0, 1, 1, 0, 0, 1, 1)
SPOT = 5
GROUPS = ((1, 3, 5, 7), (2, 3, 6, 7), (4, 5, 6, 7))  # places that the three questions look at


def add(u, v):
    return tuple((a + b) % 2 for a, b in zip(u, v, strict=True))


def ask(w):
    """1 if the number of ones in the group is odd"""
    return tuple(sum(w[p - 1] for p in g) % 2 for g in GROUPS)


GOT = tuple(d ^ (k == SPOT) for k, d in enumerate(SENT, 1))


def encode(m):
    w = [0] * 8
    w[3], w[5], w[6], w[7] = m
    for check, g in zip((1, 2, 4), GROUPS, strict=True):
        w[check] = sum(w[p] for p in g if p != check) % 2
    return tuple(w[1:])


if __name__ == '__main__':
    assert add(FIRST, SECOND) == BOTH
    assert all(add(v, v) == (0,) * 4 for v in product((0, 1), repeat=4))
    assert [2 ** n for n in (1, 2, 3, 4, 8, 32)] == [2, 4, 8, 16, 256, 4294967296]
    # a field: the usual rules, an opposite for each number, a reciprocal for 1
    for a, b, c in product((0, 1), repeat=3):
        assert (a * (b + c)) % 2 == (a * b + a * c) % 2 and ((a + b) % 2 + c) % 2 == (a + (b + c) % 2) % 2
    # even words: closed under sums, and the span of two of them
    assert {w for w in product((0, 1), repeat=3) if sum(w) % 2 == 0} == set(EVEN)
    assert all(add(u, v) in EVEN for u in EVEN for v in EVEN) and add(EVEN[1], EVEN[2]) == EVEN[3]
    assert (*WORD, sum(WORD) % 2) == (1, 0, 1, 1, 1)
    # the plane with four points has three lines through zero, each with two points
    assert len({frozenset(((0, 0), v)) for v in product((0, 1), repeat=2) if any(v)}) == 3
    # Hamming: the word, the spot, the three answers
    assert encode(WORD) == SENT and ask(SENT) == (0, 0, 0)
    assert GOT == (0, 1, 1, 0, 1, 1, 1) and ask(GOT) == (1, 0, 1) and 1 * 1 + 2 * 0 + 4 * 1 == SPOT
    for m in product((0, 1), repeat=4):
        w = encode(m)
        assert ask(w) == (0, 0, 0)
        for k in range(1, 8):
            a, b, c = ask(tuple(d ^ (j == k) for j, d in enumerate(w, 1)))
            assert a + 2 * b + 4 * c == k
    assert sum(ask(w) == (0, 0, 0) for w in product((0, 1), repeat=7)) == 16
    assert ask((1, 0, 0, 0, 1, 1, 0)) == (0, 1, 0) and encode((0, 1, 1, 0)) == (1, 1, 0, 0, 1, 1, 0)
    # two smudges, on places 5 and 6, lead to a wrong repair of place 3
    two = tuple(d ^ (k in (5, 6)) for k, d in enumerate(SENT, 1))
    assert ask(two) == (1, 1, 0) and SENT[2] == two[2]
    # the clock with four hours: 2 has no partner
    assert [2 * k % 4 for k in range(4)] == [0, 2, 0, 2]
    print('ok')
