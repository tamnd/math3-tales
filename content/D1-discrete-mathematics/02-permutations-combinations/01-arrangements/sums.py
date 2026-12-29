"""The numbers of D1 2.1: signals with three of six flags."""
from itertools import combinations, permutations, product
from math import factorial, perm

FLAGS = ['red', 'blue', 'yellow', 'white', 'black', 'striped']
ALL = list(permutations(range(6), 3))

# The tale: the book, the bet of Oliver, and the drawer of Alice.
assert len(list(combinations(FLAGS, 3))) == 20 and len(list(product(FLAGS, repeat=3))) == 216
assert len(ALL) == 6*5*4 == 20*6 == perm(6, 3) == 120 == 119+1
assert 6*(120-20) == 5*120  # five signals out of six were not in the book
assert all(sum(f in s for s in ALL) == 60 and all(sum(s[p] == f for s in ALL) == 20 for p in range(3)) for f in range(6)) and 3*120 == 360 == 6*60

# One to six flags on a rope, and one to six lengths.
assert [perm(6, k) for k in range(1, 7)] == [6, 30, 120, 360, 720, 720] and factorial(6) == 720 and perm(6, 7) == 0 and perm(6, 0) == 1

# The list in the order of the drawer. Boat 1 has red, blue, yellow.
def name(n): return tuple(FLAGS[i] for i in ALL[n-1])


assert name(1) == ('red', 'blue', 'yellow') and name(20) == ('red', 'striped', 'black')
assert name(21) == ('blue', 'red', 'yellow') and name(120) == ('striped', 'black', 'white')
assert all(ALL[20*t+4*m][0] == t for t in range(6) for m in range(5))
assert name(47) == ('yellow', 'blue', 'black')

# Puzzles: the bench, the word FLAGS, and the next signal.
assert factorial(5) == 120 and perm(5, 3) == 60 and len(set(permutations('FLAGS'))) == 120
assert perm(26, 3) == 15600 and 26**3 == 17576

# The postcard: four guests, and each one shakes hands with one other or with nobody.
assert sum(all(p[p[i]] == i for i in range(4)) for p in permutations(range(4))) == 10
