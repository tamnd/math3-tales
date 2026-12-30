"""The numbers of A1 1.5: two aeroplanes, the path x + 2y = 7, the glass roof 2x + 3y + 6z = 6, the lamp."""
from math import hypot, isclose, sqrt

A, FLY_A = (0, 0, 9), (12, 5, 0)
B, FLY_B = (9, -26, 10), (5, 12, 0)
START, STEP, NORMAL = (1, 3), (2, -1), (1, 2)
ROOF, N, D, LAMP = ((3, 0, 0), (0, 2, 0), (0, 0, 1)), (2, 3, 6), 6, (1, 1, 1)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def at(p, v, t):
    return tuple(a + t * b for a, b in zip(p, v, strict=True))


def minus(u, v):
    return tuple(a - b for a, b in zip(u, v, strict=True))


def size(u):
    return sqrt(dot(u, u))


GAP = (dot(N, LAMP) - D) / size(N)
FOOT = at(LAMP, N, -GAP / size(N))

if __name__ == '__main__':
    assert hypot(*FLY_A) == hypot(*FLY_B) == 13
    assert [at(A, FLY_A, t) for t in range(5)] == [(0, 0, 9), (12, 5, 9), (24, 10, 9), (36, 15, 9), (48, 20, 9)]
    assert [at(B, FLY_B, t) for t in range(5)] == [(9, -26, 10), (14, -14, 10), (19, -2, 10), (24, 10, 10), (29, 22, 10)]
    near = min((size(minus(at(A, FLY_A, k / 1000), at(B, FLY_B, k / 1000))), k / 1000) for k in range(-9000, 9001))
    assert near[1] == 2.5 and 12 < near[0] < 12.1
    assert at(A, FLY_A, 2.5) == (30, 12.5, 9) and at(B, FLY_B, 2.5) == (21.5, 4, 10) and round(size((8.5, 8.5, -1)), 2) == 12.06
    assert (144 - 25, 108 + 130) == (119, 238) and 119 * 2 == 238
    # 12t = 9 + 5s and 5t = -26 + 12s have one solution, because 12 * 12 - 5 * 5 is not 0
    t, s = 2, 3
    assert 12 * t == 9 + 5 * s and 5 * t == -26 + 12 * s and 12 * 12 - 5 * 5 != 0
    assert at((24, 10, 9), (24, 10, 0), -1) == A
    assert all(dot(NORMAL, at(START, STEP, k)) == 7 for k in range(-9, 9)) and dot(NORMAL, STEP) == 0
    assert all(dot(N, p) == D for p in ROOF)
    assert minus(ROOF[1], ROOF[0]) == (-3, 2, 0) and minus(ROOF[2], ROOF[0]) == (-3, 0, 1)
    assert dot(N, (-3, 2, 0)) == dot(N, (-3, 0, 1)) == 0
    assert dot(N, LAMP) == 11 and size(N) == 7 and minus(LAMP, ROOF[0]) == (-2, 1, 1) and dot(N, (-2, 1, 1)) == 5
    assert round(GAP, 2) == .71 and isclose(dot(N, FOOT), D) and isclose(size(minus(LAMP, FOOT)), GAP)
    assert (4 + 6 + 12, 22 - 12, size((4, 6, 12))) == (22, 10, 14)
    assert at((1, 3, 1), (2, -1, 0), 3) == (7, 0, 1) and at((1, 3, 1), (2, -1, 0), 1) == (3, 2, 1)
    assert tuple(2 * a for a in (1, 2, 2)) == (2, 4, 4)
    print('ok')
