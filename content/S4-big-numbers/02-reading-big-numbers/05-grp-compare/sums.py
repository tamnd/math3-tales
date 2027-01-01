"""The numbers of tale S4 2.5: two pairs of weights in grams, and how one sees which is greater."""
from itertools import permutations

RED, GREEN = 98765, 102345                              # the first cart
RED_2, GREEN_2 = 346012, 345678                         # the second cart
CAT = 4400
HOME = (704912, 704291)


def first_difference(a, b):
    """The place, counted from the right, where two numbers of the same length differ first when one reads from the left."""
    a, b = str(a), str(b)
    assert len(a) == len(b)
    return next(len(a) - 1 - i for i in range(len(a)) if a[i] != b[i])


if __name__ == '__main__':
    assert RED < GREEN and len(str(RED)) == 5 and len(str(GREEN)) == 6
    assert 99999 + 1 == 100000 and RED <= 99999 and GREEN >= 100000
    assert RED_2 > GREEN_2 and first_difference(RED_2, GREEN_2) == 3            # the thousands
    assert 345999 < 346000                                                      # the rest can not catch up
    assert HOME[0] > HOME[1] and first_difference(*HOME) == 2 and sorted(str(HOME[0])) == sorted(str(HOME[1]))
    made = [int(''.join(p)) for p in permutations('704912') if p[0] != '0']
    assert max(made) == 974210 and min(made) == 102479
    assert min(sum(a != b for a, b in zip(str(m), str(n), strict=True)) for m in made[:40] for n in made if m != n) == 2
    assert 89999 < 90000 and first_difference(89999, 90000) == 4
    assert 41024320 > 24862048 and 41024320 - 24862048 == 16162272              # the digits of the two primes
    print('S4 2.5: the numbers are right')
