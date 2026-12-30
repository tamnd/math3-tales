"""The sieves of G1 8.5: five stones, the open questions of Oliver, and the square that is cut in four."""
from fractions import Fraction as F
from itertools import combinations, product
from math import sqrt

FIVE = frozenset('abcde')
HEAPS = [frozenset(s) for k in range(6) for s in combinations('abcde', k)]  # the 32 sets of five stones
ON_C = frozenset(a for a in HEAPS if 'c' in a)
MOST = frozenset(a for a in HEAPS if len(a) >= 3)
POINT = (F(2, 7), F(3, 5))  # the point p of the square


def is_filter(kept, full, sets):
    return (full in kept and frozenset() not in kept and all(a & b in kept for a in kept for b in kept)
            and all(b in kept for a in kept for b in sets if b >= a))


def decides(kept, full, sets):
    return all((a in kept) != (full - a in kept) for a in sets)


def partitions(items):
    """All ways to cut a list in parts."""
    if not items:
        yield []
        return
    for rest in partitions(items[1:]):
        yield [frozenset(items[0])] + rest
        for i, part in enumerate(rest):
            yield rest[:i] + [part | {items[0]}] + rest[i + 1:]


def kept_after(k):
    """What Oliver keeps after k decisions: the multiples of 2 to the power k."""
    return 2 ** k


def quarters(steps):
    """The corner and the side of the quarter that has the point, after each cut."""
    x, y, side, out = F(0), F(0), F(1), []
    for _ in range(steps):
        side /= 2
        x += side * (POINT[0] >= x + side)
        y += side * (POINT[1] >= y + side)
        out.append((x, y, side))
    return out


if __name__ == '__main__':
    # Cartan's sieve on the stone c: 32 sets, 16 kept, it is a filter and it decides
    assert len(HEAPS) == 32 and len(ON_C) == 16 and is_filter(ON_C, FIVE, HEAPS) and decides(ON_C, FIVE, HEAPS)
    # the vote decides too, and keeps 16 sets, but two of them have only one stone in common
    assert len(MOST) == 16 and decides(MOST, FIVE, HEAPS) and not is_filter(MOST, FIVE, HEAPS)
    assert frozenset('abc') & frozenset('cde') == {'c'} and frozenset('c') not in MOST
    # each way to cut the five stones in parts has exactly one kept part, and there are 52 ways
    cuts = list(partitions('abcde'))
    assert len(cuts) == 52 and all(sum(p in ON_C for p in cut) == 1 for cut in cuts)
    # on three stones: a filter decides exactly when no filter is larger, and the ones that decide are built on one stone
    full, sets = frozenset('abc'), [frozenset(s) for k in range(4) for s in combinations('abc', k)]
    filters = [k for bits in product((0, 1), repeat=8) if is_filter(k := frozenset(s for s, b in zip(sets, bits, strict=True) if b), full, sets)]
    top = [k for k in filters if not any(g > k for g in filters)]
    assert len(filters) == 7 and [k for k in filters if decides(k, full, sets)] == top and len(top) == 3
    assert all(any(frozenset(p) in k for p in 'abc') for k in top)
    # Oliver keeps the multiples of 2, 4, 8, ... The heap 2, 8, 32, ... and the numbers outside it both meet each of these sets
    heap = {2 ** n for n in range(1, 60, 2)}
    for k in range(1, 20):
        multiples = [m * kept_after(k) for m in range(1, 60)] + [2 ** n for n in range(k, 60)]
        assert any(m in heap for m in multiples) and any(m not in heap for m in multiples)
    # each number falls out: n is no multiple of 2 to the power n
    assert all(n % kept_after(n) for n in range(1, 60))
    # the square: after four cuts the diagonal is smaller than 1/10, after three it is not
    assert sqrt(2) / 8 > .1 > sqrt(2) / 16 and round(sqrt(2) / 16, 3) == .088
    assert all(x <= POINT[0] <= x + s and y <= POINT[1] <= y + s for x, y, s in quarters(8))
    # that each filter lies in an ultrafilter is Theorem "Ultrafilters exist" of the handbook (F3), by Zorn's lemma
    # "compact exactly when each ultrafilter converges" is the theorem "Compactness by filters" of section 8.5 of the handbook
    print('ok')
