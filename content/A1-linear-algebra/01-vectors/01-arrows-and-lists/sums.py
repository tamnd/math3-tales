"""The numbers of A1 1.1: the boat, the three arrows, the buoy and the post, the length, the gull."""
from math import hypot, isclose, sqrt

RIVER, ROW, FLOW = 100, 2, 1  # metres, metres in a second to the north, metres in a second to the east
BOAT, SWAPPED, BACK, GULL = (FLOW, ROW), (2, 1), (-1, 2), (1, 2, 2)
OAK, REEDS, BUOY, POST = (0, 100), (50, 100), (20, 30), (60, 50)


def length(v):
    return sqrt(sum(x * x for x in v))


def move(start, end):
    return tuple(b - a for a, b in zip(start, end, strict=True))


def crossing(v):
    """The time to the far bank and the place there, east of the oak."""
    time = RIVER / v[1]
    return time, time * v[0]


if __name__ == '__main__':
    assert crossing(BOAT) == (50, 50) and crossing(SWAPPED) == (100, 200) and crossing(BACK) == (50, -50)
    assert [(t * BOAT[0], t * BOAT[1]) for t in range(10, 60, 10)] == [(10, 20), (20, 40), (30, 60), (40, 80), (50, 100)]
    assert move(BUOY, POST) == (40, 20) and move(OAK, REEDS) == (50, 0)
    assert round(length(BOAT), 2) == 2.24 and isclose(length(BOAT), sqrt(5)) and round(50 * length(BOAT), 1) == 111.8
    assert isclose(50 * length(BOAT), hypot(*REEDS)) and isclose(length(GULL), 3) and length((*BOAT, 0)) == length(BOAT)
    # the way to the oak: the oars give -1 to the east and still 2 in length, and it takes more than 50 seconds
    north = sqrt(ROW ** 2 - FLOW ** 2)
    assert north < ROW and RIVER / north > 50
    # think about it: twice as fast
    assert crossing((1, 4)) == (25, 25)
    # history: 2,200 miles are about 3,500 kilometres
    assert round(2200 * 1.609344, -2) == 3500
    print('ok')
