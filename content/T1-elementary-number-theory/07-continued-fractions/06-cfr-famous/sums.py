"""The numbers of T1 7.6: the towers of e and of pi, and a thousand floors."""
from fractions import Fraction
from math import e, log2, pi
from random import Random


def floors(x, n=10**6):
    """The tower of a fraction."""
    p, q, out = x.numerator, x.denominator, []
    while q and len(out) < n:
        out.append(p // q)
        p, q = q, p % q
    return out


def sure(low, high):
    """The floors which all numbers from low to high have in common."""
    out = []
    for a, b in zip(floors(low), floors(high), strict=False):
        if a != b:
            break
        out.append(a)
    return out


def arctan_inverse(n, one):
    """one times the angle whose slope is 1/n, rounded down a little."""
    term, total, k = one // n, 0, 0
    while term:
        total += (term // (2 * k + 1)) * (-1)**k
        term, k = term // (n * n), k + 1
    return total


def pi_floors(digits):
    one = 10**(digits + 20)
    p = 4 * (4 * arctan_inverse(5, one) - arctan_inverse(239, one)) // 10**20
    return sure(Fraction(p - 1, 10**digits), Fraction(p + 2, 10**digits))


def e_floors(digits):
    one = 10**(digits + 20)
    term, total, k = one, 0, 0
    while term:
        total, k = total + term, k + 1
        term //= k
    total //= 10**20
    return sure(Fraction(total - 1, 10**digits), Fraction(total + 2, 10**digits))


def convergents(tower):
    p, q, p0, q0, out = 1, 0, 0, 1, []
    for a in tower:
        p, q, p0, q0 = a * p + p0, a * q + q0, p, q
        out.append((p, q))
    return out


def law(k):
    return log2(1 + 1 / (k * (k + 2)))


def tally(tower):
    """The shares of 1, 2, 3, 4 and of all larger numbers."""
    share = [tower.count(k) / len(tower) for k in (1, 2, 3, 4)]
    return [*share, 1 - sum(share)]


PI = pi_floors(1200)[:1001]
E = e_floors(1200)[:301]
CARDS = ['3.14', '3.1416', '3.14159', '3.14159265']
SHARES = tally(PI[1:])
LAW = [law(1), law(2), law(3), law(4), 1 - sum(map(law, (1, 2, 3, 4)))]

if __name__ == '__main__':
    print(PI[:30], len(PI))
    print(E[:30])
    assert len(PI) == 1001 and PI[:15] == [3, 7, 15, 1, 292, 1, 1, 1, 2, 1, 3, 1, 14, 2, 1]
    assert E[0] == 2 and all(E[3 * k - 2:3 * k + 1] == [1, 2 * k, 1] for k in range(1, 101))
    for n in (1, 2, 4, 12, 365):
        print(n, round((1 + 1 / n)**n, 4))
    c = convergents(E[:9])
    print([(p, q, round(p / q - e, 6)) for p, q in c])
    assert c[:6] == [(2, 1), (3, 1), (8, 3), (11, 4), (19, 7), (87, 32)]
    assert floors(Fraction(19, 7)) == [2, 1, 2, 2] and convergents(E[:5])[-1] == (19, 7) and convergents(E[:8])[-1] == (193, 71) and E[5] == 4 and E[8] == 6
    assert abs(193 / 71 - e) < .00003
    for n in (1, 2, 5, 100):  # interest on interest: each kind is less than half of the one before
        kinds = [1.0]
        for k in range(n):
            kinds.append(kinds[-1] * (n - k) / ((k + 1) * n))
        assert abs(sum(kinds) - (1 + 1 / n)**n) < 1e-9 and kinds[1] == 1
        assert all(b < a / 2 or a == 0 for a, b in zip(kinds[1:], kinds[2:], strict=False))
    assert Fraction('3.14155') < Fraction(pi) < Fraction('3.14165')
    for card in CARDS:
        print(card, floors(Fraction(card)))
    for low, high in (('3.14159', '3.14160'), ('3.14159265', '3.14159266'), ('3.1415926535', '3.1415926536')):
        print(low, high, floors(Fraction(low))[:7], floors(Fraction(high))[:7], sure(Fraction(low), Fraction(high)))
    print('counts of pi', [PI[1:].count(k) for k in (1, 2, 3, 4)], sum(a > 4 for a in PI[1:]), [round(s, 3) for s in SHARES], max(PI), PI.index(max(PI)))
    print('law', [round(v, 3) for v in LAW])
    print('e', [round(v, 3) for v in tally(E[1:])])
    rng = Random(7)
    many = []
    for _ in range(3000):
        many += floors(Fraction(rng.getrandbits(400), 2**400), 60)[1:]
    print('chance', [round(v, 3) for v in tally(many)])
    first = [floors(Fraction(rng.getrandbits(200) + 1, 2**200), 2)[1] for _ in range(20000)]
    print('first floor by chance', [round(v, 3) for v in tally(first)], [round(1 / (k * (k + 1)), 3) for k in (1, 2, 3, 4)])
    assert abs(sum(law(k) for k in range(1, 5000)) - 1) < 1e-3
    print(floors(Fraction(355, 113)), 355 / 113 - pi)
    assert sure(Fraction('2.718'), Fraction('2.719')) == [2, 1, 2, 1, 1] and floors(Fraction('2.718'))[5:] == [4, 1, 12] and E[299] == 200
    # [3; 7, 15, 1 repeating with 3]
    y = 3.0
    for _ in range(40):
        y = 3 + 1 / (7 + 1 / (15 + 1 / (1 + 1 / y)))
    print('repeating', y, y - pi)
    p, q, p0, q0 = *convergents([3, 7, 15, 1])[3], *convergents([3, 7, 15, 1])[2]
    print('equation', q, 'y^2 +', q0 - p, 'y -', p0)
    print('ok')
