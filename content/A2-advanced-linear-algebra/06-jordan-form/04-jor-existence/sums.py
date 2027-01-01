"""The numbers of A2 6.4: a box with one plate, two builders, and the Jordan form that one reads from two recipes."""
import sys
from itertools import product
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from stairs import at, beside, block, columns, left, less, mul, one, parts, power, rank, ranks

N = ((0, 1, 0), (0, 0, 0), (0, 1, 0))
ALICE = ((1, 0, 1), (0, 1, 0), (1, 0, 0))                # lowest step, top step, single step
OLIVER = ((1, 0, 1), (2, 1, 0), (0, 0, 1))
P = ((1, 1, 1), (-1, 3, 1), (0, 0, 3))                   # the plate of tale 6.2
SHELF = (4, 2, 1)                                        # the set from which Edmund takes the top steps
BUILT = (2, 1)                                           # the stairs in the image, in the drawing of the proof
SINGLE = 2
FORM = (block(2, 1), block(1, 1), block(1, -2), block(1, -2))


def shorter(sizes):
    """The set without its top steps."""
    return tuple(k - 1 for k in sizes if k > 1)


def value(recipe, a):
    """The product of (a - c I)^k over the pairs (c, k) of the recipe."""
    out = one(len(a))
    for c, k in recipe:
        out = mul(out, power(less(a, c), k))
    return out


if __name__ == '__main__':
    for v in product(range(-2, 3), repeat=3):
        assert at(N, v) == (v[1], 0, v[1]) and at(power(N, 2), v) == (0, 0, 0)
    images = {at(N, v) for v in product(range(-5, 6), repeat=3)}
    assert not images & {(1, 0, 0), (0, 0, 1), (2, 0, 3)} and (1, 0, 1) in images
    for low, top, single in (ALICE, OLIVER):
        assert at(N, top) == low and at(N, low) == at(N, single) == (0, 0, 0)
        s = columns(low, top, single)
        assert rank(s) == 3 and mul(N, s) == mul(s, beside(block(2), block(1)))      # the same plate in both bases
    assert ALICE != OLIVER
    # the shelf: one beat takes the top steps away
    walk = [SHELF]
    while walk[-1]:
        walk.append(shorter(walk[-1]))
    assert walk == [(4, 2, 1), (3, 1), (2,), (1,), ()] and [sum(w) for w in walk] == left(SHELF, 4)
    # the count of the proof, for each set up to 7 steps
    for n in range(1, 8):
        for p in parts(n):
            a = beside(*(block(k) for k in p))
            r, s = rank(a), len(shorter(p))
            assert r == sum(shorter(p)) and p.count(1) == n - r - s >= 0
    whole = tuple(k + 1 for k in BUILT) + (1,) * SINGLE
    assert whole == (3, 2, 1, 1) and shorter(whole) == BUILT and (sum(whole), sum(BUILT), len(BUILT)) == (7, 3, 2) and 7 - 3 - 2 == SINGLE
    # the whole way once: image of the image, image, whole space
    m = ((0, 1, 0, 1), (0, 0, 1, 0), (0, 0, 0, 0), (0, 0, 0, 0))
    for v in product(range(-2, 3), repeat=4):
        assert at(m, v) == (v[1] + v[3], v[2], 0, 0) and at(power(m, 2), v) == (v[2], 0, 0, 0) and not any(at(power(m, 3), v))
    way = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 1, 0, -1))
    assert at(m, way[2]) == way[1] and at(m, way[1]) == way[0] and not any(at(m, way[3])) and ranks(m, 3) == [4, 2, 1, 0]
    assert rank(columns(*way)) == 4 and mul(m, columns(*way)) == mul(columns(*way), beside(block(3), block(1)))
    # the plate of 6.2 with the stretching put back
    assert at(P, (1, 1, 0)) == (2, 2, 0) and at(P, (0, 1, 0)) == (1, 3, 0) == tuple(2 * a + b for a, b in zip((0, 1, 0), (1, 1, 0), strict=True))
    s = columns((1, 1, 0), (0, 1, 0), (1, 1, 1))
    assert mul(P, s) == mul(s, beside(block(2, 2), block(1, 3)))
    # the order: chi = (t - 1)^3 (t + 2)^2, m = (t - 1)^2 (t + 2)
    j = beside(*FORM)
    assert not any(map(any, value(((1, 2), (-2, 1)), j))) and any(map(any, value(((1, 1), (-2, 1)), j))) and any(map(any, value(((1, 2),), j)))
    assert [p for p in parts(3) if p[0] == 2] == [(2, 1)] and [p for p in parts(2) if p[0] == 1] == [(1, 1)]
    assert 5 - rank(less(j, 1)) == 2 and 5 - rank(less(j, -2)) == 2
    assert [p for p in parts(4) if p[0] == 2] == [(2, 2), (2, 1, 1)]
    # the questions
    a = ((1, -1, 0), (1, -1, 0), (0, 0, 0))
    assert at(a, (1, 0, 0)) == (1, 1, 0) and at(a, (1, 1, 0)) == at(a, (0, 0, 1)) == (0, 0, 0) and rank(columns((1, 1, 0), (1, 0, 0), (0, 0, 1))) == 3
    b = beside(block(2), block(2))
    assert at(b, (0, 1, 0, 0)) == at(b, (1, 1, 0, 0)) == (1, 0, 0, 0) and at(b, (0, 0, 0, 1)) == (0, 0, 1, 0) and ranks(b, 2) == [4, 2, 0]
    assert rank(columns((1, 0, 0, 0), (0, 1, 0, 0), (1, 1, 0, 0))) == 2
    assert [p for p in parts(3) if len(p) == 2] == [(2, 1)]
    print('ok')
