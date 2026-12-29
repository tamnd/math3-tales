"""The numbers of D11 4.5: the last quarrel, the part that is turned round, two rooms of five, and the threads between the buttons."""
from itertools import combinations, permutations
from math import dist, factorial

PEOPLE = 'FESCMPHOTL'                   # the letters are in the plan of the chapter, and this is the order at six o'clock
QUARRELS = 'FC FP FH FL ES EH EO ET SO ST SL CM CP CL MP MO MT PH HL OT'.split()
TEN = 'EMSPOFTCHL'                      # the bench at ten o'clock
GOOD = 'SMELPOFTCH'                     # after Oliver has turned a part of it
CHAMPION = 'FEPTHMLOCS'                 # the paper on the mast
ENEMIES = {a: {b for b in PEOPLE if a+b in QUARRELS or b+a in QUARRELS} for a in PEOPLE}
FRIENDS = {a: set(PEOPLE)-ENEMIES[a]-{a} for a in PEOPLE}


def seams(order):
    """The pairs of neighbours round the mast."""
    return {frozenset(p) for p in zip(order, order[1:]+order[:1], strict=True)}


def quarrels(order, enemies=ENEMIES):
    return sum(b in enemies[a] for a, b in zip(order, order[1:]+order[:1], strict=True))


def exchanges(order):
    for i, j in combinations(range(len(order)), 2):
        q = list(order); q[i], q[j] = q[j], q[i]
        yield ''.join(q)


def turn(order, first, last):
    """Turn the part from first to last round; it may run over the end of the word."""
    i = order.index(first); r = order[i:]+order[:i]; k = r.index(last)+1
    return r[:k][::-1]+r[k:]


def mend(order):
    """Alice's way: A sits before the enemy B. Some friend X of A sits before a friend Y of B. Turn the part from B to X."""
    n = len(order)
    for i, a in enumerate(order):
        b = order[(i+1) % n]
        if b in ENEMIES[a]:
            for x in order:
                y = order[(order.index(x)+1) % n]
                if x in FRIENDS[a] and y in FRIENDS[b]: return turn(order, b, x), (a, b, x, y)
    return order, None


# buttons on a table: red to blue, and the threads between them
RED = [(100, 240), (120, 160), (200, 240), (80, 40)]
BLUE = [(160, 180), (120, 20), (60, 220), (220, 180)]
THREADS = (3, 2, 1, 0)                  # red button i has its thread to the blue button THREADS[i]


def side(p, q, r):
    return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])


def cross(p, q, r, s):
    return side(p, q, r)*side(p, q, s) < 0 and side(r, s, p)*side(r, s, q) < 0


def crossings(m):
    return [(i, j) for i, j in combinations(range(len(m)), 2) if cross(RED[i], BLUE[m[i]], RED[j], BLUE[m[j]])]


def length(m):
    return sum(dist(RED[i], BLUE[m[i]]) for i in range(len(m)))/40


def uncross(m):
    way = [tuple(m)]
    while crossings(m):
        i, j = crossings(m)[0]; m = list(m); m[i], m[j] = m[j], m[i]
        way.append(tuple(m)); assert length(way[-1]) < length(way[-2])
    return way


if __name__ == '__main__':
    assert len(QUARRELS) == 20 and all(len(ENEMIES[a]) == 4 and len(FRIENDS[a]) == 5 for a in PEOPLE)
    # ten o'clock: 45 exchanges, and each leaves at least one quarrel
    assert quarrels(TEN) == 1 and frozenset('HL') in seams(TEN)
    tried = [quarrels(q) for q in exchanges(TEN)]
    assert len(tried) == 45 and min(tried) == 1 and tried.count(1) == 11
    # the part from the lizard keeper to the small son
    assert turn(TEN, 'L', 'S') == GOOD and quarrels(GOOD) == 0 and len(seams(TEN)-seams(GOOD)) == 2
    # an exchange of two who are not neighbours, and with somebody else between, opens four seams
    assert max(len(seams(TEN)-seams(q)) for q in exchanges(TEN)) == 4
    # the five friends of the hat, and who sits after them
    after = {x: TEN[(TEN.index(x)+1) % 10] for x in FRIENDS['H']}
    assert after == dict(M='S', S='P', O='F', T='C', C='H') and [y for y in after.values() if y in FRIENDS['L']] == ['P']
    # the only turn that brings it to nought (the rest of the ring turned round is the same seating)
    done = {frozenset(seams(turn(TEN, a, b))) for a, b in permutations(TEN, 2) if quarrels(turn(TEN, a, b)) == 0}
    assert done == {frozenset(seams(GOOD))}
    # from six o'clock: how many turns with Alice's way
    o, steps = PEOPLE, [quarrels(PEOPLE)]
    while quarrels(o): o, _ = mend(o); steps.append(quarrels(o))
    print('from six o\'clock', steps, o)
    assert steps[0] == 6 and steps[-1] == 0 and all(a > b for a, b in zip(steps, steps[1:], strict=False))
    # all seatings, and Alice's way mends each of them
    count = good = 0
    for p in permutations(PEOPLE[1:]):
        if p[0] < p[-1]:
            q = PEOPLE[0]+''.join(p); n = quarrels(q); count += 1; good += n == 0
            if n: assert quarrels(mend(q)[0]) < n
    assert count == 181440 == factorial(9)//2 and good == 622
    # the paper of the champion: no quarrel, and nobody has a neighbour from the children's bench
    assert quarrels(CHAMPION) == 0 and not seams(CHAMPION) & seams(GOOD)
    # five enemies each: two rooms of five, and a full ring is not possible
    rooms = {a: {b for b in range(10) if (a < 5) != (b < 5)} for a in range(10)}
    assert all(len(e) == 5 for e in rooms.values()) and min(quarrels((0, *p), rooms) for p in permutations(range(1, 10)) if p[0] < 3) == 2
    # Edmund's four boxes
    prices = [sum(a*c for a, c in zip((1, 2, 3, 4), p, strict=True)) for p in permutations((2, 3, 5, 7))]
    assert min(prices) == 34 == 1*7+2*5+3*3+4*2 and max(prices) == 51
    # the threads
    assert all(side(p, q, r) for p, q, r in combinations(RED+BLUE, 3))
    way = uncross(THREADS)
    assert [len(crossings(m)) for m in way] == [1, 2, 1, 0]           # one crossing goes and two come, but the thread gets shorter
    assert [round(length(m), 2) for m in way] == [15.36, 13.26, 10.23, 4.94]
    assert all(not crossings(uncross(m)[-1]) for m in permutations(range(4)))
    assert not crossings(min(permutations(range(4)), key=length))
