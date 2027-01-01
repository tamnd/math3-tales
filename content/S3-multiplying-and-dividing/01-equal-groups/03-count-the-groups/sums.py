"""The numbers of S3 1.3: six perches with four hens, what Alice whispers, and what Oliver whispers."""
PERCHES, EACH = 6, 4
ALICE = [EACH * i for i in range(1, PERCHES + 1)]            # one number for each finger that folds
OLIVER = [EACH * i for i in range(1, PERCHES + 2)]           # the first number comes before the first finger
HOME = 5                                                     # the perches of spoons in the picture

if __name__ == '__main__':
    assert ALICE == [4, 8, 12, 16, 20, 24] and ALICE[-1] == PERCHES * EACH == 24
    assert OLIVER[-1] == 28 == 7 * EACH and len(OLIVER) == PERCHES + 1
    assert HOME * EACH == 20 and 3 * 4 == 12
    assert ALICE[3] + EACH == ALICE[4] == 20                 # question 2
    assert ALICE[-1] - 1 == 23                               # question 3: one hen is missing
    print('S3 1.3: the numbers are right')
