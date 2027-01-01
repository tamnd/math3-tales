"""The numbers of the workshop of D11 7: paper strips, the wheel of seven arrows, beans in rows, and the puzzles."""
from itertools import accumulate, combinations, product
from math import comb

STRIP = (0, 1, 0, 0, 1, 1, 0)  # the message of Figure 1: 1 is cut, 0 is not cut
WHEELS = [(-1, 1, 1, -1, -1, 1, 1), (1, -1, 1, 1, 1, -1, -1), (1, 1, -1, 1, -1, -1, 1), (1, 1, -1, 1, 1, -1, 1), (1, -1, 1, -1, -1, 1, -1)]


def pieces(message):
    out = [1]
    for a in message:
        if a:
            out.append(1)
        else:
            out[-1] += 1
    return tuple(out)


def message(strip):
    return tuple(a for i, p in enumerate(strip) for a in ([1] if i else []) + [0] * (p - 1))


def strips(squares):
    """(all, those that a half turn does not change, the pairs of the others)"""
    every = [pieces(m) for m in product((0, 1), repeat=squares - 1)]
    alone = [s for s in every if s == s[::-1]]
    return every, alone, sorted({max(s, s[::-1]) for s in every if s != s[::-1]}, reverse=True)


def heights(row):
    return list(accumulate(row, initial=0))


def turn(row, k):
    return row[k:] + row[:k]


def good_starts(row):
    """The good starts as places 1, 2, 3 and so on."""
    return [k + 1 for k in range(len(row)) if min(heights(turn(row, k))[1:]) > 0]


def last_lowest(row):
    h = heights(row)[:-1]
    return max(k for k, v in enumerate(h) if v == min(h)) + 1


def ways(n, top=None):
    """All ways to lay n beans in rows of different lengths, the longest row first."""
    top = n if top is None else top
    return [()] if n == 0 else [(k,) + w for k in range(min(n, top), 0, -1) for w in ways(n - k, k - 1)]


def stair(w):
    s = 1
    while s < len(w) and w[s] == w[s - 1] - 1:
        s += 1
    return s


def move(w):
    """The partner of w, or None if the move does not lead to a way of the list."""
    b, s = w[-1], stair(w)
    if b <= s:
        if len(w) - 1 < b:
            return None
        return tuple(r + (i < b) for i, r in enumerate(w[:-1]))
    new = tuple(r - (i < s) for i, r in enumerate(w)) + (s,)
    return new if all(x > y for x, y in zip(new, new[1:], strict=False)) else None


def lists(n):
    """(ways with an even number of rows, ways with an odd number of rows, ways without a partner)"""
    w = ways(n)
    return sum(len(x) % 2 == 0 for x in w), sum(len(x) % 2 for x in w), [x for x in w if move(x) is None]


def push(heaps):
    heaps = sorted(heaps, reverse=True)
    while any(heaps.count(h) >= 3 for h in heaps):
        h = next(h for h in heaps if heaps.count(h) >= 3)
        for _ in range(3):
            heaps.remove(h)
        heaps = sorted(heaps + [3 * h], reverse=True)
    return tuple(heaps)


def big(n):
    """Even and odd ways for a large n, by adding the sizes one after the other."""
    even, odd = [1] + [0] * n, [0] * (n + 1)
    for k in range(1, n + 1):
        for m in range(n, k - 1, -1):
            even[m], odd[m] = even[m] + odd[m - k], odd[m] + even[m - k]
    return even[n], odd[n]


if __name__ == '__main__':
    assert pieces(STRIP) == (2, 3, 1, 2) and pieces(STRIP[::-1]) == (2, 1, 3, 2) and message((2, 3, 1, 2)) == STRIP
    for n in range(1, 11):
        every, alone, pairs = strips(n)
        assert len(set(every)) == 2 ** (n - 1) == len(alone) + 2 * len(pairs) and all(pieces(message(s)) == s for s in every)
    assert [(len(a), len(b), len(c)) for a, b, c in map(strips, (4, 5, 8))] == [(8, 4, 2), (16, 4, 6), (128, 16, 56)]
    assert set(strips(4)[1]) == {(4,), (2, 2), (1, 2, 1), (1, 1, 1, 1)} and strips(4)[2] == [(3, 1), (2, 1, 1)]
    assert [good_starts(w) for w in WHEELS] == [[6], [3], [7], [1, 4, 7], []] and [sum(w) for w in WHEELS] == [1, 1, 1, 3, -1]
    for up in range(8):
        for down in range(8 - up):
            if up + down:
                for c in combinations(range(up + down), up):
                    w = tuple(1 if i in c else -1 for i in range(up + down))
                    assert len(good_starts(w)) == max(0, up - down)
                    assert up != down + 1 or good_starts(w) == [last_lowest(w)]
    # the beans: the move is its own way back, and changes the number of rows by one
    left = {}
    for n in range(1, 41):
        for w in ways(n):
            v = move(w)
            if v is None:
                left.setdefault(n, []).append(w)
            else:
                assert sum(v) == n and move(v) == w and abs(len(v) - len(w)) == 1
    assert sorted(left) == [1, 2, 5, 7, 12, 15, 22, 26, 35, 40] and all(len(v) == 1 for v in left.values())
    for r in range(1, 5):
        a, b = r * (3 * r - 1) // 2, r * (3 * r + 1) // 2
        assert left[a] == [tuple(range(2 * r - 1, r - 1, -1))] and left[b] == [tuple(range(2 * r, r, -1))]
    assert left[12] == [(5, 4, 3)] and left[15] == [(6, 5, 4)] and left[22] == [(7, 6, 5, 4)] and left[26] == [(8, 7, 6, 5)]
    assert [lists(n)[:2] for n in range(5, 13)] == [(2, 1), (2, 2), (3, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 8)]
    assert move((5, 4)) == (4, 3, 2) and move((8,)) == (7, 1) and move((6, 2)) == (5, 2, 1) and move((5, 3)) == (4, 3, 1)
    assert move((7,)) == (6, 1) and move((5, 2)) == (4, 2, 1) and move((4, 3)) is None and move((3, 2)) is None
    # the puzzles
    assert comb(9, 3) == 84 == 9 * 8 * 7 // 6 == sum(len(s) == 4 for s in strips(10)[0])
    assert pieces((1, 0, 0, 1, 1, 0, 0)) == (1, 3, 1, 3) and message((3, 1, 3, 1)) == (0, 0, 1, 1, 0, 0, 1)
    assert comb(11, 5) == 462 == 11 * 42
    assert [comb(5, k) for k in range(4)] == [1, 5, 10, 10] and 1 - 5 + 10 - 10 == -4 == -comb(4, 3)
    assert push([1] * 12) == (9, 3)
    orders = [m for m in product((1, 2, 3, 4), repeat=4) if [m.count(c) % 2 for c in (1, 2, 3, 4)] == [1, 1, 0, 0]]
    short = [m for m in orders if set(m) <= {1, 2}]
    fold = {s: [m for m in orders if tuple(c - 2 if c > 2 else c for c in m) == s] for s in short}
    assert (len(orders), len(short)) == (32, 8) and all(len(v) == 4 for v in fold.values()) and sum(map(len, fold.values())) == 32
    hands = list(combinations(range(1, 7), 3))
    step = {1: 2, 2: 3, 3: 1}
    assert len(hands) == 20 and sum(sum(h) % 3 == 0 for h in hands) == 8
    fixed = [h for h in hands if {step.get(c, c) for c in h} == set(h)]
    assert fixed == [(1, 2, 3), (4, 5, 6)]
    for h in hands:
        a = tuple(sorted(step.get(c, c) for c in h))
        b = tuple(sorted(step.get(c, c) for c in a))
        assert h in fixed or sorted(sum(x) % 3 for x in (h, a, b)) == [0, 1, 2]
    assert move((9, 2, 1)) == (10, 2) and move((6, 4, 2)) == (5, 4, 2, 1) and move((5, 4, 3)) is None
    assert sum(range(9, 17)) == 100 and big(12) == (7, 8) and big(100) == (222397, 222396)
    print('7.6: all sums are right')
