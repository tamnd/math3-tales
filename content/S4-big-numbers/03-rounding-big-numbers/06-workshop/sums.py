"""Each number of the workshop of S4 Chapter 3."""


def near(n, place):
    return (n + place // 2) // place * place


def whistles(n):
    return [near(n, place) for place in (10, 100, 1000)]


if __name__ == '__main__':
    steps = {3449: [3450, 3400, 3000], 745: [750, 700, 1000], 2950: [2950, 3000, 3000], 9996: [10000] * 3}
    assert all(whistles(n) == out for n, out in steps.items())
    assert [n for n in steps if len(set(whistles(n))) == 1] == [9996]
    # the number under the cup
    assert {near(n, 100) for n in range(150, 950)} == set(range(200, 1000, 100))
    about = [n for n in range(1000) if near(n, 100) == 600]
    assert (about[0], about[-1], len(about)) == (550, 649, 100) and 617 in about and 612 in about and 2 ** 6 == 64
    assert len([n for n in about if n < 600]) == 50 and 6 * 2 == 12
    assert near(281, 100) == 300 and [n for n in range(1000) if near(n, 100) == 300][::99] == [250, 349]
    assert [64 // 2 ** k for k in range(7)] == [64, 32, 16, 8, 4, 2, 1]
    # the ruler: the first mark 1 cm from the end, 20 cm of marks and 1 cm more; the belt is longer than twice the width of the strip
    assert 1 + 20 + 1 == 22 and 12 > 2 * 5 and near(18, 10) == 20 and near(180, 100) == 200 and near(140, 100) == 100
    assert all(near(10 * n, 100) == 10 * near(n, 10) for n in range(21))         # the red lines may stay
    # the puzzles
    assert whistles(646)[:2] == [650, 600]
    assert [near(n, 1000) for n in (2340, 2660, 3460)] == [2000, 3000, 3000]
    assert [d for d in range(10) if near(18052 + 100 * d, 1000) == 19000] == [5, 6, 7, 8, 9]
    assert {near(18052 + 100 * d, 1000) for d in range(5)} == {18000}
    door, left = [n for n in range(600, 801) if near(n, 100) == 700], range(672, 732)
    gone = [n for n in door if n not in left]
    assert (door[0], door[-1]) == (650, 749) and len(gone) == 40
    assert [n for n in gone if n < 700] == list(range(650, 672))
    assert [n for n in gone if n > 700] == list(range(732, 750)) and (672 - 650, 750 - 732) == (22, 18)
    pairs = [(n, n + 1) for n in range(1000) if near(n + 1, 10) - near(n, 10) == 10]
    assert all(a % 10 == 4 for a, _ in pairs) and {(4, 5), (64, 65), (374, 375)} <= set(pairs) and len(pairs) == 100
    assert near(39700, 1000) == 40000 == (39 + 1) * 1000
    clues = (lambda n: near(n, 1000) == 5000, lambda n: near(n, 100) == 4500, lambda n: n % 10 == 7, lambda n: sum(map(int, str(n))) == 20)
    assert [n for n in range(1000, 10000) if all(c(n) for c in clues)] == [4547]
    assert all(len([n for n in range(1000, 10000) if all(c(n) for c in clues if c is not out)]) > 1 for out in clues)     # no clue is there for nothing
    assert [n for n in range(1000, 10000) if all(c(n) for c in clues[1:])] == [4457, 4547]
    assert [n for n in range(300, 401) if near(near(n, 10), 100) != near(n, 100)] == [345, 346, 347, 348, 349]
    assert {near(n, 100) for n in range(345, 350)} == {300} and {near(n, 10) for n in range(345, 350)} == {350} and near(350, 100) == 400
