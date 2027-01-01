"""The numbers of tale S4 2.1: what one button is worth on seven fields, and the 7 in 4752."""
FIELDS = 7
WORTH = [10 ** i for i in range(FIELDS)]                # the place 0 is at the right
ORDER = 4752
DIGITS = [int(d) for d in str(ORDER)]                   # from the left: crates, tins, rolls, singles
PARTS = [d * WORTH[len(DIGITS) - 1 - i] for i, d in enumerate(DIGITS)]
HOME = (0, 0, 0, 2, 1, 0, 0)                            # three buttons on the board, from the left


def worth(counts):
    return sum(c * WORTH[i] for i, c in enumerate(reversed(counts)))


if __name__ == '__main__':
    assert WORTH[-1] == 1000000 and WORTH[3] == 1000
    assert all(b == 10 * a for a, b in zip(WORTH, WORTH[1:], strict=False))
    assert PARTS == [4000, 700, 50, 2] and sum(PARTS) == ORDER
    assert DIGITS.index(7) == 1 and list(reversed(DIGITS)).index(7) == 2    # the third field from the right
    assert worth(HOME) == 2100 and sum(HOME) == 3
    assert worth((0, 0, 0, 0, 0, 0, 3)) == 3 and worth((3, 0, 0, 0, 0, 0, 0)) == 3000000
    print('S4 2.1: the numbers are right')
