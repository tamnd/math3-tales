"""The sums of T1 2.5: the list of beats, the rolls, the roots, and the round of forty-eight."""
from math import gcd, isqrt

way = [pow(2, k, 13) for k in range(12)]
beat = {a: k for k, a in enumerate(way)}
assert way == [1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7]
assert [beat[a] for a in range(1, 13)] == [0, 1, 4, 2, 9, 5, 11, 3, 8, 10, 7, 6]
# the list turns times into plus
assert all(beat[a*b % 13] == (beat[a]+beat[b]) % 12 for a in beat for b in beat)
assert 40 == 3*13+1 and 77 == 5*13+12 and beat[12] == 6 == (11+7) % 12
# a round that begins on stone s is the old roll, pushed on by the beat of s
for s in beat:
    assert [s*pow(2, k, 13) % 13 for k in range(12)] == [way[(k+beat[s]) % 12] for k in range(12)]
assert [7*pow(2, k, 13) % 13 for k in range(4)] == [7, 1, 2, 4] and 7*pow(2, 11, 13) % 13 == 10
assert 12*12 == 144 and 4*12+3 == 51 and 12-4 == 8
# the way home from the list
order = {a: next(k for k in range(1, 13) if pow(a, k, 13) == 1) for a in beat}
assert all(order[a] == 12//gcd(beat[a], 12) for a in beat) and order[3] == 3


# why forty-eight
def home(a, n): return next(k for k in range(1, n) if pow(a, k, n) == 1)


assert home(10, 97) == 96 and home(3, 97) == 48 and 10*10 == 97+3
assert pow(10, 32, 97) == pow(3, 16, 97) == 61 and pow(10, 48, 97) == pow(3, 24, 97) == 96
assert [pow(10, k, 97) for k in range(6)] == [1, 10, 3, 30, 9, 90]
# roots
assert [x for x in range(1, 13) if pow(x, 5, 13) == 7] == [11] and 5*7 % 12 == 11 and 5*5 % 12 == 1 and beat[11] == 7
assert [x for x in range(1, 13) if pow(x, 3, 13) == 5] == [7, 8, 11] and 7**3 == 26*13+5
assert sorted(beat[x] for x in (7, 8, 11)) == [3, 7, 11] and all(3*y % 12 == 9 for y in (3, 7, 11))
for m in range(1, 13):
    d = gcd(m, 12)
    for a in beat:
        roots = [x for x in beat if pow(x, m, 13) == a]
        assert len(roots) == (d if beat[a] % d == 0 else 0) and (len(roots) > 0) == (pow(a, 12//d, 13) == 1)


# baby steps and giant steps
def find(g, h, n, size):
    m = isqrt(size-1)+1
    baby = {pow(g, j, n): j for j in range(m)}
    back = pow(pow(g, m, n), -1, n)
    return next(i*m+baby[h*pow(back, i, n) % n] for i in range(m) if h*pow(back, i, n) % n in baby)


assert find(2, 3, 101, 100) == 69 and find(6, 12, 41, 40) == 27
# puzzles
assert 5*11*6 % 13 == 5 and (9+7+5) % 12 == 9 == beat[5]
assert (beat[7]-10) % 12 == 1 and (beat[1]-10) % 12 == 2 and (beat[9]-3) % 12 == 5
# the card of Diffie and Hellman: 200 bits, square and multiply, and the root of 2^200
assert 2*200 == 400 and len(str(2**100)) == 31
print('T1 2.5 ok')
