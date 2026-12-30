"""The sums of the workshop of T1 7: cut sheets, a wheel for the moon, bracelets of roots, and the puzzles."""
from fractions import Fraction
from math import isqrt, sqrt

YEAR, MOON = 365.2422, 29.53059
SHEET = (297, 210)


def tower(p, q):
    """The floors of p/q, found by cutting squares."""
    floors = []
    while q:
        floors.append(p // q)
        p, q = q, p % q
    return floors


def value(floors):
    x = Fraction(floors[-1])
    for a in floors[-2::-1]:
        x = a + 1 / x
    return x


def convergents(floors):
    return [value(floors[:n + 1]) for n in range(len(floors))]


def bracelet(d):
    """The roof of the root of d, and one row (P, Q, a) for each floor of the pattern."""
    roof, rows = isqrt(d), []
    p, q, a = 0, 1, roof
    while a != 2 * roof or not rows:
        p = a * q - p
        q = (d - p * p) // q
        a = (roof + p) // q
        rows.append((p, q, a))
    return roof, rows


def beads(d):
    return [a for _, _, a in bracelet(d)[1]]


def wheel(q):
    """Pins and error in days after one turn of a wheel with q teeth."""
    p = round(q * (YEAR / MOON - 12))
    return p, q * YEAR - (12 * q + p) * MOON


if __name__ == '__main__':
    # first experiment
    assert tower(*SHEET) == [1, 2, 2, 2, 2, 2] and Fraction(*SHEET) == Fraction(99, 70)
    rests, (a, b) = [], SHEET
    while b:
        a, b = b, a % b
        rests.append(a)
    assert rests == [210, 87, 36, 15, 6, 3]
    assert abs(1 / (sqrt(2) - 1) - (1 + sqrt(2))) < 1e-12 and abs(1 - 2 * (sqrt(2) - 1) - (sqrt(2) - 1) ** 2) < 1e-12
    assert round(sqrt(2) - 1, 2) == 0.41 and round(1 / (sqrt(2) - 1), 2) == 2.41
    assert tower(22, 17) == [1, 3, 2, 2]
    # second experiment
    print([(q, wheel(q)[0], round(wheel(q)[1], 2)) for q in (1, 2, 3, 5, 8, 11, 19, 27, 30, 38, 57)])
    best = min(range(1, 61), key=lambda q: abs(wheel(q)[1]))
    assert best == 19 and wheel(19)[0] == 7
    tries = [(3, 2), (3, 5), (3, 8), (11, 8), (11, 19), (30, 19)]
    assert all(wheel(a)[0] + wheel(b)[0] == wheel(a + b)[0] and wheel(a)[1] > 0 > wheel(b)[1] for a, b in tries)
    assert [round(wheel(a + b)[1], 2) for a, b in tries] == [-4.69, -1.59, 1.5, -0.09, 1.42, 1.33]
    # after 19 turns of wheel q and q turns of wheel 19: the same number of moons, or at least one moon apart
    assert 60 * abs(wheel(19)[1]) < 6 and (MOON - 6) / 19 > 1
    assert [q for q in range(1, 61) if 19 * wheel(q)[0] == 7 * q] == [19, 38, 57]
    record, least = [], 99
    for q in range(1, 1000):
        if abs(wheel(q)[1]) < least:
            least = abs(wheel(q)[1])
            record.append(q)
    print('records', record, [round(24 * wheel(q)[1], 2) for q in record])
    # third experiment
    for d in (2, 3, 7, 13, 17, 19, 23, 31, 37, 41, 46, 48, 60, 61, 62, 63, 94):
        row = beads(d)
        assert row[-1] == 2 * isqrt(d) and row[:-1] == row[:-1][::-1]
        print(d, isqrt(d), len(row), row)
    print(bracelet(19))
    # puzzles
    assert value([2, 3, 4, 2]) == Fraction(67, 29) and value([2, 4, 3, 2]) == Fraction(67, 30)
    assert tower(31, 22) == [1, 2, 2, 4] and convergents([1, 2, 2, 4])[2] == Fraction(7, 5) and 5 * 31 - 7 * 22 == 1
    print(convergents([1, 2, 1, 90, 3]))
    assert all(not (2 * q < 5 * p and 8 * p < 3 * q) for q in range(1, 13) for p in range(q))
    assert Fraction(3, 8) < Fraction(5, 13) < Fraction(2, 5)
    # the next door: the bracelet of 61 without its last bead
    assert beads(61) == [1, 4, 3, 1, 2, 2, 1, 3, 4, 1, 14]
    p = convergents([7, 1, 4, 3, 1, 2, 2, 1, 3, 4, 1])[-1]
    assert (p.numerator, p.denominator) == (29718, 3805) and 29718 ** 2 - 61 * 3805 ** 2 == -1
    assert 3 * 3 == 2 * 2 * 2 + 1
    assert not any(isqrt(61 * n * n + 1) ** 2 == 61 * n * n + 1 for n in range(1, 10 ** 5))
    print('ok')
