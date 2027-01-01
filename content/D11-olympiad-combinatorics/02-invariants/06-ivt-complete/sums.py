"""The numbers of D11 2.6: twelve lamps over the door and ten levers. A picture is a tuple of 0 (dark) and 1 (lit)."""
from itertools import product

N = 12
START = tuple(int(k != 5) for k in range(1, N + 1))
SWEEP = [5, 6, 8, 9]                       # Oliver's levers from the left
ALONE = tuple(int(k == 2) for k in range(1, N + 1))  # only lamp 2 is lit


def pull(row, k):
    """Lever k changes the lamps k, k + 1 and k + 2."""
    return tuple(v ^ (k <= i <= k + 2) for i, v in enumerate(row, 1))


def after(row, levers):
    rows = [row]
    for k in levers:
        rows.append(pull(rows[-1], k))
    return rows


def dark(row):
    return [i for i, v in enumerate(row, 1) if not v]


def colours(row):
    """The lit lamps of each colour: red 1, 4, 7, 10, yellow 2, 5, 8, 11, blue 3, 6, 9, 12."""
    return tuple(sum(row[c::3]) for c in range(3))


def kind(row):
    return tuple(n % 2 for n in colours(row))


def reach(row, levers):
    found, edge = {row}, [row]
    while edge:
        edge = [new for now in edge for k in levers if (new := pull(now, k)) not in found and not found.add(new)]
    return found


def sweep(row, goal):
    """Go from left to right and pull lever k when lamp k is not yet as in the goal. The levers."""
    used = []
    for k in range(1, len(row) - 1):
        if row[k - 1] != goal[k - 1]:
            row = pull(row, k)
            used.append(k)
    return used, row


if __name__ == '__main__':
    rows = after(START, SWEEP)
    assert [dark(r) for r in rows] == [[5], [6, 7], [8], [9, 10], [11]]
    assert [colours(r) for r in rows] == [(4, 3, 4), (3, 4, 3), (4, 3, 4), (3, 4, 3), (4, 3, 4)]
    assert [sum(r) for r in rows] == [11, 10, 11, 10, 11]
    everything = list(product((0, 1), repeat=N))
    assert len(everything) == 4096
    found = reach(START, range(1, 11))
    assert len(found) == 1024 and (1,) * 12 not in found and (0,) * 12 not in found
    allowed = {r for r in everything if kind(r) in ((0, 1, 0), (1, 0, 1))}
    assert found == allowed
    assert sorted(dark(r)[0] for r in found if sum(r) == 11) == [2, 5, 8, 11]
    # a lever changes one lamp of each colour; levers k and k + 1 change only the lamps k and k + 3
    for k in range(1, 11):
        assert all(abs(a - b) == 1 for r in everything for a, b in zip(colours(r), colours(pull(r, k)), strict=True))
        assert {sum(pull(r, k)) - sum(r) for r in everything} == {-3, -1, 1, 3}
        if k < 10:
            assert [i for i, (a, b) in enumerate(zip(START, after(START, [k, k + 1])[2], strict=True), 1) if a != b] == [k, k + 3]
    # the sweep finds each allowed picture, and each picture with its own set of levers
    recipes = {}
    for goal in allowed:
        used, end = sweep(START, goal)
        assert end == goal
        recipes[tuple(used)] = goal
    assert len(recipes) == 1024
    used, end = sweep(START, ALONE)
    assert used == [1, 2, 3, 4, 7, 10] and end == ALONE and colours(ALONE) == (0, 1, 0)
    assert sweep(START, (1,) * 12)[1] != (1,) * 12
    # four families
    families = {}
    for r in everything:
        a, b, c = kind(r)
        families.setdefault((a ^ b, b ^ c), []).append(r)
    assert sorted(map(len, families.values())) == [1024] * 4
    assert all(reach(f[0], range(1, 11)) == set(f) for f in families.values())
    # lever 10 is stuck: lamp 12 never changes, half of the pictures
    stuck = reach(START, range(1, 10))
    assert len(stuck) == 512 and all(r[11] == 1 for r in stuck) and stuck == {r for r in allowed if r[11]}
    # questions
    assert tuple(int(k == 5) for k in range(1, 13)) in found and after(START, [2, 3])[2] == tuple(int(k != 2) for k in range(1, 13))
    assert after(START, [3, 2])[2] == after(START, [2, 3])[2]
    six = reach((0,) * 6, range(1, 5))
    assert len(six) == 16 and after((0,) * 6, [1, 4])[2] == (1,) * 6
    seven = reach((0,) * 7, range(1, 6))
    assert len(seven) == 32 and (1,) * 7 not in seven and (1,) * 8 not in reach((0,) * 8, range(1, 7)) and (1,) * 9 in reach((0,) * 9, range(1, 8))
    # the history note: a board of four times four where a switch changes its lamp and the neighbours beside it
    found, edge = {0}, [0]
    masks = [sum(1 << (4 * a + b) for a in range(4) for b in range(4) if abs(a - i) + abs(b - j) <= 1) for i in range(4) for j in range(4)]
    while edge:
        edge = [new for now in edge for m in masks if (new := now ^ m) not in found and not found.add(new)]
    assert len(found) == 2 ** 12 < 2 ** 16 and 2 ** 16 - 1 in found
    print('ok')
