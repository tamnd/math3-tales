"""Every number of F1 2.1 that a reader can check: the two lists, and the sentences with a hole on streets of numbers."""
from fractions import Fraction as F

ALICE = 23                                                   # doors that Alice wrote down
EXTRA = ['oven', 'hen house', 'piano', 'diary', 'jam cupboard', 'cat flap', 'cello case', 'painted door']
OLIVER = 32
assert OLIVER - ALICE == 9 and len(EXTRA) == 8               # the ninth is the real door number 60
assert OLIVER - len(EXTRA) == ALICE + 1 == 24
HINGES = {'oven', 'hen house', 'piano', 'diary', 'jam cupboard', 'cat flap', 'cello case'}
assert set(EXTRA) - HINGES == {'painted door'}               # the hinges throw out the paint, "through" throws out the rest


def truth_set(domain, sentence):
    return [x for x in domain if sentence(x)]


NATURAL = range(100)
WHOLE = range(-100, 101)
FRACTIONS = sorted({F(p, q) for q in range(1, 13) for p in range(-60, 61)})
assert truth_set(NATURAL, lambda x: 2*x == 1) == truth_set(WHOLE, lambda x: 2*x == 1) == []
assert truth_set(FRACTIONS, lambda x: 2*x == 1) == [F(1, 2)]
assert truth_set(NATURAL, lambda x: x*x == 4) == [2]
assert truth_set(WHOLE, lambda x: x*x == 4) == truth_set(FRACTIONS, lambda x: x*x == 4) == [-2, 2]
assert truth_set(NATURAL, lambda x: x*x == x) == truth_set(FRACTIONS, lambda x: x*x == x) == [0, 1]   # puzzle 2
assert all(x*x >= x for x in WHOLE) and not F(1, 2)**2 >= F(1, 2)                                     # puzzle 3

# the play: three streets, five sentences, five wishes
STREETS = [[F(x) for x in range(8)], [F(x) for x in range(-3, 5)], [F(x, 2) for x in range(-3, 5)]]
SENTENCES = [lambda x: 2*x == 1, lambda x: x*x == 4, lambda x: x*x == x, lambda x: x*x >= x, lambda x: x*x < 0]
counts = [[len(truth_set(d, s)) for d in STREETS] for s in SENTENCES]
assert counts == [[0, 0, 1], [1, 2, 1], [2, 2, 2], [8, 8, 7], [0, 0, 0]]
assert all(any(n in row for row in counts) for n in (0, 1, 2, 7, 8))
assert all(len(d) == 8 for d in STREETS)
