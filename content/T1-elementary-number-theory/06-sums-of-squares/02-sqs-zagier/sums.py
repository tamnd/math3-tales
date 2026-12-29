"""The numbers of T1 6.2: the windmills of a load, the two dances, and who is alone in each."""


def mills(n): return [(x, y, k//y) for x in range(1, n) if x*x < n and (n-x*x) % 4 == 0 for k in [(n-x*x)//4] for y in range(1, k+1) if k % y == 0]


def same(m):
    """The first dance: the partner with the same outline."""
    x, y, z = m
    if x < y-z: return x+2*z, z, y-x-z
    if x < 2*y: return 2*y-x, y, x-y+z
    return x-2*y, x-y+z, y


def swap(m): return m[0], m[2], m[1]


def cells(m, flip=False):
    """The tiles of a windmill, with the middle of its square at (0, 0); in half units."""
    x, y, z = m
    out = {(2*i+1-x, 2*j+1-x) for i in range(x) for j in range(x)}
    for i in range(y):
        for j in range(z):
            a, b = 2*i+1-x, 2*j+1+x
            for _ in range(4): out.add((a, b)); a, b = b, -a
    return {(-a, b) for a, b in out} if flip else out


M = mills(41)
assert M == [(1, 1, 10), (1, 2, 5), (1, 5, 2), (1, 10, 1), (3, 1, 8), (3, 2, 4), (3, 4, 2), (3, 8, 1), (5, 1, 4), (5, 2, 2), (5, 4, 1)] and len(M) == 11
# the first dance: partners of the same outline, sometimes one of them is turned over; only the thin one is alone
pairs = {frozenset((m, same(m))) for m in M}
want = [((1, 1, 10),), ((1, 2, 5), (3, 2, 4)), ((1, 5, 2), (5, 2, 2)), ((1, 10, 1), (3, 1, 8)), ((3, 4, 2), (5, 4, 1)), ((3, 8, 1), (5, 1, 4))]
assert pairs == {frozenset(p) for p in want}
for n in range(5, 400, 4):
    L = mills(n)
    if any(k*k == n for k in range(30)): continue
    for m in L:
        assert len(cells(m)) == n and same(m) in L and same(same(m)) == m
        assert cells(same(m)) in (cells(m), cells(m, True))
    # nobody else has the same outline, so the first dance has no choice
    assert n > 120 or all((cells(a) in (cells(b), cells(b, True))) == (b in (a, same(a))) for a in L for b in L)
    alone = [m for m in L if same(m) == m]
    # who is alone in the first dance can be laid as one rectangle, x by x + 4z
    assert all(m[0] == m[1] and n == m[0]*(m[0]+4*m[2]) for m in alone)
    if all(n % q for q in range(2, n)):
        assert alone == [(1, 1, n//4)] and len(L) % 2 == 1 and len([m for m in L if swap(m) == m]) == 1
# the second dance of 41
assert [m for m in M if swap(m) == m] == [(5, 2, 2)] and 25+4*4 == 41 and 5*5+4*4 == 41
# the bag with nine and four is a windmill
assert mills(13) == [(1, 1, 3), (1, 3, 1), (3, 1, 1)] and same((1, 3, 1)) == (3, 1, 1) and swap((3, 1, 1)) == (3, 1, 1)
# the load of 21: four windmills, two alone in the first dance, nobody alone in the second
assert mills(21) == [(1, 1, 5), (1, 5, 1), (3, 1, 3), (3, 3, 1)]
assert [m for m in mills(21) if same(m) == m] == [(1, 1, 5), (3, 3, 1)] and not [m for m in mills(21) if swap(m) == m] and 21 == 3*7
# the old numbers of the village: 43 and 47 leave three
assert 43 % 4 == 47 % 4 == 3
# the year of a thousand and thirteen: it leaves one and cannot be divided
assert 1013 % 4 == 1 and all(1013 % q for q in range(2, 32))
# the play: both dances in turn, from the thin one to the one that is two squares
for n in (13, 17, 29, 37, 41, 53):
    m, way = (1, 1, n//4), [(1, 1, n//4)]
    while swap(m) != m:
        m = swap(m); way.append(m); m = same(m); way.append(m)
    assert n == m[0]**2+(2*m[1])**2
    if n == 41: assert len(way) == 11 and m == (5, 2, 2)
assert same(swap(same(swap((1, 1, 5))))) == swap(same(swap((1, 1, 5)))) == (3, 3, 1)
# puzzles
assert mills(17) == [(1, 1, 4), (1, 2, 2), (1, 4, 1), (3, 1, 2), (3, 2, 1)] and swap((1, 2, 2)) == (1, 2, 2) and 17 == 1+16
assert mills(29) == [(1, 1, 7), (1, 7, 1), (3, 1, 5), (3, 5, 1), (5, 1, 1)] and 29 == 25+4
print('T1 6.2 ok')
