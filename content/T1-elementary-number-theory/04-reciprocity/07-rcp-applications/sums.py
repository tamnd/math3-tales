"""All numbers of the tale T1 4.7."""


def factors(n):
    out, p = [], 2
    while p*p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out+[n] if n > 1 else out


def loft(y): return y*y+1


def cellar(y): return y*y-2


def cupboard(y): return y*y+y+1


primes = [p for p in range(2, 2001) if factors(p) == [p]]
odd = primes[1:]
small = [p for p in primes if p <= 1000]
# last night's call
assert [x for x in range(1537) if x*x % 1537 == 219] == [402, 605, 932, 1135]
# the lock of the loft
assert loft(1000) == 1000001 and factors(1000001) == [101, 9901] and 101*9901 == 1000001
assert all(factors(loft(y))[0] == 2 for y in range(1, 1100, 2)) and 961 % 2 == 1
assert factors(loft(986)) == [loft(986)] and factors(loft(987))[0] == 2 and 987-986 == 1
# the list: 168 primes, a minute for each from 5:35 on
assert len(small) == 168 and 5*60+35+168 == 8*60+23 and small.index(101)+1 == 26 and 5*60+35+26 == 6*60+1
assert 7*11*13 == 1001 and 1000001 % 7 == 1000001 % 11 == 2
# the early years
assert [factors(loft(y)) for y in (2, 4, 6, 8, 10)] == [[5], [17], [37], [5, 13], [101]]
# the back door: 7 leaves 6
assert all((loft(y) % 7 != 0) for y in range(7))
assert [p for p in odd if any(y*y % p == p-1 for y in range(p))] == [p for p in odd if p % 4 == 1]
kept = [p for p in small if p % 4 == 1]
assert len(kept) == 80 and [p for p in small if p % 4 == 3][:6] == [3, 7, 11, 19, 23, 31]
assert [(p, 1000001 % p) for p in kept[:12]] == [
    (5, 1), (13, 2), (17, 10), (29, 23), (37, 2), (41, 11), (53, 50), (61, 28), (73, 47), (89, 86), (97, 28), (101, 0)]
assert 1000 % 101 == 101-10 and 10*10 % 101 == 100
# the three doors
for door, comes in ((loft, lambda p: p % 4 == 1), (cellar, lambda p: p % 8 in (1, 7)), (cupboard, lambda p: p == 3 or p % 3 == 1)):
    assert all(any(door(y) % p == 0 for y in range(1, p+1)) == comes(p) for p in odd if p < 500)
assert all(4*cupboard(y) == (2*y+1)**2+3 for y in range(50))
# cubes: 31 opens, 7, 13 and 19 do not, and all are one over three
assert [p for p in odd if p % 3 == 1 and any((y**3-2) % p == 0 for y in range(p))][:3] == [31, 43, 109]
# at home
assert factors(loft(38)) == [5, 17, 17] and loft(38) == 1445 and factors(loft(16)) == [257]
assert not {3, 7, 11, 19, 23} & {factors(loft(a))[0] for a in range(1, 130)}
# the puzzles
assert loft(1002) == 1004005 and factors(loft(1002))[0] == 5 and factors(loft(1003))[0] == 2
assert [factors(cellar(y)) for y in (3, 5, 7, 9, 6)] == [[7], [23], [47], [79], [2, 17]] and all(p % 8 == 7 for p in (7, 23, 47, 79)) and 17 % 8 == 1
assert factors(cupboard(1000))[0] == 3
# the quarrel: a draw at a thousand, and one more for her at eleven hundred


def race(n): return sum(p % 4 == 1 for p in odd if p <= n), sum(p % 8 in (1, 7) for p in odd if p <= n)


assert race(1000) == (80, 80) and race(1100) == (89, 88)
# the bells of day 27, and the cards
assert (27-3) % 4 == 0 and (27-6) % 7 == 0
assert [d for d, f in ((5, 3), (11, 6), (13, 5), (17, 15), (19, 7), (23, 14)) if (27-f) % d == 0] == [] and (27-2) % 3 == 1
assert [2**2**m+1 for m in (1, 2, 3, 4)] == [5, 17, 257, 65537] and 2**33*30103//100000 > 2_500_000_000
assert all(pow(3, (f-1)//2, f) == f-1 for f in (5, 17, 257, 65537)) and pow(3, 2**31, 2**32+1) != 2**32
print('T1 4.7 ok')
