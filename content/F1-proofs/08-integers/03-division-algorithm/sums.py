"""Every number and every claim of F1 8.3 that a reader can check."""
HEAP, CART = 47, 6


def book(a, b):
    """The one line of the carter: whole carts, and a rest from 0 to b-1."""
    q = 0
    while a-q*b < 0: q -= 1
    while a-q*b >= b: q += 1
    return q, a-q*b


if __name__ == '__main__':
    assert 6*6+11 == 7*6+5 == 8*6-1 == HEAP and book(47, 6) == (7, 5) and book(-47, 6) == (-8, 1)
    assert -7*6+5 == -37 and 8*6 == 48 == HEAP+1 and 5+1 == 6 and 42 < 47 < 48 and -48 < -47 < -42
    for b in range(1, 13):
        for a in range(-150, 151):
            lines = [(q, a-q*b) for q in range(-200, 201) if 0 <= a-q*b < b]
            assert lines == [book(a, b)] == [divmod(a, b)] and (book(a, b)[1] == 0) == any(a == b*k for k in range(-200, 201))
    # at home and in the puzzles
    assert book(100, 7) == (14, 2) and book(-100, 7) == (-15, 5) and (-2) % 7 == 5
    assert book(-30, 6) == (-5, 0) and book(5, 6) == (0, 5) and book(-7, 5) == (-2, 3)
    assert [n*n % 3 for n in range(6)] == [0, 1, 1, 0, 1, 1] and all(n*n % 3 != 2 for n in range(-300, 300))
    assert all((-a) % 6 == 1 for a in range(-601, 600, 6) if a % 6 == 5)
    # the cards and the postcard
    assert -5//2 == -3 and int(-5/2) == -2 and 24*60*60 == 86400 and 31+29+31+30+31+30+31+31+30+31+30+31 == 366
    assert book(-400, 360) == (-2, 320)
