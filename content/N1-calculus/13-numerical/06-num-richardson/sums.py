"""The numbers of N1 13.6. The planks are those of 13.5, for the flow 1000/t from hour 1 to hour 2."""
import runpy
from fractions import Fraction as F
from pathlib import Path

rule = runpy.run_path(str(Path(__file__).parent.parent / '05-num-quadrature' / 'sums.py'))
TRUE, flow, planks, laths, start = rule['TRUE'], rule['flow'], rule['planks'], rule['laths'], rule['start']


def mix(worse, better, factor=4):
    """The better number, moved on by the difference divided by the factor less 1."""
    return better + (better - worse) / (factor - 1)


def triangle(first):
    """The rows of the triangle: the first column is given, each next one mixes with 4, 16, 64 and so on."""
    rows = []
    for t in first:
        row = [t]
        for j, old in enumerate(rows[-1] if rows else []):
            row.append(mix(old, row[j], 4**(j + 1)))
        rows.append(row)
    return rows


T = {n: planks(flow, n) for n in (1, 2, 4, 8, 16)}
ROWS = triangle(T.values())
STEEP = {n: planks(start, n, 0., 1.) for n in (1, 2, 4, 8, 16, 32)}
STEEP_TRUE = 2000 / 3

if __name__ == '__main__':
    for row in ROWS:
        print([round(float(x), 6) for x in row], [f'{float(x) - TRUE:.7f}' for x in row])
    f = {n: float(v) for n, v in T.items()}
    assert (round(f[2], 2), round(f[4], 2)) == (708.33, 697.02) and round((f[2] + f[4]) / 2, 1) == 702.7
    assert round(f[2] - f[4], 2) == 11.31 and round((f[2] - f[4]) / 3, 2) == 3.77 and round(float(mix(T[2], T[4])), 2) == 693.25
    # the mixture is the bent ruler, exactly
    assert all(mix(T[n], T[2 * n]) == laths(flow, 2 * n) for n in (1, 2, 4, 8))
    a, b = float(ROWS[1][1]), float(ROWS[2][1])
    assert round(a, 2) == 694.44 and round(a - b, 2) == 1.19 and round((a - b) / 15, 2) == .08 and round(float(ROWS[2][2]), 2) == 693.17
    assert round(b - TRUE, 2) == .11 and round(float(ROWS[2][2]) - TRUE, 2) == .03 and abs(693.2 - TRUE) < .1
    # rounded readings: all weights of the triangle are positive and make 1, so each result moves by at most 0.05
    unit = [[planks(lambda t, k=k: F(int(t == 1 + F(k, 8))), n) for n in (1, 2, 4, 8)] for k in range(9)]
    for row in range(4):
        for col in range(row + 1):
            weights = [triangle(u)[row][col] for u in unit]
            assert sum(weights) == 1 and min(weights) >= 0
    assert abs(float(ROWS[2][2]) - TRUE) + .05 < .1
    assert round(f[16] - TRUE, 2) == .24 and abs(float(ROWS[4][4]) - TRUE) < 2e-6
    # clocks: 5 and 20 minutes past, one four times as far ahead as the other
    assert mix(20, 5) == 0
    # the test of the factor, with three straight numbers
    print('water', (f[1] - f[2]) / (f[2] - f[4]), 'steep', {n: round(v, 1) for n, v in STEEP.items()})
    assert round((f[1] - f[2]) / (f[2] - f[4]), 1) == 3.7 and round((f[2] - f[4]) / (f[4] - f[8]), 1) == 3.9
    s = STEEP
    gain = [(s[n] - s[2 * n]) / (s[2 * n] - s[4 * n]) for n in (1, 2, 4, 8)]
    print('steep gains', gain, 'with 4', mix(s[2], s[4]), 'with 2.83', mix(s[2], s[4], 8**.5))
    assert [round(s[n], 1) for n in (1, 2, 4)] == [500, 603.6, 643.3] and round(gain[0], 1) == 2.6 and gain == sorted(gain) and gain[-1] < 8**.5
    assert round(mix(s[2], s[4]), 1) == 656.5 and round(mix(s[2], s[4], 8**.5)) == 665
    # the exercises
    assert mix(10, 7) == 6 and mix(10, 7, 2) == 4 and mix(20, 14, 2) == mix(14, 11, 2) == 8
    cube = {n: planks(lambda x: x**3, n, F(0), F(2)) for n in (1, 2)}
    assert (cube[1], cube[2], mix(cube[1], cube[2])) == (8, 5, 4)
