"""The numbers of T1 11.2: one power as a question, who gives the right answer, and who has learned it by heart."""
from math import gcd, prod

DOOR = 2021027


def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**.5) + 1))


def answer(a, n):
    """The remainder of a^(n-1) modulo n."""
    return pow(a, n - 1, n)


def units(n):
    return [a for a in range(1, n) if gcd(a, n) == 1]


def deceived(n):
    return [a for a in units(n) if answer(a, n) == 1]


def parts(n):
    return [p for p in range(2, n + 1) if n % p == 0 and prime(p)]


def korselt(n):
    return prod(parts(n)) == n and all((n - 1) % (p - 1) == 0 for p in parts(n))


ROW = [(n, answer(2, n)) for n in range(3, 24, 2)]
ORDER7 = [3 * x % 7 for x in range(1, 7)]
ORDER9 = [3 * x % 9 for x in range(1, 9)]
FALSE2 = [n for n in range(3, 10000, 2) if not prime(n) and answer(2, n) == 1]
PRIMES = sum(prime(n) for n in range(3, 10000, 2))
DIALS = {p: 560 // (p - 1) for p in (3, 11, 17)}

if __name__ == '__main__':
    assert ROW == [(3, 1), (5, 1), (7, 1), (9, 4), (11, 1), (13, 1), (15, 4), (17, 1), (19, 1), (21, 4), (23, 1)]
    assert 2**6 == 64 == 9 * 7 + 1 and 2**8 == 256 == 28 * 9 + 4
    assert ORDER7 == [3, 6, 2, 5, 1, 4] and prod(range(1, 7)) == 720 and 720 % 7 and 3**6 == 729 == 104 * 7 + 1
    assert ORDER9 == [3, 6, 0, 3, 6, 0, 3, 6]
    assert sorted(2 * x % 9 for x in range(1, 9)) == list(range(1, 9)) and prod(range(1, 9)) == 40320 == 9 * 4480
    assert answer(2, DOOR) == 414493 and DOOR == 1009 * 2003
    assert 341 == 11 * 31 and 2**10 == 1024 == 3 * 341 + 1 and 340 == 34 * 10 and answer(2, 341) == 1 and answer(3, 341) == 56
    assert (len(deceived(341)), len(units(341))) == (100, 300)
    assert len(range(3, 10000, 2)) - 1228 - 22 == 3749 and 1228 + 22 == 1250 and 22 / 1250 < .02
    assert PRIMES == 1228 and len(FALSE2) == 22 and FALSE2[:4] == [341, 561, 645, 1105]
    assert 561 == 3 * 11 * 17 and len(units(561)) == len(deceived(561)) == 320 and 5 + 6 + 1 == 12
    assert DIALS == {3: 280, 11: 56, 17: 35} and answer(3, 561) != 1 and answer(3, 561) == 375
    assert 1105 == 5 * 13 * 17 and [1104 // k for k in (4, 12, 16)] == [276, 92, 69] and 1104 % 4 == 1104 % 12 == 1104 % 16 == 0
    assert 1729 == 7 * 13 * 19 and [1728 // k for k in (6, 12, 18)] == [288, 144, 96] and 1728 % 6 == 1728 % 12 == 1728 % 18 == 0
    small = [n for n in range(3, 10000, 2) if not prime(n) and korselt(n)]
    assert small == [561, 1105, 1729, 2465, 2821, 6601, 8911]
    for n in range(4, 3000):          # the rule names exactly the numbers that deceive each question without a common divisor
        if not prime(n):
            assert korselt(n) == all(answer(a, n) == 1 for a in units(n)), n
    for p in range(3, 400):           # the theorem, and the same chairs in another order
        if prime(p):
            assert all(answer(a, p) == 1 and sorted(a * x % p for x in range(1, p)) == list(range(1, p)) for a in range(1, p))
    assert answer(2, 15) == 4 and answer(4, 15) == 1 and 4 * 4 == 15 + 1
    assert 2821 == 7 * 13 * 31 and [2820 // k for k in (6, 12, 30)] == [470, 235, 94] and korselt(2821)
    assert 7 * 13 * 29 == 2639 and 2638 % 28 == 6 and not korselt(2639)
    assert not any(korselt(p * q) for p in range(2, 200) for q in range(p + 1, 200) if prime(p) and prime(q))
    print('T1 11.2: all numbers are right')
