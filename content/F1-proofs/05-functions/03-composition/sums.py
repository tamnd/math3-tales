"""The sums of F1 5.3: the hall, the rule on the wall in both orders, the puzzles and the play."""
from itertools import permutations

ROWS = 'ABCDEFGHIJKLM'
seats = [(r, side, k) for r in ROWS for side in 'LR' for k in range(1, 13)]
assert len(seats) == 312


def hook(r, side, k): return r, 2*k-(side == 'L')          # twice, and on the left one less
def wrong(r, side, k): return r, 2*(k-1) if side == 'L' else 2*k  # on the left one less, and then twice


right = {hook(*s) for s in seats}
assert len(right) == 312 and right == {(r, h) for r in ROWS for h in range(1, 25)}
assert hook('C', 'R', 5) == ('C', 10) and hook('K', 'L', 11) == ('K', 21) and wrong('K', 'L', 11) == ('K', 20)
left = [s for s in seats if s[1] == 'L']
assert len(left) == 156 and all(hook(*s)[1]-wrong(*s)[1] == 1 for s in left)
zero = [s for s in left if wrong(*s)[1] == 0]
assert len(zero) == 13 and {s[2] for s in zero} == {1} and 156-13 == 143
# each of the other 143 shares its hook with a coat of the right side; on each rail only hook 24 is free for the right side
rside = {hook(*s) for s in seats if s[1] == 'R'}
assert all(wrong(*s) in rside for s in left if s not in zero)
assert {h for r, h in rside-{wrong(*s) for s in left}} == {24}
assert [2*k-1 for k in (1, 2, 6, 12)] == [1, 3, 11, 23] and [2*(k-1) for k in (1, 2, 6, 12)] == [0, 2, 10, 22]
assert 312-1 == 311 and hook('M', 'R', 12) == ('M', 24)
# one coat has no slip, and nobody has the seat M right 12, so Oliver has one coat fewer than Alice
assert 311-156 == 155

# puzzles
f, g = (lambda x: x+3), (lambda x: 2*x)
assert (g(f(4)), f(g(4))) == (14, 11) and all(g(f(x)) == 2*x+6 and f(g(x)) == 2*x+3 for x in range(50))
assert (3+1)**2 == 16 and 3**2+1 == 10 and [x for x in range(-50, 51) if (x+1)**2 == x*x+1] == [0]

# the play: the number at the start, the machines, the wish
M = {'d': lambda x: 2*x, 't': lambda x: 3*x, 'm': lambda x: x-1, 'p': lambda x: x+3}


def run(x, order):
    for c in order: x = M[c](x)
    return x


for x, ms, goal, n in ((6, 'dm', 11, 1), (3, 'ddm', 10, 1), (4, 'pdm', 9, 1)):
    good = {o for o in permutations(ms) if run(x, o) == goal}
    assert len(good) == n, good
assert {run(5, o) for o in permutations('dt')} == {30} and 30 != 36
print('F1 5.3: all sums are right')
