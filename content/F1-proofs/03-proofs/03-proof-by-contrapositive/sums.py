"""Every number and every claim of F1 3.3 that a reader can check."""
ROWS = 14                                                                 # what Oliver counted first, and what it was in the end
assert ROWS*ROWS == 196 == 2*98 and ROWS == 2*7                           # the square of the mason: 98 pairs, seven rows on each side
assert 15*15 == 225 == 2*112+1                                            # with fifteen rows one stone would have been alone

for n in range(-200, 201):
    assert ((n*n) % 2 == 0) == (n % 2 == 0)                               # both ways
    if n % 2: k = (n-1)//2; assert n == 2*k+1 and n*n == 2*(2*k*k+2*k)+1  # the planks of Alice
    else: k = n//2; assert n*n == 2*(2*k*k)                               # the plank of Oliver, the way back
assert 7*7 == 49 == 2*24+1 and 2*3*3+2*3 == 24                            # figure 3: seven rows, 24 pairs and one
assert 6*6 == 36 == 2*18

assert all(not (a+b >= 20) or a >= 10 or b >= 10 for a in range(60) for b in range(60))      # the secret: twenty apples in two baskets
assert 9+9 == 18 < 20
# puzzle 1: the pairs of sentences
D = range(-60, 61)
assert all(n % 2 == 0 for n in D if n % 4 == 0) and all(n % 4 for n in D if n % 2) and 6 % 2 == 0 and 6 % 4
# puzzle 2: if 3n+2 is odd, then n is odd
assert all((3*n+2) % 2 == 0 and 3*n+2 == 2*(3*(n//2)+1) for n in D if n % 2 == 0)
# puzzle 3: if a times b is even, then a or b is even
assert all((a*b) % 2 == 1 for a in D if a % 2 for b in D if b % 2)

# the play: each sentence and its four slips, on the numbers of the page
R = range(1, 13)
assert all(n % 2 == 0 for n in R if n % 4 == 0) and [n for n in R if n % 2 == 0 and n % 4] == [2, 6, 10]
P = [(a, b) for a in R for b in R]
assert all(a > 5 or b > 5 for a, b in P if a+b > 10) and all(a+b <= 10 for a, b in P if a <= 5 and b <= 5)
assert 6+1 <= 10 and 1+12 > 10
