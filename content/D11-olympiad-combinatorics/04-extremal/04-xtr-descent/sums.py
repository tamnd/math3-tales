"""The numbers of D11 4.4: the five rulers and their folds, the two flags, and the exchanges on the bench."""
from itertools import combinations
from math import isqrt

QUARRELS = 'FC FP FH FL ES EH EO ET SO ST SL CM CP CL MP MO MT PH HL OT'.split()     # the letters are in the plan of the chapter
RULERS = [(2, 3), (5, 7), (12, 17), (29, 41), (70, 99)]     # notches for the plate and for the strut
SIGNALS = [(30, 8), (240, 27), (112, 30), (418, 112)]        # the four masts of the play


def fold(b, a):
    """Side and diagonal of the small square which is left when the side is laid on the diagonal."""
    return a-b, 2*b-a


def number(a, b):
    """What the harbour reads: the quotient, or None if it does not come out whole."""
    return (a*a+b*b)//(a*b+1) if (a*a+b*b) % (a*b+1) == 0 else None


def down(a, b):
    """The larger flag jumps to its other place until one flag is on the deck."""
    k, way = number(a, b), [(a, b)]
    while a and b:
        a, b = (k*b-a, b) if a >= b else (a, k*a-b)
        way.append((a, b)); assert a >= 0 and b >= 0 and number(a, b) == k
    return way


def quarrels(order):
    return [a+b for a, b in zip(order, order[1:]+order[:1], strict=True) if a+b in QUARRELS or b+a in QUARRELS]


def change(order, a, b):
    return order.translate(str.maketrans(a+b, b+a))


if __name__ == '__main__':
    for b, a in RULERS: print(b, a, 2*b*b, a*a, fold(b, a))
    assert [fold(*r) for r in RULERS[1:]] == RULERS[:-1] and fold(2, 3) == (1, 1) and all(abs(2*b*b-a*a) == 1 for b, a in RULERS)
    assert [isqrt(2*b*b)**2 == 2*b*b for b in range(1, 10000)].count(True) == 0
    assert fold(408, 577) == (169, 239) and fold(169, 239) == (70, 99) and 577**2 == 2*408**2+1 == 332929
    print(fold(17, 24), fold(*fold(17, 24)), 2*17**2, 24**2)
    print('upper flag above 8:', [(n, number(n, 8)) for n in range(31) if number(n, 8) is not None])
    for s in SIGNALS: print(s, number(*s), down(*s))
    seen = {number(a, b) for a in range(1, 700) for b in range(1, a+1)}-{None}; print(sorted(seen)); assert all(isqrt(k)**2 == k for k in seen)
    assert [(a, b) for a in range(60) for b in range(a+1) if number(a, b) == 1] == [(1, 0), (1, 1)]
    nine = 'SMEPOFTCHL'; one = change(nine, 'S', 'E'); print(nine, quarrels(nine), one, quarrels(one)); assert one == 'EMSPOFTCHL' and quarrels(one) == ['HL']
    after = {a+b: quarrels(change(one, a, b)) for a, b in combinations(one, 2)}; print(min(map(len, after.values())), {k: after[k] for k in ('CH', 'FH', 'OH')})
    assert len(after) == 45 and all(after.values())
