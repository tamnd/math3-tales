"""The numbers of T1 6.2: the windmills with p tiles, their two dances, and the walk from the cross."""
from math import isqrt


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def mills(p):
    """All (x, y, z), each at least 1, with x*x + 4*y*z == p. The middle has side x, a sail lies y along it and stands z out from it."""
    return [(x, y, q // y) for x in range(1, isqrt(p) + 1) if (p - x * x) % 4 == 0 for q in [(p - x * x) // 4] for y in range(1, q + 1) if q % y == 0]


def turn(m):
    x, y, z = m
    return x, z, y


def outline(m):
    """The other mill with the same outline."""
    x, y, z = m
    if x < y - z:
        return x + 2 * z, z, y - x - z
    if y - z < x < 2 * y:
        return 2 * y - x, y, x - y + z
    if x > 2 * y:
        return x - 2 * y, x - y + z, y
    raise ValueError(m)


def alone(p, dance):
    return [m for m in mills(p) if dance(m) == m]


def walk(p):
    """From the cross: turn, outline, turn, ... until a mill has no partner."""
    m, dance, way = (1, 1, (p - 1) // 4), turn, [(1, 1, (p - 1) // 4)]
    while dance(m) != m:
        m = dance(m)
        way.append(m)
        dance = outline if dance is turn else turn
    return way


def shape(m, mirror=False):
    """The unit cells of the mill, with the centre of the middle at (0, 0) in half cells."""
    x, y, z = m
    cells = {(2 * i + 1 - x, 2 * j + 1 - x) for i in range(x) for j in range(x)}
    for i in range(y):
        for j in range(z):
            a, b = 2 * i + 1 - x, 2 * j + 1 + x
            for _ in range(4):
                cells.add((a, b))
                a, b = b, -a
    return {(-a, b) for a, b in cells} if mirror else cells


COUNTS = [5, 13, 17, 29, 41, 21, 33, 11]

if __name__ == '__main__':
    assert mills(13) == [(1, 1, 3), (1, 3, 1), (3, 1, 1)] and len(mills(17)) == 5 and mills(11) == []
    assert walk(17) == [(1, 1, 4), (1, 4, 1), (3, 1, 2), (3, 2, 1), (1, 2, 2)]
    assert walk(21) == [(1, 1, 5), (1, 5, 1), (3, 1, 3), (3, 3, 1)] and len(mills(21)) == 4
    assert alone(21, turn) == [] and alone(21, outline) == [(1, 1, 5), (3, 3, 1)]
    assert outline((1, 3, 1)) == (3, 1, 1) and outline((3, 1, 1)) == (1, 3, 1)
    assert (3, 4, 2) in mills(41) and 3 * 3 + 4 * 8 == 41
    for p in filter(prime, range(5, 1200, 4)):
        all_mills = mills(p)
        for m in all_mills:
            assert outline(m) in all_mills and outline(outline(m)) == m and len(shape(m)) == p
            assert shape(outline(m)) == shape(m) or shape(outline(m), True) == shape(m)
        assert alone(p, outline) == [(1, 1, (p - 1) // 4)] and len(all_mills) % 2 == 1
        x, y, z = walk(p)[-1]
        assert y == z and x * x + (2 * y) ** 2 == p and alone(p, turn) == [(x, y, z)]
    print([(n, len(mills(n)), len(alone(n, outline)), len(alone(n, turn))) for n in COUNTS])
    print(walk(29), walk(41), max((len(walk(p)), p) for p in filter(prime, range(5, 1200, 4))))
    print('ok')
