"""The numbers of the workshop of D11 8: posts on wheels, jumping coins, cardboard hooks, and the puzzles.

A square is (row, column), both from 1. It is black if the sum of both numbers is even."""
from itertools import combinations


def floor(a, b):
    return [(r, c) for r in range(1, a + 1) for c in range(1, b + 1)]


def black(q):
    return sum(q) % 2 == 0


def sides(q, a=6, b=6):
    r, c = q
    return [(y, x) for y, x in ((r - 1, c), (r, c - 1), (r, c + 1), (r + 1, c)) if 1 <= y <= a and 1 <= x <= b]


def boards(posts, a=6, b=6):
    """As many boards of two squares as the floor takes beside the posts."""
    posts, mate = set(posts), {}

    def find(p, seen):
        for q in sides(p, a, b):
            if q in posts or q in seen:
                continue
            seen.add(q)
            if q not in mate or find(mate[q], seen):
                mate[q] = p
                return True
        return False
    for p in floor(a, b):
        if black(p) and p not in posts:
            find(p, set())
    return sorted(tuple(sorted(x)) for x in mate.items())


def shut_corner(posts):
    return [q for q in ((1, 1), (1, 6), (6, 1), (6, 6)) if q not in posts and set(sides(q)) <= set(posts)]


ASIDE = [(1, 2), (2, 1)]  # two posts on white
PAIR = [(3, 3), (3, 4)]
ROOM = [(1, 3), (2, 3), (3, 1), (3, 2)]  # a room of four squares in the corner
SHUT = [(1, 2), (2, 1), (4, 4), (5, 3)]
EDGE = [(1, 2), (1, 4), (2, 3), (3, 3), (4, 4), (5, 5)]


def tiling(free, shapes):
    """One covering of the squares by the shapes, or None. Goes through all cases."""
    free, dead = frozenset(free), set()

    def go(rest):
        if not rest:
            return []
        if rest in dead:
            return None
        r, c = min(rest)
        for shape in shapes:
            p = [(r + y, c + x) for y, x in shape]
            if all(q in rest for q in p):
                more = go(rest - frozenset(p))
                if more is not None:
                    return [p, *more]
        dead.add(rest)
        return None
    return go(free)


HOOK = [((0, 0), (0, 1), (1, 0)), ((0, 0), (0, 1), (1, 1)), ((0, 0), (1, 0), (1, 1)), ((0, 0), (1, 0), (1, -1))]
THREE = [((0, 0), (0, 1), (0, 2)), ((0, 0), (1, 0), (2, 0))]
ELL = [s for s in (((0, 0), (1, 0), (2, 0), (2, 1)), ((0, 0), (1, 0), (2, 0), (2, -1)), ((0, 0), (0, 1), (1, 0), (2, 0)), ((0, 0), (0, 1), (1, 1), (2, 1)),
                   ((0, 0), (0, 1), (0, 2), (1, 0)), ((0, 0), (0, 1), (0, 2), (1, 2)), ((0, 0), (1, 0), (1, 1), (1, 2)), ((0, 0), (1, 0), (1, -1), (1, -2)))]


def hooks(n, coin):
    return tiling([q for q in floor(n, n) if q != coin], HOOK)


def jump(coins, a, b):
    """The coin on a jumps over the coin on b, and b is taken away."""
    to = (2 * b[0] - a[0], 2 * b[1] - a[1])
    assert a in coins and b in coins and to not in coins and abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1
    return (coins - {a, b}) | {to}


def trick(coins, strip, helper):
    """Three jumps take away a strip of three. The helper stands beside the first coin of the strip and ends where it began."""
    first, second, third = strip
    away = (2 * first[0] - helper[0], 2 * first[1] - helper[1])
    coins = jump(coins, helper, first)
    coins = jump(coins, third, second)
    return jump(coins, away, first)


# the five strips for four by four coins, each with its helper
STRIPS = [([(4, 4), (3, 4), (2, 4)], (4, 3)), ([(1, 2), (1, 3), (1, 4)], (2, 2)), ([(4, 3), (3, 3), (2, 3)], (4, 2)),
          ([(3, 1), (2, 1), (1, 1)], (3, 2)), ([(4, 2), (3, 2), (2, 2)], (4, 1))]
# eight strips for five by five
MORE = [([(3, 1), (4, 1), (5, 1)], (3, 2)), ([(1, 5), (2, 5), (3, 5)], (1, 4)), ([(3, 4), (2, 4), (1, 4)], (3, 3)), ([(3, 2), (4, 2), (5, 2)], (3, 3)),
        ([(1, 3), (1, 2), (1, 1)], (2, 3)), ([(5, 5), (5, 4), (5, 3)], (4, 5)), ([(4, 3), (4, 4), (4, 5)], (3, 3)), ([(2, 3), (2, 2), (2, 1)], (3, 3))]


def fewest(n):
    """The smallest number of coins that can be left from n by n coins. Goes through all positions."""
    seen, todo, best = set(), [frozenset(floor(n, n))], n * n
    while todo:
        coins = todo.pop()
        best = min(best, len(coins))
        for r, c in coins:
            for y, x in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                b, to = (r + y, c + x), (r + 2 * y, c + 2 * x)
                if b in coins and to not in coins:
                    new = (coins - {(r, c), b}) | {to}
                    low, left = min(p for p, _ in new), min(q for _, q in new)
                    new = frozenset((p - low, q - left) for p, q in new)
                    if new not in seen:
                        seen.add(new)
                        todo.append(new)
    return best


if __name__ == '__main__':
    # posts
    assert all(not black(q) for q in ASIDE) and len(boards(ASIDE)) == 16 and len(boards(PAIR)) == 17
    assert len(boards(ROOM)) == 16 and sum(map(black, ROOM)) == 2
    assert sum(map(black, SHUT)) == 2 and len(boards(SHUT)) == 15 and shut_corner(SHUT) == [(1, 1)]
    assert sum(map(black, EDGE)) == 3 and len(boards(EDGE)) == 14 and not shut_corner(EDGE) and set(sides((1, 3))) <= set(EDGE)
    dark, light = [q for q in floor(6, 6) if black(q)], [q for q in floor(6, 6) if not black(q)]
    total = bad = 0
    for two in combinations(dark, 2):
        for other in combinations(light, 2):
            total += 1
            fails = len(boards(two + other)) < 16
            assert fails == bool(shut_corner(two + other))
            bad += fails
    assert (total, bad) == (23409, 540) and total == (18 * 17 // 2) ** 2 and bad == 4 * (17 * 16 // 2) - 4
    # the third task: three posts on the neighbours of an edge square, three on the other colour, not on that square, no corner shut in
    for e in (q for q in floor(6, 6) if len(sides(q)) == 3):
        good = 0
        for other in combinations([q for q in floor(6, 6) if black(q) == black(e) and q != e], 3):
            posts = (*sides(e), *other)
            assert len(set(posts)) == 6 and sum(map(black, posts)) == 3 and len(boards(posts)) < 15
            good += not shut_corner(posts)
        assert good > 500
    # coins
    assert [fewest(n) for n in (2, 3)] == [1, 2]
    for n, strips, last in ((4, STRIPS, (4, 1)), (5, MORE, (3, 3))):
        coins = set(floor(n, n))
        for strip, helper in strips:
            before = set(coins)
            coins = trick(coins, strip, helper)
            assert coins == before - set(strip)
        assert coins == {last} and 3 * len(strips) == n * n - 1
    for n in (3, 6, 9):
        assert [sum((r + c) % 3 == k for r, c in floor(n, n)) for k in range(3)] == [n * n // 3] * 3
    # hooks
    assert all(hooks(4, q) for q in floor(4, 4))
    assert [q for q in floor(5, 5) if hooks(5, q)] == [(r, c) for r in (1, 3, 5) for c in (1, 3, 5)]
    # puzzles
    marked = [q for q in floor(8, 8) if q[0] % 2 and q[1] % 2]
    assert len(marked) == 16 and 12 * 4 + 4 * 4 == 64
    bars = [[(r, c + k) for k in range(4)] for r, c in floor(8, 5)] + [[(c + k, r) for k in range(4)] for r, c in floor(8, 5)]
    assert {sum(q in marked for q in b) for b in bars} == {0, 2}
    assert all(sum((r + y) % 2 and (c + x) % 2 for y in (0, 1) for x in (0, 1)) == 1 for r, c in floor(7, 7))
    assert [q for q in floor(7, 7) if tiling([p for p in floor(7, 7) if p != q], THREE)] == [(r, c) for r in (1, 4, 7) for c in (1, 4, 7)]
    assert all(sum((r + y) % 2 for y, _ in s) in (1, 3) for s in ELL for r in (1, 2)) and tiling(floor(6, 6), ELL) is None and len(ELL) == 8
    f = [1, 3]
    while len(f) < 6:
        f.append(4 * f[-1] - f[-2])
    assert f == [1, 3, 11, 41, 153, 571] and 571 - 365 == 206
    assert (1 + 1) % 2 == (8 + 8) % 2 and 63 % 2 == 1
    print('8.7: all sums are right')
