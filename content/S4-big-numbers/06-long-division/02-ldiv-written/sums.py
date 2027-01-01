"""The numbers of S4 6.2: 952 for four boats, the seven that is too small, and 354 for two plates."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path += [str(ROOT / 'figs'), str(Path(__file__).resolve().parents[1])]
from pier import steps  # noqa: E402

if __name__ == '__main__':
    # column, what is shared, each, gone, left
    assert steps(952, 4) == [(0, 9, 2, 8, 1), (1, 15, 3, 12, 3), (2, 32, 8, 32, 0)] and 4 * 238 == 952
    assert 7 * 4 == 28 and 32 - 28 == 4 and 4 // 4 == 1
    assert 3 * 4 == 12 == 9 + 3
    # the rest is smaller than the divisor in each round of each division
    assert all(r[4] < d for d in range(1, 10) for n in range(d, 1000) for r in steps(n, d))
    assert steps(354, 2) == [(0, 3, 1, 2, 1), (1, 15, 7, 14, 1), (2, 14, 7, 14, 0)] and 2 * 177 == 354
    assert 5 + 10 == 15 and 4 + 10 == 14
    assert 116 // 36 == 3
    print('6.2 holds')
