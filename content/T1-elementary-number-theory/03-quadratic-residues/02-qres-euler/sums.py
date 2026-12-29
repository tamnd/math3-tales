"""The numbers of T1 3.2: the test at half of the round, in the hall of 13 and in the gallery of 19."""


def open_gates(p): return sorted({x*x % p for x in range(1, p)})
def way(a, p, n): return [pow(a, k, p) for k in range(1, n+1)]


# Oliver calls 1 to 9 before gate 2, for nothing
squares = [x*x % 19 for x in range(1, 10)]
assert squares == [1, 4, 9, 16, 6, 17, 11, 7, 5] and 2 not in squares and 10 == 19-9
assert open_gates(19) == [1, 4, 5, 6, 7, 9, 11, 16, 17]
# six beats in the yard of thirteen: the six chairs are Monday's open gates, and all others are on 12
assert [a for a in range(1, 13) if pow(a, 6, 13) == 1] == open_gates(13) == [1, 3, 4, 9, 10, 12]
assert {pow(a, 6, 13) for a in range(1, 13)} == {1, 12}
# the two ways in the gallery
assert way(2, 19, 9) == [2, 4, 8, 16, 13, 7, 14, 9, 18] and way(5, 19, 9) == [5, 6, 11, 17, 9, 7, 16, 4, 1]
# Alice doubles
assert 5*5 == 25 == 19+6 and 6*6 == 36 == 19+17 and 17*17 == 289 == 15*19+4 and 4*5 == 20 == 19+1
# the ninth call
assert 5 not in squares[:8] and 81 == 4*19+5 and (19-9)**2 % 19 == 5
# the test is right in every hall of an odd prime below 200
primes = [p for p in range(3, 200) if all(p % q for q in range(2, p))]
for p in primes:
    o = open_gates(p)
    assert all(pow(a, (p-1)//2, p) == (1 if a in o else p-1) for a in range(1, p))
# at home: cubes and seven
assert [x**3 % 7 for x in range(1, 7)] == [1, 1, 6, 1, 6, 6] and open_gates(7) == [1, 2, 4]
# puzzles
assert way(3, 19, 9) == [3, 9, 8, 5, 15, 7, 2, 6, 18]
assert 2*5 == 10 and 10 not in open_gates(19) and pow(10, 9, 19) == 18 and 4*5 % 19 == 1
assert 2**7 == 128 == 8*15+8
# "a thousand gates": 500 squares by pencil, and at most 20 multiplications for the test
assert max(bin(e).count('1')+e.bit_length()-2 for e in range(1, 512)) <= 20
# the play
for p, n in ((11, 5), (17, 8), (19, 9)): assert (p-1)//2 == n
# the card
assert 1833-1752 == 81
print('T1 3.2 ok')
