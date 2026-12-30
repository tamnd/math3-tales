"""The numbers of T1 2.1: the way of each dancer on a dial, and the first beat at which the dancer is home."""
from math import gcd, lcm


def way(a, n, start=1):
    """The stones of dancer a on the dial with n stones, from the start until the first stone that comes again."""
    out, x = [], start % n
    while x not in out:
        out.append(x)
        x = x * a % n
    return out


def units(n):
    return [a for a in range(1, n) if gcd(a, n) == 1]


def order(a, n):
    assert gcd(a, n) == 1
    k, x = 1, a % n
    while x != 1 % n:
        k, x = k + 1, x * a % n
    return k


STEPS = {a: order(a, 13) for a in range(1, 13)}
RINGS = [way(5, 13, s) for s in (1, 2, 4)]
LOST = way(2, 12)  # 1, 2, 4, 8 and then 4 again

if __name__ == '__main__':
    assert way(5, 13) == [1, 5, 12, 8] and 25 - 13 == 12 and 60 - 52 == 8 and 40 - 39 == 1
    assert STEPS == {1: 1, 2: 12, 3: 3, 4: 6, 5: 4, 6: 12, 7: 12, 8: 4, 9: 3, 10: 6, 11: 12, 12: 2}
    assert way(3, 13) == [1, 3, 9] and way(4, 13) == [1, 4, 3, 12, 9, 10] and way(12, 13) == [1, 12]
    assert way(2, 13) == [1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7]
    assert RINGS == [[1, 5, 12, 8], [2, 10, 11, 3], [4, 7, 9, 6]] and sorted(sum(RINGS, [])) == list(range(1, 13))
    assert LOST == [1, 2, 4, 8] and 8 * 2 % 12 == 4 == 2 * 2 % 12 and units(12) == [1, 5, 7, 11]
    assert [order(a, 12) for a in units(12)] == [1, 2, 2, 2]
    assert 1000 == 250 * 4 == 333 * 3 + 1 and pow(5, 1000, 13) == 1 and pow(3, 1000, 13) == 3
    assert pow(5, 13, 13) == 5 and 5 ** 0 == 1 and pow(5, 2, 13) == pow(5, 6, 13) == pow(5, 1002, 13) == 12
    # jumps on the way of dancer 2
    assert [pow(2, k, 13) for k in (1, 2, 3, 5)] == [2, 4, 8, 6] and [12 // gcd(k, 12) for k in (1, 2, 3, 5)] == [12, 6, 4, 12]
    # two dials
    assert order(2, 7) == 3 and order(2, 11) == 10 and order(2, 77) == 30 == lcm(3, 10)
    # think about it
    assert way(2, 7) == [1, 2, 4] and pow(2, 100, 7) == 2 and 100 == 33 * 3 + 1
    assert [order(a, 11) for a in units(11)] == [1, 10, 5, 5, 5, 10, 10, 10, 5, 2]
    assert way(3, 11) == [1, 3, 9, 5, 4] and way(3, 15) == [1, 3, 9, 12, 6] and 6 * 3 % 15 == 3
    for n in range(2, 90):  # the general claims, up to a bound: this is a test and not a proof
        for a in units(n):
            d = order(a, n)
            assert len(units(n)) % d == 0 and len(way(a, n)) == d
            assert all((pow(a, m, n) == 1 % n) == (m % d == 0) for m in range(3 * d + 1))
            assert all(order(pow(a, k, n), n) == d // gcd(k, d) for k in range(1, d + 1))
            assert all(len(way(a, n, s)) == d for s in units(n))
        for a in range(2, n):
            if gcd(a, n) > 1:
                assert all(pow(a, k, n) != 1 for k in range(1, n + 1))
    print('ok')
