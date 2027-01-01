"""The numbers of A2 7.7: a key with i on it, its two halves, and a pair of plates that whole numbers cannot join."""
from itertools import product

LEFT, RIGHT = ((0, -1), (1, 0)), ((1, -2), (1, -1))
PLAIN, WITH_I = ((1, 1), (0, 1)), ((0, -2), (1, -1))  # Oliver's key is PLAIN + i WITH_I
FLIP, SWAP = ((1, 0), (0, -1)), ((0, 1), (1, 0))
WHOLE = ((1, 1), (1, -1))  # a key between FLIP and SWAP


def use(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def mul(m, n):
    return tuple(zip(*(use(m, c) for c in zip(*n, strict=True)), strict=True))


def det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def mix(t, p, q):
    """p + t q"""
    return tuple(tuple(a + t * b for a, b in zip(r, s, strict=True)) for r, s in zip(p, q, strict=True))


def turns(s, a, b):
    return mul(s, a) == mul(b, s)


def chi(m):
    """The characteristic polynomial of a 2 by 2 plate, the constant first."""
    return (det(m), -m[0][0] - m[1][1], 1)


OLIVER = mix(1j, PLAIN, WITH_I)

if __name__ == '__main__':
    minus = ((-1, 0), (0, -1))
    assert mul(LEFT, LEFT) == minus == mul(RIGHT, RIGHT) and chi(LEFT) == (1, 0, 1) == chi(RIGHT)
    assert use(LEFT, (5, 7)) == (-7, 5) and use(RIGHT, (5, 7)) == (5 - 14, 5 - 7)
    assert use(RIGHT, (1, 0)) == (1, 1) and use(RIGHT, (1, 1)) == (-1, 0)
    # Oliver's key: the knock (1, i) and its first beat on the right
    assert OLIVER == ((1, 1 - 2j), (1j, 1 - 1j)) and use(RIGHT, (1, 1j)) == (1 - 2j, 1 - 1j)
    assert turns(OLIVER, LEFT, RIGHT) and det(OLIVER) == -1 - 2j
    # the halves
    assert turns(PLAIN, LEFT, RIGHT) and turns(WITH_I, LEFT, RIGHT) and (det(PLAIN), det(WITH_I)) == (1, 2)
    assert mul(PLAIN, LEFT) == ((1, -1), (1, 0)) == mul(RIGHT, PLAIN)
    for t in range(-9, 10):
        s = mix(t, PLAIN, WITH_I)
        assert turns(s, LEFT, RIGHT) and det(s) == (1 - t) ** 2 + t ** 2 == 2 * t * t - 2 * t + 1 > 0
    assert 2 * 1j ** 2 - 2 * 1j + 1 == det(OLIVER)
    # every key: the columns w and its beat
    for a, b in product(range(-4, 5), repeat=2):
        s = tuple(zip((a, b), use(RIGHT, (a, b)), strict=True))
        assert turns(s, LEFT, RIGHT) and det(s) == (a - b) ** 2 + b * b and (det(s) != 0 or (a, b) == (0, 0))
    # halves that are both broken: one machine with 2 and 3, and the key with 1 and i
    d, p, q = ((2, 0), (0, 3)), ((1, 0), (0, 0)), ((0, 0), (0, 1))
    assert all(turns(s, d, d) for s in (p, q, mix(1j, p, q), mix(1, p, q))) and det(p) == 0 == det(q) and det(mix(1j, p, q)) == 1j
    assert all(det(mix(t, p, q)) == t for t in range(-5, 6))
    # arrows that keep their line abroad
    assert use(LEFT, (1, -1j)) == (1j, 1) == tuple(1j * c for c in (1, -1j)) and use(RIGHT, (1 + 1j, 1)) == tuple(1j * c for c in (1 + 1j, 1))
    # whole numbers: every key between FLIP and SWAP has an even determinant
    assert chi(FLIP) == (-1, 0, 1) == chi(SWAP) and turns(WHOLE, FLIP, SWAP) and det(WHOLE) == -2
    seen = 0
    for a, b, c, e in product(range(-3, 4), repeat=4):
        s = ((a, b), (c, e))
        if turns(s, FLIP, SWAP):
            seen += 1
            assert a == c and e == -b and det(s) == -2 * a * b
    assert seen == 49
    half = ((0.5, 0.5), (0.5, -0.5))
    assert mul(WHOLE, half) == ((1, 0), (0, 1)) and use(half, (1, 0)) == (0.5, 0.5)
    assert all((x + y) % 2 == 0 for x, y in (use(WHOLE, v) for v in product(range(-4, 5), repeat=2)))
    # think about it
    r = ((0, 2), (1, 0))
    assert chi(r) == (-2, 0, 1) and all(p * p != 2 * q * q for p in range(1, 500) for q in range(1, 400))
    assert turns(((2, 0), (0, 1)), ((0, 1), (2, 0)), r) and det(((2, 0), (0, 1))) == 2
    print('ok')
