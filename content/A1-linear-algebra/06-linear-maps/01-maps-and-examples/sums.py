"""The numbers of A1 6.1: a gate that keeps the two rules, and three gates that do not."""


def T(v):
    """The stretch gate."""
    return (2 * v[0], v[1])


def F(v):
    """The red gate: one step to the right."""
    return (v[0] + 1, v[1])


def B(v):
    """The bending gate."""
    return (v[0], v[1] + v[0] ** 2 / 4)


def G(v):
    """The sulky gate: it lets through only what lies flat."""
    return v if v[1] == 0 else (0, 0)


def add(*vs):
    return tuple(sum(p) for p in zip(*vs, strict=True))


def times(c, v):
    return tuple(c * x for x in v)


U, V = (1, 2), (3, 1)
W = (2, 1)
O = (0, 0)

if __name__ == '__main__':
    assert [T(v) for v in ((3, 2), (-1, 4), (0, 3), O)] == [(6, 2), (-2, 4), (0, 3), O]
    # rule one
    assert add(U, V) == (4, 3) and T((4, 3)) == (8, 3)
    assert T(U) == (2, 2) and T(V) == (6, 1) and add(T(U), T(V)) == (8, 3)
    # rule two
    assert times(3, W) == (6, 3) and T((6, 3)) == (12, 3)
    assert T(W) == (4, 1) and times(3, (4, 1)) == (12, 3)
    # a mixture that costs nothing
    mix = add(times(5, U), times(-2, V))
    assert mix == (-1, 8) and T(mix) == (-2, 8) == add(times(5, T(U)), times(-2, T(V)))
    # the red gate
    assert F(U) == (2, 2) and F(V) == (4, 1) and add(F(U), F(V)) == (6, 3) and F(add(U, V)) == (5, 3) and F(O) == (1, 0)
    # the bending gate keeps zero and breaks the second rule
    assert B(O) == O and B((2, 0)) == (2, 1) and B((4, 0)) == (4, 4) != times(2, B((2, 0))) == (4, 2) and B((-4, 0)) == (-4, 4)
    # the broomstick stays straight behind the stretch gate
    stick = [(0, 1), (1, 2), (2, 3)]
    assert [T(v) for v in stick] == [(0, 1), (2, 2), (4, 3)] and T((1, 1)) == (2, 1)
    assert all(add(p, (1, 1)) == q and add(T(p), (2, 1)) == T(q) for p, q in zip(stick, stick[1:], strict=False))
    # the sulky gate keeps the second rule and breaks the first
    for v in ((1, 0), (0, 1), (2, 3), (-2, 0)):
        for c in (-2, 0, .5, 3):
            assert G(times(c, v)) == times(c, G(v))
    assert add(G((1, 0)), G((0, 1))) == (1, 0) and G((1, 1)) == O
    # the bill of the baker: rolls at 3 pence, cakes at 5 pence, and 2 pence for bringing them
    def bill(rolls, cakes):
        return 3 * rolls + 5 * cakes
    assert bill(2, 1) == 11 and bill(1, 3) == 18 and bill(3, 4) == 29 == 11 + 18
    assert (bill(3, 4) + 2, bill(2, 1) + 2 + bill(1, 3) + 2) == (31, 33)
    assert (1 + 1) ** 2 == 4 and 1 ** 2 + 1 ** 2 == 2
