"""The numbers of D11 8.5: a knight on a board of four rows, two colourings, and a closed tour on five rows.

A square is (row, column), both from 1, and row 1 is on top. Black: row + column is even. Outer: the first and the last row."""
STEPS = [(a, b) for a in (-2, -1, 1, 2) for b in (-2, -1, 1, 2) if abs(a) != abs(b)]


def floor(a, b):
    return [(r, c) for r in range(1, a + 1) for c in range(1, b + 1)]


def black(q):
    return (q[0] + q[1]) % 2 == 0


def outer(q, rows=4):
    return q[0] in (1, rows)


def jumps(q, a, b):
    return [(q[0] + x, q[1] + y) for x, y in STEPS if 1 <= q[0] + x <= a and 1 <= q[1] + y <= b]


def tours(a, b, closed, limit=10**9):
    """Tours of a x b from the corner (1, 1), by going through all cases. closed: the last square must see the corner."""
    near = {q: jumps(q, a, b) for q in floor(a, b)}
    found, path, seen = [], [(1, 1)], {(1, 1)}

    def go(q):
        if len(path) == a * b:
            if not closed or (1, 1) in near[q]:
                found.append(list(path))
            return
        if closed and all(p in seen for p in near[1, 1]) and q not in near[1, 1]:
            return
        for p in near[q]:
            if p not in seen and len(found) < limit:
                path.append(p)
                seen.add(p)
                go(p)
                path.pop()
                seen.remove(p)

    go((1, 1))
    return found


# columns and rows from 0, as the search wrote them
OPEN = [(r + 1, c + 1) for c, r in ((0, 0), (1, 2), (3, 3), (5, 2), (4, 0), (2, 1), (1, 3), (0, 1), (2, 0), (4, 1), (5, 3), (3, 2), (5, 1), (4, 3), (3, 1), (5, 0),
                                    (4, 2), (2, 3), (0, 2), (1, 0), (2, 2), (0, 3), (1, 1), (3, 0))]
HOME = [(r + 1, c + 1) for c, r in ((0, 0), (1, 2), (0, 4), (2, 3), (4, 4), (5, 2), (4, 0), (3, 2), (2, 4), (0, 3), (1, 1), (3, 0), (5, 1), (4, 3), (3, 1), (5, 0),
                                    (4, 2), (5, 4), (3, 3), (1, 4), (0, 2), (1, 0), (2, 2), (3, 4), (5, 3), (4, 1), (2, 0), (0, 1), (1, 3), (2, 1))]


def good(path, a, b):
    return sorted(path) == floor(a, b) and all(q in jumps(p, a, b) for p, q in zip(path, path[1:], strict=False))


SLIPS = [k for k in range(1, 24) if not outer(OPEN[k - 1]) and not outer(OPEN[k])]  # after the k-th square the knight stays inside

if __name__ == '__main__':
    assert len(STEPS) == 8
    board = floor(4, 6)
    assert sum(map(black, board)) == 12 and sum(map(outer, board)) == 12
    assert [sum(1 for q in board if black(q) == b and outer(q) == o) for b in (True, False) for o in (True, False)] == [6, 6, 6, 6]
    for q in board:
        for p in jumps(q, 4, 6):
            assert black(p) != black(q) and not (outer(q) and outer(p))
    # the tour that does not come home
    assert good(OPEN, 4, 6) and OPEN[0] == (1, 1) and OPEN[-1] == (1, 4) and sorted(jumps((1, 4), 4, 6)) == [(2, 2), (2, 6), (3, 3), (3, 5)]
    assert SLIPS == [12] and OPEN[11] == (3, 4) and OPEN[12] == (2, 6)
    assert all(black(q) == (k % 2 == 0) for k, q in enumerate(OPEN))
    assert all(outer(q) == (k % 2 == 0) for k, q in enumerate(OPEN[:12])) and all(outer(q) == (k % 2 == 1) for k, q in enumerate(OPEN[12:]))
    # all tours of four rows from the corner: none comes home, and each has one slip after the 12th square
    every = tours(4, 6, False)
    assert len(every) == 220 and not any((1, 1) in jumps(t[-1], 4, 6) for t in every)
    for t in every:
        assert [k for k in range(1, 24) if not outer(t[k - 1]) and not outer(t[k])] == [12]
    assert not any(tours(4, n, True) for n in (1, 2, 3, 4, 5))
    for n in range(2, 12):
        assert sum(1 for c in range(1, n + 1) if black((1, c))) and sum(1 for c in range(1, n + 1) if black((2, c)))
    # five by five, and five by six
    assert sum(map(black, floor(5, 5))) == 13 and 5 * 5 - 13 == 12
    assert good(HOME, 5, 6) and (1, 1) in jumps(HOME[-1], 5, 6)
    signs = [outer(q, 5) for q in HOME]
    assert sum(signs) == 12 and len(signs) - sum(signs) == 18 and sum(map(black, HOME)) == 15
    assert not any(signs[k] and signs[(k + 1) % 30] for k in range(30)) and sum(1 for k in range(30) if not signs[k] and not signs[(k + 1) % 30]) == 6
    print('8.5: all sums are right')
