"""Every number of N1 6.1 that a reader can check, and the heights of the path for the whole chapter."""
from fractions import Fraction as F
from math import sqrt

# height in metres at each pole; a pole stands every 32 metres, and between two poles the path is straight
H = [800, 805, 810, 815, 820, 827, 835, 843, 851, 862, 874, 887, 901, 915, 929, 941, 952, 962, 972, 981, 990, 999, 1007, 1014, 1020, 1024, 1026,
     1024, 1020, 1014, 1007, 1000, 993, 986, 980, 976, 974, 975, 978, 982, 987, 992, 997, 1005, 1014, 1025, 1037, 1049, 1062, 1075, 1088, 1102, 1117,
     1133, 1149, 1165, 1181, 1197, 1213, 1229, 1244, 1258, 1272, 1286, 1300]
GAP, LONG = 32, 2048


def height(x):
    i = min(int(x//GAP), 63)
    return H[i]+F(x-i*GAP)/GAP*(H[i+1]-H[i])


def places(h):
    """All places of the path at the height h."""
    out = []
    for i, (a, b) in enumerate(zip(H, H[1:], strict=False)):
        if a != b and min(a, b) <= h <= max(a, b):
            out.append(i*GAP+F(h-a, b-a)*GAP)
    return sorted(set(out))


def halving(a, b, h):
    """The places that Oliver reads, with their heights, until the height is exactly h."""
    out = []
    while True:
        m = F(a+b, 2)
        out.append((m, height(m)))
        if height(m) == h:
            return out
        a, b = (m, b) if height(m) < h else (a, m)


assert len(H) == 65 and 64*GAP == LONG and H[0] == 800 and H[-1] == 1300
assert places(1000) == [676, 992, 1356] and (H[16], H[21], H[26], H[32], H[36]) == (952, 999, 1026, 993, 974)
if __name__ == '__main__':
    assert 63*15 == 15*60+45                                                  # a reading at each pole between the first and the last
    row = halving(0, LONG, 1000)
    assert [int(x) for x, _ in row] == [1024, 1536, 1280, 1408, 1344, 1376, 1360, 1352, 1356]
    assert [int(h) for _, h in row] == [993, 1062, 987, 1014, 997, 1005, 1001, 999, 1000]       # whole metres, all of them exact
    assert all(h.denominator == 1 for _, h in row) and len(row)*15 == 2*60+15
    walk = [0]+[int(x) for x, _ in row]
    assert sum(abs(b-a) for a, b in zip(walk, walk[1:], strict=False)) == 2044 == LONG-4
    assert [LONG//2**k for k in range(1, 10)] == [1024, 512, 256, 128, 64, 32, 16, 8, 4]
    # poles are rungs: the number is left out between the poles 21 and 22 and between 42 and 43
    assert (H[21], H[22]) == (999, 1007) and (H[42], H[43]) == (997, 1005) and H[31] == 1000
    # one downhill stretch before the middle: from pole 26 to pole 32
    assert H[26]-H[32] == 33
    # the secret and the puzzles
    assert LONG/2**11 == 1 and LONG/2**17 > .01 > LONG/2**18
    f = lambda x: x**3+x                                                      # noqa: E731
    assert f(1) == 2 < 5 < 10 == f(2) and f(1.5) == 4.875 and f(1.75) > 7 and f(1.625) > 5.9
    x = 1.515980227
    assert abs(f(x)-5) < 1e-6 and 1.5 < x < 1.75
    assert F(14, 10)**2 < 2 < F(15, 10)**2 and 1.4 < sqrt(2) < 1.5
    # the card: 26 inches 3 1/2 lines less 3 inches 1 1/2 lines is 23 inches 2 lines, twelve lines to the inch
    assert 26*12+3.5-(23*12+2) == 3*12+1.5
