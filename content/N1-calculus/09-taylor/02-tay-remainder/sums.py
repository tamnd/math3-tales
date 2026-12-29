"""Every number of N1 9.2: where the next line is read, the band, thirty metres a line, and the puzzles."""
from math import e, exp, factorial, isclose, sin


def way(n, x):                                  # the copy of the sine with n lines
    return sum((-1)**k*x**(2*k+1)/factorial(2*k+1) for k in range(n))


# the cube from the place 1: how much is missing, and where the number of the next line must be read
assert 8-1 == 7 and 3*1 == 3 and 8-(1+3) == 4 and 8-(1+3+3) == 1
slope, bend = (lambda x: 3*x*x), (lambda x: 6*x)
assert slope(1) == 3 and slope(2) == 12 and bend(1) == 6 and bend(2) == 12
assert isclose(slope((7/3)**.5), 7) and 1 < (7/3)**.5 < 2 and isclose(bend(4/3)/2, 4) and bend(4/3) == 8

# the stairs: x, x^2/2, x^3/6, and 1/120 of a metre is less than a centimetre
assert factorial(5) == 120 and 100/120 < 1

# good to within five centimetres, by the promise x^(2n+1)/(2n+1)! with n lines and 40 metres to a rope
reach = [40*(.05*factorial(2*n+1))**(1/(2*n+1)) for n in range(1, 8)]
assert [int(r) for r in reach] == [26, 57, 88, 118, 149, 180, 210]
assert all(29 < b-a < 32 for a, b in zip(reach, reach[1:], strict=False))
assert reach[5] < 188 < reach[6]
promise, true = 4.7**15/factorial(15), way(7, 4.7)-sin(4.7)
assert round(100*promise, 2) == .92 and round(100*abs(true), 2) == .85 and 47*4 == 188 and isclose(188/40, 4.7)

# the poles: 2 minus the height
assert round(2-sin(1.6), 2) == 1.00 and round(2-sin(4.7), 2) == 3.00
assert 188+52 == 240 and 60*4 == 240

# puzzles
assert e < 3 and 3/factorial(3) == .5 and round(exp(1)-2.5, 2) == .22
assert 2.7e-6 < 1/factorial(9) < 3e-6 and 1/factorial(11) < 1e-6
assert abs(way(4, 1)-sin(1)) > 1e-6 and abs(way(5, 1)-sin(1)) < 1e-6
assert 6*2**3/factorial(3) == 8 == 2**3

# the play: M times u^(n+1) by (n+1)!
assert [1*3, 1*2**2/2, 3*2**2/2, 3*2**3/6] == [3, 2, 6, 4] and 26 < 100*2**5/120 < 27
assert 2016-150 == 1866
print('sums ok')
