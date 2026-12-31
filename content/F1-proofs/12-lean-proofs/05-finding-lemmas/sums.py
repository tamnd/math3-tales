"""Numbers of F1 12.5: a divisor and its number, the jugs of 3 and 5, and primes that divide a power."""

P, A = 3, 5
MEASURED_35 = sorted({x * 3 - y * 5 for x in range(6) for y in range(6) if 0 < x * 3 - y * 5 < 8})
MEASURED_42 = sorted({x * 4 - y * 2 for x in range(6) for y in range(6) if 0 < x * 4 - y * 2 < 9})


def divides(d, n):
    return n == 0 if d == 0 else n % d == 0


def prime(p):
    return p > 1 and all(p % d for d in range(2, p))


if __name__ == '__main__':
    assert divides(3, 12) and 3 <= 12 and divides(5, 0) and not 5 <= 0
    assert all(d <= n for n in range(1, 200) for d in range(200) if divides(d, n))
    assert 2 * P - A == 1 and 2 * P * A - A * A == A == 5 and not divides(3, 25)
    assert MEASURED_35[0] == 1 and MEASURED_42 == [2, 4, 6, 8]
    assert all(divides(p, m) for p in range(60) if prime(p) for m in range(60) for n in range(5) if divides(p, m ** n))
    assert divides(4, 2 * 2) and not divides(4, 2) and divides(6, 12) and divides(9, 3 * 3) and not divides(9, 3)
    assert divides(6, 6 ** 2) and all(divides(6, m) for m in range(200) if divides(6, m * m))
    assert all((2 * c) ** 2 == 4 * c * c and (3 * c) ** 2 == 9 * c * c for c in range(50))
    assert all(abs(x + y) <= abs(x) + abs(y) for x in range(-20, 20) for y in range(-20, 20)) and 5 == abs(-2 - 3) == 2 + 3 and abs(-2 + 3) == 1
    print('F1 12.5: all numbers of the tale are right')
