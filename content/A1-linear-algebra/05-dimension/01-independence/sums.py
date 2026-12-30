"""The numbers of A1 5.1: the keys of the box, the round trips of the pin, and the test by elimination."""
from fractions import Fraction as F

# The keys of the customer. One turn pushes the pin by this arrow.
U, V, W = (1, 0), (0, 1), (1, 1)
# Edmund's three keys, of which one cannot be replaced
A, B, C = (1, 0), (2, 0), (0, 1)
# two slanted keys, and a third key
P, Q, R = (2, 1), (1, 2), (4, 5)
# three keys with three numbers each. A tooth of the third key is filed, and all is different
D1, D2, D3, D4 = (1, 2, 1), (2, 1, 3), (4, 5, 5), (4, 5, 6)
# Edmund's account book: price, postage, total
BOOK = [(10, 2, 12), (7, 3, 10), (15, 2, 17)]


def mix(weights, keys):
    return tuple(sum(c * k[i] for c, k in zip(weights, keys, strict=True)) for i in range(len(keys[0])))


def steps(keys):
    """Elimination with the keys as columns: the table at the start, after the first column, and at the end."""
    m = [[F(k[i]) for k in keys] for i in range(3)]
    out = [[r[:] for r in m]]
    for i in (1, 2):
        c = m[i][0] / m[0][0]
        m[i] = [a - c * b for a, b in zip(m[i], m[0], strict=True)]
    out.append([r[:] for r in m])
    c = m[2][1] / m[1][1]
    m[2] = [a - c * b for a, b in zip(m[2], m[1], strict=True)]
    out.append([r[:] for r in m])
    return out


if __name__ == '__main__':
    # the third key does nothing new, and each of the three can be replaced by the other two
    assert mix((1, 1), (U, V)) == W and mix((1, -1), (W, V)) == U and mix((1, -1), (W, U)) == V
    assert mix((2, 1, 3), (U, V, W)) == mix((5, 4), (U, V)) == (5, 4)
    assert mix((1, 1, -1), (U, V, W)) == (0, 0)
    # east, twice east and north: the round trip has weight 0 on north
    assert mix((2, -1, 0), (A, B, C)) == (0, 0)
    # each round trip c1 A + c2 B + c3 C = 0 has c3 = 0, because C alone moves the pin north
    assert A[1] == B[1] == 0 and C[1] == 1
    # the slanted keys: no round trip, and they reach each place (x, y)
    assert P[0] * Q[1] - P[1] * Q[0] == 3 and P[0] * Q[0] + P[1] * Q[1] == 4  # not 0, so there is no right angle
    for x in range(-6, 7):
        for y in range(-6, 7):
            assert mix((F(2 * x - y, 3), F(2 * y - x, 3)), (P, Q)) == (x, y)
    assert mix((1, 2), (P, Q)) == R and mix((1, 2, -1), (P, Q, R)) == (0, 0)
    # the test by elimination
    s, t = steps((D1, D2, D3)), steps((D1, D2, D4))
    assert s[0] == [[1, 2, 4], [2, 1, 5], [1, 3, 5]] and s[1] == [[1, 2, 4], [0, -3, -3], [0, 1, 1]] and s[2][2] == [0, 0, 0]
    assert mix((2, 1), (D1, D2)) == D3 and mix((2, 1, -1), (D1, D2, D3)) == (0, 0, 0)
    assert t[1] == [[1, 2, 4], [0, -3, -3], [0, 1, 2]] and t[2][2] == [0, 0, 1]
    # the account book: price + postage = total
    assert all(p + q == s for p, q, s in BOOK)
    # polynomials as lists 1, x, x^2: (1 + x)^2 = (1 + x) + (x + x^2)
    assert mix((1, 1), ((1, 1, 0), (0, 1, 1))) == (1, 2, 1)
    print('ok')
