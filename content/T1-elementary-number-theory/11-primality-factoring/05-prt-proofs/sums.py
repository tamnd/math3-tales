"""Check each number of T1 11.5: walks on small tables, the letters of 577, 5003 and 10007, and the Lucas-Lehmer lines."""
from math import gcd


def primes_of(n):
    out, d = [], 2
    while n > 1:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    return out


def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))


def walk(a, n):
    """The places after 1, 2, 3, ... steps, until the walk stands on 1 or repeats itself."""
    out, x = [], a % n
    while x not in out:
        out.append(x)
        if x == 1:
            break
        x = x * a % n
    return out


def letter(a, n):
    """Lucas: a^(n-1) is 1, and a^((n-1)/q) is not 1 for each prime q in n - 1."""
    return pow(a, n - 1, n) == 1 and all(pow(a, (n - 1) // q, n) != 1 for q in set(primes_of(n - 1)))


def lehmer(p):
    m, line = 2**p - 1, [4]
    for _ in range(p - 2):
        line.append((line[-1]**2 - 2) % m)
    return line


WALK7, WALK9 = walk(3, 7), walk(2, 9)
assert WALK7 == [3, 2, 6, 4, 5, 1] and walk(2, 7) == [2, 4, 1]
assert WALK9 == [2, 4, 8, 7, 5, 1] and walk(4, 9) == [4, 7, 1]
assert walk(2, 9)[:6].count(3) == 0 and all(len(walk(a, 9)) < 8 for a in range(9) if gcd(a, 9) == 1)
assert all(m * a % 9 % 3 == 0 for m in (0, 3, 6) for a in range(9))

assert walk(3, 13) == [3, 9, 1] and walk(5, 13) == [5, 12, 8, 1] and walk(2, 13) == [2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7, 1]
assert pow(3, 6, 13) == 1 and pow(5, 4, 13) == 1 and all(d % 2 == 0 or d % 3 == 0 for n in (12, 576) for d in range(2, n + 1) if n % d == 0)
assert pow(5, 575, 577) * 5 % 577 == 1

N = 577
assert primes_of(576) == [2] * 6 + [3] * 2 and 576 // 2 == 288 and 576 // 3 == 192
assert [pow(5, e, N) for e in (576, 288, 192)] == [1, 576, 363] and len(set(walk(5, N))) == 576
assert pow(2, 288, N) == pow(3, 288, N) == pow(3, 192, N) == 1 and len(walk(2, N)) == 144
assert not letter(2, N) and not letter(3, N) and letter(5, N)
assert letter(3, 7) and pow(3, 3, 7) == 6 and pow(3, 2, 7) == 2

TREE = {10007: (5, [2, 5003]), 5003: (2, [2, 41, 61]), 41: (6, [2, 2, 2, 5]), 61: (2, [2, 2, 3, 5]), 5: (2, [2, 2]), 3: (2, [2])}
for n, (a, parts) in TREE.items():
    assert primes_of(n - 1) == parts and letter(a, n) and prime(n)
assert 2 * 41 * 61 + 1 == 5003 and 2 * 5003 + 1 == 10007 and pow(5, 5003, 10007) == 10006 and pow(5, 2, 10007) == 25

# Lucas up to 400: a letter exists exactly for the primes. This checks, it does not prove.
assert all(prime(n) == any(letter(a, n) for a in range(1, n)) for n in range(3, 400))

LINE127 = lehmer(7)
assert LINE127 == [4, 14, 67, 42, 111, 0] and 14**2 - 2 == 194 == 127 + 67 and 111**2 - 2 == 12319 == 97 * 127
assert lehmer(11)[-1] == 1736 and 2**11 - 1 == 2047 == 23 * 89
assert all((lehmer(p)[-1] == 0) == prime(2**p - 1) for p in (3, 5, 7, 11, 13, 17, 19))
assert len(str(2**127 - 1)) == 39
assert 2021026 // 2 == 1010513 and gcd(3, 9) == 3
assert pow(2, 96, 97) == 1 and pow(5, 48, 97) == 96 and pow(5, 32, 97) == 35 and pow(3, 48, 97) == 1 and primes_of(96) == [2] * 5 + [3]
assert lehmer(5) == [4, 14, 8, 0]

if __name__ == '__main__':
    print('T1 11.5: all numbers are right')
