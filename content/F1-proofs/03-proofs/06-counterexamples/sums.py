"""Every number and every claim of F1 3.6 that a reader can check."""
prime = lambda n: n > 1 and all(n % d for d in range(2, int(n**.5)+1))
f = lambda n: n*n+n+41
assert [f(n) for n in (0, 1, 2, 3, 10, 20, 26, 30, 38, 39)] == [41, 43, 47, 53, 151, 461, 743, 971, 1523, 1601]
assert all(prime(f(n)) for n in range(40)) and f(40) == 1681 == 41*41 == 40*41+41 == 1600+40+41
assert f(41) == 41*41+41+41 == 1763 == 41*43
assert {n: prime(f(n)) for n in range(40, 47)} == {40: False, 41: False, 42: True, 43: True, 44: False, 45: True, 46: True}
assert [f(n) for n in range(41, 47)] == [1763, 1847, 1933, 2021, 2111, 2203] and f(44) == 43*47
assert 41**2 < 1847 < 43**2 < 1933 < 2111 < 2203 < 47**2                    # how far one has to try
assert 40+4 == 44 and 4*4 == 16                                          # planks of the deck, nails of the bed
# the secret
assert .5**2 == .25 < .5 and 2*3 % 2 == 0 and 3 % 2 == 1 and (3*3+4*4)**.5 == 5 != 3+4
# puzzles
g = lambda n: n*n+n+17
assert all(prime(g(n)) for n in range(16)) and g(16) == 289 == 17*17 and g(17) == 17*19
assert prime(2) and not prime(4) and not prime(9)
assert all(c*c+c+c == c*(c+2) for c in range(2, 500))
# the circle: regions = 1 + chords + crossings, and there is one crossing for each four points
def regions(n): return 1+n*(n-1)//2+n*(n-1)*(n-2)*(n-3)//24
assert [regions(n) for n in range(2, 7)] == [2, 4, 8, 16, 31]
# the cards
e = [41-x+x*x for x in range(42)]
assert e[1:11] == [41, 43, 47, 53, 61, 71, 83, 97, 113, 131] and all(map(prime, e[:41])) and e[41] == 41*41
assert [n*n+1 for n in range(1, 21) if prime(n*n+1)] == [2, 5, 17, 37, 101, 197, 257, 401]
# the play: where the sentences break, looked at from -99 to 99
Z, N = range(-99, 100), range(100)
bad = lambda D, p, q: [n for n in D if p(n) and not q(n)]
assert bad(N, prime, lambda n: n % 2) == [2]
assert bad(Z, lambda n: n*n > 4, lambda n: n > 2) == list(range(-99, -2))
assert bad(Z, lambda n: n % 2 == 0, lambda n: n*n % 4 == 0) == []
assert bad(N, lambda n: True, lambda n: prime(f(n)))[:4] == [40, 41, 44, 49]
assert bad(N, lambda n: n % 2 == 0 and n % 4 == 0, lambda n: n % 8 == 0)[:3] == [4, 12, 20]
assert [h/2 for h in range(-198, 199) if h > 0 and h*h/4 < h/2] == [.5]
