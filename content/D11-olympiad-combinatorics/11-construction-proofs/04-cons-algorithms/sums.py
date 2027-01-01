"""The numbers of tale 11.4: boxes in a row, two rules, and two machines made of them."""
START = (1, 1, 1, 1)
# The way to 28: (rule, box, how many times)
WAY = [(1, 0, 1), (1, 1, 1), (1, 2, 3), (2, 1, 1), (1, 2, 7), (2, 1, 1), (1, 2, 14)]
PUSH = [(1, 0, 1), (1, 1, 3), (1, 2, 7)]


def one(s, j):
    """Rule one: a coin leaves box j, and two come into the next box."""
    assert s[j] > 0
    t = list(s)
    t[j], t[j + 1] = t[j] - 1, t[j + 1] + 2
    return tuple(t)


def two(s, j):
    """Rule two: a coin leaves box j, and the next two boxes change their contents."""
    assert s[j] > 0
    t = list(s)
    t[j], t[j + 1], t[j + 2] = t[j] - 1, t[j + 2], t[j + 1]
    return tuple(t)


def play(s, way):
    """The positions after each entry of the way."""
    out = [s]
    for rule, j, times in way:
        for _ in range(times):
            s = (one, two)[rule - 1](s, j)
        out.append(s)
    return out


def reach(s, rules=(1, 2)):
    """All positions that can come from s."""
    seen, todo = {s}, [s]
    for p in todo:
        for rule in rules:
            for j in range(len(p) - rule):
                if p[j]:
                    t = (one, two)[rule - 1](p, j)
                    if t not in seen:
                        seen.add(t)
                        todo.append(t)
    return seen


def worth(s):
    """A coin in the last box counts 1, and one box to the left twice as much."""
    return sum(n * 2 ** (len(s) - 1 - i) for i, n in enumerate(s))


def small_crank(s, j):
    """(a, 0, 0) at the boxes j, j+1, j+2 becomes (0, 2^a, 0). All positions, in single moves."""
    assert s[j] > 0 and s[j + 1] == s[j + 2] == 0
    out = [one(s, j)]
    while out[-1][j]:
        while out[-1][j + 1]:
            out.append(one(out[-1], j + 1))
        out.append(two(out[-1], j))
    return out


def large_crank(s, j):
    """(a, 0, 0, 0) at four boxes becomes (0, tower of a twos, 0, 0). The positions after each step of the table."""
    assert s[j] > 0 and not any(s[j + 1:j + 4])
    out, moves = [s, one(s, j)], 1
    while out[-1][j]:
        turn = small_crank(out[-1], j + 1)
        moves += len(turn) + 1
        out += [turn[-1], two(turn[-1], j)]
    return out, moves


if __name__ == '__main__':
    assert play(START, PUSH) == [START, (0, 3, 1, 1), (0, 0, 7, 1), (0, 0, 0, 15)]
    alone, both_rules = reach(START, (1,)), reach(START)
    assert len(alone) == 26 and {worth(p) for p in alone} == {15} and max(p[3] for p in alone) == 15
    assert len(both_rules) == 275 and max(p[3] for p in both_rules) == 28 and max(map(worth, both_rules)) == 28
    assert [p for p in both_rules if p[3] == 28] == [(0, 0, 0, 28)]
    way = play(START, WAY)
    assert way == [START, (0, 3, 1, 1), (0, 2, 3, 1), (0, 2, 0, 7), (0, 1, 7, 0), (0, 1, 0, 14), (0, 0, 14, 0), (0, 0, 0, 28)]
    assert [worth(p) for p in way] == [15, 15, 15, 15, 18, 18, 28, 28] and sum(w[2] for w in WAY) == 28
    # three boxes with (1, 3, 0)
    assert max(p[2] for p in reach((1, 3, 0), (1,))) == 10 and max(p[2] for p in reach((1, 3, 0))) == 12
    assert play((1, 3, 0), [(1, 1, 3), (2, 0, 1), (1, 1, 6)]) == [(1, 3, 0), (1, 0, 6), (0, 6, 0), (0, 0, 12)]
    # how the worth changes: rule one not at all, rule two by the table
    for p in both_rules:
        for j in range(3):
            assert not p[j] or worth(one(p, j)) == worth(p)
        assert not p[0] or worth(two(p, 0)) - worth(p) == -8 + 2 * p[2] - 2 * p[1]
        assert not p[1] or worth(two(p, 1)) - worth(p) == -4 + p[3] - p[2]
    # the small crank
    assert small_crank((3, 0, 0), 0)[-1] == (0, 8, 0)
    assert [p for p in small_crank((3, 0, 0), 0) if 0 in p[1:]] == [(2, 2, 0), (2, 0, 4), (1, 4, 0), (1, 0, 8), (0, 8, 0)]
    for a in range(1, 13):
        turn = small_crank((a, 0, 0), 0)
        assert turn[-1] == (0, 2 ** a, 0) and len(turn) == 2 ** a + a - 2
    # the large crank
    table, moves = large_crank((4, 0, 0, 0), 0)
    assert table == [(4, 0, 0, 0), (3, 2, 0, 0), (3, 0, 4, 0), (2, 4, 0, 0), (2, 0, 16, 0), (1, 16, 0, 0), (1, 0, 65536, 0), (0, 65536, 0, 0)]
    assert moves == 65576 and 18 < moves / 3600 < 18.5 and 10 ** 19728 < 2 ** 65536 < 10 ** 19729
    assert [large_crank((a, 0, 0, 0), 0)[0][-1][1] for a in (1, 2, 3, 4)] == [2, 4, 16, 65536]
    # questions and the history note
    assert small_crank((2, 0, 0), 0) == [(1, 2, 0), (1, 1, 2), (1, 0, 4), (0, 4, 0)]
    assert max(p[2] for p in reach((1, 1, 1), (1,))) == max(p[2] for p in reach((1, 1, 1))) == 7
    assert worth((1,) * 6) == 63
    six = play((1,) * 6, [(1, 4, 1), (2, 3, 1), (2, 2, 1), (2, 1, 1), (2, 0, 1)])
    assert six[-1] == (0, 3, 0, 0, 0, 0) and large_crank(six[-1], 1)[0][-1] == (0, 0, 16, 0, 0, 0)
    print('ok')
