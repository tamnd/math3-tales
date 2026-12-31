"""Numbers of F1 12.4: 3 divides 12 divides 60, and the twenty squares that the word decide tries."""

A, B, C, K, L = 3, 12, 60, 4, 5
SQUARES = [n * n % 4 for n in range(20)]


if __name__ == '__main__':
    assert B == A * K and C == B * L and C == A * (K * L) and K * L == 20
    assert all((a * k) * m % a == 0 for a in range(1, 20) for k in range(20) for m in range(20))
    assert len(SQUARES) == 20 and set(SQUARES) == {0, 1} and 19 * 19 == 361 == 4 * 90 + 1
    assert all(n % 2 == 1 for n in range(2000) if n % 4 == 3)
    print('F1 12.4: all numbers of the tale are right')
