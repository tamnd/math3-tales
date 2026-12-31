"""The numbers of tale 9.7: the lock 3233 and 17, the opening number 2753, the message 65, and the way of the two small clocks."""
from math import gcd, isqrt

P, Q, SHUT, OPEN, MESSAGE = 61, 53, 17, 2753, 65
N, HOME = P * Q, (P - 1) * (Q - 1)
SEALED = pow(MESSAGE, SHUT, N)


def squares(a, n, times):
    """The hours after 1, 2, 4, 8, ... turns by a."""
    out = [a % n]
    for _ in range(times):
        out.append(out[-1] ** 2 % n)
    return out


if __name__ == '__main__':
    assert (N, HOME, SEALED) == (3233, 3120, 2790)
    assert squares(65, N, 4) == [65, 992, 1232, 1547, 789] and 789 * 65 == 51285 == 15 * N + 2790
    assert [65 ** 2, 992 ** 2, 1232 ** 2, 1547 ** 2] == [4225, 984064, 1517824, 2393209] and 4225 - 3233 == 992
    assert 1 ** 17 < 2790 < 2 ** 17 == 131072
    assert SHUT * OPEN == 46801 == 15 * HOME + 1 and 15 * HOME == 46800 == 780 * 60 == 900 * 52
    assert [k for k in range(1, 16) if (k * HOME + 1) % SHUT == 0] == [15]  # the first number of the list that 17 divides
    assert pow(SEALED, OPEN, N) == MESSAGE and all(pow(m, SHUT * OPEN, N) == m for m in range(N))
    assert [9 ** k for k in (1, 2, 3)] == [3 ** k for k in (2, 4, 6)]  # one turn by 9 does the same as two by 3
    assert [m for m in range(1, 101) if pow(m, SHUT, N) == SEALED] == [MESSAGE]  # the guard who shuts all hundred sentences
    assert [65 % P, 65 % Q, 2790 % P, 2790 % Q] == [4, 12, 45, 34]
    assert 122 == 2 * P and pow(122, SHUT, N) == 1830 == 30 * P and pow(1830, OPEN, N) == 122
    assert OPEN == 2048 + 512 + 128 + 64 + 1 and bin(OPEN) == '0b101011000001'  # eleven squarings, four multiplications
    primes = [p for p in range(2, isqrt(N) + 1) if all(p % d for d in range(2, p))]
    assert primes.index(53) == 15 and [p for p in primes if N % p == 0] == [53] and isqrt(N) == 56
    # Euclid's algorithm
    assert 3120 == 183 * 17 + 9 and 17 == 9 + 8 and 9 == 8 + 1 and 2 * 3120 - 367 * 17 == 1 and 3120 - 367 == OPEN
    # think about it: the lock 55 and 3, and the sum of the two primes
    assert pow(2, 3, 55) == 8 and 3 * 27 == 81 == 2 * 40 + 1 and pow(8, 27, 55) == 2 and pow(4, 3, 55) == 9 == 64 - 55
    assert N - HOME + 1 == 114 == P + Q and 114 ** 2 - 4 * N == 64 == 8 ** 2 and gcd(SHUT, HOME) == 1
    assert gcd(3, HOME) == 3 and [pow(m, 3, 7) for m in (1, 2, 4)] == [1, 1, 1]
    # the message of Rivest, Shamir and Adleman
    assert 47 * 59 == 2773 and pow(920, 17, 2773) == 948 and pow(948, 157, 2773) == 920
    print('ok')
