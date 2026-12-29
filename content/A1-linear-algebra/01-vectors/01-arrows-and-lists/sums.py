"""Every number of A1 1.1 that a reader can check. East first, north second, metres and seconds."""
from math import asin, degrees, hypot, isclose, sqrt

LANDING, GATE, WILLOW, WIDTH = (0, 0), (0, 100), (-50, 0), 100


def ride(start, row, river, north=1):
    """Where a boat lands if its bow points straight across, and after how many seconds."""
    t = WIDTH / row
    return (start[0] + river * t, start[1] + north * row * t), t


def minus(q, p):
    return (q[0] - p[0], q[1] - p[1])


assert ride(LANDING, 2, 1) == ((50, 100), 50)
assert ride((50, 100), 2, 1, -1) == ((100, 0), 50)          # home again, a hundred metres below the landing
assert ride(LANDING, 2.5, 1) == ((40, 100), 40)
assert ride(LANDING, 10, 1) == ((10, 100), 10)
assert ride(WILLOW, 2, 1) == (GATE, 50)
assert ride(GATE, 2, 1, -1) == ((50, 0), 50)                # where the notice is, and puzzle 2
assert ride((-150, 0), 2, 3) == (GATE, 50)                  # the plan of Oliver for Saturday
assert minus(GATE, WILLOW) == (50, 100) and minus(LANDING, (50, 0)) == (-50, 0)

for t in range(0, 51, 10):                                  # the core stays opposite the boat
    boat, core = (t, 2 * t), (t, 0)
    assert boat[0] == core[0] and boat[1] == 2 * boat[0]
assert round(hypot(1, 2), 2) == 2.24 and isclose(hypot(50, 100) / 50, sqrt(5))

rest = (WIDTH - 40) / 2                                     # puzzle 1: ten seconds without oars
assert (20 + 10 + rest, 40 + 2 * rest) == (60, 100)

bow = degrees(asin(1 / 2))                                  # puzzle 3
assert isclose(bow, 30) and round(sqrt(3), 2) == 1.73 and round(WIDTH / sqrt(3)) == 58

x, y, t, dt = 0.0, 0.0, 0.0, 0.001                          # a boat that always points at the gate
while hypot(x, 100 - y) > 0.05:
    d = hypot(x, 100 - y)
    x, y, t = x + (1 - 2 * x / d) * dt, y + 2 * (100 - y) / d * dt, t + dt
assert round(t) == 67 and isclose(100 * 2 / (2**2 - 1), 200 / 3)
