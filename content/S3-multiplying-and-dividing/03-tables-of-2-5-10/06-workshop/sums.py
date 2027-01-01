"""The numbers of the workshop of S3 chapter 3: the stripes of the play, the throws of the game, the wool on the plate, and the tables of the notebook."""
from collections import Counter


def stripes(step):
    """The columns of the Hundred Tray in which each nest gets an egg."""
    return [end for end in range(1, 11) if all((10 * row + end) % step == 0 for row in range(10))]


def wool(step):
    """The digits at which the wool stops until it is back at 0."""
    stops = [0]
    while len(stops) == 1 or stops[-1]:
        stops.append((stops[-1] + step) % 10)
    return stops


if __name__ == '__main__':
    assert {n: len(stripes(n)) for n in (2, 5, 10, 3)} == {2: 5, 5: 2, 10: 1, 3: 0}
    # three rows are enough on the table: no column is full in threes there, and the twos need 15 beans
    assert not [end for end in range(1, 11) if all((10 * row + end) % 3 == 0 for row in range(3))] and 30 // 2 == 15
    assert [n for n in range(3, 31, 3)][:4] == [3, 6, 9, 12] and 13 % 3 != 0
    # the game: each of the 18 throws is as likely as the others
    throws = Counter(n * step for n in range(1, 7) for step in (2, 5, 10))
    assert sum(throws.values()) == 18 and len(throws) == 14
    assert {n: c for n, c in throws.items() if c > 1} == {10: 3, 20: 2, 30: 2}
    assert wool(2) == [0, 2, 4, 6, 8, 0] and wool(5) == [0, 5, 0] and wool(10) == [0, 0]
    assert wool(3) == [0, 3, 6, 9, 2, 5, 8, 1, 4, 7, 0]
    # the tables of the notebook, in both languages
    for name, line in (('en.md', '| {n} × 2 = {a} | {n} × 5 = {b} | {n} × 10 = {c} |'), ('vi.md', '| 2 × {n} = {a} | 5 × {n} = {b} | 10 × {n} = {c} |')):
        with open(__file__.replace('sums.py', name), encoding='utf-8') as text:
            page = text.read().replace('\u00a0', ' ')
        assert all(line.format(n=n, a=2 * n, b=5 * n, c=10 * n) in page for n in range(1, 11))
    print('3.6 holds')
