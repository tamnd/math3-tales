"""The numbers of A2 14.4. A wall answers a push with A times the push, and nobody sees A."""
from fractions import Fraction as F
from math import sqrt


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def knocks(dials, b, k):
    """b, Ab, A^2 b, ... for a wall whose dials do not disturb each other."""
    out = [b]
    for _ in range(k):
        out.append([d * v for d, v in zip(dials, out[-1], strict=True)])
    return out


WALL = (1, 2, 3)
ANSWERS = knocks(WALL, [1, 1, 1], 10)
DEAF = knocks(WALL, [1, 1, 0], 2)


def lanczos(dials, b, steps):
    """The diagonal and the numbers beside it of the small plate. Each new arrow is made orthogonal to all earlier ones."""
    size = sqrt(dot(b, b))
    basis, alpha, beta = [[v / size for v in b]], [], []
    for _ in range(steps):
        w = [d * v for d, v in zip(dials, basis[-1], strict=True)]
        alpha.append(dot(w, basis[-1]))
        for _ in range(2):
            for q in basis:
                c = dot(w, q)
                w = [x - c * y for x, y in zip(w, q, strict=True)]
        size = sqrt(dot(w, w))
        if size < 1e-12:
            break
        beta.append(size)
        basis.append([v / size for v in w])
    return alpha, beta[:len(alpha) - 1], basis


def values(alpha, beta):
    """The eigenvalues of the small plate, by counting how many lie below x and halving."""
    k = len(alpha)

    def below(x):
        count, d = 0, 1.0
        for j in range(k):
            d = alpha[j] - x - (beta[j - 1] ** 2 / d if j else 0)
            d = d or 1e-300
            count += d < 0
        return count
    reach = max(map(abs, alpha)) + 2 * max([0, *beta]) + 1
    out = []
    for i in range(k):
        lo, hi = -reach, reach
        for _ in range(80):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if below(mid) > i else (mid, hi)
        out.append(hi)
    return out


SMALL = lanczos(WALL, [1, 1, 1], 3)
RITZ_SMALL = [values(SMALL[0][:k], SMALL[1][:k - 1]) for k in (1, 2, 3)]
LONG = [2 * i / 99 for i in range(100)] + [2.5, 3.0]
BIG = lanczos(LONG, [1.0] * 102, 20)
RITZ = [values(BIG[0][:k], BIG[1][:k - 1]) for k in range(1, 21)]


def conjugate(A, b):
    """Conjugate gradients, exact."""
    x, r, p, out = [F(0)] * len(b), list(map(F, b)), list(map(F, b)), []
    while any(r):
        Ap = [dot(row, p) for row in A]
        a = dot(r, r) / dot(p, Ap)
        x = [u + a * v for u, v in zip(x, p, strict=True)]
        new = [u - a * v for u, v in zip(r, Ap, strict=True)]
        g = dot(new, new) / dot(r, r)
        p, r = [u + g * v for u, v in zip(new, p, strict=True)], new
        out.append(x)
    return out


BOWL = [[4, 1], [1, 3]]
STEPS = conjugate(BOWL, [1, 2])

if __name__ == '__main__':
    b0, b1, b2, b3 = ANSWERS[:4]
    assert b3 == [6 * z - 11 * y + 6 * x for x, y, z in zip(b0, b1, b2, strict=True)] == [1, 8, 27]
    assert all(t ** 3 - 6 * t ** 2 + 11 * t - 6 == 0 for t in WALL)
    assert DEAF[2] == [3 * y - 2 * x for x, y in zip(*DEAF[:2], strict=True)]
    assert ANSWERS[10] == [1, 1024, 59049] and ANSWERS[9] == [1, 512, 19683]
    assert [[f'{v / max(a):.5f}' for v in a[:2]] for a in ANSWERS[9:]] == [['0.00005', '0.02601'], ['0.00002', '0.01734']]
    assert all(abs(x - y) < 1e-12 for x, y in zip(SMALL[0] + SMALL[1], [2, 2, 2, sqrt(2 / 3), sqrt(1 / 3)], strict=True))
    by_hand = [-1 / sqrt(2), 0, 1 / sqrt(2), 1 / sqrt(6), -2 / sqrt(6), 1 / sqrt(6)]
    assert all(abs(x - y) < 1e-12 for x, y in zip(SMALL[2][1] + SMALL[2][2], by_hand, strict=True))
    assert [[f'{v:.3f}' for v in r] for r in RITZ_SMALL] == [['2.000'], ['1.184', '2.816'], ['1.000', '2.000', '3.000']]
    table = {2: (1.758, .491), 4: (2.873, 1.707), 6: (2.989, 2.227), 8: (2.9999, 2.490), 10: (2.999999, 2.4998)}
    assert all(abs(RITZ[k - 1][-1] - a) < 5.1e-4 and abs(RITZ[k - 1][-2] - b) < 5.1e-4 for k, (a, b) in table.items())
    assert 3 - RITZ[9][-1] < 1e-6 and 3 - RITZ[7][-1] < 1.5e-4 and 2.5 - RITZ[9][-2] < 2.5e-4
    assert STEPS == [[F(1, 4), F(1, 2)], [F(1, 11), F(7, 11)]]
    b, Ab = [1, 2], [dot(row, [1, 2]) for row in BOWL]
    assert (dot(b, Ab), dot(b, b)) == (20, 5)
    # one number each second: years for a million times a million
    assert 31000 < 10 ** 12 / (365.25 * 86400) < 32000
