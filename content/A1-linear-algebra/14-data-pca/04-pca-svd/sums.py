"""The numbers of A1 14.4: four evenings of a cat as a gate with two wheels, and the notebook with four."""
import runpy
from math import isclose, sqrt
from pathlib import Path

HERE = Path(__file__).parent
WED = [int(c) for c in '0010001000 0011011000 0011111000 0010101000 0011111001 0001110001 0011111001 0111111101 0111111110 0110110000' if c in '01']
EYE, LEFT, RIGHT = 35, [40, 50, 60, 70], [49, 59, 69, 79]


def cat(right, shut):
    """A page: 1 is a black button. The tail is right or left, the eye is open or shut."""
    page = list(WED)
    for i in LEFT: page[i] = 1-right
    for i in RIGHT: page[i] = right
    page[EYE] = shut
    return page


PAGES = [cat(0, 0), cat(1, 1), cat(1, 0), cat(0, 1)]  # Monday to Thursday
assert PAGES[2] == WED
assert [i for i in range(100) if PAGES[2][i] != PAGES[3][i]] == sorted([EYE, *LEFT, *RIGHT])
MEAN = [sum(c)/4 for c in zip(*PAGES, strict=True)]
assert sum(m == .5 for m in MEAN) == 9 and all(m in (0, .5, 1) for m in MEAN)
XC = [[a-m for a, m in zip(p, MEAN, strict=True)] for p in PAGES]
T = [1 if i in RIGHT else -1 if i in LEFT else 0 for i in range(100)]
E = [int(i == EYE) for i in range(100)]
A, B = (-.5, .5, .5, -.5), (-.5, .5, -.5, .5)
assert XC == [[a*t+b*e for t, e in zip(T, E, strict=True)] for a, b in zip(A, B, strict=True)]


def dot(u, v): return sum(a*b for a, b in zip(u, v, strict=True))


assert dot(T, T) == 8 and dot(E, E) == 1 and dot(T, E) == 0 and dot(A, A) == dot(B, B) == 1 and dot(A, B) == 0
# a direction of length 1 goes in, four shadows come out
TAIL = [dot(r, T)/sqrt(8) for r in XC]
WINK = [dot(r, E) for r in XC]
assert all(isclose(x, y) for x, y in zip(TAIL, (-sqrt(2), sqrt(2), sqrt(2), -sqrt(2)), strict=True)) and tuple(WINK) == B
assert isclose(dot(TAIL, TAIL), 8) and isclose(dot(WINK, WINK), 1)
assert isclose(dot(TAIL, TAIL)/3, 8/3) and isclose((8/3)/(8/3+1/3), 8/9) and isclose(sum(dot(r, r) for r in XC), 9)
# the big table that Alice begins: 10,000 numbers, 65 of them not nought; ten minutes for a row
S = [[dot([r[i] for r in XC], [r[j] for r in XC])/3 for j in range(100)] for i in range(100)]
assert sum(abs(v) > 1e-12 for row in S for v in row) == 65 and next(i for i in range(100) if any(S[i])) == EYE
assert divmod(9*60+100*10, 60) == (25, 40)  # begun at nine, ready at twenty to two at night
# the small one: page with page
G = [[dot(p, q) for q in XC] for p in XC]
assert G == [[2.25, -2.25, -1.75, 1.75], [-2.25, 2.25, 1.75, -1.75], [-1.75, 1.75, 2.25, -2.25], [1.75, -1.75, -2.25, 2.25]]
assert [dot(g, A) for g in G] == [8*a for a in A] and [dot(g, B) for g in G] == list(B)
# what Oliver sends in: a white button, the eye, one tail button, two of them, the whole tail, and the tail with the eye


def through(arrow):
    n = sqrt(dot(arrow, arrow))
    out = [dot(r, arrow)/n for r in XC]
    return sqrt(dot(out, out))


def only(*places): return [int(i in places) for i in range(100)]


assert through(only(0)) == 0 and through(only(EYE)) == 1 and through(only(49)) == 1 and isclose(through(only(49, 59)), sqrt(2))
assert isclose(through(T), sqrt(8)) and through([a+b for a, b in zip(T, E, strict=True)]) < sqrt(8)
# puzzle 1: with Wednesday and Thursday alone there is one wheel, and its square is 4.5
D = [a-b for a, b in zip(PAGES[2], PAGES[3], strict=True)]
assert dot(D, D) == 9 and 2*(9/4) == 4.5
# puzzle 3: 10,000 dots for each picture, a hundred numbers in ten minutes
assert round(10000**2/100*10/60/24/365) == 19

# the notebook: an arrow goes through Monday's table until it does not turn
C = runpy.run_path(str(HERE.parent/'02-covariance'/'sums.py'))['S']


def unit(v):
    n = sqrt(dot(v, v))
    return [a/n for a in v]


def turn(m, v, rounds):
    for _ in range(rounds): v = unit([dot(r, v) for r in m])
    return v


def wheels(m):
    """The eigenvalues and directions of a symmetric table, one after the other: find the longest, take it away, go on."""
    out = []
    for k in range(len(m)):
        w = turn(m, unit([1, .3+k, -.2, .7*k-1]), 4000)
        v = dot(w, [dot(r, w) for r in m])
        if max(w, key=abs) < 0: w = [-a for a in w]
        out.append((v, w))
        m = [[m[i][j]-v*w[i]*w[j] for j in range(len(m))] for i in range(len(m))]
    return out


W = wheels(C)
VAR = [v for v, _ in W]
if __name__ == '__main__':
    print([round(v, 4) for v in VAR], [round(100*v/sum(VAR), 1) for v in VAR], [[round(a, 3) for a in w] for _, w in W])
    v = [.5]*4
    for k in range(7):
        print(k, [round(a, 3) for a in v]); v = turn(C, v, 1)
    print([dot(g, A) for g in G], [dot(g, B) for g in G], [sqrt(149*v) for v in VAR])
