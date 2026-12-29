"""The numbers of N1 8.2: the box on the rope, twelve seconds from Alice's hand to the window and back.

Run: python3 sums.py
"""
HAND, LAMP, SILL, TIME = 1, 5.5, 7, 12


def height(t):
    """Metres above the yard after t seconds."""
    return HAND+t*(TIME-t)/6


def speed(t):
    """Metres a second, upwards."""
    return 2-t/3


if __name__ == '__main__':
    assert height(0) == height(12) == HAND and height(6) == SILL
    assert height(3) == height(9) == LAMP and [round(height(t), 2) for t in (1, 2, 4, 5)] == [2.83, 4.33, 6.33, 6.83]
    assert speed(6) == 0 and speed(0) == 2 and speed(12) == -2
    assert all(abs((height(t+1e-6)-height(t-1e-6))/2e-6-speed(t)) < 1e-6 for t in (1, 5, 8.5))
    # the last tenth of a second before the top: less than two millimetres
    assert 0 < height(6)-height(5.9) < .002
    assert all(height(i/100) <= SILL for i in range(1201))
    # one root only: x^5+x-1 has the slope 5x^4+1, which is never nought
    f = lambda x: x**5+x-1  # noqa: E731
    assert f(0) == -1 and f(1) == 1 and f(.75) < 0 < f(.76)
    # puzzles: x^3-x is nought at -1, 0 and 1, and its slope at two places between them
    g = lambda x: x**3-x  # noqa: E731
    r = 3**-.5
    assert g(-1) == g(0) == g(1) == 0 and abs(3*r*r-1) < 1e-12 and round(r, 3) == .577
    # x^4+x = 10 has at most two solutions; there are two
    h = lambda x: x**4+x-10  # noqa: E731
    assert h(-2) > 0 > h(0) and h(2) > 0
    print('ok')
