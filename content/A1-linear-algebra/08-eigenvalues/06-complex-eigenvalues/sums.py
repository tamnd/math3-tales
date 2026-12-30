"""Numbers of A1 8.6: a gate that turns, two arrows that change places, three spirals and a swing."""
from math import atan2, degrees, hypot, isclose, sqrt

GATE = ((0, -1), (1, 0))
OUT = ((1, -1), (1, 1))
ROUND = ((.8, -.6), (.6, .8))
IN = ((.6, -.6), (.6, .6))
LEAN = ((1, -2), (1, -1))
SWING = ((0, .95), (-.95, 0))


def go(m, v):
    return tuple(sum(a * b for a, b in zip(r, v, strict=True)) for r in m)


def path(m, v, k):
    out = [v]
    for _ in range(k):
        out.append(go(m, out[-1]))
    return out


def roots(m):
    """The two eigenvalues of a machine with two rows, the one with +i first."""
    half, det = (m[0][0] + m[1][1]) / 2, m[0][0] * m[1][1] - m[0][1] * m[1][0]
    d = half * half - det
    r = sqrt(abs(d))
    return (half + r, half - r) if d >= 0 else (complex(half, r), complex(half, -r))


if __name__ == '__main__':
    assert roots(GATE) == (1j, -1j) and [1j ** k for k in range(5)] == [1, 1j, -1, -1j, 1]
    assert path(GATE, (0, 1), 4) == [(0, 1), (-1, 0), (0, -1), (1, 0), (0, 1)]
    for m in (GATE, OUT, ROUND, IN):  # all these have the arrows (1, -i) and (1, i)
        z = roots(m)[0]
        assert all(abs(a - z * b) < 1e-12 for a, b in zip(go(m, (1, -1j)), (1, -1j), strict=True))
        assert all(abs(a - z.conjugate() * b) < 1e-12 for a, b in zip(go(m, (1, 1j)), (1, 1j), strict=True))
    p, q = (1, 0), (0, -1)
    assert go(GATE, p) == (0, 1) and go(GATE, q) == p
    facts = [(m, round(abs(roots(m)[0]), 3), round(degrees(atan2(roots(m)[0].imag, roots(m)[0].real)), 1)) for m in (OUT, ROUND, IN)]
    assert [f[1:] for f in facts] == [(1.414, 45.0), (1.0, 36.9), (.849, 45.0)]
    assert [round(hypot(*path(m, (1, 0), 8)[-1]), 2) for m in (OUT, ROUND, IN)] == [16, 1, .27]
    assert (3 + 2j) * 1j == -2 + 3j and (1 + 1j) * (1 + 1j) == 2j
    assert path(LEAN, (1, 0), 4) == [(1, 0), (1, 1), (-1, 0), (-1, -1), (1, 0)] and roots(LEAN) == (1j, -1j)
    assert go(LEAN, (2, 1)) == (0, 1) and go(LEAN, (0, 1)) == (-2, -1) and go(LEAN, (2, 1 - 1j)) == (2j, 1 + 1j)
    assert [.5j - .5j, .5j * -1j - .5j * 1j] == [0, 1]
    assert all(isclose(x * x - 2 * x * y + 2 * y * y, 1) for x, y in path(LEAN, (1, 0), 4))
    assert abs(roots(SWING)[0] - .95j) < 1e-12 and round(.95 ** 4, 2) == .81 and .95 ** 13 > .5 > .95 ** 14
    space = ((0, -1, 0), (1, 0, 0), (0, 0, 1))
    assert go(space, (0, 0, 1)) == (0, 0, 1)
    # questions
    m = ((3, -2), (4, -1))
    assert roots(m) == (1 + 2j, 1 - 2j) and round(abs(roots(m)[0]), 2) == 2.24
    print('ok')
