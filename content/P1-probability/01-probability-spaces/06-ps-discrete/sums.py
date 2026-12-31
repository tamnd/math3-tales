"""The numbers of P1 1.6: weights on endlessly many keys, their order, and keys in baskets."""
from fractions import Fraction as F
from math import log


def half(n):
    return F(1, 2 ** n)


def slow(n):
    return F(1, n * (n + 1))


def die(n):
    """The first six of a good die comes at throw n."""
    return F(5, 6) ** (n - 1) * F(1, 6)


def judge(n):
    return F(n == 3)


ORDER = [2, 1, 4, 3, 6, 5, 8, 7]  # the order in which Oliver picks up the keys


def basket(n):
    """The basket of a room: 1 for odd rooms, 2 for 2, 6, 10 and so on, 3 for 4, 12, 20 and so on."""
    k = 1
    while n % 2 == 0:
        n, k = n // 2, k + 1
    return k


if __name__ == '__main__':
    # equal weights of a thousandth
    assert 1000 * F(1, 1000) == 1 and 1001 * F(1, 1000) > 1
    # sums of the first n, and the rest
    for n in range(1, 200):
        assert sum(half(k) for k in range(1, n + 1)) == 1 - half(n)
        assert sum(slow(k) for k in range(1, n + 1)) == 1 - F(1, n + 1)
        assert sum(die(k) for k in range(1, n + 1)) == 1 - F(5, 6) ** n
        assert slow(n) == F(1, n) - F(1, n + 1)
    assert [half(n) for n in range(1, 5)] == [F(1, 2), F(1, 4), F(1, 8), F(1, 16)]
    assert [slow(n) for n in range(1, 5)] == [F(1, 2), F(1, 6), F(1, 12), F(1, 20)]
    assert [round(float(die(n)), 3) for n in range(1, 5)] == [.167, .139, .116, .096]
    assert [1 - sum(w(k) for k in range(1, 5)) for w in (half, slow, judge)] == [F(1, 16), F(1, 5), 0]
    assert round(float(F(5, 6) ** 4), 3) == .482
    # from room 10 on
    assert 1 - sum(half(k) for k in range(1, 10)) == F(1, 512) and 1 - sum(slow(k) for k in range(1, 10)) == F(1, 10)
    assert round(1 / 512, 3) == .002 and 1 - sum(slow(k) for k in range(1, 1000)) == F(1, 1000)
    # even rooms: 1/3 on the first board, about 0.307 on the second one
    assert abs(sum(half(k) for k in range(2, 80, 2)) - F(1, 3)) < F(1, 10 ** 12)
    assert abs(sum(1 / (k * (k + 1)) for k in range(2, 10 ** 6, 2)) - (1 - log(2))) < 1e-5 and round(1 - log(2), 3) == .307
    # another order
    s, run = 0, []
    for n in ORDER[:6]:
        s += half(n)
        run.append(s)
    assert run == [F(1, 4), F(3, 4), F(13, 16), F(15, 16), F(61, 64), F(63, 64)]
    # with weights below 0 the order counts: 1 - 1/2 + 1/3 - 1/4 and so on, or two above 0 and then one below
    n = 300000
    one = sum((-1) ** (k + 1) / k for k in range(1, n + 1))
    two = sum(1 / (4 * k - 3) + 1 / (4 * k - 1) - 1 / (2 * k) for k in range(1, n + 1))
    assert abs(one - .693) < .001 and abs(two - 1.040) < .001
    # baskets: 2/3, 4/15, 16/255 on the first board
    big = [sum(half(n) for n in range(1, 400) if basket(n) == k) for k in range(1, 9)]
    assert all(abs(a - b) < F(1, 10 ** 12) for a, b in zip(big, [F(2, 3), F(4, 15), F(16, 255)], strict=False))
    assert 1 - sum(big) < half(200) and F(2, 3) + F(4, 15) + F(16, 255) == F(254, 255)
    handfuls = [sum(half(n) for n in keys) for keys in ((1, 3, 5, 7), (2, 4, 6, 8))]
    assert handfuls == [F(85, 128), F(85, 256)] and sum(handfuls) == F(255, 256)
    assert [round(float(x), 3) for x in handfuls + [sum(handfuls)]] == [.664, .332, .996]
    for first, times, s in ((F(1, 2), 4, F(2, 3)), (F(1, 4), 16, F(4, 15)), (F(1, 16), 256, F(16, 255))):
        assert s == first + s / times
    assert [basket(n) for n in range(1, 13)] == [1, 2, 1, 3, 1, 2, 1, 4, 1, 2, 1, 3]
    # question 2: weights c/3^n from n = 0 on
    assert abs(sum(F(2, 3) * F(1, 3 ** n) for n in range(60)) - 1) < F(1, 10 ** 12)
    print('ok')
