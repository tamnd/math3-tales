"""The numbers of tale 11.1: kings and knights that must not attack each other."""
from itertools import combinations

SIDE = 8
# Full boards: no king can be added. A square is (row, column), counted from 1 at the top left.
TWELVE = {(1, 7), (2, 1), (2, 3), (2, 5), (3, 7), (4, 3), (5, 1), (5, 5), (5, 7), (7, 2), (7, 4), (7, 7)}
NINE = {(r, c) for r in (2, 5, 8) for c in (2, 5, 8)}
FOURTEEN = {(1, 3), (1, 7), (2, 1), (2, 5), (3, 3), (3, 7), (5, 2), (5, 4), (5, 6), (6, 8), (7, 5), (8, 1), (8, 3), (8, 7)}
SIXTEEN = {(r, c) for r in (1, 3, 5, 7) for c in (1, 3, 5, 7)}
KNIGHTS = {(r, c) for r in range(1, 9) for c in range(1, 9) if (r + c) % 2}
# A plank has 2 rows and 4 columns. Each pair is one jump of a knight.
PAIRS = [((1, 1), (2, 3)), ((1, 2), (2, 4)), ((1, 3), (2, 1)), ((1, 4), (2, 2))]
SIDES = {1: 1, 2: 1, 3: 4, 4: 4, 5: 9, 6: 9, 7: 16, 8: 16}  # the largest number of kings


def touch(a, b):
    return a != b and max(abs(a[0] - b[0]), abs(a[1] - b[1])) == 1


def jump(a, b):
    return {abs(a[0] - b[0]), abs(a[1] - b[1])} == {1, 2}


def frame(square):
    """The number of the frame, as (row, column) from 0 to 3."""
    return (square[0] - 1) // 2, (square[1] - 1) // 2


def quiet(board, bad=touch):
    return not any(bad(a, b) for a, b in combinations(board, 2))


def full(board):
    """True if each empty square touches a king."""
    return all((r, c) in board or any(touch((r, c), k) for k in board) for r in range(1, 9) for c in range(1, 9))


def empty_frames(board):
    return {(r, c) for r in range(4) for c in range(4)} - {frame(k) for k in board}


def kings(n):
    """Go through all boards of side n, row by row: the largest number of kings and the number of boards that reach it."""
    rows = [m for m in range(1 << n) if not m & m >> 1]
    state = {0: {0: 1}}
    for _ in range(n):
        new = {}
        for above, counts in state.items():
            for row in rows:
                if row & (above | above << 1 | above >> 1):
                    continue
                put = new.setdefault(row, {})
                for k, ways in counts.items():
                    k += bin(row).count('1')
                    put[k] = put.get(k, 0) + ways
        state = new
    total = {}
    for counts in state.values():
        for k, ways in counts.items():
            total[k] = total.get(k, 0) + ways
    return max(total), total[max(total)]


if __name__ == '__main__':
    for board, number in ((TWELVE, 12), (NINE, 9), (FOURTEEN, 14), (SIXTEEN, 16)):
        assert len(board) == number and quiet(board) and full(board)
    assert SIDE * SIDE - 12 == 52
    assert [len(empty_frames(b)) for b in (NINE, TWELVE, FOURTEEN, SIXTEEN)] == [7, 4, 2, 0]
    assert empty_frames(FOURTEEN) == {(1, 0), (1, 2)}
    window = [(1, 1), (1, 2), (2, 1), (2, 2)]
    assert len(list(combinations(window, 2))) == 6 and all(touch(a, b) for a, b in combinations(window, 2))
    assert (SIDE // 2) ** 2 == 16 and SIDE * 4 == 32
    found = [kings(n) for n in range(1, 9)]
    assert {n: k for n, (k, _) in enumerate(found, 1)} == SIDES == {n: ((n + 1) // 2) ** 2 for n in range(1, 9)}
    assert found[3][1] == 79 and found[7][1] == 281571
    # Knights: a frame is no use, a plank gives four pairs, and one colour reaches 32.
    assert quiet(window, jump)
    assert all(jump(a, b) for a, b in PAIRS) and len({s for p in PAIRS for s in p}) == 8
    planks = [[((a[0] + 2 * i, a[1] + 4 * j), (b[0] + 2 * i, b[1] + 4 * j)) for a, b in PAIRS] for i in range(4) for j in range(2)]
    assert len(planks) == 8 and len({s for plank in planks for pair in plank for s in pair}) == 64
    assert len(KNIGHTS) == 32 and quiet(KNIGHTS, jump)
    # Question 2: 5 rows and 9 columns
    assert 3 * 5 == 15 and quiet({(r, c) for r in (1, 3, 5) for c in (1, 3, 5, 7, 9)})
    print('ok')
