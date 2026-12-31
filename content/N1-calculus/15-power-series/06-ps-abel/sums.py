"""The numbers of N1 15.6: totals at the edge, heights on the way to it, and the weights that join them."""
from math import log, pi, sqrt


def label(n):
    """The labels 0, 1, -1/2, 1/3, ... of the area lamp of 1/(1 + x)."""
    return (-1) ** (n + 1) / n if n else 0.


def totals(count, c=label):
    out, s = [], 0.
    for n in range(count):
        s += c(n)
        out.append(s)
    return out


def light(x, c=label, count=60000):
    """The height at mark x with all wicks, inside the ring."""
    s, p = 0., 1.
    for n in range(count):
        s += c(n) * p
        p *= x
        if p < 1e-18:
            break
    return s


def weight(x, n):
    return (1 - x) * x ** n


def root(count):
    c = [1.]
    for n in range(count - 1):
        c.append(c[-1] * (.5 - n) / (n + 1))
    return c


S = totals(3001)

if __name__ == '__main__':
    assert [f'{v:.4f}' for v in S[:8]] == ['0.0000', '1.0000', '0.5000', '0.8333', '0.5833', '0.7833', '0.6167', '0.7595']
    assert [f'{S[n]:.4f}' for n in (100, 101, 1000, 1001)] == ['0.6882', '0.6981', '0.6926', '0.6936'], [S[n] for n in (100, 101, 1000, 1001)]
    assert [f'{light(x):.4f}' for x in (.5, .9, .99, .999)] == ['0.4055', '0.6419', '0.6881', '0.6926'], [light(x) for x in (.5, .9, .99, .999)]
    assert all(abs(light(x) - log(1 + x)) < 1e-12 for x in (.5, .9, .99, .999)) and f'{log(2):.4f}' == '0.6931'
    # the height is the weighted mean of the totals
    for x in (.5, .9, .99):
        assert abs(sum(weight(x, n) * S[n] for n in range(3000)) - light(x)) < 1e-12
    first = [weight(.5, n) * S[n] for n in range(6)]
    assert [f'{v:.4f}' for v in first] == ['0.0000', '0.2500', '0.0625', '0.0521', '0.0182', '0.0122'] and f'{sum(first):.4f}' == '0.3951', (first, sum(first))
    assert [f'{100 * (1 - x ** 10):.1f}' for x in (.5, .9, .99, .999)] == ['99.9', '65.1', '9.6', '1.0']
    # from total 100 on nobody is farther off than 1/100, the ones before at most 1
    assert all(abs(v - log(2)) <= 1 / (n + 1) for n, v in enumerate(S)) and all(1 - x ** 100 <= 100 * (1 - x) for x in (.9, .99, .999, .9999))
    x = .9999
    assert abs(light(x, count=600000) - log(2)) < 100 * (1 - x) + .01
    # pi/4 with the odd wicks, and the root of 2
    q = sum((-1) ** k / (2 * k + 1) for k in range(1000))
    assert f'{q:.4f}' == '0.7851' and f'{pi / 4:.4f}' == '0.7854' and abs(q - pi / 4) < 1 / 3999
    r = root(3000)
    assert all(abs(r[n + 1]) < abs(r[n]) and r[n] * r[n + 1] < 0 for n in range(1, 2999)) and abs(r[2999]) < 2e-6
    assert abs(sum(r) - sqrt(2)) < 2e-6 and f'{sum(r[:11]):.3f}' == '1.410', sum(r[:11])
    assert abs(light(.999, lambda n: (-1) ** n) - 1 / 1.999) < 1e-12
    # answers
    third = lambda n: (-1) ** (n // 3) / n if n % 3 == 1 else 0.
    assert abs(light(.9999, third, 400000) - sum(1 / (1 + ((k + .5) / 1000) ** 3) for k in range(1000)) / 1000) < 1e-4
    assert f'{1 - .99 ** 50:.3f}' == '0.395' and 1 - .9998 ** 50 < .01
    assert abs(light(.999, lambda n: (-1) ** n * (n + 1)) - 1 / 1.999 ** 2) < 1e-9
    print('ok')
