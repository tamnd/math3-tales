"""Each number of S4 3.5."""


def near(n, place):
    return (n + place // 2) // place * place


def band(r, place):
    """All the numbers that go to the round number r."""
    return [n for n in range(max(0, r - 2 * place), r + 2 * place) if near(n, place) == r]


if __name__ == '__main__':
    assert near(340, 100) == 300 and near(353, 100) == 400
    assert (349 - 300, 400 - 349) == (49, 51) and near(349, 100) == 300
    assert 350 - 300 == 400 - 350 == 50 and near(350, 100) == 400
    assert 450 - 400 == 500 - 450 == 50 and near(450, 100) == 500
    door = band(400, 100)
    assert door == list(range(350, 450)) and len(door) == 100
    below, above = [n for n in door if n < 400], [n for n in door if n > 400]
    assert (len(below), door.count(400), len(above)) == (50, 1, 49) and 50 + 1 + 49 == 100
    assert sorted(band(300, 100) + door + band(500, 100)) == list(range(250, 550))      # none left over, none shared
    people = band(4400, 100)
    assert (people[0], people[-1]) == (4350, 4449) and 4360 in people and near(4450, 100) == 4500
    village = band(3000, 1000)
    assert (village[0], village[-1]) == (2500, 3499)
    assert band(200, 100) == list(range(150, 250))
    assert band(430, 10) == list(range(425, 435)) and len(band(430, 10)) == 10
    assert band(400, 10) == list(range(395, 405))
    earth = (250000 - 5000, 250000 + 4999)
    assert earth == (245000, 254999) and near(earth[0], 10000) == near(earth[1], 10000) == 250000
    assert near(earth[0] - 1, 10000) == 240000 and near(earth[1] + 1, 10000) == 260000
