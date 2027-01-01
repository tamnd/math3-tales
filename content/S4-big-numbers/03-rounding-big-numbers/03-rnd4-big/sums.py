"""Each number of S4 3.3."""
PLACES = (1000, 10000, 100000, 1000000)


def near(n, place):
    return (n + place // 2) // place * place


def four(n):
    return [near(n, p) for p in PLACES]


if __name__ == '__main__':
    assert four(648300) == [648000, 650000, 600000, 1000000]
    assert 648300 - 648000 == 300 and 650000 - 648300 == 1700 and 648300 > 500000
    assert [648300 // (p // 10) % 10 for p in PLACES] == [3, 8, 4, 6]
    assert four(853400) == [853000, 850000, 900000, 1000000] and len(set(four(853400))) == 4
    assert four(274600) == [275000, 270000, 300000, 0]
    for n in (472600, 735800, 261700):                                     # good numbers for the game: four maps, four answers
        assert len(set(four(n))) == 4
    assert len(set(four(720300))) == 3                                     # a 0 in the middle spoils it
    first = [next(n for n in range(648300, 1600000) if near(n, p) != near(648300, p)) for p in PLACES]
    assert first == [648500, 655000, 650000, 1500000]                      # so Oliver, Alice, Sorrel, the professor
    same = [n for n in range(900000, 1100000) if four(n) == [1000000] * 4]
    assert (same[0], same[-1]) == (999500, 1000499) and near(1000500, 1000) == 1001000
