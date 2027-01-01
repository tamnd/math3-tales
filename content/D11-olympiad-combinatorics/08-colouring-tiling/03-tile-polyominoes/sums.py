"""The numbers of D11 8.3: pieces in the shape of a T, the five shapes of four squares, and hooks of three squares.

A square is a pair (row, column), both from 1, and row 1 is on top. A square is black if row + column is even."""


def floor(a, b):
    return [(r, c) for r in range(1, a + 1) for c in range(1, b + 1)]


def black(cells):
    return sum(1 for r, c in cells if (r + c) % 2 == 0)


def forms(shape):
    """All forms of a shape that one gets by turning it and turning it over."""
    found = set()
    for flip in (1, -1):
        cells = [(r, c * flip) for r, c in shape]
        for _ in range(4):
            cells = [(c, -r) for r, c in cells]
            top, left = min(r for r, c in cells), min(c for r, c in cells)
            found.add(tuple(sorted((r - top, c - left) for r, c in cells)))
    return sorted(found)


T = ((0, 0), (0, 1), (0, 2), (1, 1))
HOOK = ((0, 0), (1, 0), (1, 1))
FIVE = {'bar': ((0, 0), (0, 1), (0, 2), (0, 3)), 'square': ((0, 0), (0, 1), (1, 0), (1, 1)), 'T': T,
        'L': ((0, 0), (1, 0), (2, 0), (2, 1)), 'S': ((0, 1), (0, 2), (1, 0), (1, 1))}


def places(shape, a, b):
    """All ways to lay one piece on a x b."""
    return [tuple((r + x, c + y) for x, y in form) for form in forms(shape) for r in range(1, a + 1) for c in range(1, b + 1)
            if all(r + x <= a and c + y <= b for x, y in form)]


def coverings(free, shape, limit):
    """Coverings of a set of squares by one shape, in any position, at most limit of them. Goes through all cases."""
    options, found = forms(shape), []

    def go(free, laid):
        if not free:
            found.append(list(laid))
            return len(found) >= limit
        r, c = min(free)
        for form in options:
            x, y = min(form)
            piece = tuple((r + p - x, c + q - y) for p, q in form)
            if all(s in free for s in piece) and go(free - set(piece), [*laid, piece]):
                return True
        return False

    go(frozenset(free), [])
    return found


def kinds(n):
    """The shapes of n squares that hang together by sides, if turning and turning over makes no new shape."""
    shapes = {((0, 0),)}
    for _ in range(n - 1):
        shapes = {min(forms([*s, (r + x, c + y)])) for s in shapes for r, c in s for x, y in ((0, 1), (1, 0), (0, -1), (-1, 0)) if (r + x, c + y) not in s}
    return shapes


# Three tries with eight pieces on six by six.
TRIES = [
    [((1, 1), (1, 2), (1, 3), (2, 2)), ((1, 4), (1, 5), (1, 6), (2, 5)), ((2, 1), (3, 1), (3, 2), (4, 1)), ((2, 3), (3, 3), (3, 4), (4, 3)),
     ((2, 6), (3, 5), (3, 6), (4, 6)), ((4, 2), (5, 1), (5, 2), (6, 2)), ((4, 4), (5, 3), (5, 4), (6, 4)), ((4, 5), (5, 5), (5, 6), (6, 5))],
    [((1, 1), (1, 2), (1, 3), (2, 2)), ((1, 4), (2, 3), (2, 4), (3, 4)), ((1, 5), (2, 5), (2, 6), (3, 5)), ((3, 1), (4, 1), (4, 2), (5, 1)),
     ((3, 3), (4, 3), (4, 4), (5, 3)), ((3, 6), (4, 5), (4, 6), (5, 6)), ((5, 2), (6, 1), (6, 2), (6, 3)), ((5, 5), (6, 4), (6, 5), (6, 6))],
    [((1, 1), (1, 2), (1, 3), (2, 2)), ((1, 4), (1, 5), (1, 6), (2, 5)), ((2, 1), (3, 1), (3, 2), (4, 1)), ((2, 3), (3, 3), (3, 4), (4, 3)),
     ((2, 6), (3, 5), (3, 6), (4, 6)), ((4, 4), (5, 3), (5, 4), (6, 4)), ((4, 5), (5, 5), (5, 6), (6, 5)), ((5, 2), (6, 1), (6, 2), (6, 3))]]


def left_open(boards, cells):
    return [q for q in cells if not any(q in b for b in boards)]


SMALL = [((1, 1), (1, 2), (1, 3), (2, 2)), ((2, 1), (3, 1), (3, 2), (4, 1)), ((3, 3), (4, 2), (4, 3), (4, 4)), ((1, 4), (2, 3), (2, 4), (3, 4))]


def hooks(n, hole, r=1, c=1):
    """Hooks on a floor of side n (a power of two) whose corner is (r, c), with one square left free, by the four quarters."""
    if n == 1:
        return []
    h = n // 2
    quarters = [(r, c), (r, c + h), (r + h, c), (r + h, c + h)]
    inner = [(r + h - 1, c + h - 1), (r + h - 1, c + h), (r + h, c + h - 1), (r + h, c + h)]
    mine = next(i for i, (a, b) in enumerate(quarters) if a <= hole[0] < a + h and b <= hole[1] < b + h)
    laid = [tuple(q for i, q in enumerate(inner) if i != mine)]
    for i, (a, b) in enumerate(quarters):
        laid += hooks(h, hole if i == mine else inner[i], a, b)
    return laid


def right_hooks(laid, n, hole):
    return sorted([q for b in laid for q in b] + [hole]) == floor(n, n) and all(b in places(HOOK, n, n) for b in laid)


if __name__ == '__main__':
    assert 6 * 6 == 9 * 4 and black(floor(6, 6)) == 18
    assert len(forms(T)) == 4 and len(forms(HOOK)) == 4
    assert {black(p) for p in places(T, 8, 8)} == {1, 3}
    # three tries: eight pieces, four squares open, no two of them side by side
    opened = [left_open(b, floor(6, 6)) for b in TRIES]
    assert opened == [[(2, 4), (6, 1), (6, 3), (6, 6)], [(1, 6), (2, 1), (3, 2), (5, 4)], [(2, 4), (4, 2), (5, 1), (6, 6)]]
    assert [black(o) for o in opened] == [2, 0, 4] and [black(q for p in b for q in p) for b in TRIES] == [16, 18, 14]
    for boards, o in zip(TRIES, opened, strict=True):
        assert len(boards) == 8 and len({q for b in boards for q in b}) == 32 and all(b in places(T, 6, 6) for b in boards)
        assert all(abs(p[0] - q[0]) + abs(p[1] - q[1]) > 1 for p in o for q in o if p != q)
    assert len({frozenset(b) for b in TRIES[0]} & {frozenset(b) for b in TRIES[2]}) == 7        # the third try moves one piece of the first
    # the small floor, and all floors with sides up to six
    assert sorted(q for b in SMALL for q in b) == floor(4, 4) and all(b in places(T, 4, 4) for b in SMALL)
    assert [black(b) for b in SMALL] == [3, 1, 3, 1]
    assert len(coverings(floor(4, 4), T, 99)) == 2
    for a in range(1, 7):
        for b in range(a, 7):
            assert bool(coverings(floor(a, b), T, 1)) == (a % 4 == 0 and b % 4 == 0), (a, b)
    assert black(floor(4, 6)) == 12 and 4 * 6 == 6 * 4 and not coverings(floor(4, 6), T, 1)
    assert 10 * 10 == 25 * 4 and 8 * 8 == 16 * 4
    assert coverings(floor(6, 6), FIVE['square'], 1)
    # the family
    assert [len(kinds(n)) for n in range(1, 6)] == [1, 1, 2, 5, 12]
    assert {min(forms(s)) for s in FIVE.values()} == kinds(4)
    assert {k: {black(p) for p in places(s, 6, 6)} for k, s in FIVE.items()} == {'bar': {2}, 'square': {2}, 'T': {1, 3}, 'L': {2}, 'S': {2}}
    # hooks
    for n in (2, 4, 8, 16):
        for hole in floor(n, n):
            laid = hooks(n, hole)
            assert 3 * len(laid) + 1 == n * n and (n > 8 or right_hooks(laid, n, hole))
    assert len(hooks(8, (1, 1))) == 21 and len(hooks(4, (1, 1))) == 5
    print('8.3: all sums are right')
