"""Every number of N1 2.7 that a reader can check. Lamps up a hill at the height of the root of n, and a fog that rises."""
from math import isqrt, sqrt

h = [sqrt(n) for n in range(0, 20001)]
assert [round(x, 2) for x in h[1:5]] == [1, 1.41, 1.73, 2]
assert [round((h[n+1]-h[n])*100) for n in (1, 2, 3)] == [41, 32, 27]
squares = [n for n in range(1, 101) if isqrt(n)**2 == n]
assert squares == [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
assert [b-a for a, b in zip(squares, squares[1:], strict=False)] == [3, 5, 7, 9, 11, 13, 15, 17, 19]   # lamps for each metre
assert all((m+1)**2-m**2 == 2*m+1 for m in range(1, 999))
assert round((h[101]-h[100])*100) == 5 and round((h[17]-h[16])*100) == 12


def lamp(m):
    """The first lamp above the height m."""
    return next(n for n in range(1, 20001) if h[n] > m)


assert [lamp(m) for m in (5, 6, 9, 11, 20, 100)] == [26, 37, 82, 122, 401, 10001]
assert all(h[n] > 11 for n in range(122, 20001)) and h[121] == 11
assert round(h[1000], 1) == 31.6
crane = [n if n % 2 == 0 else 0 for n in range(1, 9)]
assert crane == [0, 2, 0, 4, 0, 6, 0, 8]
other = [8-8/n for n in range(1, 2000)]                                       # the row of the play that does stop
assert max(other) < 8 and other[7] == 7 and all(b-a > 0 for a, b in zip(other, other[1:], strict=False))
assert 32768*2 == 65536
# the secret and the puzzles
assert all(abs((h[n+1]-h[n])-1/(h[n+1]+h[n])) < 1e-9 for n in range(1, 5000))
f = [n*n-10*n for n in range(0, 200)]
assert f[1:11] == [-9, -16, -21, -24, -25, -24, -21, -16, -9, 0] and all(v > 1000 for v in f[38:]) and f[37] == 999 and 38*28 == 1064
assert round(237*.3048) == 72 and round(2*1.609, 1) == 3.2                    # the card about Caen Hill
assert 2147483647 == 2**31-1                                                  # the card about Hardy
