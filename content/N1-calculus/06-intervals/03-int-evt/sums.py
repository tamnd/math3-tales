"""Every number of N1 6.3 that a reader can check."""
import runpy
from fractions import Fraction as F
from pathlib import Path

path = runpy.run_path(str(Path(__file__).parent.parent/'01-int-ivt'/'sums.py'))
H, height = path['H'], path['height']
LEFT, RIGHT, TOP = 16*32, 32*32, 26*32                                        # the piece between pole 16 and pole 32, and its highest point

if __name__ == '__main__':
    assert H[16] < 1000 > H[32] and max(H[16:33]) == H[26] == 1026 == height(TOP) and H[16:33].count(1026) == 1
    # the needle: half of the way that is left, and two metres up each time
    left, up = F(40), 0
    pieces = []
    for _ in range(10):
        pieces.append(left/2)
        left, up = left/2, up+2
    assert pieces[:4] == [20, 10, 5, F(5, 2)] and up == 20 and .039 < left < .04
    assert 3+7 == 10
    # the cubic of the picture: 2-f = (2-x)(x+1)^2 and f+2 = (x+2)(x-1)^2, so the largest value is 2 and the smallest is -2
    f = lambda x: x**3-3*x                                                    # noqa: E731
    for k in range(-20, 21):
        x = F(k, 10)
        assert 2-f(x) == (2-x)*(x+1)**2 >= 0 and f(x)+2 == (x+2)*(x-1)**2 >= 0
    assert f(-1) == f(2) == 2 and f(1) == f(-2) == -2
    # the puzzles
    for k in range(101):
        x = F(k, 10)
        assert x*(10-x) == 25-(x-5)**2 and 0 <= x*(10-x) <= 25
    assert 2*5+2*5 == 20
    # the card
    assert 8848-6268 == 2580
