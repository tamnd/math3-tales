"""The numbers of S4 6.3: 816 for eight boats, the 12 on the note, 618 in three envelopes, and the other divisions with a 0."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path += [str(ROOT / 'figs'), str(Path(__file__).resolve().parents[1])]
from pier import steps  # noqa: E402

if __name__ == '__main__':
    # column, what is shared, each, gone, left
    assert steps(816, 8) == [(0, 8, 1, 8, 0), (1, 1, 0, 0, 1), (2, 16, 2, 16, 0)] and 8 * 102 == 816
    assert 102 - 12 == 90 and 8 * 12 == 96 and 816 - 96 == 720 and 10 + 6 == 16
    assert 618 // 6 == 103 and 6 * 103 == 618 and 6 * 13 == 78 and 8 + 10 == 18
    assert steps(1236, 4)[0][:3] == (1, 12, 3) and 4 * 309 == 1236
    assert 4 * 230 == 920 and 8 * 103 == 824
    # after the first digit of the quotient, each digit that comes down gives one digit
    for d in range(1, 13):
        for n in range(d, 2000):
            rounds = steps(n, d)
            assert [r[0] for r in rounds] == list(range(rounds[0][0], len(str(n)))) and len(str(n // d)) == len(rounds)
    print('6.3 holds')
