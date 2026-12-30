"""The numbers of T1 12.3: pairs with a whole quotient (a² + b²) / (ab + 1), the twin of a root, and the triples of Markov."""


def quotient(a, b, top=0, low=1):
    """(a² + b² + top) / (ab + low), or None if it is not whole."""
    up, down = a * a + b * b + top, a * b + low
    return up // down if down > 0 and up % down == 0 else None


PAIRS = {(a, b): quotient(a, b) for a in range(1, 31) for b in range(1, 31) if quotient(a, b)}
KNOWN = [(1, 1), (2, 8), (3, 27), (4, 64), (8, 30), (30, 112), (27, 240)]


def down(a, b):
    """The stair of twins from the pair (a, b) to a pair with 0."""
    k, chain = quotient(a, b), [max(a, b), min(a, b)]
    while chain[-1] > 0:
        chain.append(k * chain[-1] - chain[-2])
    return chain


def up(m, steps):
    """0, m and the next numbers of the chain with the quotient m²."""
    chain = [0, m]
    while len(chain) < steps:
        chain.append(m * m * chain[-1] - chain[-2])
    return chain


TALL = up(2, 7)


def markov(limit):
    seen, todo = {(1, 1, 1)}, [(1, 1, 1)]
    while todo:
        x, y, z = todo.pop()
        for t in ((3 * y * z - x, y, z), (x, 3 * x * z - y, z), (x, y, 3 * x * y - z)):
            t = tuple(sorted(t))
            if t[2] <= limit and t not in seen:
                seen.add(t)
                todo.append(t)
    return seen


if __name__ == '__main__':
    assert sorted(PAIRS) == [(1, 1), (2, 8), (3, 27), (8, 2), (8, 30), (27, 3), (30, 8)]
    assert [quotient(*p) for p in KNOWN] == [1, 4, 9, 16, 4, 4, 9]
    assert 64 + 900 == 964 == 4 * 241 and 4 + 64 == 68 == 4 * 17 and quotient(2, 0) == 4
    assert 30 + 2 == 32 == 4 * 8 and 30 * 2 == 60 == 64 - 4 and all(z * z - 32 * z + 60 == (z - 30) * (z - 2) for z in range(40))
    assert down(30, 8) == [30, 8, 2, 0] and down(240, 27) == [240, 27, 3, 0] and down(1, 1) == [1, 1, 0]
    assert TALL == [0, 2, 8, 30, 112, 418, 1560] and 4 * 30 - 8 == 112 and 4 * 8 - 2 == 30
    assert up(3, 5) == [0, 3, 27, 240, 2133]
    # each pair up to 700: the quotient is a square, the twin is smaller than both, and the way ends at (m, 0)
    for a in range(1, 701):
        for b in range(1, a + 1):
            k = quotient(a, b)
            if k:
                twin = k * b - a
                assert a * twin == b * b - k and 0 <= twin < b and round(k**.5)**2 == k
                end = down(a, b)
                assert end[-1] == 0 and end[-2]**2 == k
    # a wrong quotient for a sum less one, and the other endings
    assert {quotient(a, b, 0, -1) for a in range(1, 200) for b in range(1, 200)} - {None} == {5}
    assert quotient(1, 2, 0, -1) == quotient(1, 3, 0, -1) == 5
    assert {quotient(a, b, 1, 0) for a in range(1, 200) for b in range(1, 200)} - {None} == {3} and quotient(5, 13, 1, 0) == 3
    # Markov
    assert (1 + 4 + 25) == 3 * 1 * 2 * 5 and 3 * 2 * 5 - 1 == 29 and 3 * 1 * 5 - 2 == 13 and 3 * 1 * 2 - 5 == 1
    brute = {(x, y, z) for x in range(1, 40) for y in range(x, 201) for z in range(y, 201) if x * x + y * y + z * z == 3 * x * y * z}
    assert brute == markov(200)
    big = [t[2] for t in markov(10**12)]
    assert len(big) == len(set(big))
    assert sorted({t[2] for t in markov(1000)}) == [1, 2, 5, 13, 29, 34, 89, 169, 194, 233, 433, 610, 985]
    assert quotient(112, 418) == 4 and 6 * 6 - 6 * 6 == 0 and up(5, 4) == [0, 5, 125, 3120] and quotient(125, 3120) == 25
    print('ok')
