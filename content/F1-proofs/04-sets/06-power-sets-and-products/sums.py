"""The sums of F1 4.6: the three hats, the rooms, the cube, the fingers, the pairs, the puzzles and the play."""
from itertools import chain, combinations, permutations, product


def subsets(a): return {frozenset(c) for c in chain.from_iterable(combinations(sorted(a), k) for k in range(len(a)+1))}


# The boxes of Oliver, in the order of the tale. The hat maker has nine hats upstairs and three on the head.
row = [frozenset(b) for b in ('t', 's', 'ts', 'tn', 'sn', 'tsn', 'n')]
assert len(set(row)) == 7 and all(sum(h in b for b in row) == 4 for h in 'tsn') and sum(map(len, row)) == 12 == 9+3
pile = dict(t=3, s=3, n=3)
for b in row[:5]:
    for h in b: pile[h] -= 1
assert pile == dict(t=0, s=0, n=1)   # for the sixth box there is one nightcap left, so the top hat and the straw hat come from the head
assert pile['n'] == 1                # that nightcap goes into the sixth box, and the seventh gets the one from the head
assert subsets('tsn')-set(row) == {frozenset()}

# Two rows of four: with the nightcap and without it. Then the doubling.
front = [b for b in subsets('tsn') if 'n' not in b]
assert len(front) == 4 and {b | {'n'} for b in front} | set(front) == subsets('tsn')
assert [len(subsets(range(n))) for n in range(11)] == [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]

# The house: nine floors, three rooms on each, and the list strips of the night.
assert len(set(product(range(1, 10), range(1, 4)))) == 27 and (2, 3) != (3, 2) and {2, 3} == {3, 2}

# The cube has twelve edges, and each edge changes one hat. Eight signs of three fingers in a circle, one finger at a time.
corners = list(product((0, 1), repeat=3)); one = [(a, b) for a, b in combinations(corners, 2) if sum(x != y for x, y in zip(a, b, strict=True)) == 1]
assert len(corners) == 8 and len(one) == 12
walk = [i ^ i >> 1 for i in range(8)]
assert walk[0] == 0 and sorted(walk) == list(range(8)) and all(bin(walk[i] ^ walk[(i+1) % 8]).count('1') == 1 for i in range(8))


# A pair out of boxes, as Kuratowski made it.
def pair(a, b): return frozenset({frozenset({a}), frozenset({a, b})})


assert all((pair(a, b) == pair(c, d)) == ((a, b) == (c, d)) for a, b, c, d in product(range(4), repeat=4))
assert pair(2, 3) == {frozenset({2}), frozenset({2, 3})} and pair(3, 2) == {frozenset({3}), frozenset({2, 3})}

# The puzzles, the hats on one head, and the keys of the Key Branch.
assert subsets({1, 2}) == {frozenset(), frozenset({1}), frozenset({2}), frozenset({1, 2})} and 2**5 == 32
assert 2**10-1 > 1000 and len(list(permutations('tsn'))) == 6 and 2**12 == 4096

# The card: a family that is closed under pouring together has a thing in at least half of its boxes. All families of subsets of three things.
P = sorted(subsets('tsn'), key=sorted); seen = 0
for bits in range(1, 2**8):
    fam = [b for i, b in enumerate(P) if bits >> i & 1]
    if fam == [frozenset()] or any(a | b not in fam for a in fam for b in fam): continue
    seen += 1; assert any(2*sum(h in b for b in fam) >= len(fam) for h in 'tsn')
assert seen > 50

# The play: a choice is a number from 0 to 7. Sorted, the first four are without the nightcap, and each has its partner four places on.
assert all(not c & 4 and (c | 4) == c+4 for c in range(4)) and sorted(list(range(8))+[c+8 for c in range(8)]) == list(range(16))
