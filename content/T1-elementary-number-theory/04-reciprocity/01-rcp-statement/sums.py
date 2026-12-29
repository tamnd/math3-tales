"""The numbers of T1 4.1: the two books, the six fields that quarrel, and gate 219 in the hall of 383."""


def prime(n): return n > 1 and all(n % d for d in range(2, int(n**.5)+1))
def gates(p): return {x*x % p for x in range(1, p)}
def opens(a, p): return a % p in gates(p)


HIS, HERS = [3, 5, 11, 13, 73], [7, 17, 19, 23, 383]
assert all(prime(p) for p in HIS+HERS) and 11*20-1 == 219 == 3*73
his = {(p, q): opens(q, p) for p in HIS for q in HERS}
hers = {(p, q): opens(p, q) for p in HIS for q in HERS}
# four Sundays the same, and then 11 and 7
assert [(his[k], hers[k]) for k in ((5, 17), (13, 23), (5, 7), (73, 19))] == [(False, False), (True, True), (False, False), (True, True)]
assert [x*x % 11 for x in range(1, 6)] == [1, 4, 9, 5, 3] and not his[11, 7] and hers[11, 7] and gates(7) == {1, 4, 2} and 11 % 7 == 4
# the table: twenty fields, six of them red, and they are the rows 3 and 11 and the columns 7, 19 and 23
red = [(p, q) for p in HIS for q in HERS[:4] if his[p, q] != hers[p, q]]
assert red == [(p, q) for p in (3, 11) for q in (7, 19, 23)] and len(red) == 6 and 20-6 == 14
assert [n for n in HIS+HERS if n % 4 == 3] == [3, 11, 7, 19, 23, 383] and [n % 4 for n in (5, 13, 73, 17)] == [1]*4 and 383 == 380+3
assert all(opens(p-1, p) == (p % 4 == 1) for p in HIS+HERS)
# the empty column
assert [his[p, 383] for p in HIS] == [False, False, True, False, True] and [hers[p, 383] for p in HIS] == [True, False, False, False, True]
assert 383 % 3 == 2 and 383 % 73 == 18 and 23*23-7*73 == 18 and opens(219, 383) and len(gates(383)) == 191
# the law, for all odd primes below 200
P = [p for p in range(3, 200) if prime(p)]
assert all((opens(p, q) == opens(q, p)) == (not (p % 4 == q % 4 == 3)) for p in P for q in P if p != q)
assert all((opens(3, p)) == (p % 12 in (1, 11)) for p in P if p > 3) and all(opens(5, p) == (p % 10 in (1, 9)) for p in P if p != 5)
# the play on paper, try it at home, puzzles
assert 29 % 13 == 3 and opens(29, 13) and opens(13, 29) and 31 % 11 == 9 and opens(31, 11) and not opens(11, 31)
assert len(gates(13)) == 6 and len(gates(17)) == 8 and 17 % 13 == 4 and opens(17, 13) and opens(13, 17)
assert 103 % 5 == 3 and gates(5) == {1, 4} and not opens(5, 103) and opens(7, 19) and not opens(19, 7) and 8*8-57 == 7 and 29 % 4 == 1
# the card
assert prime(10223) and (10223-1)//2 == 5111
print('T1 4.1 ok')
