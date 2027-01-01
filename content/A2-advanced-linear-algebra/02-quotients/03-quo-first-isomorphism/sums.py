"""The numbers of A2 2.3: loads of coal and their dial, dials that can read a line, and seven lamps with one mistake."""
from itertools import product

LOADS = [(3, 0), (2, 1), (0, 3)]
KERNEL = (1, -1)
WORD, WRONG = (1, 1, 1, 0, 0, 0, 0), 5


def dial(v):
    return v[0] + v[1]


def heat(v):
    return 2 * v[0] + 2 * v[1]


def hard(v):
    return v[0]


def minus(p, q):
    return tuple(a - b for a, b in zip(p, q, strict=True))


def pairs(v):
    return (v[0] + v[1], v[1] + v[2])


def digits(n):
    return (n >> 2 & 1, n >> 1 & 1, n & 1)


def check(word):
    """The sum of the numbers of the lit lamps, digit by digit with 1 + 1 = 0."""
    return tuple(sum(digits(k)[j] for k, lamp in enumerate(word, 1) if lamp) % 2 for j in range(3))


def flip(word, k):
    return tuple(1 - a if j == k else a for j, a in enumerate(word, 1))


if __name__ == '__main__':
    assert [dial(v) for v in LOADS] == [3, 3, 3] and dial(KERNEL) == 0
    grid = list(product(range(-5, 6), repeat=2))
    for u, v in product(grid, repeat=2):
        d = minus(u, v)
        assert (dial(u) == dial(v)) == (d == (d[0], -d[0]))   # one reading exactly when the difference is a multiple of (1, -1)
    # which dials can read a line x + y = c
    assert [heat(v) for v in LOADS] == [6, 6, 6] and heat(KERNEL) == 0
    assert [hard(v) for v in LOADS] == [3, 2, 0] and hard(KERNEL) == 1
    # both axes meet each line once: (c, 0) and (0, c)
    for c in range(-5, 6):
        assert dial((c, 0)) == dial((0, c)) == c
        assert [v for v in grid if dial(v) == c and v[1] == 0] == [(c, 0)] and [v for v in grid if dial(v) == c and v[0] == 0] == [(0, c)]
    # three sorts of coal: W = multiples of (1, -1, 0) is smaller than the kernel of x + y + z
    assert sum((1, -1, 0)) == 0 == sum((0, 1, -1)) and (0, 1, -1)[2] != 0
    # seven lamps
    assert digits(5) == (1, 0, 1) and digits(1) == (0, 0, 1) and digits(2) == (0, 1, 0) and digits(3) == (0, 1, 1)
    assert check(WORD) == (0, 0, 0) and flip(WORD, WRONG) == (1, 1, 1, 0, 1, 0, 0) and check(flip(WORD, WRONG)) == digits(WRONG)
    words = list(product((0, 1), repeat=7))
    good = [w for w in words if check(w) == (0, 0, 0)]
    assert len(words) == 128 and len(good) == 16 and 16 * 8 == 128
    classes = {}
    for w in words:
        classes.setdefault(check(w), []).append(w)
    assert len(classes) == 8 and all(len(c) == 16 for c in classes.values())
    for m in good:   # each message, each single mistake: the check names the lamp
        for k in range(1, 8):
            assert check(flip(m, k)) == digits(k)
    assert len({check(tuple(w[k] if k in (0, 1, 3) else 0 for k in range(7))) for w in words}) == 8   # lamps 1, 2, 4 make each sum
    for j, k in product(range(1, 8), repeat=2):   # two mistakes name a third lamp
        if j != k:
            assert check(flip(flip(WORD, j), k)) in {digits(n) for n in range(1, 8) if n not in (j, k)}
    assert check(flip(flip(WORD, 1), 2)) == digits(3)
    # questions
    assert check((1, 0, 0, 1, 1, 1, 0)) == digits(6) and check(flip((1, 0, 0, 1, 1, 1, 0), 6)) == (0, 0, 0)
    assert flip((1, 0, 0, 1, 1, 1, 0), 6) == (1, 0, 0, 1, 1, 0, 0)
    for a, b in grid:   # T(x, y, z) = (x + y, y + z) reaches each pair, and it is zero on the multiples of (1, -1, 1)
        assert pairs((a - b, b, 0)) == (a, b) and pairs((a, -a, a)) == (0, 0)
    print('ok')
