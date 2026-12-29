"""Every number of D11 1.1 that a reader can check. A supper is a set of pairs of guests who have shaken hands."""
from itertools import combinations


def supper(n):
    """The supper with n + 1 couples: the guests are 0 to 2n, k and 2n - k are partners, and n is the partner of the host H."""
    rank = {**{k: k for k in range(2*n+1)}, 'H': n}
    mate = {**{k: 2*n-k for k in range(2*n+1)}, 'H': n, n: 'H'}
    shaken = {(a, b) for a, b in combinations(rank, 2) if mate[a] != b and rank[a]+rank[b] >= 2*n+1}
    return rank, mate, shaken


def hands(who, shaken): return sum(who in pair for pair in shaken)


rank, mate, shaken = supper(4)
assert len(rank) == 10 and all(mate[mate[g]] == g for g in rank)
assert [hands(k, shaken) for k in range(9)] == list(range(9)) and hands('H', shaken) == 4    # such a supper exists
assert sum(range(9)) == 36 and 36//2 == 18 and len(shaken) == (36+4)//2 == 20                # Oliver has forgotten the host
assert 10-2 == 8                                                                              # nobody can shake more than eight hands

# send the couples home: the largest number and nought are partners, and everybody else loses one
left, pairs = dict.fromkeys(range(9)), []
for k in left: left[k] = k
while len(left) > 1:
    top, low = max(left, key=left.get), min(left, key=left.get)
    assert mate[top] == low and left[low] == 0 and left[top] == len(left)-1
    pairs.append((top, low))
    left = {k: v-1 for k, v in left.items() if k not in (top, low)}
assert pairs == [(8, 0), (7, 1), (6, 2), (5, 3)] and left == {4: 0}


def answers(n, partners_may):
    """All the numbers that the partner of the host can have, tried with every supper of n + 1 couples."""
    guests = range(2*n+2)                                    # 0 is the host, 1 the partner, then 2 and 3, 4 and 5
    can = [(a, b) for a, b in combinations(guests, 2) if partners_may or a//2 != b//2]
    found = set()
    for bits in range(2**len(can)):
        count = [0]*len(guests)
        for i, (a, b) in enumerate(can):
            if bits >> i & 1: count[a] += 1; count[b] += 1
        if len(set(count[1:])) == len(guests)-1: found.add(count[1])
    return found


assert answers(0, False) == {0} and answers(1, False) == {1} and answers(2, False) == {2}
assert answers(1, True) == {0, 1, 2, 3}                      # puzzle 3: without the rule for partners nobody can know it

assert [(6-k, k) for k in range(3)] == [(6, 0), (5, 1), (4, 2)]                               # puzzle 1: four couples, seven answers
assert (12-1)*1 == 11 and (6-1)*1 == 5                                                        # puzzle 2: the strokes of the clock
assert [k for k in range(1, 11) if 5 in (k, k+1, k+2)] == [3, 4, 5]                           # the levers that reach the fifth lamp
