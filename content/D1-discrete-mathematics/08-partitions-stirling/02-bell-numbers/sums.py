"""The numbers of D1 8.2. All songs are listed and compared with the rules."""
from itertools import combinations, product
from math import comb


def songs(n):
    """All rhyme patterns of n lines, as words: each line has an old letter or the next new one."""
    out = ['']
    for _ in range(n):
        out = [w + c for w in out for c in 'abcdefghijkl'[:len(set(w)) + 1]]
    return out


def triangle(rows):
    """The triangle of the tale: a row starts with the last number of the row before."""
    t = [[1]]
    while len(t) < rows:
        row = [t[-1][-1]]
        for up in t[-1]:
            row.append(row[-1] + up)
        t.append(row)
    return t


def bell(n):
    b = [1]
    for m in range(n):
        b.append(sum(comb(m, k) * b[k] for k in range(m + 1)))
    return b[n]


PAIRS = list(combinations(range(4), 2))
FIFTEEN = songs(4)
PARTS = [(comb(4, k), bell(k)) for k in range(5)]


def can_be_sung(yes):
    """yes is a set of pairs of lines that rhyme. No three lines may have exactly two rhymes."""
    return all(sum(p in yes for p in combinations(three, 2)) != 2 for three in combinations(range(4), 3))


if __name__ == '__main__':
    answers = [{p for p, a in zip(PAIRS, w, strict=True) if a} for w in product((0, 1), repeat=6)]
    good = [a for a in answers if can_be_sung(a)]
    assert len(answers) == 64 and len(good) == 15 and 64 - 15 == 49
    assert [sum(len(a) == r for a in answers) for r in range(7)] == [1, 6, 15, 20, 15, 6, 1]
    assert [sum(len(a) == r for a in good) for r in range(7)] == [1, 6, 3, 4, 0, 0, 1]
    # each answer that can be sung is the pattern of exactly one song
    of_song = [{p for p in PAIRS if w[p[0]] == w[p[1]]} for w in FIFTEEN]
    assert all(a in of_song for a in good) and all(a in good for a in of_song) and len(FIFTEEN) == 15
    assert [sum(len(set(w)) == k for w in FIFTEEN) for k in (1, 2, 3, 4)] == [1, 7, 6, 1]
    # the last line is asked
    assert PARTS == [(1, 1), (4, 1), (6, 2), (4, 5), (1, 15)] and [a * b for a, b in PARTS] == [1, 4, 12, 20, 15] and bell(5) == 52
    for k, (a, b) in enumerate(PARTS):
        assert sum(sum(c != w[-1] for c in w) == k for w in songs(5)) == a * b
    # the triangle, and what stands in it
    t = triangle(6)
    assert t[3] == [5, 7, 10, 15] and t[4] == [15, 20, 27, 37, 52] and t[5] == [52, 67, 87, 114, 151, 203]
    for n, row in enumerate(t, 1):
        for i, v in enumerate(row):
            assert v == sum(all(w[j] != w[-1] for j in range(i, n - 1)) for w in songs(n))
    # the step from 7 to 10: strike out line 2 and name the sounds afresh
    seven = [w for w in FIFTEEN if w[3] not in w[1:3]]
    new = [w for w in FIFTEEN if w[3] == w[1] != w[2]]
    short = [''.join('abc'[sorted(set(v), key=v.index).index(c)] for c in v) for v in (w[0] + w[2:] for w in new)]
    assert seven == ['aaab', 'aabc', 'abac', 'abba', 'abbc', 'abca', 'abcd'] and new == ['aaba', 'abab', 'abcb'] and short == ['aba', 'aab', 'abc']
    assert sorted(short) == [w for w in songs(3) if w[2] != w[1]]
    # the sizes
    assert [bell(n) for n in range(11)] == [1, 1, 2, 5, 15, 52, 203, 877, 4140, 21147, 115975] and all(len(songs(n)) == bell(n) for n in range(9))
    assert bell(14) == 190899322 and 362 < bell(14) / 60 / 24 / 365.25 < 364
    assert triangle(7)[6] == [203, 255, 322, 409, 523, 674, 877]
    print('D1 8.2: all sums are right')
