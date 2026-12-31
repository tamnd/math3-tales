"""The numbers of F1 3.2: pairs and spares, the sum of two odd numbers, the plank with one letter too few, and the tray."""

OLIVER, ALICE = 7, 9
SUMS = [(7, 9), (3, 5), (1, 1), (21, 13)]


def pairs(n):
    """The number of pairs and the number of spares, 0 or 1."""
    return n//2, n % 2


def odd(n):
    return pairs(n)[1] == 1


if __name__ == '__main__':
    assert pairs(OLIVER) == (3, 1) and pairs(ALICE) == (4, 1) and pairs(16) == (8, 0) and pairs(0) == (0, 0)
    assert pairs(-3) == (-2, 1) and 2*(-2)+1 == -3 and 2*3.5 == 7
    assert [a+b for a, b in SUMS] == [16, 8, 2, 34] and all(odd(a) and odd(b) and not odd(a+b) for a, b in SUMS)
    assert [(a+b)//2 for a, b in SUMS] == [8, 4, 1, 17]
    for k in range(-40, 41):
        for m in range(-40, 41):
            assert (2*k+1)+(2*m+1) == 2*(k+m+1)
            assert (2*k+1)*(2*m+1) == 2*(2*k*m+k+m)+1
    assert 3+4+1 == 8
    # the plank with one letter: right for 7 and 7, wrong for 7 and 9
    assert 7+7 == 14 == 4*3+2 and [n for n in range(-99, 99) if 4*n+2 == 16] == []
    assert 5*7 == 35 == 2*17+1 and 2*2*3+2+3 == 17
    assert (4+1)*(6+1) == 35 == 24+4+6+1 == 4*6+4*1+1*6+1*1
    assert 2003*2005 == 4016015 and odd(4016015)
    # think about it
    assert 2+3 == 5 == 4*1+1 and 2+5 == 7 and 7 % 4 == 3
    assert all(odd(sum(2*x+1 for x in range(s, s+7))) for s in range(-20, 20))
    print('ok')
