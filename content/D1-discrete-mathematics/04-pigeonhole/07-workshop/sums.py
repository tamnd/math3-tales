"""The numbers of the workshop D1 4.7: the ferry game, the lamp at the bedroom window, patience, and the answers of the puzzles."""
from functools import lru_cache
from itertools import combinations, permutations, product
from math import isqrt

QUEUE = (4, 7, 2, 9, 5, 1, 8, 3, 10, 6)
SHEET = ('RRL', 'RLR', 'LRR', 'LLR', 'LRL', 'RLL')  # six columns of three stamps, no four equal corners


def step(state, k):
    """The Up and Down that each free card would get, after card k is laid."""
    up, down = state[k]
    return tuple(None if c is None or j == k else (max(c[0], up + 1), c[1]) if j > k else (c[0], max(c[1], down + 1)) for j, c in enumerate(state))


@lru_cache(None)
def wins(state, stair):
    """Can the player who moves now force the other one to complete the stair?"""
    return any(c and max(c) < stair and not wins(step(state, k), stair) for k, c in enumerate(state))


def good(row, n, stair):
    """The cards that win for the player who moves after this row."""
    state = ((1, 1),) * n
    for x in row:
        assert max(state[x - 1]) < stair
        state = step(state, x - 1)
    return [k + 1 for k, c in enumerate(state) if c and max(c) < stair and not wins(step(state, k), stair)]


def dark(angle, flashes=9):
    """How near the lamp comes to its start, and at which flash first."""
    return min((min(k * angle % 360, -k * angle % 360), k) for k in range(1, flashes + 1))


def deal(cards):
    """Patience: each card goes on the first pile whose top card is higher, or it begins a new pile on the right."""
    piles = []
    for x in cards:
        for p in piles:
            if p[-1] > x:
                p.append(x)
                break
        else:
            piles.append([x])
    return piles


def longest(row):
    up, down = [], []
    for k, x in enumerate(row):
        up.append(1 + max((up[j] for j in range(k) if row[j] < x), default=0))
        down.append(1 + max((down[j] for j in range(k) if row[j] > x), default=0))
    return up, down


if __name__ == '__main__':
    assert good((), 10, 4) == [2, 5, 6, 9] and good((), 9, 4) == [2, 5, 8]
    assert good((), 5, 3) == [2, 3, 4]
    for reply, answer in ((1, 2), (2, 4), (4, 2), (5, 4)):
        assert answer in good((3, reply), 5, 3)
        for last in {1, 2, 4, 5} - {reply, answer}:
            up, down = longest((3, reply, answer, last))
            assert max(up + down) == 3
    best = {a: dark(a)[0] for a in range(360)}
    assert max(best.values()) == 36 and [a for a in best if best[a] == 36] == [36, 108, 252, 324]
    assert dark(51) == (3, 7) and dark(40) == (0, 9) and dark(72) == (0, 5) and dark(37) == (27, 9) and dark(35) == (35, 1)
    assert max(min(min(k * a % 60, -k * a % 60) for k in range(1, 10)) for a in range(60)) == 6
    assert max(dark(a / 100)[0] for a in range(36000)) == 36
    assert deal(QUEUE) == [[4, 2, 1], [7, 5, 3], [9, 8, 6], [10]] and deal(QUEUE[:5]) == [[4, 2], [7, 5], [9]]
    assert longest((3, 8, 5, 1)) == ([1, 2, 2, 1], [1, 1, 2, 3])         # the row of Figure 1
    back, lying = {}, []        # which card lies on top of the pile to the left when a card comes
    for x in QUEUE:
        p = next((k for k, pile in enumerate(lying) if pile[-1] > x), len(lying))
        back[x] = lying[p - 1][-1] if p else None
        lying = deal(QUEUE[:QUEUE.index(x) + 1])
    assert (back[10], back[8], back[5], back[2]) == (8, 5, 2, None)
    assert [c for c in range(1, 10) if all(c * k % 10 for k in range(1, 10))] == [1, 3, 7, 9] and 2 * 5 % 10 == 0
    for row in permutations(range(7)):
        up, down = longest(row)
        piles = deal(row)
        assert len(piles) == max(up) and all(row[k] in piles[u - 1] for k, u in enumerate(up))
        assert max(len(piles), *map(len, piles)) >= isqrt(6) + 1 and max(map(len, piles)) <= max(down)
    assert deal((3, 2, 1, 6, 5, 4, 9, 8, 7)) == [[3, 2, 1], [6, 5, 4], [9, 8, 7]]
    # the puzzles
    stamps = ('RLR', 'LLR', 'RRR', 'LRL', 'RLR', 'LLL', 'RRL')       # the sheet of Figure 5
    assert [stamps[c][r] for c in (0, 4) for r in (0, 2)] == ['R'] * 4
    assert 4 * 4 + 1 == 17 and 39 + 5 == 44
    for n in range(2, 6):       # a party of n: two people know equally many
        pairs = list(combinations(range(n), 2))
        for yes in product((0, 1), repeat=len(pairs)):
            know = [sum(y for p, y in zip(pairs, yes, strict=True) if k in p) for k in range(n)]
            assert len(set(know)) < n
    four = ((0, 0), (1, 0), (0, 1), (1, 1))
    assert all((a[0] + b[0]) % 2 or (a[1] + b[1]) % 2 for a, b in combinations(four, 2))
    six = (0, 1, 2, 3, 4, 5)
    assert all((a + b) % 10 and (a - b) % 10 for a, b in combinations(six, 2))
    assert all(any((a + b) % 10 == 0 or a == b for a, b in combinations(r, 2)) for r in product(range(10), repeat=7) if list(r) == sorted(r))
    rest, seen, digits = 1, [], []
    while rest not in seen:
        seen.append(rest)
        digits.append(rest * 10 // 7)
        rest = rest * 10 % 7
    assert seen == [1, 3, 2, 6, 4, 5] and digits == [1, 4, 2, 8, 5, 7] and rest == 1

    def corners(columns):
        return any(a[i] == a[j] == b[i] == b[j] for a, b in combinations(columns, 2) for i, j in combinations(range(3), 2))
    assert not corners(SHEET)
    kinds = [''.join(c) for c in product('RL', repeat=3)]
    assert all(corners((*six_, c)) for six_ in permutations(kinds, 6) if not corners(six_) for c in kinds)
    # a sheet that repeats a kind has four equal corners at once, so different kinds are enough
    assert all(corners((c, c)) for c in kinds)
    assert 30 + 30 == 60 and 45 + 14 == 59
    print('ok')
