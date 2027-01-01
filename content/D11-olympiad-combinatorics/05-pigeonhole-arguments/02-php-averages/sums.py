"""The numbers of D11 5.2. Each number in the text and in the pictures comes from here."""
from math import factorial

WET = [[9, 4, 13, 7], [1, 11, 6, 3], [12, 8, 2, 15], [5, 14, 10, 16]]  # as the tickets came out of the bucket
ROWS = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
SNAKE = [[1, 2, 3, 4], [8, 7, 6, 5], [9, 10, 11, 12], [16, 15, 14, 13]]
SLANT = [[1, 2, 4, 7], [3, 5, 8, 11], [6, 9, 12, 14], [10, 13, 15, 16]]
TWO = [[1, 2], [3, 4]]
THREE = [[1, 2, 4], [3, 5, 7], [6, 8, 9]]


def fences(n):
    """The pairs of tiles with a common side on a floor of n by n tiles."""
    return [((r, c), (r, c + 1)) for r in range(n) for c in range(n - 1)] + [((r, c), (r + 1, c)) for r in range(n - 1) for c in range(n)]


def gap(floor, fence):
    (r, c), (p, q) = fence
    return abs(floor[r][c] - floor[p][q])


def quarrels(floor):
    return [f for f in fences(len(floor)) if gap(floor, f) >= 3]


def largest(floor):
    return max(gap(floor, f) for f in fences(len(floor)))


def find(floor, number):
    return next((r, c) for r, row in enumerate(floor) for c, x in enumerate(row) if x == number)


def walk(floor):
    """The tiles from the 1 along its row and then along the column of the largest number."""
    (r, c), (p, q) = find(floor, 1), find(floor, len(floor)**2)
    tiles = [(r, c)]
    while c != q:
        c += 1 if q > c else -1
        tiles.append((r, c))
    while r != p:
        r += 1 if p > r else -1
        tiles.append((r, c))
    return tiles


def climbs(floor):
    numbers = [floor[r][c] for r, c in walk(floor)]
    return [b - a for a, b in zip(numbers, numbers[1:], strict=False)]


def possible(n, limit):
    """Is there a floor of n by n tiles on which no neighbours differ by more than the limit? All cases, row by row."""
    floor, used = [[0] * n for _ in range(n)], set()

    def put(k):
        if k == n * n:
            return True
        r, c = divmod(k, n)
        near = [floor[r - 1][c]] * (r > 0) + [floor[r][c - 1]] * (c > 0)
        for x in range(1, n * n + 1):
            if x not in used and all(abs(x - y) <= limit for y in near):
                floor[r][c] = x
                used.add(x)
                if put(k + 1):
                    return True
                used.discard(x)
        return False

    return put(0)


if __name__ == '__main__':
    for floor in (WET, ROWS, SNAKE, SLANT):
        assert sorted(x for row in floor for x in row) == list(range(1, 17))
    assert len(fences(4)) == 24 and ((2, 2), (2, 3)) in fences(4) and gap(WET, ((2, 2), (2, 3))) == 13
    print([(largest(f), len(quarrels(f)), sum(gap(f, x) for x in fences(4))) for f in (WET, ROWS, SNAKE, SLANT)])
    assert [WET[r][c] for r, c in walk(WET)] == [1, 11, 6, 3, 15, 16] and climbs(WET) == [10, -5, -3, 12, 1] and sum(climbs(WET)) == 15
    assert [SLANT[r][c] for r, c in walk(SLANT)] == [1, 2, 4, 7, 11, 14, 16] and climbs(SLANT) == [1, 2, 3, 4, 3, 2]
    assert factorial(16) == 20_922_789_888_000
    print(factorial(16) / 86400 / 365.25)
    # a step of at most 2, six times
    assert 6 * 2 == 12 < 15 and 15 / 6 == 2.5 and 63 / 14 == 4.5 and 8 / 4 == 2 and 3 / 2 == 1.5
    # the truth on small floors: n is possible and n - 1 is not
    for n in (2, 3, 4):
        assert possible(n, n) and not possible(n, n - 1)
    assert largest(TWO) == 2 and largest(THREE) == 3
    assert max(gap([[8 * r + c for c in range(8)] for r in range(8)], f) for f in fences(8)) == 8
    print('ok')
