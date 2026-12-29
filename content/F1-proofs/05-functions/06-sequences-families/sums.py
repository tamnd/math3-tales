"""Every number of F1 5.6, checked."""
from itertools import product
from math import comb


def plate(n): return ('red', 'white', 'green')[(n-1) % 3]


# the builder's numbers: rail r (A = 1), hook h
def number(r, h): return 24*(r-1)+h


assert sorted(number(r, h) for r in range(1, 14) for h in range(1, 25)) == list(range(1, 313))
assert number(13, 24) == 312 and number(11, 21) == 261
# the plates of the story
assert [plate(n) for n in (500, 600, 700, 1000, 624)] == ['white', 'green', 'red', 'red', 'green']
assert plate(503) == 'white' and plate(504) == 'green' and 1000 == 3*333+1 and 600 == 3*200 and 500 == 3*166+2
assert {plate(n) for n in range(1, 701)} == {'red', 'white', 'green'}
# coats and umbrellas, and the hooks that must come down again
assert 312+312 == 624 and len(range(625, 701)) == 76 and len(range(313, 625)) == 312
# from four to ten o'clock, 700 plates: about 30 seconds for each
assert 30 < 6*3600/700 < 31

# the posters: each time one more than the last time, or twice as many
more = [1+n*(n-1)//2 for n in range(1, 11)]
twice = [2**(n-1) for n in range(1, 11)]
assert more[:6] == [1, 2, 4, 7, 11, 16] and twice[:6] == [1, 2, 4, 8, 16, 32] and (more[9], twice[9]) == (46, 512)
assert more[:3] == twice[:3]

# counting functions: n^m, all of them listed; the injections among them
for m in range(5):
    for n in range(5):
        fs = list(product(range(n), repeat=m))
        assert len(fs) == n**m
        inj = 1
        for i in range(m): inj *= max(n-i, 0)
        assert sum(len(set(f)) == m for f in fs) == inj
assert 3**3 == 27

# puzzle 3: the pieces of a circle
assert [1+comb(n, 2)+comb(n, 4) for n in range(1, 7)] == [1, 2, 4, 8, 16, 31]


# the play: seven rules that begin with 1, 2, 4
def grow(step):
    a = [1]
    while len(a) < 10: a.append(step(a, len(a)))
    return a


primes = [p for p in range(2, 40) if all(p % d for d in range(2, p))]
RULES = {
    'thirds': [n for n in range(1, 20) if n % 3][:10],
    'turns': grow(lambda a, k: a[-1]+1 if k % 2 else 2*a[-1]),
    'primes': [p-1 for p in primes][:10],
    'pairs': grow(lambda a, k: a[-1]+k//2+1),
    'more': more,
    'two': grow(lambda a, k: a[-1]+(a[-2] if k > 1 else 0)+(1 if k > 1 else 1)),
    'digits': grow(lambda a, k: a[-1]+sum(map(int, str(a[-1])))),
    'double': twice,
}
assert RULES['thirds'] == [1, 2, 4, 5, 7, 8, 10, 11, 13, 14]
assert RULES['turns'] == [1, 2, 4, 5, 10, 11, 22, 23, 46, 47]
assert RULES['primes'] == [1, 2, 4, 6, 10, 12, 16, 18, 22, 28]
assert RULES['pairs'] == [1, 2, 4, 6, 9, 12, 16, 20, 25, 30] == [(n+1)**2//4 for n in range(1, 11)]
assert RULES['two'] == [1, 2, 4, 7, 12, 20, 33, 54, 88, 143]
assert RULES['digits'] == [1, 2, 4, 8, 16, 23, 28, 38, 49, 62]
assert all(r[:3] == [1, 2, 4] for r in RULES.values()) and len({tuple(r) for r in RULES.values()}) == 8
# whatever the reader says for the fourth lamp, another rule fits; and after it two rules are left
for four in (5, 6, 7, 8): assert sum(r[3] == four for r in RULES.values()) == 2
print('F1 5.6: all sums are right')
