"""The numbers of T1 5.3: the numbers that are their own sum, the recipe for the even ones, and the odd ones up to 2,000."""


def divisors(n): return [d for d in range(1, n+1) if n % d == 0]
def below(n): return sum(divisors(n))-n
def prime(n): return n > 1 and all(n % d for d in range(2, int(n**.5)+1))


# the clerk's first entry, the form of Alice, the old man of Monday
assert divisors(361) == [1, 19, 361] and below(361) == 20 and below(12) == 16 == 1+2+3+4+6 and below(360) == 810
# the eight visitors of Wednesday are odd, and all too small
day = [(1, 0), (3, 1), (23, 1), (69, 27), (73, 1), (219, 77), (1679, 97), (5037, 2067)]
assert [d for d, _ in day] == divisors(5037) and all(below(n) == s < n for n, s in day) and 5037 == 3*23*73
# the four pictures and their tags
assert [n for n in range(1, 10000) if below(n) == n] == [6, 28, 496, 8128]
assert (6, 28, 496, 8128) == (2*3, 2**2*7, 2**4*31, 2**6*127) and all(map(prime, (3, 7, 31, 127)))
assert 1+2+4 == 7 and 7+7 == 14 and 14+14 == 28 and divisors(28) == [1, 2, 4, 7, 14, 28]
assert 1+2+4+8+16 == 31 and 31+31+62+124+248 == 496 and below(496) == 496
# the picture that does not work, and the fifth one that does
assert 8*15 == 120 and below(120) == 240 and 1+2+4+8+15+30+60 == 120 and below(32*63) > 32*63 == 2016
assert prime(8191) and 2**13-1 == 8191 and 4096*8191 == 33550336 and 90**2 < 8191 < 91**2
n = 33550336
assert sum(d+n//d for d in range(1, int(n**.5)+1) if n % d == 0)-n == n
assert [k for k in range(2, 14) if prime(2**k-1)] == [2, 3, 5, 7, 13] and 2047 == 23*89
# the odd ones: the ladder of Alice
ladder = [(3, 1), (15, 9), (45, 33), (105, 87), (315, 309), (945, 975)]
assert all(below(n) == s for n, s in ladder) and 315-309 == 6 and 975-945 == 30 and 945 == 3*315 == 3*3*3*5*7
odd = range(1, 2000, 2)
assert len(odd) == 1000 and [n for n in odd if below(n) > n] == [945, 1575] and not [n for n in odd if below(n) == n]
assert below(1155) == 1149 and [n for n in odd if n > 15 and abs(below(n)-n) <= 6] == [315, 1155]
# the puzzles
assert (below(8), below(20), below(70)) == (7, 22, 74)
assert (2**8-1, 2**9-1, 2**10-1) == (255, 511, 1023) and 255 % 3 == 511 % 7 == 1023 % 3 == 0
assert below(220) == 284 and below(284) == 220
# the hint of the home part
assert 8*15 == 1+2+4+8+15+30+60 and [d for d in divisors(120)[:-1] if d not in (1, 2, 4, 8, 15, 30, 60)] == [3, 5, 6, 10, 12, 20, 24, 40]
print('T1 5.3 ok')
