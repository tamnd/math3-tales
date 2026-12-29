"""The numbers of D1 6.5, worked out again."""
from decimal import Decimal, getcontext
from fractions import Fraction as Q
from math import isqrt

getcontext().prec = 60
ROOT = Decimal(5).sqrt()
PHI, PSI = (1+ROOT)/2, (1-ROOT)/2

fib = [0, 1]
while len(fib) < 101: fib.append(fib[-1]+fib[-2])
paths = [1, 1]  # the number of patterns for n steps, with plain short and long stones
while len(paths) < 33: paths.append(paths[-1]+paths[-2])
assert paths == fib[1:34] and paths[10] == 89 and paths[32] == 3524578 and fib[11] == 89

# Between one and two: the number times itself, against the number and one more
rows = {'1.5': ('2.25', '2.5'), '1.6': ('2.56', '2.6'), '1.7': ('2.89', '2.7'), '1.61': ('2.5921', '2.61')}
rows |= {'1.62': ('2.6244', '2.62'), '1.618': ('2.617924', '2.618'), '1.619': ('2.621161', '2.619')}
for r, (square, more) in rows.items(): assert Decimal(r)**2 == Decimal(square) and Decimal(r)+1 == Decimal(more)
assert [Decimal(r)**2 < Decimal(r)+1 for r in rows] == [True, True, False, True, False, True, False]
assert all(d*d % 10 for d in range(1, 10))  # the last digit of a square is never lost, so the number never ends
assert Decimal('-0.618')**2 == Decimal('0.381924') and Decimal('-0.618')+1 == Decimal('0.382')
assert abs(PHI**2-PHI-1) < Decimal('1e-50') and abs(PSI**2-PSI-1) < Decimal('1e-50') and abs((2*PHI-1)**2-5) < Decimal('1e-50')
assert abs(PHI+PSI-1) < Decimal('1e-50') and abs(PHI*PSI+1) < Decimal('1e-50')

# The mixture, and the whole number that is nearest
for n in range(33): assert abs((PHI**(n+1)-PSI**(n+1))/ROOT-paths[n]) < Decimal('1e-40')
for n in range(101): assert round(PHI**n/ROOT) == fib[n] and abs(PSI**n/ROOT) < Decimal('0.5')
assert [str(round(PHI**(n+1)/ROOT, 3)) for n in (1, 2, 3, 4, 10)] == ['1.171', '1.894', '3.065', '4.960', '88.998']
assert Decimal('5e-8') < abs(PSI**33/ROOT) < Decimal('6e-8')


def edmund(phi, n):
    """The count for n steps with only a few digits; the root of five is twice the number less one."""
    p = Decimal(phi)
    return round(p**(n+1)/(2*p-1))


assert edmund('1.618', 10) == 89 and [edmund(p, 32) for p in ('1.618', '1.61803', '1.618034')] == [3522243, 3524304, 3524579]
assert 3524578-3522243 == 2335
assert [k for k in range(1, 15) if edmund(str(round(PHI, k)), 32) == paths[32]][0] == 8 and str(round(PHI, 8)) == '1.61803399'
p, first = 1.0, None  # with the 16 digits of an ordinary computer number it goes wrong between 70 and 80
for n in range(101):
    if first is None and round(p/5**.5) != fib[n]: first = n
    p *= (1+5**.5)/2
assert 70 < first < 80

# The two columns: a and b stand for (a + b·√5)/2
col = [(1, 1)]
while len(col) < 33:
    a, b = col[-1]
    assert (a+5*b) % 2 == 0 == (a+b) % 2
    col.append(((a+5*b)//2, (a+b)//2))
assert col[:7] == [(1, 1), (3, 1), (4, 2), (7, 3), (11, 5), (18, 8), (29, 13)] and [b for _, b in col] == fib[1:34]
for k, (a, b) in enumerate(col, 1): assert a*a-5*b*b == (-4 if k % 2 else 4) and a == round(PHI**k+PSI**k)
jump, seen, k = (3, 1), [], 2
while k <= 32:
    assert jump == col[k-1]; seen.append((k, *jump))
    a, b = jump
    assert (a*a+5*b*b)//2 == a*a-2
    jump, k = (a*a-2, a*b), 2*k
assert seen == [(2, 3, 1), (4, 7, 3), (8, 47, 21), (16, 2207, 987), (32, 4870847, 2178309)]
assert (4870847+2178309)//2 == 3524578 and 4870847+2178309 == 7049156

# The secret, the play and the puzzles
for m in range(50):
    x, y = fib[m], fib[m+1]
    assert fib[2*m] == x*(2*y-x) and fib[2*m+1] == x*x+y*y
assert fib[100] == 354224848179261915075 and len(str(fib[100])) == 21
for n in range(2, 12): assert abs(PHI**n-(fib[n]*PHI+fib[n-1])) < Decimal('1e-50')
quotients = [Q(paths[n+1], paths[n]) for n in range(1, 11)]
assert quotients[:5] == [2, Q(3, 2), Q(5, 3), Q(8, 5), Q(13, 8)] and quotients[9] == Q(144, 89)
assert [q*q > q+1 for q in quotients] == [True, False]*5 and abs(Decimal(144)/89-PHI) < Decimal('0.00006')
assert isqrt(5*10**16) == 223606797 and 565+67 == 632 and round(100*565/768) == 74
print('ok')
