"""The numbers of D11 4.2: the ropes from friend to friend, the ring of seven, and Edmund's net."""
from itertools import pairwise

PEOPLE = 'FESCMPHOTL'                   # the letters are in the plan of the chapter
QUARRELS = 'FC FP FH FL ES EH EO ET SO ST SL CM CP CL MP MO MT PH HL OT'.split()
FRIENDS = {a: [b for b in PEOPLE if b != a and a+b not in QUARRELS and b+a not in QUARRELS] for a in PEOPLE}
ROPE = 'EMSCOFTH'                       # the first rope; it gets stuck at the woman with the feather hat
RING = ROPE[1:]                         # she gives the end to the sailor, and the elder son lets go
LEFT = 'EPL'

# Edmund's net: twelve knots, eleven cords, no ring
CORDS = [(0, 1), (1, 2), (2, 3), (3, 4), (1, 5), (5, 6), (2, 7), (7, 8), (7, 9), (3, 10), (10, 11)]


def is_rope(p):
    return len(set(p)) == len(p) and all(b in FRIENDS[a] for a, b in pairwise(p))


def is_ring(p):
    return len(p) > 2 and is_rope(p) and p[0] in FRIENDS[p[-1]]


def stuck(p):
    return is_rope(p) and all(f in p for f in FRIENDS[p[-1]])


def farthest(p):
    """The friend of the last one who got the rope first."""
    return min(FRIENDS[p[-1]], key=p.index)


def stuck_ropes(p):
    """All ropes that begin with p and cannot go on."""
    more = [f for f in FRIENDS[p[-1]] if f not in p]
    if not more: yield p
    for f in more: yield from stuck_ropes(p+f)


if __name__ == '__main__':
    assert all(len(f) == 5 for f in FRIENDS.values())
    print(FRIENDS['H'], stuck(ROPE), farthest(ROPE), is_ring(RING)); assert stuck(ROPE) and farthest(ROPE) == 'M' and is_ring(RING)
    gaps = [a+b for a, b in zip(RING, RING[1:]+RING[:1], strict=True)]
    print({x: [g for g in gaps if g[0] in FRIENDS[x] and g[1] in FRIENDS[x]] for x in LEFT})
    assert not any(g[0] in FRIENDS[x] and g[1] in FRIENDS[x] for x in LEFT for g in gaps)
    assert is_ring('MELPSCOFTH')        # together the three do fit, between the sailor and the small son
    alls = [p for s in PEOPLE for p in stuck_ropes(s)]
    sizes = {n: sum(len(p) == n for p in alls) for n in range(1, 11)}
    rings = {n: sum(len(p)-p.index(farthest(p)) == n for p in alls) for n in range(1, 11)}
    print('stuck ropes', sizes, 'rings', rings); assert min(n for n in rings if rings[n]) == 6
    print('short ones', [p for p in alls if len(p) == 6][:4])
    ends = [k for k in range(12) if sum(k in c for c in CORDS) == 1]
    print('loose ends of the net', ends); assert len(CORDS) == 11 and len(ends) == 6
