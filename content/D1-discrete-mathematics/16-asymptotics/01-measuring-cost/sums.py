"""The numbers of D1 16.1: how many looks a search needs, line by line and with the middle."""
from math import floor, log2

ARRIVED = [37, 80, 14, 58, 3, 94, 25, 42, 71, 8, 66, 21, 49, 55, 30]  # fifteen boats in the order in which they came
SORTED = sorted(ARRIVED)
WANTED = 58
PILOT, OLIVER = 4, 1  # looks in one second
ROUND = [('A', 'B'), ('A', 'C'), ('B', 'C'), ('B', 'D'), ('C', 'E'), ('D', 'E')]  # a small harbour: 5 landing stages and 6 ways


def by_line(book, x):
    """The number of looks when one reads from the first line on."""
    for i, number in enumerate(book):
        if number == x:
            return i + 1
    return len(book)


def by_middle(book, x):
    """The steps (first place, one past the last place, middle) of the search with the middle, and whether x was found."""
    lo, hi, steps = 0, len(book), []
    while lo < hi:
        mid = lo + (hi - lo) // 2
        steps.append((lo, hi, mid))
        if book[mid] == x:
            return steps, True
        if book[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return steps, False


def lengths(n):
    """The largest number of lines that can be left after each look."""
    row = [n]
    while row[-1]:
        row.append(row[-1] // 2)
    return row


def most_looks(n):
    book = list(range(1, 2 * n, 2))
    return max(len(by_middle(book, x)[0]) for x in range(2 * n + 1))


if __name__ == '__main__':
    assert len(SORTED) == 15
    assert [SORTED[m] for _, _, m in by_middle(SORTED, WANTED)[0]] == [42, 66, 55, 58] and by_middle(SORTED, WANTED)[1]
    assert [SORTED[m] for _, _, m in by_middle(SORTED, 60)[0]] == [42, 66, 55, 58] and not by_middle(SORTED, 60)[1]
    assert [ARRIVED[m] for _, _, m in by_middle(ARRIVED, WANTED)[0]] == [42, 21, 55, 30] and not by_middle(ARRIVED, WANTED)[1]
    assert by_line(ARRIVED, WANTED) == 4
    book = list(range(1000))
    assert by_line(book, 0) == 1 and by_line(book, 999) == 1000 and by_line(book, -5) == 1000
    assert sum(by_line(book, x) for x in book) / 1000 == 500.5
    assert 1000 / PILOT == 250 and 250 == 4 * 60 + 10 and 1000 / OLIVER == 16 * 60 + 40
    assert lengths(1000) == [1000, 500, 250, 125, 62, 31, 15, 7, 3, 1, 0]
    assert len(lengths(1000)) - 1 == 10 and len(lengths(10**6)) - 1 == 20
    assert all(max(L // 2, L - L // 2 - 1) == L // 2 for L in range(1, 200))
    for n in range(1, 130):
        assert most_looks(n) == floor(log2(n)) + 1 == len(lengths(n)) - 1
        assert all(by_middle(list(range(n)), x)[1] == (0 <= x < n) for x in range(-1, n + 1))
    assert floor(log2(1000)) + 1 == 10 and floor(log2(10**6)) + 1 == 20 and 2**10 == 1024
    assert most_looks(1000) == 10 and len(by_middle(list(range(1, 1001)), 0)[0]) == 10
    assert 10**6 / PILOT == 250_000 and round(250_000 / 3600) == 69
    points = {p for way in ROUND for p in way}
    assert len(points) == 5 and len(ROUND) == 6 and sum(p in way for p in points for way in ROUND) == 12
    assert all(5 * n + 2 * m <= 5 * (n + m) for n in range(50) for m in range(50))
    assert lengths(1000).index(1) == 9 == floor(log2(1000)) and 16 - 16 // 2 - 1 == 7  # the right one of the two middle numbers
    print('16.1: all sums agree')
