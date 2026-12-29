"""The sums of A2 2.6: the row of halls, the row of Number Eight, and the giant on the steam."""
from itertools import product


def flows(row):
    """What goes through each door, from the left to the right. None if there is no such row of halls."""
    out, come = [], 0
    for n in row:
        go = n-come
        if go < 0:
            return None
        out.append(go)
        come = go
    return out[:-1] if out[-1] == 0 else None


def sign_sum(row):
    return sum((-1)**i*n for i, n in enumerate(row))


if __name__ == '__main__':
    # the four halls, and only the 1 opens the last door
    assert [x for x in range(10) if flows((2, 5, 4, x))] == [1]
    assert flows((2, 5, 4, 1)) == [2, 3, 1]
    assert sign_sum((2, 5, 4, 1)) == 0
    # the guess of Oliver, three
    assert flows((2, 5, 4, 3)) is None
    # Number Eight: two are forgotten, eight go in, six are left
    assert [x for x in range(9) if flows((2, 8, x))] == [6]
    # the play: job two and job three
    assert [x for x in range(20) if flows((3, x, 6, 2))] == [7]
    assert flows((3, 7, 6, 2)) == [3, 4, 2]
    assert flows((2, 3, 4, 1)) is None
    assert sign_sum((2, 3, 4, 1)) == 2
    assert flows((2, 3, 4, 3)) == [2, 1, 3]
    # the puzzles
    assert flows((4, 9, 5)) == [4, 5]
    assert flows((1, 4, 3)) == [1, 3]
    assert sign_sum((2, 1, 3, 4)) == 0
    assert flows((2, 1, 3, 4)) is None
    # the slope of a recipe with four jars is nought only if the jars x, x² and x³ are empty
    assert all(((b, 2*c, 3*d) == (0, 0, 0)) == ((b, c, d) == (0, 0, 0)) for a, b, c, d in product(range(-2, 3), repeat=4))
    # the clock with four hours: 2 is lost on the way to the clock with two hours, and no hour of order two goes to 1
    assert [h for h in range(4) if h % 2 == 0] == [2*k for k in range(2)]
    assert all(h % 2 == 0 for h in range(4) if 2*h % 4 == 0)
    # the giant: one step from the lamp to the stoker, seven steps from the lamp to the steam
    assert 7/1 == 7
    # people at the table
    assert len(('Alice', 'Oliver', 'professor', 'Dunmirra', 'Gerdisk', 'Gilmirk', 'Gessolk')) == 7
    print('sums of 2.6: ok')
