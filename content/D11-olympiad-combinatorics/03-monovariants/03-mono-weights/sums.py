"""The numbers of D11 3.3: the armies that reach row 1, 2, 3 and 4, the weights of the places, and the whole beach."""
from itertools import combinations
from math import isclose, sqrt

X = (sqrt(5)-1)/2                    # the number with x + x*x = 1
FLAG = (0, 5)                        # a place is (column, row). The rope lies below row 1, and the army stands in the rows 0, -1, -2, ...
ARMY = {
    1: ((0, 0), (0, -1)),
    2: ((-2, 0), (-1, 0), (0, 0), (0, -1)),
    3: ((-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (0, -1), (0, -2), (0, -3)),
    4: (*((c, 0) for c in range(-4, 5)), *((c, -1) for c in range(-3, 2)), *((c, -2) for c in range(-2, 2)), (-2, -3), (0, -3)),
}
WAY = {
    1: (((0, -1), (0, 1)),),
    2: (((0, -1), (0, 1)), ((-2, 0), (0, 0)), ((0, 0), (0, 2))),
    3: (((0, -1), (0, 1)), ((0, -3), (0, -1)), ((-2, 0), (0, 0)), ((0, 0), (0, 2)), ((2, 0), (0, 0)), ((0, -1), (0, 1)), ((0, 1), (0, 3))),
    4: (((-2, -1), (-2, 1)), ((-4, 0), (-2, 0)), ((-2, -3), (-2, -1)), ((-1, -1), (-1, 1)), ((-3, -1), (-1, -1)), ((-2, 1), (0, 1)),
        ((-1, -2), (-1, 0)), ((0, 0), (0, 2)), ((-2, 0), (0, 0)), ((0, -1), (0, 1)),
        ((0, -3), (0, -1)), ((0, 1), (0, 3)), ((2, 0), (0, 0)), ((0, -1), (0, 1)), ((1, -2), (1, 0)),
        ((4, 0), (2, 0)), ((2, 0), (0, 0)), ((0, 0), (0, 2)), ((0, 2), (0, 4))),
}
STEPS = ((0, 1), (1, 0), (-1, 0), (0, -1))


def far(p, flag=FLAG): return abs(p[0]-flag[0])+abs(p[1]-flag[1])


def weigh(s, flag=FLAG): return sum(X**far(p, flag) for p in s)


def jump(s, a, b):
    """One soldier jumps from a to b, and the one between them goes home."""
    m = ((a[0]+b[0])//2, (a[1]+b[1])//2)
    assert a in s and m in s and b not in s and sorted((abs(a[0]-b[0]), abs(a[1]-b[1]))) == [0, 2]
    return (s-{a, m}) | {b}


def play(k):
    out = [frozenset(ARMY[k])]
    for a, b in WAY[k]: out.append(jump(out[-1], a, b))
    return out


def best(s, memo):
    """The highest row that an army can reach."""
    if s not in memo:
        memo[s] = max(r for _, r in s)
        for a in s:
            for dx, dy in STEPS:
                b = (a[0]+2*dx, a[1]+2*dy)
                if (a[0]+dx, a[1]+dy) in s and b not in s: memo[s] = max(memo[s], best(jump(s, a, b), memo))
    return memo[s]


if __name__ == '__main__':
    for k in ARMY:
        s = play(k); w = [weigh(t) for t in s]
        assert len(s[0]) == {1: 2, 2: 4, 3: 8, 4: 20}[k] and s[-1] == {(0, k)} and all(v <= u+1e-12 for u, v in zip(w, w[1:], strict=False))
        print('row', k, 'soldiers', len(s[0]), 'jumps', len(s)-1, 'weight', round(w[0], 4), '->', round(w[-1], 4))
    print('weights', [round(X**n, 3) for n in range(8)], 'halves', .5+.25, 'tries', .6+.36, .62+.62**2, .618+.618**2)
    assert isclose(X+X*X, 1) and all(isclose(X**n, X**(n+1)+X**(n+2)) for n in range(20))
    # the three kinds of jumps: towards the flag nothing changes, the two others make the army lighter
    assert all(X**(d+1)+X**d > X**(d+2) and X**d+X**(d-1) > X**d for d in range(1, 30))
    print('away from 5 over 6 to 7:', round(X**5+X**6-X**7, 3), round(X**4-X**7, 3))
    # a line from place n to the horizon weighs like place n-2; the column under the flag begins at 5 steps, its neighbours at 6
    assert all(isclose(sum(X**k for k in range(n, 400)), X**(n-2)) for n in range(2, 12))
    beach = {f: sum(X**(abs(c)+f-r) for c in range(-150, 151) for r in range(0, -150, -1)) for f in (1, 2, 3, 4, 5)}
    print('the whole beach', {f: round(v, 4) for f, v in beach.items()}); assert isclose(beach[5], 1) and isclose(beach[4], 1/X)
    # three soldiers never reach row 2 (all armies in a box that is large enough for three)
    box, memo = [(c, r) for c in range(6) for r in range(0, -5, -1)], {}
    assert max(best(frozenset(t), memo) for t in combinations(box, 3)) == 1 and max(best(frozenset(t), memo) for t in combinations(box, 4)) == 2
    print('hundred soldiers in a block of ten by ten weigh', round(weigh([(c, r) for c in range(-5, 5) for r in range(0, -10, -1)]), 4))
    n, tot = 0, 0.0
    for p in sorted(((c, r) for c in range(-60, 61) for r in range(0, -60, -1)), key=far):
        if n in (20, 50, 100, 1000): print(n, 'nearest soldiers weigh', round(tot, 5))
        n += 1; tot += X**far(p)
