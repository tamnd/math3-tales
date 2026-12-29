"""All numbers of the tale T1 4.6."""
from math import gcd, prod


def primes(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out


def sign(a, p): return 0 if a % p == 0 else 1 if a % p in {x*x % p for x in range(1, p)} else -1


def product(a, n): return prod(sign(a, p) for p in primes(n))


def quick(a, n):
    """The quick answer: turn around, throw away, take out the twos."""
    a, t, seen = a % n, 1, []
    while a:
        seen.append((a, n))
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): t = -t
        if a % 4 == 3 and n % 4 == 3: t = -t
        a, n = n % a, a
    return (t if n == 1 else 0), seen


def calls(a, n): return [x for x in range(n) if (x*x-a) % n == 0]


# the quick answer is the product of the answers of the small halls
assert all(quick(a, n)[0] == product(a, n) for n in range(3, 160, 2) for a in range(1, n))
assert all(not calls(a, n) for n in range(3, 160, 2) for a in range(1, n) if quick(a, n)[0] == -1)
# yesterday's gate, with 219 in one piece
assert 219 == 3*73 and 219 % 4 == 3 and 73 % 4 == 1 and 21 % 4 == 1 and quick(219, 383)[0] == 1 and calls(219, 383) == [169, 214]
assert all((u*v) % 4 == (1 if u % 4 == v % 4 else 3) for u in range(1, 60, 2) for v in range(1, 60, 2))
# the hall of fifteen: three noes in the morning, all right
assert [quick(a, 15)[0] for a in (7, 11, 13)] == [-1]*3 and not any(calls(a, 15) for a in (7, 11, 13))
assert [x*x % 15 for x in range(1, 15)] == [1, 4, 9, 1, 10, 6, 4, 4, 6, 10, 1, 9, 4, 1]
assert quick(2, 15)[0] == 1 and not calls(2, 15) and sign(2, 3) == sign(2, 5) == -1 and 15 % 8 == 7
units = [a for a in range(1, 15) if gcd(a, 15) == 1]
assert [a for a in units if quick(a, 15)[0] == 1] == [1, 2, 4, 8] and [a for a in units if calls(a, 15)] == [1, 4]
# the hall of 893
assert quick(219, 893) == (1, [(219, 893), (17, 219), (15, 17), (2, 15), (1, 1)][:4]+quick(219, 893)[1][4:])
assert 893 % 4 == 1 and 893-4*219 == 17 and 219-12*17 == 15 and 17 % 15 == 2 and 17 % 4 == 1
assert (893-1)//2 == 446 and not calls(219, 893) and 44 < 446*6/60 < 45 and 446/60 < 7.5
assert primes(893) == [19, 47] and [p for p in range(3, 20, 2) if len(primes(p)) == 1].index(19) == 6
assert 219 % 19 == 10 and 219 % 47 == 31 and sign(10, 19) == sign(31, 47) == -1
assert 19 % 8 == 3 and 19 % 5 == 4 and 47 % 4 == 31 % 4 == 3 and 47 % 31 == 16
# the hall of 1537
assert 1537 % 4 == 1 and 1537 % 219 == 4 and primes(1537) == [29, 53] and [p for p in range(3, 30, 2) if len(primes(p)) == 1].index(29) == 8
assert 219 % 29 == 16 and 219 % 53 == 7 and 53 % 4 == 1 and 53 % 7 == 4 and sign(219, 29) == sign(219, 53) == 1
assert 22*22 == 9*53+7 and calls(16, 29) == [4, 25] and calls(7, 53) == [22, 31]
assert calls(219, 1537) == [402, 605, 932, 1135] and 402*402 == 105*1537+219 and 402 % 29 == 25 and 402 % 53 == 31
# the puzzles
assert quick(2, 21)[0] == -1 and quick(5, 21)[0] == 1 and not calls(5, 21) and sign(5, 3) == sign(5, 7) == -1
assert quick(1001, 9907)[0] == -1 and [a for a, _ in quick(1001, 9907)[1]][:5] == [1001, 898, 103, 37, 29] and primes(9907) == [9907]
assert [a for a in range(1, 9) if quick(a, 9)[0] == 1] == [1, 2, 4, 5, 7, 8] and [a for a in range(1, 9) if gcd(a, 3) == 1 and calls(a, 9)] == [1, 4, 7]
# the play
for n in (15, 21, 33, 35, 55, 77):
    u = [a for a in range(1, n) if gcd(a, n) == 1]
    assert 4*sum(bool(calls(a, n)) for a in u) == len(u) == 2*sum(quick(a, n)[0] == 1 for a in u)
print('T1 4.6 ok')
