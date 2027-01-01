"""The numbers of A2 3.2: two rods, the two gauges that belong to them, and what happens when a rod is exchanged."""
from fractions import Fraction as Q

ROD1, ROD2, NEW = (2, 1), (1, 1), (0, 1)         # notches of the left and of the right handle for one pull
STAND = (3, 1)                                   # where the handles stand in the evening
G1, G2 = (1, -1), (-1, 2)                        # x - y and -x + 2y
H1, H2 = (Q(1, 2), 0), (Q(-1, 2), 1)             # the gauges for the rods ROD1 and NEW
G19 = (1, 2)
GLASS = (8, 5)                                   # blue and red light that the glass keeps


def read(gauge, push):
    return sum(a * x for a, x in zip(gauge, push, strict=True))


def mix(a, u, b, v):
    return tuple(a * x + b * y for x, y in zip(u, v, strict=True))


def dual(u, v):
    """The two rows that show 1 0 and 0 1 for the rods u and v."""
    d = u[0] * v[1] - u[1] * v[0]
    return (Q(v[1], d), Q(-v[0], d)), (Q(-u[1], d), Q(u[0], d))


def product(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


if __name__ == '__main__':
    assert mix(2, ROD1, -1, ROD2) == STAND and (read(G1, STAND), read(G2, STAND)) == (2, -1)
    assert [read(g, r) for g in (G1, G2) for r in (ROD1, ROD2)] == [1, 0, 0, 1]
    assert dual(ROD1, ROD2) == (G1, G2) and dual(ROD1, NEW) == (H1, H2)
    # the table: x, y, first, second on rod 1, rod 2 and the stand
    assert [[read(g, v) for v in (ROD1, ROD2, STAND)] for g in ((1, 0), (0, 1), G1, G2)] == [[2, 1, 3], [1, 1, 1], [1, 0, 2], [0, 1, -1]]
    # rows times columns, in both orders
    rods = ((2, 1), (1, 1))                      # its columns are the rods
    assert product((G1, G2), rods) == ((1, 0), (0, 1)) == product(rods, (G1, G2))
    # each push is known by its two readings
    for a in range(-5, 6):
        for b in range(-5, 6):
            v = mix(a, ROD1, b, ROD2)
            assert (read(G1, v), read(G2, v)) == (a, b)
    # the exchanged rod
    assert mix(Q(3, 2), ROD1, Q(-1, 2), NEW) == STAND and mix(2, ROD1, -1, NEW) == (4, 1)
    assert [read(H1, v) for v in (ROD1, NEW, STAND)] == [1, 0, Q(3, 2)] and [read(H2, v) for v in (ROD1, NEW, STAND)] == [0, 1, Q(-1, 2)]
    assert [read(G1, v) for v in (ROD1, NEW, STAND)] == [1, -1, 2] and [read(G2, v) for v in (ROD1, NEW, STAND)] == [0, 2, -1]
    # gauge 19 is a mixture of the two gauges, with its own readings on the rods
    assert (read(G19, ROD1), read(G19, ROD2)) == (4, 3) and mix(4, G1, 3, G2) == G19 and read(G19, STAND) == 5 == 4 * 2 + 3 * (-1)
    # the glass with two dyes
    assert (read(G1, GLASS), read(G2, GLASS)) == (3, 2) and mix(3, ROD1, 2, ROD2) == GLASS
    # rods (2, 1) and (4, 2) have no such gauges
    assert 2 * 2 - 1 * 4 == 0
    # the endless shelf: a mixture of the first n coefficient gauges shows 0 for the next power, the sum of all coefficients shows 1
    for n in range(1, 9):
        power = [0] * n + [1]
        assert all(sum(m * p for m, p in zip(row, power, strict=False)) == 0 for row in ([1] * n, list(range(1, n + 1)))) and sum(power) == 1
    assert dual((2, 1), (3, 2)) == ((2, -3), G2)
    # the questions: rods (1, 2) and (1, 3); three rods in space; the trace of plates
    assert dual((1, 2), (1, 3)) == ((3, -1), (-2, 1))
    assert (read((3, -1), (4, 9)), read((-2, 1), (4, 9))) == (3, 1) and mix(3, (1, 2), 1, (1, 3)) == (4, 9)
    # the amounts of two pushes add up: (3, 1) and (3, 2) make (6, 3)
    assert [(read(G1, v), read(G2, v)) for v in ((3, 1), (3, 2), (6, 3))] == [(2, -1), (1, 1), (3, 0)]
    print('ok')
