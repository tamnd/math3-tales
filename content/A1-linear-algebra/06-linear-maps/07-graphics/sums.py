"""Check the numbers of tale 6.7: the church that turns on the spot, the pack of cards, and the one plate that brings the shadow home."""


def mul(m, n):
    return tuple(tuple(sum(a*b for a, b in zip(r, c, strict=True)) for c in zip(*n, strict=True)) for r in m)


def use(m, v):
    return tuple(sum(a*b for a, b in zip(r, v, strict=True)) for r in m)


def add(u, v):
    return tuple(a+b for a, b in zip(u, v, strict=True))


def flat(m, p):
    """The point p of the plane, one floor up, through the plate m."""
    x, y, w = use(m, (*p, 1))
    assert w == 1
    return x, y


def step(a, b):
    return (1, 0, a), (0, 1, b), (0, 0, 1)


def wide(m):
    return (*m[0], 0), (*m[1], 0), (0, 0, 1)


# the pack of cards: the card on floor 0 stays, floor 1 goes one step, floor 2 goes two steps, and the two rules hold
left = step(-1, 0)
assert [use(left, (3, 2, z)) for z in range(3)] == [(3, 2, 0), (2, 2, 1), (1, 2, 2)]
assert use(left, (0, 0, 0)) == (0, 0, 0) and use(left, (0, 0, 1)) == (-1, 0, 1)
P = [(x, y, z) for x in range(-2, 3) for y in range(-2, 3) for z in range(3)]
assert all(use(left, add(u, v)) == add(use(left, u), use(left, v)) for u in P for v in P)
assert all(use(left, tuple(3*a for a in u)) == tuple(3*a for a in use(left, u)) for u in P)

# the church: its corners seen from above, a quarter turn about the nail, and a quarter turn about its own corner (1, 0)
quarter = wide(((0, -1), (1, 0)))
church = [(1, 0), (3, 0), (3, 1), (1, 1)]
assert [flat(quarter, p) for p in church] == [(0, 1), (0, 3), (-1, 3), (-1, 1)]                # in the harbour, where x < 0
spot = mul(step(1, 0), mul(quarter, step(-1, 0)))
assert spot == ((0, -1, 1), (1, 0, -1), (0, 0, 1))
assert [flat(spot, p) for p in church] == [(1, 0), (1, 2), (0, 2), (0, 0)]

# the shadow: slant and step in one plate, and the same two in the wrong order
G, red = wide(((2, 1), (1, 1))), step(1, 0)
back = wide(((1, -1), (-1, 2)))
boy = [(0, 0), (0, 3), (1, 2)]
wall = [flat(mul(G, red), p) for p in boy]
assert wall == [(2, 1), (5, 4), (6, 4)] and mul(back, G) == step(0, 0)
one, wrong = mul(left, back), mul(back, left)
assert one == ((1, -1, -1), (-1, 2, 0), (0, 0, 1)) and wrong == ((1, -1, -1), (-1, 2, 1), (0, 0, 1))
assert [flat(one, p) for p in wall] == boy and [flat(wrong, p) for p in wall] == [(0, 1), (0, 4), (1, 3)]
assert [flat(left, p) for p in wall] == [(1, 1), (4, 4), (5, 4)] and flat(back, (1, 1)) == (0, 1)
assert flat(back, (2, 1)) == (1, 0) and flat(left, (1, 0)) == (0, 0)
assert use(one, (3, 3, 0)) == (0, 3, 0)                                                     # from the feet to the head: no step

# 9412 corners, each one with three steps by hand, or with one plate
assert 112-1 == 111 and 3*214 == 642

# puzzles
assert flat(step(2, -3), (4, 5)) == (6, 2) and mul(step(-2, 3), step(2, -3)) == step(0, 0) and mul(step(2, -3), step(1, 1)) == step(3, -2)
about = mul(step(2, 1), mul(quarter, step(-2, -1)))
assert about == ((0, -1, 3), (1, 0, -1), (0, 0, 1)) and flat(about, (2, 1)) == (2, 1)
twice = wide(((2, 0), (0, 2)))
assert mul(step(1, 0), twice) == ((2, 0, 1), (0, 2, 0), (0, 0, 1)) and mul(twice, step(1, 0)) == ((2, 0, 2), (0, 2, 0), (0, 0, 1))

# the sheet with the dots at home: turn by a quarter and push by (4, 2): exactly one point stays
turn = mul(step(4, 2), quarter)
assert [(x, y) for x in range(-9, 10) for y in range(-9, 10) if flat(turn, (x, y)) == (x, y)] == [(1, 3)]

# the last gate turns a circle into an egg and leaves two spokes square: for example 2 1 over 1 2
E, s, t = ((2, 1), (1, 2)), (1, 1), (1, -1)
assert sum(a*b for a, b in zip(s, t, strict=True)) == 0 == sum(a*b for a, b in zip(use(E, s), use(E, t), strict=True))
print('sums of 6.7: ok')
