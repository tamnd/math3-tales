"""Every number and every claim of F1 7.2 that a reader can check. Squares are (column, row), counted from 0 at the wall on the left."""


def lay(n, hole, x=0, y=0):
    """Alice's way: the elbows of a floor of 2**n by 2**n squares without the square hole, each one a set of three squares."""
    if n == 0: return []
    h = 2**(n-1)
    mid = [(x+h-1+i, y+h-1+j) for j in (0, 1) for i in (0, 1)]                      # the four squares around the middle
    quarter = lambda s: ((s[0]-x) >= h, (s[1]-y) >= h)
    out = [frozenset(s for s in mid if quarter(s) != quarter(hole))]
    for s in mid:
        a, b = quarter(s)
        out += lay(n-1, hole if (a, b) == quarter(hole) else s, x+a*h, y+b*h)
    return out


def elbow(p):
    c, r = zip(*p, strict=True)
    return len(p) == 3 and max(c)-min(c) == max(r)-min(r) == 1


def whole(n, hole): return sorted(s for p in lay(n, hole) for s in p) == sorted((c, r) for c in range(2**n) for r in range(2**n) if (c, r) != hole)


def moved(n, a, b): return len(set(lay(n, a))-set(lay(n, b)))


FIRST, SECOND, THIRD, FOURTH = (0, 0), (2, 7), (5, 2), (4, 2)                         # the four places of the keeper
if __name__ == '__main__':
    for n in range(1, 5):
        every = [(c, r) for c in range(2**n) for r in range(2**n)]
        assert all(whole(n, s) and all(map(elbow, lay(n, s))) for s in every)            # for each square
        assert {len(lay(n, s)) for s in every} == {(4**n-1)//3}
    assert [(4**n-1)//3 for n in range(6)] == [0, 1, 5, 21, 85, 341] and 8*8-1 == 63 == 3*21 and 21 == 7*3
    assert all((4**(n+1)-1)//3 == 4*((4**n-1)//3)+1 and (4**n-1) % 3 == 0 for n in range(60))
    assert 1+4*5 == 21 and 1+4*1 == 5
    # the keeper's last wish: one elbow is turned, and the other twenty stay
    assert THIRD[1] == FOURTH[1] and THIRD[0]-1 == FOURTH[0] and moved(3, THIRD, FOURTH) == 1
    assert (moved(3, FIRST, SECOND), moved(3, SECOND, THIRD)) == (7, 5)
    assert max(moved(3, (a, b), (c, d)) for a in range(8) for b in range(8) for c in range(8) for d in range(8)) == 7 == 1+2+4
    # the elbow that Oliver takes out leaves two squares for one elbow
    assert sum(SECOND in p for p in lay(3, FIRST)) == 1
    # three squares in a row come out in the numbers, and no elbow lies on them
    assert not elbow([(0, 0), (1, 0), (2, 0)]) and elbow([(0, 0), (1, 0), (1, 1)])
    # puzzles: the big landing, and the odd numbers
    assert (16*16-1)//3 == 85 == 4*21+1 and 1+4+16 == 21
    assert all(sum(range(1, 2*n, 2)) == n*n and n*n+2*n+1 == (n+1)**2 for n in range(1, 200)) and 1+3+5+7+9 == 25
    # the hats: for n >= 2 somebody is in both groups, for n = 1 nobody is
    assert all(set(range(n)) & set(range(1, n+1)) for n in range(2, 30)) and not set(range(1)) & set(range(1, 2))
    # the play: at most 1, 3 and 7 elbows are new when the lamp moves
    assert [max(moved(n, (a, b), (c, d)) for a in range(2**n) for b in range(2**n) for c in range(2**n) for d in range(2**n)) for n in (1, 2, 3)] == [1, 3, 7]
