"""The numbers of S3 1.5: 5 mothers with 3 chicks each, the wrong picture 3 with 5, and two flocks that are not equal."""
MOTHERS, CHICKS = 5, 3
SUN, SHADE = 8, 3
CUPS, SPOONS = 4, 2

if __name__ == '__main__':
    assert sum([CHICKS] * MOTHERS) == MOTHERS * CHICKS == 15        # the picture that belongs to the story
    assert sum([MOTHERS] * CHICKS) == 15 and [MOTHERS] * CHICKS != [CHICKS] * MOTHERS
    assert SUN + SHADE == 11 and SUN != SHADE and SUN * SHADE == 24 != 11
    assert CUPS * SPOONS == 8 and 6 + 2 == 8
    assert 4 * 2 == 8 and 3 * 4 == 12 and 2 * 5 == 10
    print('S3 1.5: the numbers are right')
