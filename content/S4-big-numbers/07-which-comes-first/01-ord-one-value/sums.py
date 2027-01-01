"""The numbers of Seventeen Cups or Thirty-two?"""

if __name__ == '__main__':
    assert 5 + 3 * 4 == 5 + 12 == 3 * 4 + 5 == 17
    assert (5 + 3) * 4 == 8 * 4 == 32 and 32 - 17 == 15
    assert 2 + 4 * 3 == 14 and (2 + 4) * 3 == 18 and 18 <= 30
    assert 1 + 5 * 2 == 11 and 3 * 3 + 4 == 13
    assert 7 + 2 * 4 == 2 * 4 + 7 == 15
    assert 20 - 3 * 4 == 8 and (20 - 3) * 4 == 68
