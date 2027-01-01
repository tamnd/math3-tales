"""The numbers of the workshop of S3 chapter 10, and the sums behind each answer. figs.py draws its bars from the same numbers."""
PLAY = (30, 45)                                  # hens and ducks in the play
RACE = (2, 4, 0, 3, 5, 1)                        # squares over 1 to 6 when somebody has reached 5
DOGS = (3, 0, 4)                                 # Monday to Wednesday on the kitchen door
WEEK = (40, 25, 10)                              # puzzle 1
PAPER = ((7, 7), (6, 8), (4, 4))                 # puzzle 2: squares, and the number that the top reaches
DRAWER = (5, 9, 3, 7)                            # puzzle 3: the bars A to D
LOST = (4, 7, 2)                                 # puzzle 4: steps of hens, ducks and geese
LADDERS = ((0, 5, 10, 20, 40), (0, 3, 6, 9, 12), (0, 10, 20, 30, 50))
LYING = (30, 50, 15)                             # puzzle 6, one square is 10 eggs


def fits(eggs, each, high=10):
    """What happens to the bars: 'roof', 'cut' or 'whole'."""
    return 'roof' if any(n > each * high for n in eggs) else 'cut' if any(n % each for n in eggs) else 'whole'


def steps(marks):
    return {b - a for a, b in zip(marks, marks[1:], strict=False)}


if __name__ == '__main__':
    from itertools import permutations
    assert [fits(PLAY, e) for e in (1, 2, 5, 10)] == ['roof', 'roof', 'whole', 'cut']
    assert [[n / e for n in PLAY] for e in (10, 5, 2, 1)] == [[3, 4.5], [6, 9], [15, 22.5], [30, 45]]
    assert [e for e in range(1, 46) if fits(PLAY, e) == 'whole'] == [5, 15] and [n // 15 for n in PLAY] == [2, 3]      # two answers
    assert 'whole' not in [fits((50, 1), e) for e in (1, 2, 5, 10)] and fits((50, 1), 5) == 'cut'
    assert sum(RACE) == 15 and max(RACE) == RACE[5 - 1] == 5 and RACE[2 - 1] > RACE[4 - 1] and 6 * 4 + 1 == 25
    assert sum(DOGS) == 7
    assert 8 * 5 == 5 * 8 == WEEK[0] and 5 * 5 == WEEK[1] and WEEK[1] - WEEK[2] == 15
    assert [a for a, b in PAPER if a != b] == [6]
    # puzzle 3: most are spoons, there are two more knives than cups, and the forks are fewer than the cups
    found = [p for p in permutations(DRAWER) for spoons, knives, cups, forks in [p] if spoons == max(DRAWER) and knives == cups + 2 and forks < cups]
    assert found == [(9, 7, 5, 3)]
    assert 20 // LOST[0] == 5 and [n * 5 for n in LOST] == [20, 35, 10]
    assert [len(steps(m)) == 1 for m in LADDERS] == [False, True, False] and steps(LADDERS[1]) == {3}
    assert sum(LYING) == 95 and 3 * 10 == 30 and 5 * 10 == 50
    paper = (40, 15, 25)                         # puzzle 7: a sheet with 8 squares above each other
    assert [fits(paper, e, 8) for e in (1, 2, 5, 10)] == ['roof', 'roof', 'whole', 'cut'] and [n // 5 for n in paper] == [8, 3, 5]
    assert 6 * 5 == 5 * 6 == 30 and 30 // 3 == 10 and 3 * 10 == 30
