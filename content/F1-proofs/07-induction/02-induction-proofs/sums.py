"""The numbers of tale 7.2. The names are for figs.py; run this file to test all of them."""

LOW, HIGH = 5, 100            # the small staircase and the one in the cliff
HOLE = (5, 2)                 # column and row of the lamp post in the pictures, counted from 0 at the top left


def blocks(n):
    return sum(range(1, n + 1))


def tile(n, hole, x=0, y=0):
    """Lay the floor of 2^n by 2^n squares with one hole. Each piece is a list of three squares, and the first pieces are the largest cuts."""
    if n == 0:
        return []
    half = 2 ** (n - 1)
    mid, pieces, rest = [], [], []
    for dx in (0, 1):
        for dy in (0, 1):
            a, b = x + dx * half, y + dy * half
            if a <= hole[0] < a + half and b <= hole[1] < b + half:
                rest.append((hole, a, b))
            else:
                near = (x + half - 1 + dx, y + half - 1 + dy)
                mid.append(near)
                rest.append((near, a, b))
    pieces.append(mid)
    for h, a, b in rest:
        pieces += tile(n - 1, h, a, b)
    return pieces


def good(n, hole):
    pieces = tile(n, hole)
    squares = [q for p in pieces for q in p] + [hole]
    def near(line):               # the piece takes two columns, or two rows, that lie side by side
        return len(set(line)) == 2 and max(line) - min(line) == 1
    corner = all(len(set(p)) == 3 and near([q[0] for q in p]) and near([q[1] for q in p]) for p in pieces)
    return corner and sorted(squares) == [(i, j) for i in range(2 ** n) for j in range(2 ** n)]


PIECES = [(4 ** n - 1) // 3 for n in range(5)]

if __name__ == '__main__':
    assert blocks(LOW) == 15 == LOW * (LOW + 1) // 2 and blocks(6) == 21 == 15 + 6 == 6 * 7 // 2 and blocks(HIGH) == 5050 == 100 * 101 // 2
    assert PIECES == [0, 1, 5, 21, 85] and 5 == 4 * 1 + 1 and 21 == 4 * 5 + 1 and 63 == 3 * 21
    for n in range(200):
        assert 2 * blocks(n) == n * (n + 1)
        assert sum(2 * j - 1 for j in range(1, n + 1)) == n * n
        assert sum(2 ** j for j in range(n + 1)) == 2 ** (n + 1) - 1
        assert (4 ** n - 1) % 3 == 0 and 4 ** (n + 1) - 1 == 3 * 4 ** n + (4 ** n - 1)
        for x in (-1, -.5, 0, .5, 1, 2):
            assert (1 + x) ** n >= 1 + n * x - 1e-9
    assert (1 - 3) ** 5 == -32 and 1 + 5 * -3 == -14
    for n in range(6):
        for i in range(2 ** n):
            for j in range(2 ** n):
                assert good(n, (i, j)), (n, i, j)
    assert len(tile(3, HOLE)) == 21
    # the claim about hats: with two hats the two heaps of one hat have no hat in common, with more they have
    for n in range(2, 9):
        hats = set(range(n))
        assert (len((hats - {0}) & (hats - {n - 1})) > 0) == (n > 2)
    print('ok')
