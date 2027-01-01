"""The numbers of S4 6.4: 757 for four boats, two notes that both give 757, 50 buttons in four cups with both tricks, and why only one answer passes."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path += [str(ROOT / 'figs'), str(Path(__file__).resolve().parents[1])]
from pier import steps  # noqa: E402


def passes(n, d, q, r):
    return d * q + r == n, r < d


if __name__ == '__main__':
    assert passes(757, 4, 189, 1) == (True, True) and passes(757, 4, 188, 5) == (True, False)
    assert 4 * 189 == 756 and 4 * 188 == 752 and steps(757, 4)[-1] == (2, 37, 9, 36, 1) and 8 * 4 + 5 == 37
    assert divmod(50, 4) == (12, 2) and passes(50, 4, 12, 1) == (False, True) and passes(50, 4, 11, 6) == (True, False)
    assert passes(65, 4, 15, 5) == (True, False) and divmod(65, 4) == (16, 1)
    assert 6 * 23 + 4 == 142 and divmod(142, 6) == (23, 4)
    assert {n % 4 for n in range(100)} == {0, 1, 2, 3}
    assert [[n % d for d in (3, 5, 7)] for n in (23, 128)] == [[2, 3, 2]] * 2
    # only one answer passes both questions
    for d in range(1, 13):
        for n in range(200):
            assert [(q, n - d * q) for q in range(n // d + 2) if 0 <= n - d * q < d] == [divmod(n, d)]
    assert [n for n in range(105) if (n % 3, n % 5, n % 7) == (2, 3, 2)] == [23]
    print('6.4 holds')
