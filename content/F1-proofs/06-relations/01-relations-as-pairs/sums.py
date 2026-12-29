"""The sums of F1 6.1: the page of the lane, the letters, the two sides of the table and the puzzles."""
from itertools import permutations, product

R = {tuple(p) for p in 'AB AC AD AE BD CA CB DB DE EB EE'.split()}   # the left one knows the right one
P = 'ABCDE'
assert len(R) == 11 and len(P)**2 == 25 and 25-11 == 14

# a letter to x may be brought by y if x knows y
bring = {x: {y for y in P if (x, y) in R} for x in P}
assert bring == {'A': set('BCDE'), 'B': {'D'}, 'C': set('AB'), 'D': set('BE'), 'E': set('BE')}
assert ('A', 'B') in R and ('B', 'A') not in R                         # the sweep at the door of the doctor
assert {x for x in P if (x, 'A') in R} == {'C'}                        # the sweep can knock at one door only
assert {x for x in P if (x, 'B') in R} == set('ACDE')                  # everybody but the doctor himself knows the doctor

# the other side of the table
INV = {(b, a) for a, b in R}
assert len(INV) == 11 and {(b, a) for a, b in INV} == R and INV != R
assert {frozenset(p) for p in R if p[0] != p[1] and p[::-1] in R} == {frozenset('AC'), frozenset('BD')}

# each of the five carries one letter: two ways, and in one of them the watchman knocks at his own door
ways = [dict(zip(P, q, strict=True)) for q in permutations(P) if all((x, y) in R for x, y in zip(P, q, strict=True))]   # recipient -> carrier
assert len(ways) == 2 and all(w['A'] == 'C' and w['C'] == 'A' and w['B'] == 'D' for w in ways) and sum(w['E'] == 'E' for w in ways) == 1

# relations and functions
assert 2**25 == 33554432 and 2**4 == 16
two = [set(s) for n in range(16) for s in [[p for i, p in enumerate(product('AB', 'AB')) if n >> i & 1]]]
assert len(two) == 16 and sum(all(sum(a == x for a, _ in r) == 1 for x in 'AB') for r in two) == 4

# puzzle 2: divides on 1 to 6
D = [(a, b) for a in range(1, 7) for b in range(1, 7) if b % a == 0]
assert len(D) == 14 and sum(a == b for a, b in D) == 6 and [b for a, b in D if a == 2] == [2, 4, 6] and [a for a, b in D if b == 6] == [1, 2, 3, 6]

# the second lane of the play: nobody can bring a letter to C
R2 = {tuple(p) for p in 'AC AE BA BC DB DC ED EC'.split()}
assert [x for x in P if not any((x, y) in R2 for y in P)] == ['C'] and all((x, 'C') in R2 for x in 'ABDE')
assert any(len(set(q)) == 4 for q in product(P, repeat=4) if all((x, y) in R2 for x, y in zip('ABDE', q, strict=True)))
print('F1 6.1: all sums are right')
