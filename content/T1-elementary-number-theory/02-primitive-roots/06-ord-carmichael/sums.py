"""The numbers of T1 2.6: forty-eight children on dial 65, one bell for all of them, small dials for a large one, 561, and a lock."""
import runpy
from collections import Counter
from math import gcd, lcm
from pathlib import Path

HERE = Path(__file__).parent
ONE = runpy.run_path(str(HERE.with_name('01-ord-order') / 'sums.py'))
TWO = runpy.run_path(str(HERE.with_name('02-ord-counting') / 'sums.py'))
order, units, way, phi, prime = ONE['order'], ONE['units'], ONE['way'], TWO['phi'], TWO['prime']


def bell(n):
    """The first beat at which all units are at home."""
    return lcm(*(order(a, n) for a in units(n)))


CHILDREN = {a: order(a, 65) for a in units(65)}
HOW_MANY = dict(sorted(Counter(CHILDREN.values()).items()))


def parts(n):
    """The prime powers of n."""
    out, p = [], 2
    while n > 1:
        q = 1
        while n % p == 0:
            n, q = n // p, q * p
        if q > 1:
            out.append(q)
        p += 1
    return out


def bell_of_part(q):
    """The rule of the tale: φ for an odd prime and for 2 and 4, half of φ from 8 on."""
    return phi(q) // 2 if q % 8 == 0 else phi(q)


if __name__ == '__main__':
    assert len(CHILDREN) == 48 == phi(65) and HOW_MANY == {1: 1, 2: 3, 3: 2, 4: 12, 6: 6, 12: 24} and bell(65) == 12
    home = {beat: sum(beat % d == 0 for d in CHILDREN.values()) for beat in range(1, 49)}
    assert home[4] == 16 and home[6] == 12 and home[12] == 48 and [b for b in home if home[b] == 48] == [12, 24, 36, 48]
    # two dancers with ways of 3 and 4 beats on the dial of thirteen
    assert order(3, 13) == 3 and order(5, 13) == 4 == order(8, 13) and 3 * 5 == 15 and order(2, 13) == 12 and 5 * 8 == 40 == 3 * 13 + 1
    assert (order(16, 65), order(8, 65), 16 * 8 % 65, order(63, 65)) == (3, 4, 63, 12) and order(3, 65) == 12 and order(4, 65) == 6 and 8 * 16 == 128
    for n in range(3, 80):
        for a in units(n):
            for b in units(n):
                if gcd(order(a, n), order(b, n)) == 1:
                    assert order(a * b % n, n) == order(a, n) * order(b, n)
    for n in range(2, 260):
        assert bell(n) == max(order(a, n) for a in units(n)) == lcm(*map(bell_of_part, parts(n))) and phi(n) % bell(n) == 0
    table = {15: (4, 8), 24: (2, 8), 65: (12, 48), 100: (20, 40), 105: (12, 48), 561: (80, 320)}
    assert {n: (bell(n), phi(n)) for n in table} == table
    assert [list(map(bell_of_part, parts(n))) for n in table] == [[2, 4], [2, 2], [4, 12], [2, 20], [2, 4, 6], [2, 10, 16]]
    assert parts(24) == [8, 3] and parts(100) == [4, 25] and parts(105) == [3, 5, 7] and parts(561) == [3, 11, 17]
    assert all(a * a % 24 == 1 for a in units(24)) and units(24) == [1, 5, 7, 11, 13, 17, 19, 23]
    # the guest
    assert 560 == 7 * 80 and all(pow(a, 560, 561) == 1 for a in units(561)) and pow(3, 560, 561) != 1 and not prime(561)
    assert 14 % 4 == 2 and pow(2, 14, 15) == 4 and all(pow(a, p - 1, p) == 1 for p in filter(prime, range(3, 60)) for a in range(1, p))
    assert not any(pow(a, n - 1, n) == 1 for n in (15, 65) for a in [2])
    low = [n for n in range(4, 1200) if not prime(n) and (n - 1) % bell(n) == 0]
    assert low == [561, 1105]
    # the lock
    assert bell(33) == 10 == lcm(bell(3), bell(11)) and 3 * 7 == 21 == 2 * 10 + 1 and 4 ** 3 == 64 == 33 + 31 and 31 ** 7 % 33 == 4
    assert all(pow(m, 21, 33) == m for m in range(33)) and all(pow(m, 20, 33) == 1 for m in units(33))
    # the questions
    assert 1001 == 7 * 11 * 13 and lcm(6, 10, 12) == 60 == bell(1001) and phi(1001) == 720 and order(2, 15) == 4
    assert parts(1105) == [5, 13, 17] and lcm(4, 12, 16) == 48 and 1104 == 23 * 48
    print('ok')
