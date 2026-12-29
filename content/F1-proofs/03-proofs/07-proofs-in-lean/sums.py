"""Every number and every claim of F1 3.7 that a reader can check. The Lean listings were run on their own, with Lean 4.36.0 and Mathlib."""
Z = range(-60, 61)
even, odd = (lambda n: any(n == 2*k for k in range(-9999, 9999))), (lambda n: any(n == 2*k+1 for k in range(-9999, 9999)))
# Wednesday with all its nails
assert all(even(n) != odd(n) for n in range(-20, 21))                     # each number is one of the two, and none is both
assert all((2*k+1)**2 == 2*(2*k*k+2*k)+1 for k in Z)
assert all(n % 2 == 0 for n in Z if n*n % 2 == 0)
assert 14 % 2 == 0 and 14*14 == 196
# number 41 has 43 laths, of 41 fibres each; from Friday three o'clock to one at night
assert 41*41+41+41 == 41*43 and (24-15)+24+1 == 34
# puzzles
assert [x for x in Z if x*x == 4*x] == [0, 4]
assert all((n*n+n) % 2 == 0 for n in Z)
# the play: each paper, for all small numbers that fit what is given
R = range(-12, 13)
for n in R:
    if n % 2: k = (n-1)//2; assert n == 2*k+1 and n*n == 2*(2*k*k+2*k)+1 and n*n % 2
    assert n*(n+1) % 2 == 0 and (n % 2 == 0 or (n+1) % 2 == 0)
assert all(b == c for a in range(1, 9) for b in R for c in R if a*b == a*c) and 0*1 == 0*2
assert all(m+n == 2*((m-1)//2+(n-1)//2+1) and m and n for m in R for n in R if m % 2 and n % 2)
assert all((x*x == 4*x) == (x*x-4*x == 0) == (x*(x-4) == 0) for x in R) and 0*0 == 4*0 and 0 != 4
assert all((x*x-9 == 0) == ((x-3)*(x+3) == 0) for x in R) and [x for x in R if x*x == 9] == [-3, 3]
assert all(x+3 != 0 for x in R if x > 0) and 3-3 == 0
# Euclid IX.22: an even number of odd numbers
assert all(sum((3, 5, 7, 11, 1, 9)[:j]) % 2 == 0 for j in (2, 4, 6))
# the paper on Kepler's problem: from the announcement to the report
assert 2015-1998 == 17
