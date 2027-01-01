"""The numbers of S3 11.2."""
if __name__ == '__main__':
    baker, cake = 6, 6
    more, times = baker + 3, 3 * baker
    assert (more, times) == (9, 18) and more / cake == 1.5 and times / cake == 3
    assert times - more == 9 and times / 3 == baker
    assert (4 + 3, 3 * 4) == (7, 12) and (1 + 3, 3 * 1) == (4, 3)
    assert 3 * 5 == 15 and (2 + 3, 3 * 2) == (5, 6) and (0 + 3, 3 * 0) == (3, 0)
    assert [n for n in range(100) if n + 3 > 3 * n] == [0, 1]                     # only then are three more the larger number
    steps = [7 ** n for n in range(1, 6)]
    assert steps == [7, 49, 343, 2401, 16807] and sum(steps) == 19607
