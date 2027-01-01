"""Each number of S4 3.4."""


def near(n, place):
    return (n + place // 2) // place * place


def whisper(n):
    out = []
    for place in (10, 100, 1000):
        n = near(n, place)
        out.append(n)
    return out


if __name__ == '__main__':
    assert whisper(3449) == [3450, 3500, 4000] and near(3449, 1000) == 3000
    assert (3450 - 3449, 3500 - 3450, 4000 - 3500) == (1, 50, 500)
    assert (3449 - 3000, 4000 - 3449) == (449, 551) and 3449 < 3500
    assert near(3449, 100) == 3400 and (3449 - 3400, 3500 - 3449) == (49, 51)
    assert whisper(2746) == [2750, 2800, 3000] and near(2746, 1000) == 3000
    assert whisper(1447) == [1450, 1500, 2000] and near(1447, 1000) == 1000
    assert whisper(6446) == [6450, 6500, 7000] and near(6446, 1000) == 6000
    assert near(3499, 1000) == 3000 and near(3500, 1000) == 4000                # what the bags hold
    assert near(3504, 10) == 3500
    wrong = [n for n in range(10000) if whisper(n)[-1] != near(n, 1000)]
    assert wrong == [n for n in range(10000) if 445 <= n % 1000 <= 499]
    assert all(whisper(n)[-1] > near(n, 1000) for n in wrong)               # never too small
