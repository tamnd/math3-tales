"""Every number of A1 3.1 that a reader can check. A machine is its two columns: where (1, 0) and (0, 1) go."""
from itertools import product


def machine(a, b, c, d):
    """The machine with the plate a b over c d."""
    return lambda x, y: (a*x+b*y, c*x+d*y)


# the stretcher and the house of Alice
stretcher = machine(2, 0, 0, 1)
assert stretcher(1, 1) == (2, 1) and stretcher(0, 1) == (0, 1)
assert [stretcher(*p) for p in ((0, 0), (2, 0), (2, 2), (1, 3), (0, 2))] == [(0, 0), (4, 0), (4, 2), (2, 3), (0, 2)]

# the worn plate: the list of Oliver
worn = machine(2, 1, 1, 3)
assert worn(1, 0) == (2, 1) and worn(0, 1) == (1, 3) and worn(1, 1) == (3, 4) and worn(2, 0) == (4, 2)
assert worn(3, 1) == (7, 6) and worn(4, 2) == (10, 10)
assert (4*2+2*1, 4*1+2*3) == (10, 10)
assert worn(-1, 2) == (0, 5)

# it is fair: sums go to sums, and multiples to multiples
R = range(-3, 4)
for p in product(R, repeat=2):
    for q in product(R, repeat=2):
        u, v, w = worn(*p), worn(*q), worn(p[0]+q[0], p[1]+q[1])
        assert w == (u[0]+v[0], u[1]+v[1])
    assert worn(5*p[0], 5*p[1]) == (5*worn(*p)[0], 5*worn(*p)[1])

# no four numbers move the corner, so no box can push a whole picture to the right
assert all(machine(*m)(0, 0) == (0, 0) for m in product(R, repeat=4))

# the shadow of a stick: three numbers in, two out. Sun that moves the shadow one to the right for each step up
shadow = lambda x, y, z: (1*x+0*y+1*z, 0*x+1*y+0*z)          # noqa: E731
assert shadow(1, 0, 0) == (1, 0) and shadow(0, 1, 0) == (0, 1) and shadow(0, 0, 1) == (1, 0) and shadow(2, 1, 3) == (5, 1)

# puzzles
assert machine(0, 1, 1, 0)(5, 2) == (2, 5)                   # 1: the plate 0 1 over 1 0
assert machine(3, -1, 0, 2)(1, 0) == (3, 0) and machine(3, -1, 0, 2)(0, 1) == (-1, 2) and machine(3, -1, 0, 2)(2, 3) == (3, 6)
f = machine(1, 2, 3, 0)                                       # 3: (1, 1) to (3, 3) and (1, 0) to (1, 3)
assert f(1, 1) == (3, 3) and f(1, 0) == (1, 3) and f(0, 1) == (2, 0)

# the jobs of the play, and the last one has no answer
flag = ((0, 0), (2, 0), (2, 1), (1, 2), (0, 1))
for m, goal in (((2, 0, 0, 1), ((0, 0), (4, 0), (4, 1), (2, 2), (0, 1))), ((1, 1, 0, 1), ((0, 0), (2, 0), (3, 1), (3, 2), (1, 1))),
                ((0, -1, 1, 0), ((0, 0), (0, 2), (-1, 2), (-2, 1), (-1, 0)))):
    assert tuple(machine(*m)(*p) for p in flag) == goal
print('3.1 ok')
