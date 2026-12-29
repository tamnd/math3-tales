"""The numbers of P1 1.2. A porter throws a coin until the first head. The weight of throw n is 1/2^n."""
from fractions import Fraction as F
from itertools import product

w = [None] + [F(1, 2**n) for n in range(1, 60)]
assert sum(w[1:11]) == 1 - F(1, 1024) and w[11] == F(1, 2048)     # ten lines, and the throw of yesterday
assert all(1 - sum(w[1:n + 1]) == F(1, 2**n) for n in range(1, 40))   # what is left of the strip
assert w[1] + w[2] == F(3, 4) and w[1] + w[2] + w[3] == F(7, 8)

# the event "even": the first pieces, and the limit 1/3. Each even piece is a half of the odd piece before it
assert all(w[2 * k] == w[2 * k - 1] / 2 for k in range(1, 25))
even = sum(w[2 * k] for k in range(1, 25))
assert 0 < F(1, 3) - even < F(1, 10**14)
assert F(1, 4) / (1 - F(1, 4)) == F(1, 3)
assert F(1, 4) + F(1, 16) + F(1, 64) == F(21, 64)

# the finite model agrees: words of n letters with the first head at place n
for n in range(1, 9):
    words = list(product('HT', repeat=n))
    assert F(sum(x == ('T',) * (n - 1) + ('H',) for x in words), len(words)) == w[n]

# puzzles
assert 1 - sum(w[1:4]) == F(1, 8)
assert F(1, 2) / (1 - F(1, 8)) == F(4, 7) and F(1, 4) / (1 - F(1, 8)) == F(2, 7) and F(1, 8) / (1 - F(1, 8)) == F(1, 7)
assert F(4, 7) + F(2, 7) + F(1, 7) == 1
assert next(n for n in range(1, 60) if F(1, 2**n) < F(1, 1000)) == 10

# the play: tea or coffee, sixty mornings
assert w[1] == 1 - w[1]                                             # round 2: it does not matter
assert w[2] + w[3] == F(3, 8) and 1 - F(3, 8) == F(5, 8)               # round 3

# the card: 154 throws, and the right answer to the wrong question
wrong = float(F(5, 6))**154
assert 1.55e12 < 1 / wrong < 1.57e12 and 5.58e9 < 1 / 0.178882426e-9 < 5.60e9
print('P1 1.2: all numbers agree')
