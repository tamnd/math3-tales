"""The numbers of T1 8.5: the wheel in the barn, turn by turn."""
from math import gcd, isqrt


def turn(d, t, m):
    a, b, k = t; q = abs(k)
    if (a+b*m) % q: return None                       # the teeth do not grip
    assert (a*m+d*b) % q == 0 and (m*m-d) % k == 0    # then the other two can be divided as well
    s = (a*m+d*b)//q, (a+b*m)//q, (m*m-d)//k
    assert s[0]**2-d*s[1]**2 == s[2] and gcd(s[0], s[1]) == 1
    return s


def best(d, t): return min((m for m in range(1, 4*d) if (t[0]+t[1]*m) % abs(t[2]) == 0), key=lambda m: (abs(m*m-d), m))


def start(d):
    a = min(isqrt(d), isqrt(d)+1, key=lambda a: abs(a*a-d))
    return a, 1, a*a-d


def run(d):
    t, out = start(d), []
    while t[2] != 1: m = best(d, t); t = turn(d, t, m); out.append((m, *t))
    return out


# the first turns by hand
S = start(61)
assert S == (8, 1, 3) and turn(61, S, 1) == (23, 3, -20) and turn(61, S, 4) == (31, 4, -15) and turn(61, S, 7) == (39, 5, -4)
assert [m for m in range(1, 9) if turn(61, S, m)] == [1, 4, 7] and turn(61, S, 8) is None
assert 8*7+61 == 117 == 3*39 and 8+7 == 15 == 3*5 and 7*7-61 == -12 and 117**2-61*15**2 == -36
assert 39*8+61*5 == 617 and 39+5*8 == 79 and 617 % 4 and 79 % 4 and 8*8-61 == 3 and round(61**.5, 2) == 7.81
assert [(m, 39+5*m) for m in range(1, 14) if (39+5*m) % 4 == 0] == [(1, 44), (5, 64), (9, 84), (13, 104)]
assert 61-25 == 36 and 81-61 == 20 and turn(61, (39, 5, -4), 1) == (86, 11, 15)
# all thirteen turns
R = run(61)
assert [r[0] for r in R] == [7, 9, 6, 9, 7, 8, 8, 7, 9, 6, 9, 7, 8] and [r[3] for r in R] == [-4, -5, 5, 4, -3, -1, -3, 4, 5, -5, -4, 3, 1]
assert [r[1:3] for r in R[:6]] == [(39, 5), (164, 21), (453, 58), (1523, 195), (5639, 722), (29718, 3805)] and R[-1][1:] == (1766319049, 226153980, 1)
# the rule of the middle cousin: old hand and new hand together are a multiple of the miss
H, K = [8]+[r[0] for r in R], [3]+[r[3] for r in R]
assert all((H[i]+H[i+1]) % K[i] == 0 for i in range(13)) and [H[i]+H[i+1] for i in range(1, 5)] == [16, 15, 15, 16]
for d in range(2, 400):
    if isqrt(d)**2 == d: continue
    t = start(d); m = t[0]                             # the first pair is the first setting
    while True:
        assert [n for n in range(1, 3*d) if turn(d, t, n)] == [n for n in range(1, 3*d) if (n+m) % t[2] == 0]
        if t[2] == 1: break
        m = best(d, t); t = turn(d, t, m)
# once more: the misses go in a circle, the same from both sides
t, more = R[-1][1:], []
for _ in range(4): m = best(61, t); t = turn(61, t, m); more.append((m, t[2]))
assert more == [(8, 3), (7, -4), (9, -5), (6, 5)]
RING = [1]+K[:-1]
assert len(RING) == 14 and all(RING[i] == RING[-i] for i in range(14)) and RING[7] == -1 and H == H[::-1]
# no shorter way with this wheel, for settings below 80
for d, n in ((7, 1), (13, 5), (61, 13), (67, 7)):
    assert len(run(d)) == n
    F, seen, k = {start(d)}, set(), 0
    while not any(t[2] == 1 for t in F):
        k += 1; G = set()
        for t in F:
            for m in range(1, 80):
                s = turn(d, t, m)
                if s and (s[2], -m % abs(s[2])) not in seen: seen.add((s[2], -m % abs(s[2]))); G.add(s)
        F = G
    assert k == n, (d, k)
# puzzles
assert turn(7, (3, 1, 2), 3) == (8, 3, 1) and start(7) == (3, 1, 2) and start(13) == (4, 1, 3)
assert 25+23 == 48 and 2*5 == 10 and 24**2 == 576 == 23*25+1 and 5*5-23 == 2
print('T1 8.5 ok')
