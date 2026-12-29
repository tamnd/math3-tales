"""Every number and every claim of F1 3.5 that a reader can check."""
assert 12*13 == 156 == 2*78 and 13*14 == 182 and 11*12 % 2 == 0
assert all(n*(n+1) % 2 == 0 for n in range(-2000, 2000))                  # the floor of the crane
for k in range(-300, 300):                                                # the two roads, one by one
    n = 2*k; assert n*(n+1) == 2*(k*(2*k+1)) and n*n == 4*k*k
    n = 2*k+1; assert n*(n+1) == 2*(2*k+1)*(k+1) and n*n == 4*(k*k+k)+1 and n*n % 8 == 1
assert {n*n % 4 for n in range(1000)} == {0, 1} and 2003 == 4*500+3        # the crate goes back
assert [d*d % 10 for d in range(10)] == [0, 1, 4, 9, 6, 5, 6, 9, 4, 1]      # the table with ten roads
assert {n*n % 10 for n in range(5000)} == {0, 1, 4, 5, 6, 9}
assert all(n % 4 == (n % 100) % 4 for n in range(5000))                    # the last two digits are enough
assert all((n*n+n+1) % 2 == 1 for n in range(-500, 500))                  # puzzle 1
# figure 4: a square of 6 falls into 9 fours; in a square of 7 there are 4 strips of 3 by 4 and one slab
assert 6*6 == 4*9 and 7*7 == 4*3*4+1
def sails(n):
    k = (n-1)//2; c = {}
    for name, x0, y0, w, h in (('a', 0, 0, k+1, k), ('b', k+1, 0, k, k+1), ('c', k, k+1, k+1, k), ('d', 0, k, k, k+1)):
        for x in range(x0, x0+w):
            for y in range(y0, y0+h): assert (x, y) not in c; c[x, y] = name
    return {(x, y) for x in range(n) for y in range(n)}-set(c), k
for n in range(3, 40, 2): rest, k = sails(n); assert rest == {(k, k)}
# the play: which sets of signs leave a traveller standing, looked at from -200 to 200
prime = lambda n: n > 1 and all(n % d for d in range(2, n))
split = lambda n: n > 3 and any(n % d == 0 for d in range(2, n))
Z, N = range(-200, 201), range(201)
left = lambda D, *s: [n for n in D if not any(f(n) for f in s)]
assert left(Z, lambda n: n > 0, lambda n: n < 0) == [0]
assert left(Z, lambda n: n % 2 == 0, lambda n: n % 2 == 1) == [] == left(Z, lambda n: n >= 0, lambda n: n <= 0)
assert {n % 10 for n in left(N, lambda n: n % 2 == 0, lambda n: n % 10 in (1, 3, 7, 9))} == {5}
assert left(N, prime, split) == [0, 1]
assert left(Z, lambda n: n % 3 == 0, lambda n: n % 3 == 1) == [n for n in Z if n % 3 == 2]
assert left(Z, lambda n: n*n < 50, lambda n: n > 7) == [n for n in Z if n < -7]
