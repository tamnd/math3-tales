"""The chest of F1 4.2, the multiples of 6, the empty box, and two sets that are almost equal."""
from fractions import Fraction as F

TIN = frozenset({'button', 'needle'})
SHUT = frozenset({'clock', 'lamp', TIN})
POURED = frozenset({'clock', 'lamp'}) | TIN
TABLE = [('button' in SHUT, 'button' in POURED), (TIN in SHUT, TIN in POURED), (TIN <= SHUT, TIN <= POURED)]
SIXES = {n for n in range(-12, 25) if n % 6 == 0}
EVEN = {n for n in range(-12, 25) if n % 2 == 0}

if __name__ == '__main__':
    assert TABLE == [(False, True), (True, False), (False, True)]
    assert len(SHUT) == 3 and len(POURED) == 4 and 'button' in TIN
    box = {1, frozenset({1})}
    assert len(box) == 2 and frozenset({1}) in box and frozenset({1}) <= box
    assert all(6 * k == 2 * (3 * k) for k in range(-1000, 1001))
    assert SIXES < EVEN and 4 in EVEN - SIXES and all(6 * k != 4 for k in range(-9, 9))
    assert SIXES == {-12, -6, 0, 6, 12, 18, 24} and -18 % 6 == 0 == 600 % 6
    grey = frozenset()
    assert all(grey <= box for box in (TIN, SHUT, POURED, grey)) and grey not in SHUT
    # the numbers with a square below 4 are those between -2 and 2, tested on quarters
    quarters = [F(k, 4) for k in range(-40, 41)]
    low, near, wide = ({x for x in quarters if t(x)} for t in (lambda x: x * x < 4, lambda x: -2 < x < 2, lambda x: -3 < x < 3))
    assert low == near and low < wide and F(5, 2) in wide - low and 2.5 ** 2 == 6.25
    # the questions at the end
    b = {1, frozenset({2})}
    assert grey <= b and grey not in b and frozenset({2}) in b and not frozenset({2}) <= b
    assert all(4 * k == 2 * (2 * k) for k in range(-99, 99)) and all(4 * k != 2 for k in range(-9, 9))
    assert set('ab') == set('bab')
