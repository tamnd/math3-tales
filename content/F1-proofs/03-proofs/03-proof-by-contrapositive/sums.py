"""The facts of F1 3.3: the four nights, the squares and their sides, the two ropes and the claims that fail when one turns them round."""

SIDES = [3, 4, 5, 6, 11, 12]


def implies(p, q):
    return not p or q


# a night is (rain, wet deck); the columns are the claim, the claim from the other side, and the claim turned round
NIGHTS = [(True, True), (True, False), (False, True), (False, False)]


def columns(p, q):
    return implies(p, q), implies(not q, not p), implies(q, p)


def even(n):
    return n % 2 == 0


if __name__ == '__main__':
    assert [columns(*night) for night in NIGHTS] == [(True, True, True), (False, False, True), (True, True, False), (True, True, True)]
    assert [n*n for n in SIDES] == [9, 16, 25, 36, 121, 144]
    for n in range(-300, 301):
        assert implies(even(n*n), even(n)) and implies(not even(n), not even(n*n)) and implies(even(n), even(n*n))
    # the ropes, in tenths of a metre
    ropes = [(x, y) for x in range(0, 60) for y in range(0, 60)]
    assert all(implies(x+y >= 20, x >= 10 or y >= 10) for x, y in ropes)
    assert all((not (x >= 10 or y >= 10)) == (x < 10 and y < 10) for x, y in ropes)
    assert 5+16 == 21 >= 20 and (9+9 == 18 < 20)
    # think about it
    assert 2*2 % 4 == 0 and 2 % 4 != 0 and 6*6 == 36 and 36 % 4 == 0 and 6 % 4 != 0
    assert all(implies(x+y+z >= 100, max(x, y, z) >= 34) for x in range(0, 101) for y in range(0, 101) for z in range(0, 101))
    assert 33*3 == 99
    print('ok')
