"""The numbers of F1 3.1: the square deck, the four orders, the five planks and what falls when a plank or a rule is taken away."""

ORDERS = [(3, 4), (1, 2), (5, 5), (10, 1)]
# what each thing lies on; a thing that is not a key here is rock
LIES = {
    1: ['square'],
    2: [1, 'brackets'],
    3: [2, 'brackets'],
    4: [3, 'swap', 'square'],
    5: [4, 'twice'],
}


def row(a, b):
    """Whole deck, the two corners, and the panels that are missing."""
    return (a+b)**2, a**2+b**2, (a+b)**2-a**2-b**2


def lines(a, b):
    """The value of the right side of each of the five planks."""
    return [(a+b)*(a+b), a*(a+b)+b*(a+b), a*a+a*b+b*a+b*b, a**2+a*b+a*b+b**2, a**2+2*a*b+b**2]


def falls(gone):
    down = {gone}
    while more := {k for k, on in LIES.items() if k not in down and down & set(on)}:
        down |= more
    return sorted(k for k in down if k in LIES and k != gone)


if __name__ == '__main__':
    assert row(3, 4) == (49, 25, 24)
    assert [row(a, b) for a, b in ORDERS] == [(49, 25, 24), (9, 5, 4), (100, 50, 50), (121, 101, 20)]
    assert all(row(a, b)[2] == 2*a*b for a, b in ORDERS)
    assert lines(3, 4) == [49]*5
    assert (3*7, 4*7) == (21, 28) and [9, 12, 12, 16] == [3*3, 3*4, 4*3, 4*4]
    assert all(len(set(lines(a, b))) == 1 for a in range(-30, 31) for b in range(-30, 31))  # a test, not a proof
    assert falls('swap') == [4, 5] and falls('twice') == [5] and falls('square') == [1, 2, 3, 4, 5]
    assert falls(3) == [4, 5]
    assert 21**2 == 20**2+2*20+1 == 441
    assert (5+(-2))**2 == 9 == 25-20+4
    assert (3+4)*7 == 3*7+4*7 and 7*(3+4) == 7*3+7*4
    assert 13**2 == 169 == 100+60+9
    print('ok')
