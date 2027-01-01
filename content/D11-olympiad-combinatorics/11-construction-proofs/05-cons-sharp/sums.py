"""The numbers of tale 11.5: a triangle of lamps with one red lamp in each row."""
from collections import Counter
from itertools import product

OLIVER = (1, 2, 1, 4, 1, 6)  # red lamps left and right by turns
NOLBREN = (1, 1, 3, 1, 3, 5, 7)  # the stingy arrangement for up to seven rows


def raw(row):
    """What a row hands down: each new lamp takes the larger number of the lamps above it."""
    return [max(row[max(j - 1, 0):j + 1]) for j in range(len(row) + 1)]


def numbers(reds):
    """Beside each lamp the largest number of red lamps on a walk to it, the lamp itself included."""
    rows = [[1]]
    for place in reds[1:]:
        row = raw(rows[-1])
        row[place - 1] += 1
        rows.append(row)
    return rows


def best(reds):
    return max(numbers(reds)[-1])


def walk(reds):
    """One walk with the largest number of red lamps, as the places from top to bottom."""
    rows = numbers(reds)
    j = rows[-1].index(max(rows[-1]))
    way = [j]
    for i in range(len(rows) - 1, 0, -1):
        above = [k for k in (j - 1, j) if 0 <= k < i]
        j = max(above, key=lambda k: rows[i - 1][k])
        way.append(j)
    return [k + 1 for k in reversed(way)]


def walks(n):
    """All walks through n rows."""
    for steps in product((0, 1), repeat=n - 1):
        yield [1 + sum(steps[:i]) for i in range(n)]


def arrangements(n):
    return product(*(range(1, i + 1) for i in range(1, n + 1)))


def bound(n):
    """For each row the least sum and the least largest number that the proof gives."""
    out, s = [], 1
    for i in range(1, n + 1):
        m = -(-s // i)
        out.append((s, m))
        s += m + 1
    return out


def stingy(n):
    """Put each red lamp beside the smallest number, the first one from the left."""
    row, reds = [1], [1]
    for _ in range(n - 1):
        row = raw(row)
        reds.append(row.index(min(row)) + 1)
        row[reds[-1] - 1] += 1
    return tuple(reds)


def grouped(n):
    """The arrangement in groups that begin at the rows 1, 2, 4, 8 and so on."""
    return tuple(2 * (i - 2 ** (i.bit_length() - 1)) + 1 for i in range(1, n + 1))


if __name__ == '__main__':
    assert bound(8) == [(1, 1), (3, 2), (6, 2), (9, 3), (13, 3), (17, 3), (21, 3), (25, 4)]
    # six rows: all 720 arrangements, checked also by counting along all 32 walks
    count = Counter()
    for reds in arrangements(6):
        rows = numbers(reds)
        assert max(sum(p == r for p, r in zip(way, reds, strict=True)) for way in walks(6)) == max(rows[-1])
        assert all(sum(row) >= s and max(row) >= m for row, (s, m) in zip(rows, bound(6), strict=True))
        count[best(reds)] += 1
    assert count == {3: 46, 4: 410, 5: 232, 6: 32} and sum(count.values()) == 720
    # what a row hands down: at least all old numbers and the largest one again
    for reds in arrangements(5):
        for row in numbers(reds):
            assert sum(raw(row)) >= sum(row) + max(row)
    assert numbers(NOLBREN) == [[1], [2, 1], [2, 2, 2], [3, 2, 2, 2], [3, 3, 3, 2, 2], [3, 3, 3, 3, 3, 2], [3] * 7]
    assert [sum(row) for row in numbers(NOLBREN)] == [s for s, _ in bound(7)] == [1, 3, 6, 9, 13, 17, 21]
    assert [raw(row) for row in numbers(NOLBREN)[1:5]] == [[2, 2, 1], [2, 2, 2, 2], [3, 3, 2, 2, 2], [3, 3, 3, 3, 2, 2]]
    assert stingy(7) == NOLBREN and best(NOLBREN[:6]) == best(NOLBREN) == 3
    # a walk meets at most one red lamp in the rows 4 to 7, and at most one in the rows 2 and 3
    for way in walks(7):
        hit = [p == r for p, r in zip(way, NOLBREN, strict=True)]
        assert sum(hit[1:3]) <= 1 and sum(hit[3:7]) <= 1
    print(OLIVER, numbers(OLIVER), walk(OLIVER), best((1, 1, 1, 1, 1, 1)))
    # the least number of sweets for one to seven rows, by all arrangements
    assert [min(map(best, arrangements(n))) for n in range(1, 8)] == [1, 2, 2, 3, 3, 3, 3]
    # up to 200 rows the bound and the arrangement in groups say the same
    rows, least = numbers(grouped(200)), bound(200)
    assert grouped(7) == NOLBREN and len(rows) == 200
    for n, (row, (s, m)) in enumerate(zip(rows, least, strict=True), 1):
        assert sum(row) == s and max(row) == m == n.bit_length()
    # the examples in the text
    assert best((1,) * 6) == 6 and best(OLIVER) == 4 and raw([1, 3, 2]) == [1, 3, 3, 2]
    assert numbers((1, 2, 2))[2] == [1, 3, 2] and numbers(OLIVER)[4:] == [[3, 2, 2, 3, 3], [3, 3, 2, 3, 3, 4]]
    # the other arrangement in the questions
    assert best((1, 1, 1, 3, 5, 6)) == 3 and numbers((1, 1, 1, 3, 5, 6))[3:] == [[3, 3, 3, 1], [3, 3, 3, 3, 2], [3] * 6]
    print('ok')
