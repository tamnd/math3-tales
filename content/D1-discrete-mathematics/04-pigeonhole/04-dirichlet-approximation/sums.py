"""The numbers of D1 4.4: a lamp that turns pi times between two flashes, and the fractions near pi."""
from fractions import Fraction
from math import floor, pi, sqrt

STEP = pi % 1 * 360                      # degrees that are left after the full turns
FLASH = [k * STEP % 360 for k in range(10)]
PIECE = [floor(d / 40) for d in FLASH]
NEAR = [(3, 1), (9, 3), (22, 7), (333, 106), (355, 113)]


def gaps(angles):
    a = sorted(angles)
    return [(b - x, x, b) for x, b in zip(a, [*a[1:], a[0] + 360], strict=True)]


def good(alpha, most):
    """The fractions in lowest terms with a bottom up to most and an error below 1 / q^2."""
    pairs = [(p, q) for q in range(1, most + 1) for p in (floor(alpha * q), floor(alpha * q) + 1)]
    return sorted({Fraction(p, q) for p, q in pairs if abs(alpha - Fraction(p, q)) < Fraction(1, q * q)})


if __name__ == '__main__':
    assert round(STEP, 3) == 50.973 and round(pi % 1, 4) == .1416
    assert [round(d, 1) for d in FLASH] == [0, 51.0, 101.9, 152.9, 203.9, 254.9, 305.8, 356.8, 47.8, 98.8]
    assert [round(k * 50.973 % 360, 1) for k in range(10)] == [round(d, 1) for d in FLASH]
    assert [(i, j) for j in range(10) for i in range(j) if PIECE[i] == PIECE[j]] == [(1, 8), (2, 9)] and PIECE[1] == 1 and PIECE[2] == 2
    assert round(FLASH[1] - FLASH[8], 1) == round(360 - FLASH[7], 1) == round(FLASH[2] - FLASH[9], 1) == 3.2
    # nearer than 5 degrees: 72 pieces and 73 flashes, for each angle in steps of a tenth of a degree
    assert 72 * 5 == 360
    for tenth in range(1, 3600):
        assert any(min(k * tenth % 3600, -k * tenth % 3600) <= 50 for k in range(1, 73))
        assert any(min(k * tenth % 3600, -k * tenth % 3600) <= 360 for k in range(1, 10))
    assert abs(sum(g for g, _, _ in gaps(FLASH)) - 360) < 1e-9 and min(gaps(FLASH))[0] < 36
    # the fractions
    assert round(7 * pi, 4) == 21.9911 and round(22 - 7 * pi, 4) == .0089 and round(22 / 7 - pi, 5) == .00126
    assert round((22 - 7 * pi) * 360, 1) == 3.2 and round(1 / 14, 3) == .071 and 50 < (1 / 14) / (22 / 7 - pi) < 60
    assert [round(1 / (2 * q), 4) for _, q in NEAR] == [.5, .1667, .0714, .0047, .0044]
    assert [round(1 / q ** 2, 6) for _, q in NEAR] == [1, .111111, .020408, .000089, .000078]
    assert [round(abs(pi - p / q), 7) for p, q in NEAR] == [.1415927, .1415927, .0012645, .0000832, .0000003]
    assert [abs(pi - p / q) < 1 / q ** 2 for p, q in NEAR] == [True, False, True, True, True] and round(3 * pi) == 9
    assert round(abs(113 * pi - 355) * 360, 3) == .011
    assert all(abs(pi - round(q * pi) / q) > abs(pi - 355 / 113) for q in range(1, 113))
    # Dirichlet for some numbers and all n up to 200
    for x in (pi, sqrt(2), .375, (1 + sqrt(5)) / 2):
        for n in range(1, 201):
            assert min(abs(q * x - round(q * x)) for q in range(1, n + 1)) <= 1 / (n + 1) + 1e-12
    # a lamp with three eighths of a turn comes back after eight flashes, and has only finitely many such fractions
    x = Fraction(3, 8)
    assert [k * 135 % 360 for k in range(9)] == [0, 135, 270, 45, 180, 315, 90, 225, 0]
    assert max(f.denominator for f in good(x, 400)) == 8 and all(f == x or f.denominator < 8 for f in good(x, 400))
    # the questions: the square root of two with five flashes; a tenth of a turn
    parts = [round(k * sqrt(2) % 1, 2) for k in range(6)]
    assert parts == [0, .41, .83, .24, .66, .07] and round(7 - 5 * sqrt(2), 2) == -.07 and abs(sqrt(2) - 1.4) < 1 / 25
    assert min(min(k % 10, 10 - k % 10) for k in range(1, 10)) == 1
    assert round(7 * pi, 5) == 21.99115 and round(.00885 / 7, 5) == .00126 and round(.00885 * 360, 1) == 3.2
    print('ok')
