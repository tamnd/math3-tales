"""Each number of S4 3.1."""


def near(n, place):
    return (n + place // 2) // place * place


if __name__ == '__main__':
    assert near(372, 10) == 370 and 372 - 370 == 2 and 380 - 372 == 8
    assert near(372, 100) == 400 and 372 - 300 == 72 and 400 - 372 == 28 and 72 + 28 == 100
    assert near(450, 100) == 500 and 450 - 400 == 500 - 450 == 50
    assert near(37, 10) == 40 and (37 - 30, 40 - 37) == (7, 3)
    assert near(37, 100) == 0 and 100 - 37 == 63
    assert near(45, 10) == 50 and 45 - 40 == 50 - 45
    assert near(218, 10) == 220 and (220 - 218, 218 - 210) == (2, 8)
    assert near(218, 100) == 200 and (218 - 200, 300 - 218) == (18, 82)
    assert near(349, 100) == 300 and near(350, 100) == 400 and (349 - 300, 400 - 349) == (49, 51)
    assert near(400, 100) == 400
    assert near(4372, 100) == 4400 and 4300 < 4372 < 4400
