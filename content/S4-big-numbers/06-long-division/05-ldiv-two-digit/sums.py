"""The numbers of S4 6.5: 936 for twelve boats, the tries 8 and 7 for the rolls and 7 and 8 for the singles, and the numbers of the home task."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path += [str(ROOT / 'figs'), str(Path(__file__).resolve().parents[1])]
from pier import steps  # noqa: E402

if __name__ == '__main__':
    assert 9 * 10 + 3 == 93 and 12 * 8 == 96 and 11 * 8 == 88 and 93 - 88 == 5 and 96 - 93 == 3
    assert [93 - 12 * q for q in (5, 6, 7)] == [33, 21, 9] and 12 * 7 == 84
    assert 5 + 11 - 2 - 7 == 7 and 11 - 2 == 9 and 96 - 12 * 7 == 12
    assert steps(936, 12) == [(1, 93, 7, 84, 9), (2, 96, 8, 96, 0)] and 12 * 78 == 936
    assert [12 * i for i in range(1, 10)] == [12, 24, 36, 48, 60, 72, 84, 96, 108]
    assert 168 // 12 == 14 and 444 // 12 == 37 and 900 // 12 == 75 and not any(n % 12 for n in (168, 444, 900))
    assert steps(936, 13) == [(1, 93, 7, 91, 2), (2, 26, 2, 26, 0)]
    # exactly one digit fits in each round
    for d in range(1, 40):
        for n in range(d, 1000, 7):
            for _, now, q, _, _ in steps(n, d):
                assert [k for k in range(10) if 0 <= now - k * d < d] == [q]
    print('6.5 holds')
