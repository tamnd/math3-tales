"""Every number and every claim of F1 3.1 that a reader can check."""
from datetime import datetime, timedelta

LAID = [(1, 2, 3), (2, 3, 4), (4, 5, 6), (10, 11, 12)]                   # the examples of Oliver that the tale names
assert [sum(t) for t in LAID] == [6, 9, 15, 33] and all(sum(t) % 3 == 0 for t in LAID)
assert all(n+(n+1)+(n+2) == 3*(n+1) for n in range(1000))                 # planks 3, 4 and 6
assert 4+5+6 == 3*5                                                       # the sugar lumps of Alice

PLANKS = {1: (), 2: (), 3: (1,), 4: (2, 3), 5: (), 6: (4, 5)}             # what each plank lies on; () is rock


def holds(on, rock, out=()):
    """The planks that stay up when the rope is let go: those on rock, and those that lie only on planks that hold."""
    up = set()
    while True:
        more = {p for p in on if p not in out and p not in up and (p in rock or (on[p] and set(on[p]) <= up))}
        if not more: return up
        up |= more


ROCK = {1, 2, 5}
assert holds(PLANKS, ROCK) == {1, 2, 3, 4, 5, 6}
assert holds(PLANKS, ROCK, {2}) == {1, 3, 5}                              # Oliver pulls out number 2: 4 and 6 go with it
assert holds(PLANKS, ROCK, {5}) == {1, 2, 3, 4}
assert holds({1: (2,), 2: (1,)}, set()) == set()                          # the two planks of Alice
assert holds({1: ()}, set()) == set()                                     # the plank of Oliver

for a in range(-20, 21):                                                  # the secret: the chain for the square of a sum
    for b in range(-20, 21):
        assert (a+b)**2 == (a+b)*(a+b) == a*(a+b)+b*(a+b) == a*a+a*b+b*a+b*b == a*a+2*a*b+b*b
assert all((m-1)+m+(m+1) == 3*m for m in range(1, 1000))
assert all((n+n+1+n+2+n+3) == 4*(n+1)+2 and (n+n+1+n+2+n+3) % 4 == 2 for n in range(1000))      # puzzle 1
assert all(sum(range(n, n+5)) == 5*(n+2) for n in range(1000))
assert all(2*n+1 == n+(n+1) for n in range(1000))                         # the second yard of the play
INN = {'A': 'B', 'B': 'C', 'C': 'A', 'D': '', 'E': 'AD'}                  # puzzle 3
assert holds({k: tuple(v) for k, v in INN.items()}, {'D'}) == {'D'}

fell, landed = datetime(2026, 9, 19, 21, 30), datetime(2026, 9, 21, 7, 30)       # a Saturday night and a Monday morning
assert fell.weekday() == 5 and landed.weekday() == 0 and landed-fell == timedelta(hours=34)
