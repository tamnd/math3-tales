"""The numbers of A2 5.1. A recipe is the list of its coefficients, the constant first."""
from fractions import Fraction


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def plus(a, b, k=1, hours=None):
    """a + k b, over the fractions or on a clock."""
    size = max(len(a), len(b))
    out = [(a[i] if i < len(a) else 0) + k * (b[i] if i < len(b) else 0) for i in range(size)]
    return trim(v % hours for v in out) if hours else trim(out)


def times(a, b, hours=None):
    out = [0] * max(len(a) + len(b) - 1, 0)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[i + j] += u * v
    return trim(v % hours for v in out) if hours else trim(out)


def divide(a, b):
    """Quotient and remainder over the fractions."""
    q, r = [], trim(a)
    while len(r) >= len(b):
        k = Fraction(r[-1]) / b[-1]
        step = [0] * (len(r) - len(b)) + [k]
        q, r = plus(q, step), plus(r, times(step, b), -1)
    return q, r


def value(a, c, hours=None):
    out = 0
    for v in reversed(a):
        out = out * c + v
    return out % hours if hours else out


def common(a, b):
    while b:
        a, b = b, divide(a, b)[1]
    return [Fraction(v) / a[-1] for v in a]


CUBE, SQUARE = [-1, 0, 0, 1], [-1, 0, 1]
SHARED = common(CUBE, SQUARE)
FIRST, SECOND = divide(CUBE, SQUARE), divide(SQUARE, [-1, 1])
AT_TWO, AT_ONE = value(CUBE, 2), value(CUBE, 1)
SILENT_CARD = [value([0, 1, 1], c, 2) for c in range(2)]  # x^2 + x on the clock with two hours
SQUARES = [c * c % 5 for c in range(5)]
PLUS_ONE = [value([1, 0, 1], c, 5) for c in range(5)]     # x^2 + 1 on the clock with five hours
ROOTS = [c for c in range(5) if PLUS_ONE[c] == 0]
DOUBLE = times([1, 0, 1], [1, 0, 1])                      # (x^2 + 1)^2
FOURTH = [c for c in range(5) if value([-1, 0, 0, 0, 1], c, 5) == 0]

if __name__ == '__main__':
    assert divide([17], [5]) == ([Fraction(17, 5)], []) and 17 == 3 * 5 + 2
    assert FIRST == ([0, 1], [-1, 1]) and SECOND == ([1, 1], [])
    for a, b, (q, r) in ((CUBE, SQUARE, FIRST), (SQUARE, [-1, 1], SECOND)):
        assert plus(times(q, b), r) == a
    assert SHARED == [-1, 1] and plus(CUBE, times([0, 1], SQUARE), -1) == [-1, 1]
    assert times([1, 1, 1], [-1, 1]) == CUBE and common([1, 1, 1], [1, 1]) == [1]
    assert AT_TWO == 7 and divide(CUBE, [-2, 1]) == ([4, 2, 1], [7]) and AT_ONE == 0
    assert SILENT_CARD == [0, 0] and times([0, 1], [1, 1], 2) == [0, 1, 1]
    assert SQUARES == [0, 1, 4, 4, 1] and PLUS_ONE == [1, 2, 0, 0, 2] and ROOTS == [2, 3]
    assert times([3, 1], [2, 1], 5) == [1, 0, 1] and times([1, 1], [1, 1], 2) == [1, 0, 1]
    assert times([3, 1], [2, 1]) == [6, 5, 1]
    assert DOUBLE == [1, 0, 2, 0, 1] and min(value(DOUBLE, Fraction(k, 7)) for k in range(-30, 31)) == 1
    assert times(times([-1, 1], [1, 1]), [1, 0, 1]) == [-1, 0, 0, 0, 1]
    assert FOURTH == [1, 2, 3, 4]
    # the questions
    assert divide([2, 1, 0, -3, 0, 1], SQUARE) == ([0, -2, 0, 1], [2, -1])
    assert [value([1, 1, 0, 1], c, 2) for c in range(2)] == [1, 1]
    two = [times([a, 1], [b, c, 1], 2) for a in range(2) for b in range(2) for c in range(2)]
    assert [1, 1, 0, 1] not in two
    print('ok')
