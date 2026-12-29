"""Checks each number of T1 1.7: the number of the year, the way by halves, the wall beside the bell, the puzzles and the cards."""
from itertools import pairwise

N, B = 97, 3
walk = [1]
for _ in range(1000):
    walk.append(walk[-1]*B % N)
assert walk[:9] == [1, 3, 9, 27, 81, 49, 50, 53, 62] and walk[1000] == 36 == pow(3, 1000, 97)
assert 20*1000 == 5*3600+33*60+20 and 25*40 == 1000


def path(e):
    """The years on the way by halves, from 1 up to e."""
    out = [e]
    while out[-1] > 1: out.append(out[-1]//2)
    return out[::-1]


def moves(e):
    """Doublings and single steps."""
    p = path(e)
    return len(p)-1, sum(b % 2 for a, b in pairwise(p))


assert path(1000) == [1, 3, 7, 15, 31, 62, 125, 250, 500, 1000] and moves(1000) == (9, 5)
assert [walk[y] for y in path(1000)] == [3, 27, 53, 85, 44, 93, 48, 73, 91, 36]
assert 27*27 == 729 == 7*97+50 and 50*3-97 == 53 and 53*53 == 2809 == 28*97+93 and 93*3 == 279 == 2*97+85
assert 85*85 == 7225 == 74*97+47 and 47*3-97 == 44 and 44*44 == 1936 == 19*97+93 and 97-93 == 4 and 16*3 == 48
assert 48*48 == 2304 == 23*97+73 and 73*73 == 5329 == 54*97+91 and 97-91 == 6 and 6*6 == 36
# the wall beside the bell: each fortieth year
wall = [walk[40*k] for k in range(1, 26)]
assert wall == [36, 35, 96, 61, 62, 1]*4+[36]
ones = [y for y in range(1, 1001) if walk[y] == 1]
assert ones == [48*k for k in range(1, 21)] and 1000 == 20*48+40 and walk[40] == 36
# the secret
assert bin(1000)[2:] == '1111101000' and 0.301 < 1/3.3219 < .3011
for e in range(1, 3000):
    s, t = moves(e)
    assert s == e.bit_length()-1 and t == bin(e).count('1')-1 and s+t <= 2*s
assert 1990 <= (10**600-1).bit_length() <= 1994
# at home: one per cent, a thousand times
assert round(1.01**1000) == 20959
assert 96*96 == 9216 > 48*48*2 and max(walk) <= 96
# puzzles
assert path(100) == [1, 3, 6, 12, 25, 50, 100] and sum(moves(100)) == 8 and [walk[y] for y in path(100)] == [3, 27, 50, 75, 94, 9, 81]
assert [walk[2**i] for i in range(10)] == [3, 9, 81, 62, 61, 35, 61, 35, 61, 35] and 512+256+128+64+32+8 == 1000
assert 35*61 == 2135 == 22*97+1 and 35*62 == 2170 == 22*97+36


def shortest(n):
    """The length of a shortest addition chain."""
    d = 0
    while True:
        def go(c):
            if c[-1] == n: return True
            if len(c) > d or c[-1] << (d+1-len(c)) < n: return False
            return any(go([*c, s]) for s in sorted({a+b for a in c for b in c}, reverse=True) if c[-1] < s <= n)
        if go([1]): return d
        d += 1


assert shortest(15) == 5 and sum(moves(15)) == 6 and [a for a in range(2, 15) if shortest(a) < sum(moves(a))] == []
c = [1, 2, 3, 6, 12, 15]
assert all(any(x+y == z for x in c[:i] for y in c[:i]) for i, z in enumerate(c) if i)
# the cards
assert 2**16+1 == 65537 and sum(moves(65537)) == 17
assert 30978119+31-1 == 30978149 == 30978148+1
# the play
for goal, best in ((15, 6), (100, 8), (83, 9), (1000, 14), (1024, 10)):
    dist, todo = {1: 0}, [1]
    for y in todo:
        for z in (2*y, y+1):
            if z <= goal and z not in dist: dist[z] = dist[y]+1; todo.append(z)
    assert dist[goal] == best == sum(moves(goal))
print('T1 1.7 ok')
