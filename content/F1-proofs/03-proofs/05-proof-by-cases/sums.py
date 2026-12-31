"""The numbers of F1 3.5: rows of n + 1 planks, the last digits of the squares, the sign of a square, and the odd squares."""

PLATFORMS = [(n, n*(n+1), n*(n+1)//2) for n in range(1, 7)]
LAST = [(b, b*b, b*b % 10) for b in range(10)]
ODD_SQUARES = [(n, n*n-1, (n*n-1)//8) for n in (3, 5, 7, 9)]


if __name__ == '__main__':
    assert PLATFORMS == [(1, 2, 1), (2, 6, 3), (3, 12, 6), (4, 20, 10), (5, 30, 15), (6, 42, 21)]
    assert all(n*(n+1) % 2 == 0 for n in range(-500, 501))
    for k in range(-50, 51):
        assert 2*k*(2*k+1) == 2*(k*(2*k+1)) and (2*k+1)*(2*k+2) == 2*((2*k+1)*(k+1))
    assert [d for *_, d in LAST] == [0, 1, 4, 9, 6, 5, 6, 9, 4, 1] and {2, 3, 7, 8} == set(range(10))-{d for *_, d in LAST}
    assert all((10*a+b)**2 == 10*(10*a*a+2*a*b)+b*b for a in range(100) for b in range(10))
    assert all(n*n != 4444447 for n in range(2200)) and 37**2 == 1369 and 10*(10*9+2*3*7)+49 == 1369
    assert ODD_SQUARES == [(3, 8, 1), (5, 24, 3), (7, 48, 6), (9, 80, 10)]
    assert all((2*k+1)**2-1 == 4*k*(k+1) and ((2*k+1)**2-1) % 8 == 0 for k in range(-200, 201))
    assert 7**2-1 == 48 == 4*3*4 and 2020 == 8*252+4 and all(n*n != 2021 for n in range(46))
    assert 25 == 4*3*2+1 == 8*3+1
    assert {b*b % 10 for b in (6, 7, 8, 9)} <= {b*b % 10 for b in range(6)}  # the orange arrows
    # think about it
    assert all((n*n+3*n) % 2 == 0 for n in range(-100, 101))
    assert all((3*k+2)**2 == 3*(3*k*k+4*k+1)+1 and (3*k+1)**2 == 3*(3*k*k+2*k)+1 for k in range(-100, 101)) and 5 == 3+2
    assert 1111**2 == 1234321 and 1112**2 == 1236544 and 1111**2 < 1234566 < 1112**2 and 1111**2 < 1234568 < 1112**2
    print('ok')
