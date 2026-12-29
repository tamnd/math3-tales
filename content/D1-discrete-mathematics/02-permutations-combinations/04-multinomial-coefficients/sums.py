"""The numbers of D1 2.4: the words of BANANA, and the signals that are left after the washing."""
from collections import Counter, defaultdict
from itertools import permutations
from math import comb, factorial, prod


def words(w):
    """The number of words with the letters of w."""
    return factorial(len(w))//prod(factorial(k) for k in Counter(w).values())


# The six flags of the skipper: each word is hoisted equally often.
often = Counter(''.join('BANANA'[i] for i in p) for p in permutations(range(6)))
assert sum(often.values()) == 720 == 6*5*4*3*2*1 and set(often.values()) == {12} and 12 == 3*2*1*2*1
assert len(often) == 60 == 720//12 == words('BANANA') and 60-1 == 59
assert 6*comb(5, 2) == 60  # first the B, then two of five places for the N

# The washing: white (3) comes out as red (0). There are 120 signals before, and one or two of them for each signal after.
pairs = defaultdict(list)
for n, s in enumerate(permutations(range(6), 3), 1): pairs[tuple(0 if k == 3 else k for k in s)].append(n)
free = [s for s in permutations(range(6), 3) if not {0, 3} & set(s)]
one = [s for s in permutations(range(6), 3) if len({0, 3} & set(s)) == 1]
two = [s for s in permutations(range(6), 3) if {0, 3} <= set(s)]
assert (len(free), len(one), len(two)) == (4*3*2, 72, 4*6) == (24, 72, 24) and 24+72+24 == 120
size = Counter(len(v) for v in pairs.values())
assert size == {1: 24, 2: 48} and 72//2 == 36 and 24//2 == 12 and 24+36+12 == 72 == len(pairs) and 120-72 == 48 and 120//2 == 60 == 5*4*3
assert pairs[0, 1, 4] == [3, 67]  # the coal boat (red, blue, black) and the flower boat (white, blue, black)
assert len(pairs[5, 4, 0]) == 2 and 119*3+3 == 360

# The puzzles, the play and the Mississippi.
assert words('EDMUND') == 360 and words('RRRRWWWW') == 70 == comb(8, 4) and words('RRRRRRRR') == 1
assert words('MISSISSIPPI') == 34650 == 11*comb(10, 4)*comb(6, 4) and comb(10, 4) == 210 and comb(6, 4) == 15
assert words('ANNA') == 6 and factorial(4) == 24 and 2*2 == 4

# The card of Galileo: the same 37 letters three times. U and V are one letter.
def letters(s): return Counter(s.lower().replace(' ', '').replace('v', 'u'))


SENT = letters('smaismrmilmepoetaleumibunenugttauiras')
assert SENT == letters('Altissimum planetam tergeminum observavi') == letters('Salve umbistineum geminatum Martia proles') and sum(SENT.values()) == 37
assert factorial(37)//prod(factorial(k) for k in SENT.values()) > 10**33

# The card of Bhaskara, and the postcard with the coefficient of a^2 b c in (a+b+c)^4.
assert words('2211') == 6 and words('48555') == 20 and factorial(10) == 3628800 and factorial(4) == 24 and words('AABC') == 12
