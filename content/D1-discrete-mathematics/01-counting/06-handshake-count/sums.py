"""The numbers of D1 1.6: nine guests, thirteen handshakes and a paw, the numbers 3, 3, 1, 1, and fourteen ends of bridges."""
from itertools import combinations, product

# the guests in the order of the picture: 0 Oliver, 1 baker, 2 Alice, 3 Abel, 4 tall clerk, 5 broad clerk, 6 Brennisk, 7 ropemaker, 8 night watch
GUESTS = 9
SHAKES = [(i, (i + 1) % GUESTS) for i in range(GUESTS)] + [(1, 5), (2, 6), (3, 7), (4, 8)]
SMALL = [(0, 1), (1, 2)]        # Alice and Oliver, Oliver and Brennisk
PARTS = {'north': 3, 'island': 5, 'south': 3, 'east': 3}
BRIDGES = [('north', 'island'), ('north', 'island'), ('south', 'island'), ('south', 'island'), ('island', 'east'), ('north', 'east'), ('south', 'east')]


def numbers(n, shakes):
    """For each guest, in how many handshakes he was."""
    return [sum(i in s for s in shakes) for i in range(n)]


def odd(ns):
    return sum(k % 2 for k in ns)


def parties(n):
    """All parties of n guests in which two guests shake hands at most once."""
    pairs = list(combinations(range(n), 2))
    for bits in product((0, 1), repeat=len(pairs)):
        yield [p for p, b in zip(pairs, bits, strict=True) if b]


if __name__ == '__main__':
    assert numbers(3, SMALL) == [1, 2, 1] and sum(numbers(3, SMALL)) == 4 == 2 * len(SMALL)
    ns = numbers(GUESTS, SHAKES)
    assert ns == [2] + [3] * 8 and len(set(SHAKES)) == 13 and sum(ns) == 26 == 2 * 13 and odd(ns) == 8
    assert 9 * 3 == 27 == 2 * 13 + 1
    cat = numbers(10, [*SHAKES, (0, 9)])
    assert cat == [3] * 9 + [1] and sum(cat) == 28 == 2 * 14 and odd(cat) == 10
    # each handshake changes two guests, so the number of odd ones changes by 2, 0 or -2; tested along the whole supper
    for k in range(len(SHAKES)):
        a, b = numbers(GUESTS, SHAKES[:k]), numbers(GUESTS, SHAKES[:k + 1])
        i, j = SHAKES[k]
        assert odd(b) - odd(a) == {0: 2, 1: 0, 2: -2}[a[i] % 2 + a[j] % 2]
    # a test on all 1024 parties of five guests; the proof is in the text
    assert sum(1 for _ in parties(5)) == 1024 and all(odd(numbers(5, p)) % 2 == 0 and sum(numbers(5, p)) == 2 * len(p) for p in parties(5))
    # 3, 3, 1, 1: no party with at most one handshake for two guests, but one if two guests shake twice
    assert not any(sorted(numbers(4, p)) == [1, 1, 3, 3] for p in parties(4))
    twice = [(0, 1), (0, 1), (0, 2), (1, 3)]
    assert [sum(i in s for s in twice) for i in range(4)] == [3, 3, 1, 1] and len(twice) == 4
    # bridges
    assert {p: sum(p in b for b in BRIDGES) for p in PARTS} == PARTS and sum(PARTS.values()) == 14 == 2 * len(BRIDGES)
    # questions: ball, roads, six guests
    assert 12 * 5 + 20 * 6 == 180 and 180 / 2 == 90 and 180 / 3 == 60
    assert 15 * 5 == 75 and 14 * 5 / 2 == 35
    assert {numbers(6, p)[5] for p in parties(6) if numbers(6, p)[:5] == [1, 2, 3, 4, 5]} == {3}
    town = [(i, (i + d) % 14) for i in range(14) for d in (1, 2)] + [(i, i + 7) for i in range(7)]
    assert numbers(14, town) == [5] * 14 and len(town) == 35
