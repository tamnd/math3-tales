"""The numbers of the workshop of D1 Chapter 1: nine cups, a tray of beans, sixteen handfuls, and eight puzzles."""
from itertools import combinations, product

N = 9
WISHES = [{1, 4}, {1, 6}, {2, 5, 8}, {1, 3, 6, 8}, {1, 2, 4, 5, 7, 8}]
TRAY = [[2, 1, 3, 2, 1], [1, 3, 2, 2, 3], [3, 2, 1, 2, 2], [2, 2, 3, 1, 3]]
TAKEN = (2, 3)                  # the first visit: a bean goes out of this box (row, column, from 0)
MOVED = ((1, 2), (3, 1))        # the second visit: a bean goes from the first box to the second
MOVES = [1, 2, 1, 3, 1, 2, 1, 4, 1, 2, 1, 3, 1, 2, 1]


def cups(pairs):
    """The cups that stand up after the handshakes i with i + 1 for each i in pairs (9 with 1)."""
    up = set()
    for i in pairs:
        up ^= {i, i % N + 1}
    return up


def ways(wish):
    """All sets of neighbours that fulfil a wish, the shortest first. To use a pair twice changes nothing."""
    return [p for k in range(N + 1) for p in combinations(range(1, N + 1), k) if cups(p) == wish]


def margins(tray):
    return [sum(r) for r in tray], [sum(c) for c in zip(*tray, strict=True)]


def changed(tray, box, by):
    return [[v + by * ((i, j) == box) for j, v in enumerate(r)] for i, r in enumerate(tray)]


if __name__ == '__main__':
    assert [[len(p) for p in ways(w)] for w in WISHES] == [[3, 6], [4, 5], [], [4, 5], [3, 6]]
    assert [ways(w)[:1] for w in WISHES] == [[(1, 2, 3)], [(6, 7, 8, 9)], [], [(1, 2, 6, 7)], [(1, 4, 7)]]
    # the first wish step by step: 'no' for the pair 9 and 1 gives three handshakes, 'yes' gives the other six
    assert ways({1, 4}) == [(1, 2, 3), (4, 5, 6, 7, 8, 9)] and cups((2, 3, 4)) == {2, 5}
    even = [set(c) for k in range(0, N + 1, 2) for c in combinations(range(1, N + 1), k)]
    assert len(even) == 256 and {frozenset(cups(p)) for k in range(N + 1) for p in combinations(range(1, N + 1), k)} == set(map(frozenset, even))
    assert all(len(ways(w)) == 2 and sum(map(len, ways(w))) == 9 for w in even)     # so the shortest way has at most 4
    # beans
    assert margins(TRAY) == ([9, 11, 10, 11], [8, 8, 9, 7, 9]) and sum(margins(TRAY)[0]) == 41
    assert margins(changed(TRAY, TAKEN, -1)) == ([9, 11, 9, 11], [8, 8, 9, 6, 9])
    second = changed(changed(TRAY, MOVED[0], -1), MOVED[1], 1)
    assert margins(second) == ([9, 10, 10, 12], [8, 9, 8, 7, 9]) and min(map(min, second)) >= 0
    # handfuls: 15 moves through all 16
    now, seen = set(), [frozenset()]
    for m in MOVES:
        now ^= {m}
        seen.append(frozenset(now))
    assert len(MOVES) == 15 and len(set(seen)) == 16
    # puzzles
    assert 5 / 5 * 11 == 11
    assert sum(k % 2 == 0 or k % 5 == 0 for k in range(1, 101)) == 60 == 50 + 20 - 10
    assert sum(a != d and b != c for a, d in product(range(3), repeat=2) for b, c in product(range(4), repeat=2)) == 72 == 3 * 4 * 3 * 2
    assert 4 * 10 != 5 * 7 and 12 * 4 / 3 == 16
    assert len(list(combinations(range(9), 2))) == 36 == 9 * 8 / 2 and 9 * 5 % 2
    assert sum(sum(w) % 2 == 0 for w in product((0, 1), repeat=10)) == 512
