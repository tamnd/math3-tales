"""Every number and every claim of F1 8.5 that a reader can check."""
from collections import deque
from math import gcd

SMALL, BIG, WANT = 3, 5, 4
# Oliver's way: (in the small jug, in the big jug) after each step
WAY = [(0, 0), (0, 5), (3, 2), (0, 2), (2, 0), (2, 5), (3, 4)]
GAMES = [(3, 5, 4), (4, 9, 6), (6, 15, 4), (6, 10, 8), (9, 12, 7)]


def steps(a, b, x, y):
    """All pairs that one step gives: fill, empty, or pour until one is empty or the other is full."""
    s, t = min(x, b-y), min(y, a-x)
    return [(a, y), (x, b), (0, y), (x, 0), (x-s, y+s), (x+t, y-t)]


def reach(a, b):
    """For each pair that can be reached: the least number of steps."""
    d, todo = {(0, 0): 0}, deque([(0, 0)])
    while todo:
        p = todo.popleft()
        for n in steps(a, b, *p):
            if n not in d: d[n] = d[p]+1; todo.append(n)
    return d


def fewest(a, b, c): return min((k for p, k in reach(a, b).items() if c in p), default=None)


def bezout(a, b):
    """Coefficients x, y with a*x + b*y = gcd(a, b)."""
    if not b: return 1, 0
    x, y = bezout(b, a % b)
    return y, x-(a//b)*y


if __name__ == '__main__':
    assert all(q in steps(SMALL, BIG, *p) for p, q in zip(WAY, WAY[1:], strict=False)) and WAY[-1][1] == WANT and fewest(3, 5, 4) == len(WAY)-1 == 6
    assert 2*5-2*3 == 4 and 2*3-5 == 1 and 5-3 == 2 and 2*5-3 == 7 and 2*5-3-3 == 4
    # every jug pair up to 16: what one can have in a jug is exactly a multiple of the longest common rod
    for a in range(1, 17):
        for b in range(a, 17):
            g = gcd(a, b); assert {v for p in reach(a, b) for v in p} == {k for k in range(b+1) if k % g == 0}
            x, y = bezout(a, b); assert a*x+b*y == g
            assert min(v for i in range(-20, 21) for j in range(-20, 21) if (v := a*i+b*j) > 0) == g
    assert sorted({v for p in reach(6, 15) for v in p}) == [0, 3, 6, 9, 12, 15] and gcd(6, 15) == 3 and 4 % 3 == 1 and 15-2*6 == 3 and 15-6 == 9
    # the cords of 8.4 run backwards
    assert 252-198 == 54 and 198-3*54 == 36 and 54-36 == 18 and 4*54-198 == 18 and 4*252-5*198 == 18 and (4*252, 5*198) == (1008, 990)
    # the play
    assert [fewest(*g) for g in GAMES] == [6, 8, None, 6, None] and [gcd(a, b) for a, b, _ in GAMES] == [1, 1, 3, 2, 3]
    # at home and in the puzzles
    assert 2*5-3*3 == 1 and gcd(4, 6) == 2 and 2*4-7 == 1 and fewest(4, 7, 1) == 4
    assert 3*6-10 == 8 and gcd(6, 10) == 2 and 7*5-2*17 == 1 and 17 == 3*5+2 and 5 == 2*2+1 and 7*3-4*5 == 1 and (-3)*3+2*5 == 1
    # the cards and the postcard
    assert 43*67 == 48*60+1 == 2881
    # x^3 - 1 = x*(x^2 - 1) + (x - 1), and x - 1 goes into x^2 - 1: checked at more points than the degree
    assert all(x**3-1 == x*(x*x-1)+(x-1) and x*x-1 == (x-1)*(x+1) for x in range(-9, 10))
