"""The numbers of N1 1.5: a garden with the area 2, the two repairs of the fence, and the halving."""
from fractions import Fraction as F

ROOT = 2 ** .5


def left_over(side):
    """Turf for the goat in square metres; the side is in units of 10 metres."""
    return (2 - F(side) ** 2) * 100


def wider(s):
    """A fifth of what is left over: still too short, but longer."""
    return s + (2 - s * s) / 5


def shorter(s):
    """A quarter of what is missing: still too long, but shorter."""
    return s - (s * s - 2) / 4


def halving(x, a, b, steps, power=2):
    rows = [(a, b)]
    for _ in range(steps):
        m = (a + b) / 2
        a, b = (m, b) if m ** power < x else (a, m)
        rows.append((a, b))
    return rows


if __name__ == '__main__':
    assert [left_over(q) for q in ('1.4', '1.41', '1.414')] == [4, F('1.19'), F('0.0604')]
    assert left_over('1.4142') == F('0.003836')  # about 38 square centimetres
    s = F('1.4')
    assert wider(s) == F('1.408') and wider(s) ** 2 == F('1.982464') and 2 * s * F('.008') + F('.008') ** 2 == F('.022464')
    s = F('1.5')
    assert shorter(s) == F('1.4375') and shorter(s) ** 2 == F('2.06640625')
    for n in range(100, 200):
        s = F(n, 100)
        if s * s < 2:
            assert wider(s) > s and wider(s) ** 2 < 2
        else:
            assert shorter(s) < s and shorter(s) ** 2 > 2
    rows = halving(2, F(1), F(2), 20)
    assert rows[1] == (1, F(3, 2)) and rows[2] == (F(5, 4), F(3, 2)) and rows[3] == (F(11, 8), F(3, 2))
    assert rows[4] == (F(11, 8), F(23, 16)) and rows[5] == (F(45, 32), F(23, 16)) and rows[6] == (F(45, 32), F(91, 64)) and rows[7] == (F(181, 128), F(91, 64))
    assert float(rows[7][0]) == 1.4140625 and float(rows[7][1]) == 1.421875
    assert F(1, 2 ** 10) * 10 < F(1, 100) and F(1, 2 ** 20) < F(1, 10 ** 6) < F(1, 2 ** 19)
    assert halving(3, F(1), F(2), 2)[-1] == (F(3, 2), F(7, 4))
    assert F('1.25') ** 3 < 2 < F('1.26') ** 3 and F('1.26') ** 3 == F('2.000376')
    assert abs(1.0594630943592953 ** 12 - 2) < 1e-12
    # the box: a nineteenth of the rest is not too much, a twelfth of what is missing is not too much
    for n in range(100, 201):
        c = F(n, 100)
        if c ** 3 < 2:
            assert (c + (2 - c ** 3) / 19) ** 3 < 2
        else:
            assert (c - (c ** 3 - 2) / 12) ** 3 > 2
    print(100 / 2 ** 10, float(rows[10][0]), float(rows[10][1]))
    print('ok')
