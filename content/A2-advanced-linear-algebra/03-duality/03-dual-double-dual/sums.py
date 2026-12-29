"""Check the numbers of tale 3.3: the book of right readings is the pump at 4 and 1, with one misprint."""
from fractions import Fraction as F
from itertools import product

L = {'red': (1, -1), 'green': (-1, 2), '7': (1, 2), '12': (3, 0), '16': (3, -1), '19': (1, -2)}
read = lambda p: {k: a*p[0]+b*p[1] for k, (a, b) in L.items()}
book = {'red': 3, 'green': -2, '7': 6, '12': 12, '16': 11, '19': 3}
D = list(product(range(10), repeat=2))
hits = lambda bk: {p: sum(read(p)[k] == bk[k] for k in L) for p in D}

# at rest all show nought, and the book agrees with nobody
assert set(read((0, 0)).values()) == {0} and hits(book)[0, 0] == 0
# one setting gives all but number 19, and no setting gives all six; the next best one gives three at most
h = hits(book)
assert h[4, 1] == 5 and read((4, 1))['19'] == 2 and max(v for p, v in h.items() if p != (4, 1)) <= 3
# Oliver: three red pulls and two green ones back. Alice: red and green together show the right dial
assert (3*2-2*1, 3*1-2*1) == (4, 1) and [a+b for a, b in zip(L['red'], L['green'], strict=True)] == [0, 1]
assert book['red']+book['green'] == 1 and book['red']+1 == 4 and book['12']//3 == 4 and 3*4-book['16'] == 1
assert [(2*i, i) for i in range(4)][-1] == (6, 3) and [(6-j, 3-j) for j in range(3)][-1] == (4, 1)
# number 19 is the green one turned round, and the misprint is not fair
assert all(read(p)['19'] == -read(p)['green'] for p in D) and book['19'] != -book['green']
# where the pump would have to stand to make 19 right with red, and what green says then
q = [p for p in D if read(p)['red'] == 3 and read(p)['19'] == 3]
assert q == [(3, 0)] and read((3, 0))['green'] == -3 and read((3, 0))['12'] == 9
# the table of the professor
T = [[read(p)[k] for p in ((3, 1), (4, 1), (5, 3))] for k in ('red', 'green', '7', '19')]
assert T == [[2, 3, 2], [-1, -2, 1], [5, 6, 11], [1, 2, -1]]
# a setting has no gauge of its own: with the plain levers (4, 1) goes to 4, 1, with red and green to 5, −7
assert tuple(3*a-2*b for a, b in zip(L['red'], L['green'], strict=True)) == (5, -7)
# the second and the third book of the play
second = {'red': -3, 'green': 8, '7': 10, '12': 6, '16': 1, '19': -8}
h = hits(second)
assert h[2, 5] == 5 and read((2, 5))['7'] == 12 and max(v for p, v in h.items() if p != (2, 5)) <= 3
third = dict.fromkeys(L, 2)
assert max(hits(third).values()) == 3 and [p for p in D if read(p)['red'] == read(p)['green'] == 2] == [(6, 4)] and read((6, 4))['12'] == 18
# puzzles
s = [p for p in D if read(p)['red'] == 1 and read(p)['green'] == 2]
assert s == [(4, 3)] and (read((4, 3))['7'], read((4, 3))['19']) == (10, -2)
assert F(12, 3) == 4 and [p for p in D if not any(read(p).values())] == [(0, 0)]
print('sums of 3.3: ok')
