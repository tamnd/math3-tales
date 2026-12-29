"""The numbers of D1 6.1: the patterns of short and long stones, the garden gates, and the rabbits."""
from itertools import product


def paths(n):
    """All patterns of n steps with stones of length one and two, laid one by one."""
    return [p for k in range(n+1) for p in product((1, 2), repeat=k) if sum(p) == n]


def rule(n, a=1, b=1):
    """The n-th number of the rule 'add the last two', from the first two numbers a and b."""
    for _ in range(n): a, b = b, a+b
    return a


# The old path of the Paving Branch is ten steps long and has seven stones
assert sum((1, 2, 1, 2, 1, 2, 1)) == 10

# On Sunday 41 patterns lie in the yard, and two of them are the same
assert (1, 1, 2, 2, 1, 2, 1) in paths(10) and 41 - 1 == 40 < 89

# The small paths, laid by hand
assert [len(paths(n)) for n in range(1, 6)] == [1, 2, 3, 5, 8]

# Five steps: five patterns end in a short stone and three in a long one
assert [sum(p[-1] == s for p in paths(5)) for s in (1, 2)] == [5, 3]
for n in range(2, 14):
    assert sorted(p[:-1] for p in paths(n) if p[-1] == 1) == sorted(paths(n-1))
    assert sorted(p[:-1] for p in paths(n) if p[-1] == 2) == sorted(paths(n-2))
    assert len(paths(n)) == rule(n)

# The row in the yard, and the gate
assert [rule(n) for n in range(1, 12)] == [1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144]
assert rule(10) == 89 and 100 - 89 == 11 and rule(11) == 144 > 100

# The rabbits: a small pair is grown after one month, and then it brings one small pair each month
small, grown, door = 1, 0, []
for _month in range(12):
    door.append(small+grown)
    small, grown = grown, grown+small
assert door[:10] == [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
assert door[10] == 89 and 89 - 55 == 34
assert all(door[n-1] == rule(n-1) for n in range(1, 13))         # month n: F_n, and a path of n-1 steps

# The verse has 1, 1, 2, 3, 5 and 8 syllables
assert [rule(n) for n in range(6)] == [1, 1, 2, 3, 5, 8]

# Other first numbers, the same rule
assert [rule(n, 1, 3) for n in range(6)] == [1, 3, 4, 7, 11, 18]

# Puzzle 1: eleven steps, and the last stone is long
assert sum(p[-1] == 2 for p in paths(11)) == 55 == rule(9)

# Puzzle 2: stairs, one or two or three at a time
stairs = [1, 1, 2]
while len(stairs) < 6: stairs.append(sum(stairs[-3:]))
assert stairs[1:] == [1, 2, 4, 7, 13]

# Puzzle 3: a joint after the fifth step of eleven
def joint(p, at): return at in [sum(p[:k]) for k in range(len(p)+1)]
assert sum(joint(p, 5) for p in paths(11)) == 8*13 == 104
assert sum(not joint(p, 5) for p in paths(11)) == 5*8 == 40 == 144 - 104

print('ok')
