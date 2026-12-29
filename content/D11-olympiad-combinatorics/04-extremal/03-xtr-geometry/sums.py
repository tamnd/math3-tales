"""The numbers of D11 4.3: eleven pies, the nails on the professor's board, and the seven people of the play."""
from fractions import Fraction as Fr
from itertools import combinations
from math import dist

QUARRELS = 'FC FP FH FL ES EH EO ET SO ST SL CM CP CL MP MO MT PH HL OT'.split()     # the letters are in the plan of the chapter
# where they stand at the bell, seen from above; K is the champion
FIELD = dict(S=(699, 88), E=(602, 63), F=(66, 176), C=(107, 78), O=(234, 147), T=(340, 193), L=(707, 353),
             M=(573, 362), H=(453, 109), P=(523, 183), K=(142, 354))
SEVEN = [(70, 70), (152, 100), (250, 62), (330, 104), (214, 176), (80, 214), (322, 232)]     # the play begins like this


def aims(p):
    """Who throws at whom: for each person the nearest other one."""
    return {a: min((b for b in p if b != a), key=lambda b: dist(p[a], p[b])) for a in p}


def clean(p):
    return [a for a in p if a not in aims(p).values()]


# the board: three corners, the middles of the sides, and the centre. Half a hand is the unit
A, B, C = (Fr(0), Fr(0)), (Fr(14), Fr(0)), (Fr(5), Fr(8))
mid = lambda p, q: ((p[0]+q[0])/2, (p[1]+q[1])/2)
NAILS = dict(A=A, B=B, C=C, D=mid(B, C), E=mid(A, C), F=mid(A, B), G=((A[0]+B[0]+C[0])/3, (A[1]+B[1]+C[1])/3))


def area2(p, q, r):
    return abs((q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]))


def strings(nails):
    """Each straight string over two nails or more, with all the nails under it."""
    return sorted({tuple(sorted(k for k in nails if area2(nails[a], nails[b], nails[k]) == 0)) for a, b in combinations(nails, 2)}, key=lambda s: (-len(s), s))


def gap(nail, s, nails):
    a, b = nails[s[0]], nails[s[1]]
    return area2(a, b, nails[nail])/dist(a, b)


def closest(nails):
    """The nail and the string that lie closest to each other, the nail not under the string."""
    return min((gap(n, s, nails), n, s) for s in strings(nails) for n in nails if n not in s)


def quarrels(order):
    return [a+b for a, b in zip(order, order[1:]+order[:1], strict=True) if a+b in QUARRELS or b+a in QUARRELS]


if __name__ == '__main__':
    d = [dist(FIELD[a], FIELD[b]) for a, b in combinations(FIELD, 2)]
    pair = min(combinations(FIELD, 2), key=lambda q: dist(FIELD[q[0]], FIELD[q[1]]))
    print(aims(FIELD), clean(FIELD), pair); assert len(set(d)) == 55 and clean(FIELD) == ['K'] and set(pair) == {'S', 'E'}
    for k in (3, 6, 7):
        part = dict(list(NAILS.items())[:k]); print(k, strings(part))
    s = strings(NAILS); print([len(x) for x in s]); assert [len(x) for x in s] == [3]*6+[2]*3
    two = min(combinations(NAILS, 2), key=lambda q: dist(NAILS[q[0]], NAILS[q[1]])); print('closest two nails', two, [x for x in s if set(two) <= set(x)])
    print('nail and string', closest(NAILS), sorted((round(gap(n, x, NAILS), 3), n, x) for x in s for n in NAILS if n not in x)[:6])
    assert len(closest(NAILS)[2]) == 2
    p = dict(enumerate(SEVEN)); print('play', aims(p), clean(p))
    print(quarrels('SMEPOFTCHL')); assert quarrels('SMEPOFTCHL') == ['HL', 'LS']
