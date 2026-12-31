"""The numbers of P1 2.2: the baker calls a cab yellow. All chances are exact, and one long row of evenings checks them."""
import random
from fractions import Fraction as F

TOWN = {'yellow': 10, 'blue': 90}
# the chance that a witness says "yellow", given the colour of the cab
BAKER = {'yellow': F(4, 5), 'blue': F(1, 5)}
LAMPLIGHTER = {'yellow': F(9, 10), 'blue': F(3, 10)}
POST = {'yellow': F(7, 10), 'blue': F(1, 10)}
SHARES = (1, 10, 20, 50)
PEOPLE, ILL, FOUND, FALSE = 1000, 20, F(95, 100), F(5, 100)


def table(before, says):
    """Four steps: the share before, times how often each kind makes him say it, the sum, and each part over the sum."""
    parts = {k: before[k] * says[k] for k in before}
    total = sum(parts.values())
    return parts, total, {k: v / total for k, v in parts.items()}


def town(yellow):
    return {'yellow': F(yellow), 'blue': F(100 - yellow)}


if __name__ == '__main__':
    parts, total, after = table(TOWN, BAKER)
    assert parts == {'yellow': 8, 'blue': 18} and total == 26 and after == {'yellow': F(4, 13), 'blue': F(9, 13)}
    assert round(4 / 13, 2) == .31 and round(9 / 13, 2) == .69 and round(4 / 13, 3) == .308
    # when he says blue
    parts, total, after = table(TOWN, {k: 1 - v for k, v in BAKER.items()})
    assert parts == {'yellow': 2, 'blue': 72} and total == 74 and round(72 / 74, 2) == .97 and 8 + 72 == 80
    # with chances instead of cabs
    parts, total, after = table({'yellow': F(1, 10), 'blue': F(9, 10)}, BAKER)
    assert parts['yellow'] == F(8, 100) and parts['blue'] == F(18, 100) and total == F(26, 100) and after['yellow'] == F(4, 13)
    # other towns
    got = [table(town(n), BAKER) for n in SHARES]
    assert [g[0]['yellow'] for g in got] == [F(4, 5), 8, 16, 40] and [g[0]['blue'] for g in got] == [F(99, 5), 18, 16, 10]
    assert [g[2]['yellow'] for g in got] == [F(4, 103), F(4, 13), F(1, 2), F(4, 5)] and round(4 / 103, 2) == .04 and F(4, 5) + F(99, 5) == F(103, 5)
    # other witnesses
    assert table(TOWN, LAMPLIGHTER)[0] == {'yellow': 9, 'blue': 27} and table(TOWN, LAMPLIGHTER)[2]['yellow'] == F(1, 4)
    assert table(TOWN, POST)[0] == {'yellow': 7, 'blue': 9} and table(TOWN, POST)[2]['yellow'] == F(7, 16) and round(7 / 16, 2) == .44
    # the test: 1000 people
    ill, well = ILL * FOUND, (PEOPLE - ILL) * FALSE
    assert ill == 19 and well == 49 and ill + well == 68 and round(19 / 68, 2) == .28 and 980 - 49 == 931 and 931 + 1 == 932
    # three companies: a partition with three cases (think about it)
    three = table({'yellow': 10, 'blue': 60, 'green': 30}, {'yellow': F(4, 5), 'blue': F(1, 5), 'green': F(1, 5)})
    assert three[2]['yellow'] == F(4, 13)
    # an estimate as a second way: 200000 evenings, fixed start
    rng, said, right = random.Random(22), 0, 0
    for _ in range(200_000):
        yellow = rng.random() < .1
        if rng.random() < (.8 if yellow else .2):
            said, right = said + 1, right + yellow
    assert abs(right / said - 4 / 13) < .008
