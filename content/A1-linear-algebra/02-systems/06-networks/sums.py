"""The numbers of A1 2.6 that a reader can check. The unknowns are x (A to B), y (A to C) and z (B to C), in buckets a minute."""
from itertools import product


def rest(x, y, z):
    """What comes in minus what goes out at the corners A, B and C."""
    return 100 - x - y, x - z - 40, y + z - 60


# what comes to the town is what the two fountains need, and before Thursday it was 30 and 70
assert 40 + 60 == 100 == 30 + 70 and rest(40, 60, 0) == (0, 0, 0)
# Oliver sets one valve at each corner, in the order B, C, A; the seventh turn is the first one
x = y = z = 0
turns = []
for k in range(7):
    if k % 3 == 0: x = 40 + z
    if k % 3 == 1: z = 60 - y
    if k % 3 == 2: y = 100 - x
    turns.append((x, y, z))
    assert rest(x, y, z)[(1, 2, 0)[k % 3]] == 0 and any(rest(x, y, z))
assert turns == [(40, 0, 0), (40, 0, 60), (40, 60, 60), (100, 60, 60), (100, 60, 0), (100, 0, 0), (40, 0, 0)]
# the balances of the three corners always add up to nought, so the last corner follows from the two others
assert all(sum(rest(*v)) == 0 for v in product(range(-50, 101, 10), repeat=3))
# all answers, and the water that goes round the ring
assert all((rest(*v) == (0, 0, 0)) == (v == (40 + v[2], 60 - v[2], v[2])) for v in product(range(-60, 131, 5), repeat=3))
assert all(rest(40 + t, 60 - t, t) == (0, 0, 0) for t in range(-100, 101))
# with minus ten the old pipe carries thirty
assert (40 - 10, 60 + 10, -10) == (30, 70, -10) and rest(30, 70, -10) == (0, 0, 0)
# free flows: pipes - corners + 1, for the town, for the four streets and for the postcard
assert 3 - 3 + 1 == 1 and 4 - 4 + 1 == 1 and 12 - 9 + 1 == 4 and 12 - 4 == 8

# at home: ten beans, four in B and six in C; z of them (net) have gone from B to C
assert all((4 + z) + (6 - z) == 10 and (4 + z) - z == 4 and (6 - z) + z == 6 for z in range(-20, 21))
# puzzle 1
assert rest(65, 35, 25) == (0, 0, 0) and 65 > 50
# puzzle 2: t carts from D to A; more come in at A (2), go out at B (4), come in at C (1) and D (1)
assert 2 - 4 + 1 + 1 == 0
for t in range(9):
    ab, bc, cd = t + 2, t - 2, t - 1
    assert t + 2 == ab and ab - 4 == bc and bc + 1 == cd and cd + 1 == t and (min(ab, bc, cd) >= 0) == (t >= 2)
# puzzle 3: hydrogen and oxygen
assert min((v for v in product(range(1, 9), repeat=3) if 2 * v[0] == 2 * v[2] and 2 * v[1] == v[2]), key=sum) == (2, 1, 2)
print('ok')
