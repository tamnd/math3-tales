"""The numbers of T1 2.4: which dials have somebody who visits everyone."""
from math import gcd, lcm


def way(a, n):
    w = [1 % n]
    while (x := w[-1]*a % n) != 1 % n: w.append(x)
    return w


def units(n): return [a for a in range(1, n+1) if gcd(a, n) == 1]
def order(a, n): return len(way(a, n))
def good(n): return [a for a in units(n) if order(a, n) == len(units(n))]


def split(n):
    """The prime powers of n."""
    out, q = [], 2
    while n > 1:
        k = 1
        while n % q == 0: n, k = n//q, k*q
        if k > 1: out.append(k)
        q += 1
    return out


# the gate: the pegs 3, 5 and 7 are home after two steps, the left plate after four
assert [order(a, 8) for a in (1, 3, 5, 7)] == [1, 2, 2, 2] and 9 % 8 == 1 and 11 % 8 == 3 and 25-3*8 == 49-6*8 == 1
assert 13*13 == 169 == 21*8+1 and 101*101 == 10201 and 13*13-1 == 12*14 and all((a*a-1) % 8 == 0 for a in range(1, 2001, 2))
# the mugs: 3 turns the first one, 5 the second one, 7 both
mug = {1: (0, 0), 3: (1, 0), 5: (0, 1), 7: (1, 1)}
assert all(mug[a*b % 8] == ((mug[a][0]+mug[b][0]) % 2, (mug[a][1]+mug[b][1]) % 2) for a in mug for b in mug)
# the list on the menu
assert way(2, 9) == [1, 2, 4, 8, 7, 5] and 3 in good(10) and 3 in good(14) and [max(order(a, n) for a in units(n)) for n in (12, 15)] == [2, 4]
odd = [p for p in range(3, 400) if all(p % q for q in range(2, p))]
rule = {2, 4} | {m*p**k for p in odd for k in range(1, 6) for m in (1, 2)}
assert all(bool(good(n)) == (n in rule) for n in range(2, 400))
assert [n for n in range(2, 29) if not good(n)] == [8, 12, 15, 16, 20, 21, 24, 28]
assert all(len(units(n)) % 2 == 0 for n in range(3, 400)) and len(units(2)) == 1
# the table
assert [len(units(n)) for n in (8, 9, 10, 12, 14, 15, 16, 18, 20)] == [4, 6, 4, 4, 6, 8, 8, 6, 8]
assert [max(order(a, n) for a in units(n)) for n in (8, 9, 10, 12, 14, 15, 16, 18, 20)] == [2, 6, 4, 2, 6, 4, 4, 6, 4]
# the secret
assert all(max(order(a, 2**k) for a in units(2**k)) == 2**(k-2) for k in range(3, 11))
for n in (12, 15, 20, 21, 24, 28, 35, 63):
    m = split(n)
    m1, m2 = m[0], n//m[0]
    top = lcm(len(units(m1)), len(units(m2)))
    assert m1 > 2 and m2 > 2 and top <= len(units(n))//2 and all(pow(a, top, n) == 1 for a in units(n))
assert 11 in good(18) and all(pow(10, 486//q, 487) != 1 for q in (2, 3)) and pow(10, 486, 487**2) == 1
# the coins: turning over never shows more than two pictures, turning and changing places shows four
seen, c = [], (0, 0)
while c not in seen: seen.append(c); c = (c[1], 1-c[0])
assert len(seen) == 4 and c == (0, 0)
# puzzles
assert [bool(good(n)) for n in (18, 25, 28, 50, 100)] == [True, True, False, True, False]
assert [order(2, n) for n in (3, 9, 27)] == [2, 6, 18] and way(3, 16) == [1, 3, 9, 11] and [a for a in units(16) if order(a, 16) == 4] == [3, 5, 11, 13]
# the play: three of the six gates have a peg
assert [bool(good(n)) for n in (8, 9, 10, 12, 14, 15)] == [False, True, True, False, True, False]
# the cards
assert 8*6+1 == 49 and all(8*(k*(k+1)//2)+1 == (2*k+1)**2 for k in range(1, 100))
assert 2**31 == 2147483648 and pow(65539, 2**29, 2**31) == 1 and pow(65539, 2**28, 2**31) != 1 and 2**29*4 == 2**31
print('T1 2.4 ok')
