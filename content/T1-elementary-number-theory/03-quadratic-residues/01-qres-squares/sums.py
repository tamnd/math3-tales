"""The numbers of T1 3.1: which gates open in a round hall, and for which calls."""


def echo(x, p): return x*x % p
def open_gates(p): return sorted({echo(x, p) for x in range(1, p)})
def calls(a, p): return [x for x in range(1, p) if echo(x, p) == a % p]


def walk(g, p):
    """The way of the dancer g on the dial of p, from stone 1 until she is home."""
    w = [1]
    while (x := w[-1]*g % p) != 1: w.append(x)
    return w


# the calls of the goatherd and of Oliver
assert [echo(x, 13) for x in range(1, 13)] == [1, 4, 9, 3, 12, 10, 10, 12, 3, 9, 4, 1]
assert 5*5 == 25 == 13+12 and 7*7-3*13 == 10 and 8*8-4*13 == 12 and 12*12 == 144 == 11*13+1
assert open_gates(13) == [1, 3, 4, 9, 10, 12] and [a for a in range(1, 13) if not calls(a, 13)] == [2, 5, 6, 7, 8, 11]
# two calls for each gate, and together they are 13
primes = [p for p in range(3, 200) if all(p % q for q in range(2, p))]
for p in primes:
    assert len(open_gates(p)) == (p-1)//2 and all(len(calls(a, p)) == 2 and sum(calls(a, p)) == p for a in open_gates(p))
# the goats: the way on is behind gate 10
assert calls(10, 13) == [6, 7] and calls(1, 13) == [1, 12]
# the walk of the Two: each second place opens
w = walk(2, 13)
assert w == [1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7] and sorted(w[::2]) == open_gates(13)
# the products of open and shut gates
for p in primes[:12]:
    o = set(open_gates(p))
    for a in range(1, p):
        for b in range(1, p): assert (a*b % p in o) == ((a in o) == (b in o))
# the herd
assert 24-8 == 16
# at home: the last figure of a square
assert [x*x % 10 for x in range(1, 10)] == [1, 4, 9, 6, 5, 6, 9, 4, 1] and {x*x % 10 for x in range(100)} == {0, 1, 4, 5, 6, 9}
# puzzles
assert open_gates(7) == [1, 2, 4] and calls(9, 23) == [3, 20] and calls(1, 8) == [1, 3, 5, 7] and sum(x % 2 and x*x % 8 == 1 for x in range(8)) == 4
# the card: the wells of the sound wall
assert [n*n % 7 for n in range(7)] == [0, 1, 4, 2, 2, 4, 1]
print('T1 3.1 ok')
