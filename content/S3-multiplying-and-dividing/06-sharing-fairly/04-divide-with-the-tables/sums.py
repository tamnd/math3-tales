"""The sums of S3 6.4: 5, 7 and 35, and the trays that one can find from two numbers."""


def count_up(step, goal):
    """Count in steps and put up one finger for each step, until the goal is there."""
    fingers, reached = 0, 0
    while reached < goal:
        fingers, reached = fingers + 1, reached + step
    assert reached == goal
    return fingers


def family(a, b):
    """The different facts on a card with a and b below."""
    return {(a, '*', b), (b, '*', a), (a * b, '/', a), (a * b, '/', b)}


if __name__ == '__main__':
    assert 5 * 5 == 25 and count_up(5, 35) == 7 and count_up(7, 35) == 5
    assert 7 * 5 == 5 * 7 == 35 and 35 // 5 == 7 and 35 // 7 == 5
    assert [7 * n for n in range(1, 6)] == [7, 14, 21, 28, 35]
    assert count_up(4, 24) == 6 and 6 - 1 == 5
    assert count_up(4, 20) == 5
    assert {(5, 6), (3, 10), (10, 3)} <= {(c, 30 // c) for c in range(1, 31) if 30 % c == 0}
    assert len(family(5, 7)) == 4 and len(family(6, 6)) == 2
    for a in range(1, 11):                      # two numbers of a card always give the third one
        for b in range(1, 11):
            assert count_up(a, a * b) == b and len(family(a, b)) == (2 if a == b else 4)
    assert all(a * b == 60 for a, b in ((2, 30), (3, 20), (4, 15), (5, 12), (6, 10))) and 60 % 7
