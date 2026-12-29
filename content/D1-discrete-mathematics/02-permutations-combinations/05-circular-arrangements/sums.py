"""The numbers of D1 2.5: seatings at a round table, knots, and rings with walnuts and cherries."""
from collections import Counter
from itertools import permutations, product
from math import factorial


def turns(w): return {w[i:]+w[:i] for i in range(len(w))}


def heaps(words): return {min(turns(w)) for w in words}


# The six plans of the clerk: coal, flowers, Banana, bread, thread, herring, clockwise from the window. Who sits at the window?
first = ('coal', 'flowers', 'banana', 'bread', 'thread', 'herring')
plans = [first[-i:]+first[:-i] for i in range(7)]
assert [p[0] for p in plans] == ['coal', 'herring', 'thread', 'bread', 'banana', 'flowers', 'coal'] and len(set(plans)) == 6 and plans[6] == plans[0]
for p in plans:  # seen from the middle of the chair, the left neighbour is the next one clockwise
    t = p.index('thread')
    assert p[(t+1) % 6] == 'herring' and p[t-1] == 'bread'
seats = list(permutations(first))
assert len(seats) == 720 == 6*5*4*3*2*1 and {len(turns(s)) for s in seats} == {6} and len(heaps(seats)) == 120 == 720//6 == 5*4*3*2*1 == factorial(5) == 6*5*4
beside = [s for s in heaps(seats) if abs(s.index('coal')-s.index('flowers')) in (1, 5)]
assert len(beside) == 48 == 2*4*3*2*1 and 4*3*2*1 == 24

# The flags: 60 knots, ten for each captain, and 48 pairs. With the knots there are 120 signals again.
assert 6*10 == 60 and 6*20 == 120 and len(set(permutations(['red', 'blue', 'yellow', 'red with a knot', 'black', 'striped'], 3))) == 120

# The rings.
rings = [''.join(w) for w in product('WC', repeat=4)]
assert len(rings) == 16 == 2*2*2*2 and 16//4 == 4
assert Counter(len(turns(w)) for w in heaps(rings)) == {1: 2, 2: 1, 4: 3} and len(heaps(rings)) == 6 and 1+1+2+4+4+4 == 16
assert len(turns('WWWW')) == 1 and turns('CWCW') == {'CWCW', 'WCWC'}

# The puzzles.
ropes = list(permutations(range(6), 3))
assert len(ropes) == 120 and len(heaps(ropes)) == 40 == 120//3
small = [''.join(w) for w in product('WC', repeat=3)]
assert len(small) == 8 and 8 % 3 != 0 and len(heaps(small)) == 4 and 1+1+3+3 == 8
