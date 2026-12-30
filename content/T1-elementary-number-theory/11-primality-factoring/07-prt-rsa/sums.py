"""Check each number of T1 11.7: the lock 33, the lock 3233, the weak locks and the sizes."""
from math import gcd, isqrt, log


def ring(m, n):
    """The places after 1, 2, 3, ... steps "times m", for one round."""
    out = [m % n]
    while out[-1] * m % n != m % n:
        out.append(out[-1] * m % n)
    return out


RING33 = ring(7, 33)
assert RING33 == [7, 16, 13, 25, 10, 4, 28, 31, 19, 1] and pow(7, 3, 33) == 13 and pow(13, 7, 33) == 7
assert 7**3 == 343 == 10 * 33 + 13 and 3 * 7 == 21 == 2 * 10 + 1 == 20 + 1 and (3 - 1) * (11 - 1) == 20
assert all(pow(pow(m, 3, 33), 7, 33) == m for m in range(33))

P, Q, N, E, D = 61, 53, 3233, 17, 2753
assert P * Q == N and (P - 1) * (Q - 1) == 60 * 52 == 3120 and E * D == 46801 == 15 * 3120 + 1
SQUARES = [65]
for _ in range(4):
    SQUARES.append(SQUARES[-1]**2 % N)
assert SQUARES == [65, 992, 1232, 1547, 789] and 789 * 65 % N == 2790 == pow(65, E, N) and pow(2790, D, N) == 65
assert all(pow(pow(m, E, N), D, N) == m for m in range(N))
assert pow(E, -1, 3120) == D and 2**16 + 1 == 65537

assert 1009 * 1013 == 1022117 == 1011**2 - 2**2 and isqrt(1022117) == 1010
assert 61 * 67 == 4087 and gcd(3233, 4087) == 61 and 3233 // 61 == 53 and 4087 // 61 == 67
assert len(str(2**2048 - 1)) == 617 and round(1024 * log(2)) == 710 and round(1024 * log(2) / 2) == 355
assert 3120 == 183 * 17 + 9 and 17 == 9 + 8 and 9 == 8 + 1 and 2 * 3120 - 367 * 17 == 1 and 3120 - 367 == D
assert 1009 * 2003 == 2021027 and 5040 % 1008 == 0 and all(pow(pow(m, 3, 55), k, 55) == m for m in range(55) for k in (7, 27))
# questions
assert pow(3, 3, 33) == 27 and pow(27, 7, 33) == 3 and gcd(3, 33) == 3
assert 2773 == 47 * 59 and 46 * 58 == 2668 and 17 * 157 == 2669 == 2668 + 1
assert 5 * 11 == 55 and 4 * 10 == 40 and 3 * 27 == 81 == 2 * 40 + 1

if __name__ == '__main__':
    print('T1 11.7: all numbers are right')
