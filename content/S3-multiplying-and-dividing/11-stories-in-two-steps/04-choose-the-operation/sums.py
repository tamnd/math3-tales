"""The numbers of S3 11.4."""
if __name__ == '__main__':
    assert 9 + 4 == 13
    mine, more = 12, 5
    sister = mine - more
    assert sister == 7 and sister + more == mine and mine + more == 17
    assert 3 * 10 == 30 and 24 / 4 == 6
    home = {'C': 3 + 5, 'A': 10 - 4, 'B': 4 * 3, 'D': 15 // 3}
    assert max(3 + 8, 10 + 6, 4 * 3, 15) == 16               # the spoons that one story needs, both persons together
    assert home == {'C': 8, 'A': 6, 'B': 12, 'D': 5} and len(set(home.values())) == 4
    assert 10 + 4 == 14 and 4 + 3 == 7 and 15 - 3 == 12       # the wrong signs at home
    assert 6 + 2 == 8 and 8 + 3 == 11 and 8 - 3 == 5 and 6 - 2 == 4
