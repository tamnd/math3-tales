"""The numbers of N1 13.4. Newton's slide on f(d) = d*d*(3 - d) - 2.4, the ball of 13.2."""
from decimal import Decimal, getcontext

getcontext().prec = 60
D = Decimal


def f(d):
    return d * d * (3 - d) - type(d)('2.4')


def steep(d):
    return 6 * d - 3 * d * d


def slide(d):
    """The zero of the tangent at d."""
    return d - f(d) / steep(d)


def run(start, n):
    out = [D(start)]
    for _ in range(n):
        out.append(slide(out[-1]))
    return out


FROM_HIGH = run('1.5', 5)
DEEP = run('1.5', 9)[-1]
ABOVE, BELOW = run('0.1', 12)[-1], run('1.9', 12)[-1]     # the two other zeros of the curve
CAREFUL = run('0.1', 6)

if __name__ == '__main__':
    assert abs(f(DEEP)) < D('1e-50') and abs(f(ABOVE)) < D('1e-50') and abs(f(BELOW)) < D('1e-50')
    print('ball', DEEP, 'above', ABOVE, 'below', BELOW)
    for start in ('1.5', '1', '0.1', '1.9', '0.2', '0.3', '0.5', '0.8', '1.8', '1.99', '1.13379'):
        print(start, [f'{x:.10f}' for x in run(start, 6)])
    for a, b in zip(FROM_HIGH, FROM_HIGH[1:], strict=False):
        print(f'{a:.12f} error {abs(a - DEEP):.2e}  next/square {abs(b - DEEP) / (a - DEEP)**2:.4f}')
    # from 1.5: f = 0.975, slope 2.25
    assert f(D('1.5')) == D('0.975') and steep(D('1.5')) == D('2.25')
    assert steep(D(2)) == 0 and steep(D(0)) == 0
    # the constant: half the bend over the slope, at the zero
    k = abs((6 - 6 * DEEP) / 2 / steep(DEEP))
    print('constant', k)
    assert abs(k - D('0.1366')) < D('0.0001')
    # the promise of the box on [1, 1.5]: bend at most 3, slope at least 2.25
    assert min(steep(D(k) / 100) for k in range(100, 151)) == D('2.25') and max(abs(6 - 6 * D(k) / 100) for k in range(100, 151)) == 3
    # the table of the four slides, and the reason with numbers
    rows = [(f'{x:.10f}', f'{f(x):.10f}', f'{steep(x):.10f}', f'{f(x) / steep(x):.10f}') for x in FROM_HIGH[:4]]
    print(rows)
    assert rows[1:] == [('1.0666666667', '-0.2002962963', '2.9866666667', '-0.0670634921'), ('1.1337301587', '-0.0012011213', '2.9463487339', '-0.0004076643'),
                        ('1.1341378230', '-0.0000000667', '2.9460211333', '-0.0000000227')]
    a = FROM_HIGH[1]
    gap = f(DEEP) - f(a) - steep(a) * (DEEP - a)
    assert abs(abs(gap) - D('0.0012')) < D('0.00005') and abs(abs(gap) / (DEEP - a)**2 - D('0.25')) < D('0.03') and abs(DEEP - a - D('0.0675')) < D('0.0001')
    assert f(D('0.1')) == D('-2.371') and steep(D('0.1')) == D('0.57') and f'{CAREFUL[1]:.10f}' == '4.2596491228'
    # the same gap from the numbers of the text, and the curve of the square at 0.1 and 0.01
    assert f'{D("2.9867") * D("0.06747"):.4f}' == '0.2015' and D('0.2015') - D('0.2003') == D('0.0012') and round(D('0.0675')**2, 4) == D('0.0046')
    assert D('0.1')**2 == D('0.01') and D('0.01')**2 == D('0.0001') and D('0.2') / D('0.002') == 100 and D('0.002') / D('0.0000001') == 20000
    # the box: the interval of radius 0.366 round the zero
    ball = [DEEP - D('0.366') + D('0.732') * k / 500 for k in range(501)]
    low, bend = min(map(steep, ball)), max(abs(6 - 6 * x) for x in ball)
    print('slope at least', low, 'bend at most', bend)
    assert low > D('2.249') and bend < D('3.001') and D('3.001') / 2 / D('2.249') * D('0.367') < D('0.25')
    # the ladder first: from the tenth middle of 13.2
    first, second = run('1.1337890625', 2)[1:]
    assert f'{first:.10f}' == '1.1341378291' and f'{second:.10f}' == f'{DEEP:.10f}' == '1.1341378457'
    # the exercises
    assert D(3) / 2 - (D(9) / 4 - 2) / 3 == D(3) / 2 - D(1) / 12 and abs(D(17) / 12 - D(2).sqrt() - D('0.0025')) < D('0.0001')
    # the bill: ten digits by halving
    n = 0
    while D(1) / 2**(n + 1) > D('5e-10'):
        n += 1
    print('halvings for ten digits', n)
