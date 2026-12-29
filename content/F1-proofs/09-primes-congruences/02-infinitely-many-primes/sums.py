"""The sums of F1 9.2: the album of six stamps, door 30,031, the album of eight, the numbers of the secret, the play, the puzzles."""
from itertools import combinations
from math import factorial, prod

prime = lambda n: n >= 2 and all(n % d for d in range(2, int(n**.5)+1))


def split(n):
    out, d = [], 2
    while d*d <= n:
        while n % d == 0: out.append(d); n //= d
        d += 1
    return out+[n] if n > 1 else out


album = [2, 3, 5, 7, 11, 13]
assert prod(album) == 30030 and all(30031 % p == 1 for p in album) and split(6) == [2, 3] and split(12) == [2, 2, 3]
# the doors that have post: those that split into stamps of the album only
doors = [n for n in range(2, 30031) if set(split(n)) <= set(album)]
assert [d for d in doors if 14 <= d <= 24] == [14, 15, 16, 18, 20, 21, 22, 24] and doors[-1] == 30030 and not {17, 19, 23, 29} & set(doors)
# the next door into which 13 goes is 13 further on
assert all(min(n for n in range(30031, 30060) if n % p == 0) == 30030+p for p in album) and [31 % p for p in (2, 3, 5)] == [1, 1, 1]
rest = {p: 30031 % p for p in range(17, 60) if prime(p)}
assert rest == {17: 9, 19: 11, 23: 16, 29: 16, 31: 23, 37: 24, 41: 19, 43: 17, 47: 45, 53: 33, 59: 0}
assert split(30031) == [59, 509] and 59*509 == 30031 and prime(59) and prime(509)
assert len(str(prod([*album, 59, 509])+1)) == 9 and prod([*album, 59, 509]) == 30030*30031
# the secret
assert [prod(album[:k])+1 for k in range(1, 7)] == [3, 7, 31, 211, 2311, 30031] and all(prime(n) for n in (3, 7, 31, 211, 2311)) and not prime(30031)
for n in range(2, 13):
    assert min(split(factorial(n)+1)) > n and all((factorial(n)+k) % k == 0 for k in range(2, n+1))
assert sum(map(prime, range(101))) == 25 and sum(map(prime, range(10001))) == 1229
# the play: all albums made of the six stamps. No stamp of the album goes into the number opposite
splits = []
for k in range(1, 7):
    for a in combinations(album, k):
        n = prod(a)+1; assert not set(split(n)) & set(a)
        if 2 in a and not prime(n): splits.append((a, n))
assert ((2, 7), 15) in splits and ((2, 13), 27) in splits and len(splits) == 12, len(splits)
assert sum(2 in a for k in range(1, 7) for a in combinations(album, k)) == 32
# puzzles
assert split(16) == [2]*4 and all((prod(a)+1) % 2 == 0 for k in range(1, 6) for a in combinations(album[1:], k))
assert not any(prime(factorial(11)+k) for k in range(2, 12)) and not any(prime(n) for n in range(114, 127)) and 126-114+1 == 13
assert prime(29) and split(209) == [11, 19] and prod((2, 3, 5, 7)) == 210
assert prime(136279841) and int(136279841*.30102999566398)+1 == 41024320  # the exponent and the digits on the card
print('F1 9.2: all sums are right')
