"""The numbers of A1 2.7 that a reader can check: the bill for a table of n goods, the two halves, the clock, and the fifty grams."""
from fractions import Fraction as F
from random import Random


def bill(n):
    """Steps for a table without noughts: one step is a division, a multiplication or a subtraction."""
    return (n-1)*n*(4*n+7)//6, n*n


def solve(table):
    """Eliminate from top to bottom, go back up, and count each step on numbers that are not known to be nought."""
    t, n, down, up = [[F(v) for v in row] for row in table], len(table), 0, 0
    for k in range(n):
        for r in range(k+1, n):
            m = t[r][k]/t[k][k]; down += 1
            for c in range(k+1, n+1):
                t[r][c] -= m*t[k][c]; down += 2
    x = [F(0)]*n
    for k in reversed(range(n)):
        rest = t[k][n]
        for c in range(k+1, n):
            rest -= t[k][c]*x[c]; up += 2
        x[k] = rest/t[k][k]; up += 1
    return x, down, up


def clock(steps, seconds, start=8*3600+15*60):
    s = start+steps*seconds
    return s//3600, s//60 % 60, s % 60


assert bill(3) == (19, 9) and bill(10) == (705, 100) and bill(20) == (5510, 400) and bill(5) == (90, 25) and bill(40) == (43420, 1600)
# the first good of a table: one division and one multiplication and one subtraction for each number that is left in the row
assert 9*(1+2*10) == 189 and 19*(1+2*20) == 779 and all(sum(m*(2*m+3) for m in range(1, n)) == bill(n)[0] for n in range(1, 60))
rnd = Random(27)
half = lambda: [[rnd.randint(1, 4) for _ in range(10)] for _ in range(10)]
true = [F(rnd.randint(1, 60), 10) for _ in range(20)]
A, B = half(), half()
whole = [r+[0]*10 for r in A]+[[0]*10+r for r in B]
load = [sum(a*x for a, x in zip(r, true, strict=True)) for r in whole]
xa, da, ua = solve([r+[s] for r, s in zip(A, load[:10], strict=True)])
xb, db, ub = solve([r+[s] for r, s in zip(B, load[10:], strict=True)])
assert xa+xb == true and (da, ua) == (db, ub) == bill(10)
x, d, u = solve([r+[s] for r, s in zip(whole, load, strict=True)])
assert x == true and (d, u) == bill(20)

# twice as many goods, about eight times the work; two halves are a little more than a quarter
assert 5910 == sum(bill(20)) and 805 == sum(bill(10)) and 7.3 < 5910/805 < 7.4 and .27 < 1610/5910 < .275
assert 7.99 < sum(bill(2000))/sum(bill(1000)) < 8
# the clock: Percy needs 5 seconds, each of the children 10
assert 5910*5 == 5910*10//2 == 8*3600+12*60+30 and clock(5910, 5) == (16, 27, 30)
assert 805*10 == 2*3600+14*60+10 and clock(805, 10, 8*3600+40*60) == (10, 54, 10)
# at that moment Percy has made 1,910 steps and works on the third good; at half past eight he was in row five
assert (39*60+10+2*3600)//5 == 1910 and 779+702 == 1481 < 1910 < 1481+17*37 and 4*41 < 15*60/5 < 5*41
assert 20*(10+9) == 380 and clock(380, 5, 10*3600+54*60+10) == (11, 25, 50)
assert 5910-1910 == 4000 and 5.5 < 4000*5/3600 < 6
# the largest table that Percy finishes before noon
assert max(n for n in range(2, 41) if clock(sum(bill(n)), 5) < (12, 0, 0)) == 15 and max(n for n in range(2, 41) if clock(sum(bill(n)), 10) < (12, 0, 0)) == 11
# a table of a thousand goods
assert sum(bill(1000)) == 668165500 and 211 < 668165500*10/31557600 < 212.5 and 105.5 < 668165500*5/31557600 < 106.5
assert 1 < sum(bill(1000))/(2*1000**3/3) < 1.01
# the table of the secret
assert 805*5 == 3600+7*60+5 and 45020 == sum(bill(40)) and 45020*5 == 62*3600+31*60+40

# fifty grams: ten bags of pepper and ten of mustard, then ten and eleven
two = lambda a, b, s, c, d, t: ((s*d-b*t)/F(a*d-b*c), (a*t-s*c)/F(a*d-b*c))
assert two(10, 10, 2000, 10, 11, 2100) == (100, 100) and two(10, 10, 2000, 10, 11, 2150) == (50, 150)
assert F(1050, 10) == 105 and two(10, 10, 2000, 5, 10, 1550) == (90, 110)
assert F(50, 5000) == F(1, 100) and F(50, 2000) == F(25, 1000)
# a pan of forty centimetres: the wind that lifts fifty grams, in metres a second
assert 2.4 < (2*.05*9.81/(1.2*3.1416*.2**2))**.5 < 2.7
# at home
assert solve([[1, 1, 1, 12], [2, 1, 1, 17], [1, 2, 3, 23]])[0] == [5, 3, 4] and solve([[1, 1, 10], [2, 1, 16]])[0] == [6, 4]
assert solve([[1, 1, 1, 1, 10], [1, 2, 3, 4, 30], [1, 3, 6, 10, 65], [1, 4, 10, 20, 119]])[0] == [1, 2, 3, 4]
assert [sum(bill(n)) for n in (2, 3, 4)] == [9, 28, 62]
# puzzles
assert clock(805, 5) == (9, 22, 5) and 7.6 < 45020/5910 < 7.63 and 7.8 < 45020*5/3600/8 < 7.85
assert 4*sum(bill(5)) == 460 and 460*10 == 3600+16*60+40
# the largest machine, by our own count
assert .9e22 < 2*24837120**3/3 < 1.1e22 and 2 < 2*24837120**3/3/1.353e18/3600 < 2.2
print('ok')
