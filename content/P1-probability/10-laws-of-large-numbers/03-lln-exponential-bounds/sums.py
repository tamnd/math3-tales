"""The numbers of P1 10.3: the red questions of the harbour office, the slate, Hoeffding's promise, and a count that is stopped at pleasure."""
import random
from fractions import Fraction as F
from math import ceil, comb, exp, lgamma, log, sqrt

FACTORS = (1.2, 1.5, 2, 3)


def old(d, doubt):
    """The number of throws that Chebyshev's promise asks for: 1/(4 n d^2) at most the doubt."""
    return ceil(1 / (4 * F(d) ** 2 * F(doubt)))


def new(d, doubt):
    """The number of throws that Hoeffding's promise asks for: 2 e^(-2 n d^2) at most the doubt."""
    return ceil(log(2 / F(doubt)) / (2 * float(F(d)) ** 2))


def band(n, doubt=.05):
    """How near the share is to the coin's number, by Hoeffding, but for the doubt."""
    return sqrt(log(2 / doubt) / (2 * n))


def far(n, d):
    """The exact chance that the share of a fair coin in n throws is at least d away from 1/2."""
    return F(sum(comb(n, k) for k in range(n + 1) if abs(F(k, n) - F(1, 2)) >= F(d)), 2 ** n)


def bernoulli(n):
    """The chance that the share of a thing with the chance 3/5 is off by more than 1/50 in n cases."""
    return sum(exp(lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) + k * log(.6) + (n - k) * log(.4))
               for k in range(n + 1) if abs(50 * k - 30 * n) > n)


def slate(factor, n=100, least=60):
    """The mean of the slate after n throws of a fair coin, divided by what it is at least after so many heads."""
    return ((1 + factor) / 2) ** n / factor ** least


def patient(nights, each=10):
    """The chance that a fair coin is called unfair on some morning, if one looks each morning and may stop."""
    p, out, r = [1.0], 0.0, []
    for n in range(1, nights * each + 1):
        q = [0.0] * (n + 1)
        for k, v in enumerate(p):
            if v > 1e-18:
                q[k] += v / 2
                q[k + 1] += v / 2
        if n % each == 0:
            w = band(n)
            for k in range(n + 1):
                if q[k] and abs(k / n - .5) > w:
                    out += q[k]
                    q[k] = 0
            r.append(out)
        p = q
    return r


def helpers(count=40, n=1000, start=1713):
    """The shares of heads of so many helpers, who throw a fair coin n times each."""
    r = random.Random(start)
    return [sum(r.random() < .5 for _ in range(n)) / n for _ in range(count)]


if __name__ == '__main__':
    assert old('1/100', '1/20') == 50_000 and new('1/100', '1/20') == 18_445
    assert old('3/100', '1/20') == 5556 and new('3/100', '1/20') == 2050
    assert old('1/100', '1/1000') == 2_500_000 and new('1/100', '1/1000') == 38_005
    assert old('1/1000', '1/20') == 5_000_000 and new('1/1000', '1/20') == 1_844_440
    assert 13 < 5000 / 365.25 < 14 and 5 < 1845 / 365.25 < 5.1
    assert abs(float(far(100, '1/10')) - .0569) < 5e-5 and 2.7e-10 < float(far(1000, '1/10')) < 2.8e-10
    assert [round(slate(f), 2) for f in FACTORS] == [.24, .13, .35, 29.90]
    assert abs(slate(1.5) - .1335) < 5e-5 and abs(exp(-2) - .1353) < 5e-5 and 1.75e-9 < slate(1.5, 1000, 600) < 1.85e-9
    assert abs(slate(1.5) ** 10 / slate(1.5, 1000, 600) - 1) < 1e-9
    assert min(range(105, 400, 5), key=lambda f: slate(f / 100)) == 150
    assert abs(band(10_000) - .0136) < 5e-5 and abs(band(1000) - .0429) < 5e-5
    assert (round(.5043 - band(10_000), 4), round(.5043 + band(10_000), 4)) == (.4907, .5179)
    assert abs(float(far(10_000, F(band(10_000)))) - .0067) < 5e-5  # one look, after 1000 nights
    assert 2 * exp(-2 * 18_445 / 10_000) <= .05 < 2 * exp(-2 * 18_444 / 10_000)
    r = patient(1000)
    assert abs(r[-1] - .117) < 5e-4 and next(i for i, x in enumerate(r, 1) if x > .05) > 1
    print('the doubt passes 1/20 in the morning', next(i for i, x in enumerate(r, 1) if x > .05))
    h = helpers()
    print('helpers that miss', sum(abs(x - .5) > band(1000) for x in h), 'worst', max(h), min(h))
    # Bernoulli's own case, with the promise of this tale; answers of the questions
    assert new('1/50', '1/1001') == 9503
    low = 1 / 1001  # 6519 cases are too few, some smaller numbers pass, and from 6520 on all of them do
    assert bernoulli(6490) > low > bernoulli(6491) and bernoulli(6519) > low and all(bernoulli(n) < low for n in range(6520, 6600))
    h40 = [x + band(1000) for x in helpers() if x + band(1000) < .5]
    assert len(h40) == 1 and round(h40[0], 5) == .49995
    assert (ceil(old('1/50', '1/20')), new('1/50', '1/20')) == (12_500, 4612)
    print('ok')
