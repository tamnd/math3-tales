"""The sums of F1 6.3: the windows and the list, the two ropes, the classes of numbers, the questions of the play."""
from itertools import combinations, product

# the list of the mayor and the windows of the night: the baker stands in the Oven, and Gavonn nowhere
lst = {2: 36, 4: 30, 5: 48, 6: 54, 7: 71}
assert sum(lst.values()) == 239
oven = {f'o{i}' for i in range(35)}
names, lit = oven | {'baker'}, oven | {'gavonn'}
assert len(names) == len(lit) == 36 and names-lit == {'baker'} and lit-names == {'gavonn'}
windows = {**lst, 7: 72}
assert sum(windows.values()) == 240 and windows[7]-lst[7] == 1
# Gavonn in both: 35 others, himself and 54 of the Wheel make one guild of 90, and the sheets have 241 entries
assert 35+1+54 == 90 and 240+1 == 241 and 6-2 == 4


def classes(S, same):
    out = []
    for x in S:
        k = frozenset(y for y in S if same(x, y))
        assert x in k
        if k not in out: out.append(k)
    assert all(not a & b for a, b in combinations(out, 2)) and sum(map(len, out)) == len(S)
    return out


# one member in common makes two guilds one: for each relation on 4 people that passes the three questions
P = list(product(range(4), repeat=2)); n = 0
for bits in product((0, 1), repeat=6):
    R = {(x, x) for x in range(4)}
    for (x, y), b in zip(combinations(range(4), 2), bits, strict=True): R |= {(x, y), (y, x)} if b else set()
    if all((x, w) in R for x, y in R for z, w in R if y == z):
        n += 1; K = {x: {y for y in range(4) if (y, x) in R} for x in range(4)}
        assert all(K[x] == K[y] or not K[x] & K[y] for x, y in P) and all((K[x] == K[y]) == ((x, y) in R) for x, y in P)
assert n == 15
# figure 4 and puzzle 1: the numbers 1 to 12, with a - b a multiple of 4
c = classes(range(1, 13), lambda a, b: (a-b) % 4 == 0)
assert [sorted(k) for k in c] == [[1, 5, 9], [2, 6, 10], [3, 7, 11], [4, 8, 12]]
# puzzle 2: the same distance from zero
assert sorted(sorted(k) for k in classes(range(-3, 4), lambda a, b: abs(a) == abs(b))) == [[-3, 3], [-2, 2], [-1, 1], [0]]


# the play: how few questions are enough? One yes less than people in each guild, and one no for each two guilds
def fewest(t): k = len(set(t)); return len(t)-k+k*(k-1)//2


towns = ['12113232', '12341212', '11212122', '12324143', '12131141']
print([fewest(t) for t in towns])
assert [fewest(t) for t in towns] == [8, 10, 7, 10, 10] and 8*7//2 == 28
# the most names for a guild: each member gives one
assert len({frozenset(lit) for _ in lit}) == 1
print('F1 6.3: all sums are right')
