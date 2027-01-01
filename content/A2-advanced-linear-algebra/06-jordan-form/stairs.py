"""What the tales of this chapter share: exact sums with small matrices, and the drawing of a stair.

A matrix is a tuple of rows, and its entries are whole numbers or fractions. The rank is found by elimination with fractions, never with decimals.
In the pictures a stair goes up to the right. Step 1 is the lowest one and stands on the left. A beat moves everything one step to the left and down.
"""
from fractions import Fraction as F
from math import hypot

from sheet import BLUE, GREY, INK, ORANGE

WOOD, DARK = '#e3cfa8', '#5a4632'


def mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))


def at(a, v):
    """The image of the vector v."""
    return tuple(sum(p * q for p, q in zip(row, v, strict=True)) for row in a)


def one(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def less(a, c):
    """The matrix a minus c times the identity."""
    return tuple(tuple(v - c * (i == j) for j, v in enumerate(row)) for i, row in enumerate(a))


def power(a, k):
    out = one(len(a))
    for _ in range(k):
        out = mul(a, out)
    return out


def rank(a):
    rows, r = [[F(v) for v in row] for row in a], 0
    for c in range(len(rows[0])):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(r + 1, len(rows)):
            q = rows[i][c] / rows[r][c]
            rows[i] = [u - q * v for u, v in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def ranks(a, beats):
    """The ranks of the powers of a, from the power 0 to the power beats."""
    return [rank(power(a, k)) for k in range(beats + 1)]


def block(k, number=0):
    """One Jordan block, with the ones above the main diagonal."""
    return tuple(tuple(number if i == j else int(j == i + 1) for j in range(k)) for i in range(k))


def beside(*blocks):
    """The blocks along the main diagonal, and 0 everywhere else."""
    n, out, k = sum(len(b) for b in blocks), [], 0
    for b in blocks:
        out += [(0,) * k + tuple(row) + (0,) * (n - k - len(b)) for row in b]
        k += len(b)
    return tuple(out)


def columns(*vectors):
    return tuple(zip(*vectors, strict=True))


def left(sizes, beats):
    """What is left of a set of stairs: a stair with s steps keeps s - k of them after k beats, and never fewer than 0."""
    return [sum(max(s - k, 0) for s in sizes) for k in range(beats + 1)]


def named(r):
    """The set of stairs from the list of the ranks, which must end with two equal numbers."""
    falls = [a - b for a, b in zip(r, r[1:], strict=False)]
    return [k for k in range(len(falls), 0, -1) for _ in range(falls[k - 1] - (falls[k] if k < len(falls) else 0))]


def parts(n, most=None):
    """All ways to cut n steps into stairs, the longest stair first."""
    if n == 0:
        return [()]
    return [(k, *rest) for k in range(min(n, most or n), 0, -1) for rest in parts(n - k, k)]


# ---- drawing
def stair(s, x, y, k, w=46, h=26, balls=None, colour=ORANGE, fill=WOOD, names=None, r=11):
    """One stair with k steps. (x, y) is its lower left corner. balls[j] is the word in the ball on step j + 1, or None for an empty step."""
    top = [(x, y)]
    for j in range(k):
        top += [(x + j * w, y - (j + 1) * h), (x + (j + 1) * w, y - (j + 1) * h)]
    s.poly([*top, (x + k * w, y)], fill=fill, stroke=DARK, width=2)
    for j, word in enumerate(balls or ()):
        if word is not None:
            s.dot(x + (j + .5) * w, y - (j + 1) * h - r - 1, colour, r, word if word != '' else None)
    for j, word in enumerate(names or ()):
        s.text(x + (j + .5) * w, y - (j + 1) * h + 18, word, size=14)


def dots(s, x, y, sizes, gap=30, r=9, gone=0, colour=BLUE):
    """The dot diagram: one column for each stair, step 1 in the first row. The first rows that are gone after some beats are empty rings."""
    for i, size in enumerate(sizes):
        for j in range(size):
            if j < gone:
                s.ring(x + i * gap, y + j * gap, r - 1, colour=GREY, dash='')
            else:
                s.dot(x + i * gap, y + j * gap, colour, r)


def bend(s, x1, y1, cx, cy, x2, y2, colour=INK, width=2, dash=''):
    """A curved arrow from (x1, y1) to (x2, y2). The curve is drawn towards the point (cx, cy)."""
    long = hypot(x2 - cx, y2 - cy) or 1
    ux, uy = (x2 - cx) / long, (y2 - cy) / long
    s.path(f'M{x1:.1f} {y1:.1f}Q{cx:.1f} {cy:.1f} {x2 - 8 * ux:.1f} {y2 - 8 * uy:.1f}', stroke=colour, width=width,
           extra=f'stroke-dasharray="{dash}"' if dash else '')
    s.poly([(x2, y2), (x2 - 10 * ux - 4.5 * uy, y2 - 10 * uy + 4.5 * ux), (x2 - 10 * ux + 4.5 * uy, y2 - 10 * uy - 4.5 * ux)], fill=colour)
