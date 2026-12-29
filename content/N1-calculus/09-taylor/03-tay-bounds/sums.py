"""Every number of N1 9.3: the bells, the stamp 3, two results with ten and thirteen digits, and the puzzles."""
from decimal import Decimal, getcontext
from math import factorial

getcontext().prec = 40
E = Decimal(1).exp()


def column(n, d):                               # each line is the last one divided by k and rounded, in units of the last place
    t = [10**d]
    for k in range(1, n+1):
        t.append((2*t[-1]+k)//(2*k))
    return t


assert 60-13 == 47 and 11+1+1 == 13

# the bells: less than 3/n between the two rows, ten digits, one bell in an hour
bells = 30_000*10**6
assert Decimal(3)/bells == Decimal('1e-10') and 3.4e6 < bells/8766 < 3.45e6

# what is missing at most
assert .004 < 3/factorial(6) < .0043 and 3/factorial(11) < 1e-7
assert factorial(14) == 87_178_291_200 and f'{3/factorial(14):.11f}' == '0.00000000003'
s = [sum(Decimal(1)/factorial(k) for k in range(n+1)) for n in range(18)]
assert all(Decimal(1)/factorial(n+1) < E-s[n] < Decimal(3)/factorial(n+1) for n in range(1, 18))

# first try: ten digits, eleven rounded lines
ten = column(13, 10)
assert ten[3] == 1666666667 and sum(ten) == 27182818286 and str(E)[:12] == '2.7182818284'
true = [Decimal(10**10)/factorial(k) for k in range(14)]
assert all(t == u for t, u in zip(ten[:3], true, strict=False)) and all(t != u and abs(t-u) < 1 for t, u in zip(ten[3:], true[3:], strict=True))
assert len(ten[3:]) == 11 and len(range(sum(ten)-11, sum(ten)+12)) > 20

# second try: thirteen digits
col = column(13, 13)
assert col[3:] == [1666666666667, 416666666667, 83333333333, 13888888889, 1984126984, 248015873, 27557319, 2755732, 250521, 20877, 1606]
assert sum(col) == 27182818284468 and all(abs(t-Decimal(10**13)/factorial(k)) < 1 for k, t in enumerate(col))
miss = -(-3*10**13//factorial(14))
low, high = sum(col)-11, sum(col)+11+miss
assert miss == 345 and (low, high) == (27182818284457, 27182818284824) and low//1000 == high//1000 == 27182818284
assert low < E*10**13 < high
last = [t % 10 for t in col]
assert last[-1]+last[-2] == 13 and last[-3] == 1 and last[-4] == 2 and sum(last) == 58
assert 0 < E*10**10-27182818284 < 1

# the verse: count the letters
assert ''.join(str(len(w)) for w in 'By evening a thousand or thirteen I answered by dividing down'.split()) == '27182818284'

# puzzles
assert 3/factorial(15) > 1e-12 > 3/factorial(16) and round(3e12/factorial(15), 1) == 2.3 and round(3e13/factorial(16), 1) == 1.4
r = Decimal('1.1').sqrt()
assert Decimal(1)+Decimal('.05')-Decimal('.00125') == Decimal('1.04875') and round(.375*.1**3/6, 9) == .0000625
assert str(r)[:8] == '1.048808' and round(r-Decimal('1.04875'), 5) == Decimal('.00006')
four = column(5, 4)
assert four[3:] == [1667, 417, 83] and sum(four) == 27167 and -(-3*10**4//factorial(6)) == 42 and 27167-3 == 27164 and 27167+3+42 == 27212
assert 2**35 > 3e10
print('sums ok')
