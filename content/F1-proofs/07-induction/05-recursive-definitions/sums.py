"""Every number and every claim of F1 7.5 that a reader can check."""
from functools import cache
from itertools import product


def ask_down(n):
    """Oliver: reads letter n and goes down until a letter gives a number. Returns the number and the letters that he read."""
    if n == 0: return 1, 1
    value, read = ask_down(n-1)
    return 2*value, read+1


@cache
def fib(n): return n if n < 2 else fib(n-1)+fib(n-2)


def walk(n, tally):
    """Letters that ask the two below them. Letters 1 and 2 say 'once'. Counts how often each letter is read."""
    tally[n] = tally.get(n, 0)+1
    return 1 if n <= 2 else walk(n-1, tally)+walk(n-2, tally)


# the ten letters
turns = [ask_down(n)[0] for n in range(10)]
assert turns == [1, 2, 4, 8, 16, 32, 64, 128, 256, 512] == [2**n for n in range(10)]
assert sum(ask_down(n)[1] for n in range(10)) == 55 and 10+9+8 == 27 and turns[9] == 512 and turns[8] == 256 and turns[7] == 128
assert sum(turns[:9]) == 511 and sum(turns) == 1023 and divmod(1023, 60) == (17, 3)
for n in range(60): assert sum(2**k for k in range(n+1)) == 2**(n+1)-1

# nine letters without the lowest one: each start fits
for start in range(1, 50): assert all(b == 2*a for a, b in zip([start*2**k for k in range(9)], [start*2**k for k in range(1, 10)], strict=True))
assert [3*2**k for k in range(3)] == [3, 6, 12]

# the three bad letters: n = n+1 has no solution, n = n has all of them, and halving never ends on a whole number for ever
assert not [n for n in range(10**4) if n == n+1]
for start in range(1, 500):
    k = 0
    while start % 2 == 0: start //= 2; k += 1
    assert start % 2 == 1 and k <= 8

# letters that ask two others
F = [fib(n) for n in range(13)]
assert F[1:11] == [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
for n in range(1, 21):
    tally = {}
    assert walk(n, tally) == fib(n) and sum(tally.values()) == 2*fib(n)-1
    assert all(tally[k] == fib(n-k+1) for k in range(2, n+1)) and (n < 3 or tally[1] == fib(n-2))
tally = {}
walk(5, tally)
assert tally == {5: 1, 4: 1, 3: 2, 2: 3, 1: 2} and sum(tally.values()) == 9
assert [2*fib(n)-1 for n in (5, 6, 8, 10)] == [9, 15, 41, 109] and 2*fib(30)-1 == 1664079 and fib(30) == 832040

# the tower: brute force for the least number of moves
def tower(n):
    start, goal = (0,)*n, (2,)*n
    seen, front, d = {start}, [start], 0
    while goal not in seen:
        d, new = d+1, []
        for s in front:
            for a, b in product(range(3), repeat=2):
                ta, tb = [i for i in range(n) if s[i] == a], [i for i in range(n) if s[i] == b]
                if a != b and ta and (not tb or ta[0] < tb[0]):
                    t = s[:ta[0]]+(b,)+s[ta[0]+1:]
                    if t not in seen: seen.add(t); new.append(t)
        front = new
    return d


assert [tower(n) for n in range(1, 7)] == [1, 3, 7, 15, 31, 63] and 2**8-1 == 255 and 2**10-1 == 1023

# puzzle 1: factorials
f = [1]
for n in range(1, 7): f.append(n*f[-1])
assert f == [1, 1, 2, 6, 24, 120, 720] and sum(f[:6]) == 154
# puzzle 2: (a) 5, 8, 11, ...; (c) 7, 5, 3, 1 then nothing; (d) needs the two lowest
assert [5+3*n for n in range(4)] == [5, 8, 11, 14]
for a1 in (1, 4):
    s = [1, a1]
    while len(s) < 6: s.append(s[-1]+s[-2])
    assert (s == [1, 1, 2, 3, 5, 8]) == (a1 == 1)
print('sums of 7.5 ok')
