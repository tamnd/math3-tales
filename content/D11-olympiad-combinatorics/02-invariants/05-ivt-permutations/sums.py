"""The numbers of D11 2.5: the box with fifteen tiles. A box is a list read row by row, and the gap counts as the largest number."""
from itertools import permutations
from math import factorial

GOAL = list(range(1, 17))
PRIZE = GOAL[:13] + [15, 14, 16]                    # only 14 and 15 stand wrong
BOTH = [2, 1] + PRIZE[2:]                           # 1 and 2 as well
OLIVER = GOAL[:10] + [12, 11] + GOAL[12:]           # 14 and 15 are right, and now 11 and 12 are not
SLID = PRIZE[:11] + [16] + PRIZE[12:15] + [12]      # from PRIZE the 12 has slid down
CUPS = [2, 5, 3, 6, 1, 4]


def wrong(row):
    """The pairs that stand in the wrong order."""
    return [(a, b) for i, a in enumerate(row) for b in row[i + 1:] if a > b]


def walk(row, a, b):
    """Swap a and b (a stands first) by steps of neighbours: a walks to the place of b, then b walks back. All rows."""
    rows, i, j = [list(row)], row.index(a), row.index(b)
    for k in [*range(i, j), *range(j - 2, i - 1, -1)]:
        new = list(rows[-1])
        new[k], new[k + 1] = new[k + 1], new[k]
        rows.append(new)
    return rows


def near(box, wide):
    """All boxes after one step of the gap."""
    gap = max(box)
    at = box.index(gap)
    for to in (at - 1, at + 1, at - wide, at + wide):
        if 0 <= to < len(box) and (abs(to - at) == wide or to // wide == at // wide):
            new = list(box)
            new[at], new[to] = new[to], new[at]
            yield tuple(new)


def reach(box, wide):
    """Each box that can come, with the least number of steps."""
    found, edge = {tuple(box): 0}, [tuple(box)]
    while edge:
        new = []
        for now in edge:
            for after in near(now, wide):
                if after not in found:
                    found[after] = found[now] + 1
                    new.append(after)
        edge = new
    return found


def ring(start):
    """The boxes of two by two with three tiles, in the order in which the gap walks round."""
    row, last = [tuple(start)], None
    while True:
        now = row[-1]
        new = [b for b in near(now, 2) if b != last][0] if last else next(near(now, 2))
        if new == row[0]:
            return row
        last = now
        row.append(new)


if __name__ == '__main__':
    assert wrong(PRIZE) == [(15, 14)] and len(wrong(GOAL)) == 0
    assert len(wrong(BOTH)) == 2 and len(wrong(OLIVER)) == 1
    assert len(wrong(SLID)) == 8 and len(wrong(GOAL[:11] + [16, 13, 14, 15, 12])) == 7
    assert [len(wrong(r)) for r in walk(CUPS, 5, 1)] == [7, 6, 7, 6, 5, 4]
    assert walk(CUPS, 5, 1)[3] == [2, 3, 6, 1, 5, 4] and walk(CUPS, 5, 1)[-1] == [2, 1, 3, 6, 5, 4]
    # each swap of two things changes the number of wrong pairs by an odd number: all rows of up to 6 things
    for n in range(2, 7):
        for row in permutations(range(n)):
            for i in range(n):
                for j in range(i + 1, n):
                    new = list(row)
                    new[i], new[j] = new[j], new[i]
                    steps = walk(row, row[i], row[j])
                    assert steps[-1] == new and len(steps) - 1 == 2 * (j - i) - 1
                    assert (len(wrong(new)) - len(wrong(row))) % 2 == 1
    # a part of the prize box: the last two rows without the first column
    part = reach((10, 11, 12, 15, 14, 16), 3)
    assert len(part) == 360 and (10, 11, 12, 14, 15, 16) not in part
    assert part[(10, 12, 11, 14, 15, 16)] == 16
    # small boxes: half of all
    for high, wide, half in ((2, 2, 12), (2, 3, 360), (3, 3, 181440)):
        n = high * wide
        found = reach(range(1, n + 1), wide)
        assert len(found) == half == factorial(n) // 2
        assert tuple([*range(1, n - 2), n - 1, n - 2, n]) not in found
    one, two = ring((1, 2, 3, 4)), ring((1, 3, 2, 4))
    assert len(one) == len(two) == 12 and not set(one) & set(two)
    # in every box that can come, wrong pairs and way home of the gap are both even or both odd
    for box in reach(range(1, 10), 3):
        at = box.index(9)
        assert (len(wrong(box)) + 2 - at // 3 + 2 - at % 3) % 2 == 0
    # questions
    assert len(wrong(list(range(15, 0, -1)) + [16])) == 105
    first = [16] + GOAL[:15]
    assert len(wrong(first)) == 15 and len(wrong(PRIZE)) == 1
    print('ok')
