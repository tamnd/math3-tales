"""The sums of F1 9.3: door 1,260 taken apart, the even side of the street, the divisors, the street 1, 4, 7, the play, the puzzles."""
from math import gcd, lcm, prod


def split(n):
    out, d = [], 2
    while d*d <= n:
        while n % d == 0: out.append(d); n //= d
        d += 1
    return out+[n] if n > 1 else out


def recipes(n, world, least=2):
    """All ways to write n as a product of members of the world that do not split there, in order of size."""
    solid = lambda m: not any(m % d == 0 and world(d) and world(m//d) for d in range(2, m))
    out = [(n,)] if world(n) and n >= least and solid(n) else []
    for d in range(least, int(n**.5)+1):
        if n % d == 0 and world(d) and solid(d): out += [(d, *r) for r in recipes(n//d, world, d)]
    return out


every, even, third = lambda n: n >= 2, lambda n: n >= 2 and n % 2 == 0, lambda n: n >= 4 and n % 3 == 1

# two beginnings
assert 10*126 == 36*35 == 1260 and 126 == 2*63 and 63 == 7*9
assert sorted([2, 5, 2, 7, 3, 3]) == sorted([2, 3, 2, 3, 5, 7]) == split(1260)
assert 2*2310 == 66*70 == 4620 and 300-3 == 297 and 300-280 == 20
assert all(recipes(n, every) == [tuple(split(n))] for n in range(2, 700)) and recipes(1260, every) == [(2, 2, 3, 3, 5, 7)]
# the even side
solid = [n for n in range(2, 32, 2) if recipes(n, even) == [(n,)]]
assert solid == [2, 6, 10, 14, 18, 22, 26, 30] and recipes(8, even) == [(2, 2, 2)] and recipes(60, even) == [(2, 30), (6, 10)]
assert all(recipes(n, even) for n in range(2, 700, 2)) and 60 % 6 == 0 and 2 % 6 and 30 % 6 == 0 and (30//6) % 2 == 1
assert min(n for n in range(2, 700, 2) if len(recipes(n, even)) > 1) == 36
# the secret
div = lambda n: [d for d in range(1, n+1) if n % d == 0]
assert len(div(1260)) == 36 == 3*3*2*2 and 2**2*3**2*5*7 == 1260 and len(div(360)) == 24
assert gcd(1260, 720) == 2**2*3**2*5 and lcm(1260, 720) == 2**4*3**2*5*7
# the play: doors and what is possible
assert [len(recipes(n, even)) for n in (24, 36, 60, 84)] == [1, 2, 2, 2] and recipes(24, even) == [(2, 2, 6)]
assert recipes(36, even) == [(2, 18), (6, 6)] and recipes(84, even) == [(2, 42), (6, 14)]
# the puzzles
assert split(1001) == [7, 11, 13] and split(2024) == [2, 2, 2, 11, 23] and set(split(1001)) & set(split(2024)) == {11}
assert len(div(720)) == 30 == 5*3*2 and 2**4*3**2*5 == 720
assert [n for n in range(4, 26, 3) if recipes(n, third) == [(n,)]] == [4, 7, 10, 13, 19, 22, 25] and recipes(16, third) == [(4, 4)]
assert recipes(100, third) == [(4, 25), (10, 10)] and prod((10, 10)) == 100
print('F1 9.3: all sums are right')
