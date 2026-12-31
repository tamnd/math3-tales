"""The numbers of F1 10.1. The rules are tested on many rooms, and a test is not a proof."""
from math import hypot

MANY = 5000


def one_on(n):
    """The first night: the guest of room n goes to the next room."""
    return n + 1


def guest_to(n):
    """The bus: the guest of room n goes to room 2n."""
    return 2 * n


def passenger_to(n):
    """The bus: the passenger of seat n goes to room 2n + 1."""
    return 2 * n + 1


def stop(n):
    """The room at stop n of the evening round, between the upper floor and the cellar."""
    return n // 2 if n % 2 == 0 else -(n + 1) // 2


def stop_of(room):
    """The stop at which the round comes to a room."""
    return 2 * room if room >= 0 else -2 * room - 1


def on_floor(x, y):
    """The lamp hangs at height 1 above the origin, the bowl has the radius 1, and (x, y) is a point of the bowl. The ray meets the floor here."""
    return x / (1 - y)


ROUND = [stop(n) for n in range(7)]

if __name__ == '__main__':
    rooms = range(MANY)
    # the first night: no two guests in one room, and only room 0 is free
    moved = [one_on(n) for n in rooms]
    assert len(set(moved)) == MANY and set(rooms) - set(moved) == {0}
    assert one_on(57) == 58
    # the bus: rooms 0 to 2 MANY - 1 have exactly one person each
    both = [guest_to(n) for n in rooms] + [passenger_to(n) for n in rooms]
    assert sorted(both) == list(range(2 * MANY))
    assert guest_to(0) == 0 and all(guest_to(n) != n for n in rooms if n)
    assert (guest_to(3), passenger_to(3)) == (6, 7) and guest_to(500) == 1000
    # the three ways to pair the houses, for the first rooms: (main house, annex)
    assert [(n, one_on(n)) for n in range(3)] == [(0, 1), (1, 2), (2, 3)]
    # the round
    assert ROUND == [0, -1, 1, -2, 2, -3, 3]
    assert sorted(stop(n) for n in range(2 * MANY + 1)) == list(range(-MANY, MANY + 1))
    assert all(stop(stop_of(z)) == z for z in range(-MANY, MANY)) and all(stop_of(stop(n)) == n for n in rooms)
    assert stop_of(57) == 114 and stop_of(-57) == 113 and stop(113) == -57 and stop(114) == 57
    # the ribbon of 1 cm that is pulled to 100 cm
    assert 100 * .25 == 25 and .25 * 100 / 100 == .25
    # the lamp: the point (0.6, 0.2) of the bowl of radius 1 round (0, 1), and the floor
    assert abs(hypot(.6, .2 - 1) - 1) < 1e-12 and abs(on_floor(.6, .2) - .75) < 1e-12
    print('ok')
