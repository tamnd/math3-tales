"""The numbers of 7.2: rows of arrows up and down, the wheel, and the one good start."""
from itertools import accumulate, permutations
from math import comb

WHEEL = (-1, 1, -1, 1, 1)  # the wheel of the tale, read from place 1
TWO_MORE = (1, -1, 1, 1, 1, -1)  # four up and two down, for the secret: two good starts


def rows(up, down):
    """All rows with so many arrows up (+1) and down (-1)."""
    if up == 0 or down == 0:
        return [(1,) * up + (-1,) * down]
    return [(1,) + r for r in rows(up - 1, down)] + [(-1,) + r for r in rows(up, down - 1)]


def heights(row):
    return list(accumulate(row, initial=0))


def good(row):
    return all(h > 0 for h in heights(row)[1:])


def turn(row, k):
    return row[k:] + row[:k]


def good_starts(row):
    return [k for k in range(len(row)) if good(turn(row, k))]


def last_lowest(row):
    """The last moment of the first round at the lowest height of the round."""
    h = heights(row)[:-1]
    return max(k for k, v in enumerate(h) if v == min(h))


def wheels(up, down):
    """The rows sorted into wheels: each wheel is the list of its different rows."""
    left, out = list(rows(up, down)), []
    while left:
        mine = list(dict.fromkeys(turn(left[0], k) for k in range(up + down)))
        out.append(mine)
        left = [r for r in left if r not in mine]
    return out


GOOD = [r for r in rows(3, 2) if good(r)]

if __name__ == '__main__':
    assert len(rows(3, 2)) == 10 == comb(5, 2) and set(rows(3, 2)) == set(permutations((1, 1, 1, -1, -1)))
    assert GOOD == [(1, 1, 1, -1, -1), (1, 1, -1, 1, -1)]
    assert [(len(rows(a, a - 1)), sum(map(good, rows(a, a - 1)))) for a in (1, 2, 3, 4, 5)] == [(1, 1), (3, 1), (10, 2), (35, 5), (126, 14)]
    for up in range(1, 8):
        for r in rows(up, up - 1):
            assert good_starts(r) == [last_lowest(r)] and len({turn(r, k) for k in range(len(r))}) == len(r)
    assert heights(WHEEL + WHEEL) == [0, -1, 0, -1, 0, 1, 0, 1, 0, 1, 2] and last_lowest(WHEEL) == 3
    assert [heights(turn(WHEEL, k))[1:] for k in range(5)] == [[-1, 0, -1, 0, 1], [1, 0, 1, 2, 1], [-1, 0, 1, 0, 1], [1, 2, 1, 2, 1], [1, 0, 1, 0, 1]]
    assert sorted(map(len, wheels(3, 2))) == [5, 5] and sorted(map(len, wheels(4, 3))) == [7] * 5
    # nothing: as many up as down. And with more than one up too many there are as many good starts as the sum says
    assert len(rows(2, 2)) == 6 and not any(map(good, rows(2, 2))) and sorted(map(len, wheels(2, 2))) == [2, 4]
    for up in range(1, 7):
        for down in range(up):
            assert all(len(good_starts(r)) == up - down for r in rows(up, down))
            assert sum(map(good, rows(up, down))) * (up + down) == (up - down) * comb(up + down, up)
    assert (len(rows(4, 2)), sum(map(good, rows(4, 2)))) == (15, 5)
    assert good_starts(TWO_MORE) == [2, 3] and heights(TWO_MORE) == [0, 1, 0, 1, 2, 3, 2]
    assert (len(rows(5, 2)), sum(map(good, rows(5, 2)))) == (21, 9)
    assert good_starts((3, -1)) == [0]  # one step of three up: the sum is 2, and there is still only one good start
    c = [comb(2 * n + 1, n) // (2 * n + 1) for n in range(14)]
    assert c[:6] == [1, 1, 2, 5, 14, 42] and c[13] == 742900
    print('7.2: all sums are right')
