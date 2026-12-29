"""Every number of A1 2.3 that a reader can check. A row of the form is (sugar, salt, coffee, kilograms)."""
from fractions import Fraction as F
from itertools import product

FORM = [(1, 1, 1, 12), (2, 1, 1, 17), (1, 2, 3, 23)]
END = [(1, 0, 0, 5), (0, 1, 0, 3), (0, 0, 1, 4)]


def add(m, to, k, frm):
    """k times the row frm is added to the row to (rows count from 1)."""
    m = [tuple(map(F, r)) for r in m]
    m[to - 1] = tuple(p + k * q for p, q in zip(m[to - 1], m[frm - 1], strict=True))
    return m


def times(m, i, k):
    return [tuple(F(k) * v for v in r) if n == i - 1 else tuple(map(F, r)) for n, r in enumerate(m)]


def swap(m, i, j):
    m = [tuple(map(F, r)) for r in m]
    m[i - 1], m[j - 1] = m[j - 1], m[i - 1]
    return m


def fits(m, x):
    return all(sum(p * q for p, q in zip(r, x, strict=False)) == r[-1] for r in m)


def run(m, steps):
    out = [m]
    for f, *a in steps:
        out.append(f(out[-1], *a))
    return out


# Oliver's seven steps, and the same steps backwards
STEPS = [(add, 2, -2, 1), (add, 3, -1, 1), (times, 2, -1), (add, 3, -1, 2), (add, 2, -1, 3), (add, 1, -1, 2), (add, 1, -1, 3)]
film = run(FORM, STEPS)
assert film[2] == [(1, 1, 1, 12), (0, -1, -1, -7), (0, 1, 2, 11)]
assert film[4] == [(1, 1, 1, 12), (0, 1, 1, 7), (0, 0, 1, 4)] and film[5][1] == (0, 1, 0, 3) and film[6][0] == (1, 0, 1, 9) and film[7] == END
back = [(add, a[0], -a[1], a[2]) if f is add else (f, a[0], F(1, a[1])) for f, *a in reversed(STEPS)]
assert run(END, back)[-1] == FORM
# Percy begins with a swap and comes to the same last table
PERCY = [(swap, 1, 3), (add, 2, -2, 1), (add, 3, -1, 1), (times, 2, F(-1, 3)), (add, 3, 1, 2), (times, 3, -3)]
PERCY += [(add, 2, F(-5, 3), 3), (add, 1, -2, 2), (add, 1, -3, 3)]
assert run(FORM, PERCY)[-1] == END

# the two scales: what lies on the pans is level before, after pouring one into the other, and after taking it out again
APPLE, PEAR, STONE, BRICK = 2, 3, 5, 9
assert APPLE + PEAR == STONE and 3 * PEAR == BRICK and (APPLE + PEAR) + 3 * PEAR == STONE + BRICK

# Oliver's two steps at once lose a note
a, b = FORM[0], FORM[1]
lost = [tuple(p - q for p, q in zip(a, b, strict=True)), tuple(q - p for p, q in zip(a, b, strict=True)), FORM[2]]
assert lost[0] == (-1, 0, 0, -5) and lost[1] == (1, 0, 0, 5)
assert fits(lost, (5, 3, 4)) and fits(lost, (5, 9, 0)) and not fits(FORM, (5, 9, 0)) and 5 + 9 + 0 == 14
assert [x for x in product(range(24), repeat=3) if fits(FORM, x)] == [(5, 3, 4)]
one_after_the_other = add(add(FORM, 1, -1, 2), 2, -1, 1)      # this is fair, and it has a way back
assert add(add(one_after_the_other, 2, 1, 1), 1, 1, 2) == FORM

assert run([(1, 2, 7), (3, 5, 18)], [(add, 2, -3, 1), (times, 2, -1), (add, 1, -2, 2)])[-1] == [(1, 0, 1), (0, 1, 3)]     # puzzle 2
assert run([(1, 2, 7), (3, 5, 18)], [(add, 1, 1, 2), (add, 2, -1, 1), (add, 1, 1, 2), (times, 2, -1)])[-1] == [(3, 5, 18), (1, 2, 7)]    # puzzle 3

# the other forms of the play
assert fits([(0, 1, 1, 5), (1, 2, 1, 9), (1, 1, 1, 6)], (1, 3, 2))
assert fits([(2, 4, 2, 14), (1, 3, 2, 11), (2, 5, 4, 21)], (2, 1, 3))
