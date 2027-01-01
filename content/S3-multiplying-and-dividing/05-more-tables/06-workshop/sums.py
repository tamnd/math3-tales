"""The numbers of the workshop of S3 Chapter 5: the ways in the play, the board of the game, the curtain and the puzzles."""
import random
from itertools import combinations_with_replacement, count

BOARD = [[81, 18, 36, 63, 49], [9, 0, 12, 56, 32], [48, 64, 27, 42, 4], [54, 16, 0, 21, 24], [14, 28, 72, 8, 6]]     # 0 is a china egg
FACTORS = (2, 3, 4, 6, 7, 8, 9)
STEPS = {'double': lambda n: 2 * n, 'more': lambda n: n + 1, 'less': lambda n: n - 1}


def shortest(goal):
    """The ways with the fewest steps from 2, 5 or 10 in each row to the goal, with 1 to 10 in each row. Each way is the list of its numbers."""
    ways = [[start] for start in (2, 5, 10)]
    for _ in count():
        if found := [way for way in ways if way[-1] == goal]:
            return found
        ways = [[*way, step(way[-1])] for way in ways for step in STEPS.values() if 1 <= step(way[-1]) <= 10]


def lines():
    """All lines of four fields on the board."""
    for r in range(5):
        for c in range(5):
            for a, b in ((0, 1), (1, 0), (1, 1), (1, -1)):
                line = [(r + i * a, c + i * b) for i in range(4)]
                if all(0 <= x < 5 and 0 <= y < 5 for x, y in line):
                    yield line


def play(rng):
    """One game with moves by chance. Returns the winner (None for a draw) and the number of turns."""
    place = {n: (r, c) for r, row in enumerate(BOARD) for c, n in enumerate(row) if n}
    eggs = {(r, c) for r, row in enumerate(BOARD) for c, n in enumerate(row) if not n}
    own, arrows, passed, turns = (set(eggs), set(eggs)), None, 0, 0
    for turn in count():
        pairs = list(combinations_with_replacement(FACTORS, 2))
        if arrows:                                                          # one arrow stays, the other one goes to another number
            pairs = [(stay, new) for stay, old in (arrows, arrows[::-1]) for new in FACTORS if new != old]
        free = [pair for pair in pairs if place[pair[0] * pair[1]] not in own[0] | own[1]]
        if not free:
            passed += 1
            if passed == 2:
                return None, turns
            continue
        passed, turns, arrows = 0, turns + 1, rng.choice(free)
        own[turn % 2].add(place[arrows[0] * arrows[1]])
        if any(set(line) <= own[turn % 2] for line in lines()):
            return turn % 2, turns


if __name__ == '__main__':
    table = {3: [[2, 3]], 4: [[2, 4], [5, 4]], 6: [[5, 6]], 7: [[5, 6, 7]], 8: [[2, 4, 8], [5, 4, 8], [10, 9, 8]], 9: [[10, 9]]}
    assert {goal: sorted(shortest(goal)) for goal in table} == {goal: sorted(ways) for goal, ways in table.items()}
    for rows in (6, 7, 8):                                                  # the table for the grown-up
        assert [rows * 2 + rows, 2 * rows * 2, rows * 5 + rows, rows * 5 + 2 * rows, rows * 2 * 2 * 2, rows * 10 - rows] == [rows * n for n in table]
    fields = [n for row in BOARD for n in row if n]
    assert len(fields) == len(set(fields)) == 23 and set(fields) == {a * b for a in FACTORS for b in FACTORS}
    assert all(sum(BOARD[r][c] == 0 for r, c in line) < 2 for line in lines())   # no line has both china eggs
    moves = [(3, 9), (3, 4), (3, 6), (3, 8), (2, 8), (6, 8)]                 # picture 3: bean and button in turn, and only one arrow moves each time
    assert all((set(a) & set(b)) and a != b for a, b in zip(moves, moves[1:], strict=False)) and [a * b for a, b in moves] == [27, 12, 18, 24, 16, 48]
    spots = [{(r, c) for r, row in enumerate(BOARD) for c, n in enumerate(row) if n in [a * b for a, b in moves[k:5:2]] or not n} for k in (0, 1)]
    assert not any(set(line) <= spot for line in lines() for spot in spots)  # nobody has won yet
    rng = random.Random(5)
    games = [play(rng) for _ in range(300)]
    assert max(turns for _, turns in games) <= 23 and {winner for winner, _ in games} >= {0, 1}     # each game ends, and 12 beans are enough
    assert [(2 * n, 4 * n, 8 * n) for n in (5, 7)] == [(10, 20, 40), (14, 28, 56)] and [8 * n for n in range(6, 10)] == [48, 56, 64, 72]
    assert 7 * 2 + 7 * 2 - 1 == 27 and (5 * 2, 5 * 4, 5 * 8) == (10, 20, 40)                          # puzzles 1 and 2
    assert [n for n in (18, 36, 45, 56, 63) if n % 9] == [56] and 5 * 7 + 4 == 39 and 6 * 6 - 3 == 33      # puzzles 3, 4 and 5
    assert 6 * 6 == 30 + 6 == 36 and 28 + 28 == 70 - 7 - 7 == 5 * 8 + 2 * 8 == 7 * 8 == 56                # puzzles 6 and 7
    assert 4 * 6 * 2 == 6 * 8 == 48
