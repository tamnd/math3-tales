"""Check each number of T1 11.6: three ways to take 91 and 2021027 apart, the two squares of 1649, and Cole's number."""
from math import gcd, isqrt

DOOR = 2021027


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def squares(n):
    """Fermat: the squares above n, one after the other, until the rest is a square too."""
    x, tried = isqrt(n - 1) + 1, 0
    while True:
        tried += 1
        y = isqrt(x * x - n)
        if y * y == x * x - n:
            return tried, x, y
        x += 1


def powers(n, last, a=2):
    """a^(1*2*...*k) modulo n for k = 1, ..., last, with the common divisor of n and the number before it."""
    out, x = [], a
    for k in range(1, last + 1):
        x = pow(x, k, n)
        out.append((k, x, gcd(x - 1, n)))
    return out


def rho(n, c=1):
    x = y = 2
    out = []
    while True:
        x = (x * x + c) % n
        y = ((y * y + c)**2 + c) % n
        out.append((x, y, gcd(x - y, n)))
        if out[-1][2] > 1:
            return out


def shape(p, c=1):
    """The places of x -> x^2 + c from 2, and how many of them come before the loop."""
    seen, x = [], 2
    while x not in seen:
        seen.append(x)
        x = (x * x + c) % p
    return seen, seen.index(x)


assert 1009 * 2003 == DOOR and prime(1009) and prime(2003)
assert squares(91) == (1, 10, 3) and 10**2 - 3**2 == 7 * 13 == 91
assert squares(DOOR) == (85, 1506, 497) and isqrt(DOOR) == 1421 and 1506 - 497 == 1009 and 1506 + 497 == 2003 and (1009 + 2003) // 2 == 1506
FERMAT = [(x, x * x - DOOR) for x in (1422, 1423, 1424, 1506)]
assert FERMAT == [(1422, 1057), (1423, 3902), (1424, 6749), (1506, 247009)] and 497**2 == 247009
assert 32**2 < 1057 < 33**2 and 62**2 < 3902 < 63**2 and 82**2 < 6749 < 83**2

assert 1 * 2 * 3 == 6 and 2**6 == 64 and gcd(63, 91) == 7 and 6 % 12 and pow(2, 6, 13) == 12
assert 1 * 2 * 3 * 4 * 5 * 6 * 7 == 5040 == 5 * 1008 and 1008 == 2**4 * 3**2 * 7 and 2002 == 2 * 7 * 11 * 13 and 5040 % 2002
STEPS = powers(DOOR, 7)
assert [s[1] for s in STEPS] == [2, 4, 64, 609000, 872352, 1093606, 6055] and [s[2] for s in STEPS] == [1] * 6 + [1009]
assert 6054 == 6 * 1009 and 6055 % 2003 == 46

assert rho(91)[0] == (5, 26, 7) and shape(7) == ([2, 5], 1) and shape(13) == ([2, 5, 0, 1], 0)
ROUNDS = rho(DOOR)
assert len(ROUNDS) == 45 and ROUNDS[-1] == (505057, 280721, 2003) and 505057 - 280721 == 224336 == 112 * 2003
RHO2003, TAIL2003 = shape(2003)
assert TAIL2003 == 38 and len(RHO2003) - TAIL2003 == 15 and 45 == 3 * 15 and shape(1009)[1] == 0 and len(shape(1009)[0]) == 49
assert sum(prime(q) for q in range(2, 1010)) == 169

slow, quick, met = 2, 2, 0
while True:
    slow, quick, met = (slow * slow + 1) % 1009, ((quick * quick + 1)**2 + 1) % 1009, met + 1
    if slow == quick:
        break
assert met == 49 and 38 == 5 * 7 + 3 and 91 == 13 * 7 and 41 * 43 == 1763 == 1649 + 114 and 41**2 == 1681 and 43**2 == 1849

no = 1.0
for i in range(23):
    no *= (365 - i) / 365
assert .5 < 1 - no < .51 and 44 < 2003**.5 < 45

assert 41**2 % 1649 == 32 and 43**2 % 1649 == 200 and 32 * 200 == 80**2 and 41 * 43 % 1649 == 114
assert gcd(34, 1649) == 17 and 17 * 97 == 1649 and gcd(194, 1649) == 97
assert 42**2 % 1649 == 115 and all(isqrt(k * k % 1649)**2 != k * k % 1649 for k in range(41, 57)) and 57**2 - 1649 == 40**2
assert all(isqrt(a * b)**2 != a * b for a, b in ((32, 115), (115, 200)))
assert 2**67 - 1 == 147573952589676412927 == 193707721 * 761838257287 and len(rho(2**67 - 1)) == 5528
# questions
assert squares(8051) == (1, 90, 7) and 83 * 97 == 8051 and squares(3 * 1009)[0] == 451 and isqrt(3027) == 55
assert powers(4087, 5)[-1][2] == 61 and 61 * 67 == 4087 and 60 == 2 * 2 * 3 * 5 and 66 == 2 * 3 * 11 and 120 % 66

if __name__ == '__main__':
    print('T1 11.6: all numbers are right')
