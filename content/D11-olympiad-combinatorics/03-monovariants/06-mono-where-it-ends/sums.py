"""The numbers of D11 3.6: three gold coins G and three silver coins S in a row, and a pointer at one place."""
from itertools import combinations, groupby


def blocks(row):
    return [''.join(g) for _, g in groupby(row)]


def count(row):
    return len(blocks(row))


def block_at(row, place):
    """The index of the block that holds the coin at this place, counted from 1."""
    end = 0
    for i, b in enumerate(blocks(row)):
        end += len(b)
        if place <= end:
            return i
    raise ValueError(place)


def move(row, place):
    b, i = blocks(row), block_at(row, place)
    return b[i] + ''.join(b[:i] + b[i + 1:])


def run(row, place, moves):
    rows = [row]
    for _ in range(moves):
        rows.append(move(rows[-1], place))
    return rows


ROWS = [''.join('G' if i in gold else 'S' for i in range(6)) for gold in combinations(range(6), 3)]
RUN4, RUN5, RUN6 = run('GSGSGS', 4, 5), run('GSGGSS', 5, 5), run('GGSGSS', 6, 4)


def ends(row, place):
    """After how many moves are there two blocks? None if never."""
    seen, n = set(), 0
    while count(row) > 2:
        if row in seen:
            return None
        seen.add(row)
        row, n = move(row, place), n + 1
    return n


GOOD = {p: sum(ends(r, p) is not None for r in ROWS) for p in range(1, 7)}

if __name__ == '__main__':
    print(RUN4, [*map(count, RUN4)], RUN5, [*map(count, RUN5)], RUN6, [*map(count, RUN6)], GOOD)
    assert len(ROWS) == 20
    for p in range(1, 7):
        for r in ROWS:
            c, i, new = count(r), block_at(r, p), count(move(r, p))
            if i == 0:
                assert move(r, p) == r
            elif i == c - 1:
                assert new == c - (c % 2)
            else:
                assert new == c - 1 - (i % 2 == 0)
    print({p: max((ends(r, p) or 0, r) for r in ROWS) for p in range(1, 7)})
    # longest rest with pointer 5
    def rest(r, p):
        n = 0
        while count(r) > 2 and count(move(r, p)) == count(r) and n < 50:
            r, n = move(r, p), n + 1
        return n
    assert [max(rest(r, p) for r in ROWS) for p in (4, 5)] == [0, 2]
    print({p: max((rest(r, p), r) for r in ROWS) for p in (3, 4, 5, 6)}, [r for r in ROWS if ends(r, 6) is not None])
