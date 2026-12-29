"""Every number of N1 6.5 that a reader can check."""
import runpy
from fractions import Fraction as F
from pathlib import Path

path = runpy.run_path(str(Path(__file__).parent.parent/'01-int-ivt'/'sums.py'))
H, GAP, LONG, height, places = path['H'], path['GAP'], path['LONG'], path['height'], path['places']
# the list of Alice: from pole 32 to pole 16, one line for each eight metres
LIST = [(x, height(x)) for x in range(32*GAP, 16*GAP-1, -8)]


def back(h, a=16*GAP, b=26*GAP):
    """The one place between a and b at the height h. The path must rise all the way from a to b."""
    assert height(a) <= h <= height(b)
    a, b = F(a), F(b)
    for i in range(a.numerator//GAP, b.numerator//GAP):
        if H[i] <= h <= H[i+1]:
            return i*GAP+GAP*F(h-H[i])/F(H[i+1]-H[i])


if __name__ == '__main__':
    assert len(LIST) == 65 and LIST[4] == (992, 1000) and 992 == 31*GAP and [h for x, h in LIST].count(1000) == 1
    lines = dict(LIST)
    assert lines[672] == 999 and lines[680] == 1001 and 672 == 21*GAP
    # one height, two places
    assert (lines[704], lines[960]) == (1007, 1007) and 704 == 22*GAP and 960 == 30*GAP and places(1000) == [676, 992, 1356]
    # on the near side of the flag the path only rises, behind it the path only falls
    assert all(H[i] < H[i+1] for i in range(26)) and all(H[i] > H[i+1] for i in range(26, 32))
    # read backwards: a thousand is at 676, and ten centimetres of height are forty centimetres of way
    assert back(1000) == 676 == 21*GAP+4 and [back(1000+F(s, 10))-676 for s in (-1, 1)] == [F(-2, 5), F(2, 5)]
    # the light can be seen from the house of the gauge if it is on the near side of the hump, and not if it is behind it
    eye = 810
    sight = lambda x, to: eye+(1003-eye)*F(x, to)                              # noqa: E731
    assert all(height(x) < sight(x, 676) for x in range(0, 676)) and height(832) > sight(832, 992) and height(832) > sight(832, 1356)
    # the play: the longest pieces of the path of the tale that only rise or only fall
    turns = [0]+[i for i in range(1, 64) if (H[i]-H[i-1])*(H[i+1]-H[i]) < 0]+[64]
    assert turns == [0, 26, 36, 64] and (64-36)*GAP == 896 and 26*GAP == 832
    # the two other paths: level from pole 24 to 36, and a gorge from pole 27 to 35
    assert 24*GAP == 768 < (64-36)*GAP == 896 and 27*GAP == 864 < (64-35)*GAP == 928 and 35*GAP == 1120
    # the puzzles
    assert back(996) == 20*GAP+GAP*F(6, 9) and round(float(back(996))) == 661
    f = lambda x: x**3+x                                                       # noqa: E731
    assert f(2) == 10 and f(1) == 2 and f(10) == 1010
