"""The numbers of T1 3.3: the back door p-1 and the side door 2 in each hall of the map, and the count of the turned numbers."""


def calls(a, p): return [x for x in range(1, p) if (x*x-a) % p == 0]
def turned(a, p): return sum(k*a % p > p/2 for k in range(1, (p-1)//2+1))
def doors(p): return ('back ' if calls(-1, p) else '')+('side' if calls(2, p) else '')


HALLS = (17, 29, 43, 23, 37, 31, 19, 13, 11, 41)
WANT = {17: 'back side', 29: 'back', 43: '', 23: 'side', 37: 'back', 31: 'side', 19: '', 13: 'back', 11: '', 41: 'back side'}
assert {p: doors(p).strip() for p in HALLS} == WANT
# the calls of the tale
assert 6*6 == 36 == 2*17+2 and 4*4 == 16 == 17-1 and 12*12 == 144 == 4*29+28 and 5*5 == 25 == 23+2 and 8*8 == 64 == 2*31+2
assert not calls(2, 43) and not calls(42, 43)
# Alice at the side door of 43: the numbers that are 2 more than some forty-threes
near = [2+43*k for k in range(1, 11)]
assert near == [45, 88, 131, 174, 217, 260, 303, 346, 389, 432] and max(near) < 21*21 == 441 and not any(int(n**.5)**2 == n for n in near)
# half of the round
assert [(p-1)//2 for p in (17, 29, 43, 23, 31, 41)] == [8, 14, 21, 11, 15, 20]
# the strip of thirteen
row = [2*k for k in range(1, 7)]
assert row == [2, 4, 6, 8, 10, 12] and sorted(min(n, 13-n) for n in row) == [1, 2, 3, 4, 5, 6] and [13-n for n in row if n > 6] == [5, 3, 1]
assert {p: turned(2, p) for p in (17, 13, 7, 11, 23, 43, 19)} == {17: 4, 13: 3, 7: 2, 11: 3, 23: 6, 43: 11, 19: 5}
# the two rules, and the lemma of Gauss, for all odd primes below 400
primes = [p for p in range(3, 400) if all(p % q for q in range(2, p))]
for p in primes:
    assert bool(calls(-1, p)) == (p % 4 == 1) and bool(calls(2, p)) == (p % 8 in (1, 7)) == (turned(2, p) % 2 == 0)
    assert turned(-1, p) == (p-1)//2
    if p < 60: assert all(bool(calls(a, p)) == (turned(a, p) % 2 == 0) for a in range(1, p))
# puzzles
assert [(p, p % 8) for p in (73, 79, 83)] == [(73, 1), (79, 7), (83, 3)] and doors(73) == 'back side' and doors(79) == 'side' and doors(83) == ''
assert 16*16 == 256 == 5*43+41 and calls(41, 43) == [16, 27]
# infinitely many: 2 times 5 times 13
n = (2*5*13)**2+1
f = [q for q in primes if n % q == 0]
assert n == 16901 and all(q % 4 == 1 for q in f) and 101 == (2*5)**2+1
# the cards
assert 2**11-1 == 2047 == 23*89 and pow(2, 11, 23) == 1 and (2**23-1) % 47 == 0
c = {1: 0, 3: 0}
lead = None
sieve = bytearray([1])*26864
for q in range(2, 164):
    if sieve[q]: sieve[q*q::q] = bytes(len(sieve[q*q::q]))
for q in range(3, 26864, 2):
    if sieve[q]:
        c[q % 4] += 1
        if c[1] > c[3] and lead is None: lead = q
assert lead == 26861 and sieve[26863]
print('T1 3.3 ok')
