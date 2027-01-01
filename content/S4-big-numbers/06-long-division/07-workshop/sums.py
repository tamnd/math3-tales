"""The numbers of the workshop of S4 Chapter 6: the four sums of the play, the game with four dice, the booklet and the puzzles."""
import sys
from itertools import permutations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path += [str(ROOT / 'figs'), str(Path(__file__).resolve().parents[1])]
from pier import steps  # noqa: E402

if __name__ == '__main__':
    play = {(738, 6): (123, 0), (785, 5): (157, 0), (428, 4): (107, 0), (871, 7): (124, 3)}
    assert all(divmod(*pair) == answer for pair, answer in play.items())
    assert [pair for pair in play if any(r[2] == 0 for r in steps(*pair))] == [(428, 4)] and max(r[1] for pair in play for r in steps(*pair)) <= 40
    # the game: only with three boats each order of each throw leaves the same remainder
    orders = lambda dice: {100 * a + 10 * b + c for a, b, c in permutations(dice)}          # noqa: E731
    assert sorted(n for n in orders((2, 3, 5)) if n % 4 == 0) == [352, 532] and 352 // 4 == 88 and 532 // 4 == 133
    throws = [dice for dice in product(range(1, 7), repeat=3) if len(set(dice)) > 1]
    assert [boats for boats in range(2, 8) if all(len({n % boats for n in orders(dice)}) == 1 for dice in throws)] == [3]
    assert 100 % 3 == 10 % 3 == 1 and 33 * 3 + 1 == 100 and {n % 3 for n in orders((2, 3, 5))} == {(2 + 3 + 5) % 3} == {1}
    assert [r[1:] for r in steps(746, 3)] == [(7, 2, 6, 1), (14, 4, 12, 2), (26, 8, 24, 2)] and 3 * 248 == 744 and 744 + 2 == 746
    # the puzzles
    assert 345 // 3 == 115 and [r[4] for r in steps(345, 3)] == [0, 1, 0]
    assert steps(868, 7) == [(0, 8, 1, 7, 1), (1, 16, 2, 14, 2), (2, 28, 4, 28, 0)]
    assert [(n, d) for n, d in ((456, 6), (618, 6), (734, 9), (913, 8)) if n // d >= 100] == [(618, 6), (913, 8)]
    assert 612 // 6 == 102 and 545 // 5 == 109 and 434 == 7 * 62 and not 612 % 6 and not 545 % 5
    assert divmod(75, 6) == (12, 3) and 7 * 45 == 315 and max(n for n in range(1000) if n // 7 == 45) == 321
    assert steps(864, 24) == [(1, 86, 3, 72, 14), (2, 144, 6, 144, 0)]
    assert 3 * 6 == 18 and (18 - 2) // 4 == 4
    print('6.7 holds')
