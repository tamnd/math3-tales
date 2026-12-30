"""The wire letters of 4.6 as graphs: take out points and count the pieces. Then the mixing of digits."""
from itertools import combinations

FINE = 6  # inner points on each wire between two marks

# Each letter is a list of wires between marks. A loop is made of two or more wires.
WIRES = {
    'T': [('centre', 'left'), ('centre', 'right'), ('centre', 'foot')],
    'O': [('north', 'south'), ('south', 'north')],
    'P': [('joint', 'nose'), ('nose', 'joint'), ('joint', 'foot')],
    'L': [('top', 'corner'), ('corner', 'end')],
    'I': [('top', 'foot')],
    'A': [('west', 'east'), ('west', 'peak'), ('peak', 'east'), ('west', 'left foot'), ('east', 'right foot')],
    'theta': [('west', 'east'), ('west', 'north'), ('north', 'east'), ('west', 'south'), ('south', 'east')],
}
WORD = 'TOPOLIA'
CARTER = 'TOPOILA'  # the sign with the two straight letters changed


def graph(letter):
    """Points and neighbours of a letter. Each wire gets FINE inner points."""
    near = {}
    for k, (a, b) in enumerate(WIRES[letter]):
        chain = [a, *((k, i) for i in range(FINE)), b]
        for x, y in zip(chain, chain[1:], strict=False):
            near.setdefault(x, set()).add(y)
            near.setdefault(y, set()).add(x)
    return near


def pieces(letter, *gone):
    """The number of pieces that are left when the points in gone are taken out."""
    near = graph(letter)
    left, count = set(near) - set(gone), 0
    while left:
        todo, count = [left.pop()], count + 1
        while todo:
            more = near[todo.pop()] & left
            left -= more
            todo += more
    return count


def table(letter):
    """For each number of pieces the marks and the number of inner points that give it."""
    out = {}
    for x in graph(letter):
        out.setdefault(pieces(letter, x), []).append(x)
    return out


def cuts(letter):
    """All points that leave more than one piece."""
    return [x for x in graph(letter) if pieces(letter, x) > 1]


def mix(a, b):
    """Mix the digits of two numbers between 0 and 1, given as strings of the same length."""
    return '0.' + ''.join(x + y for x, y in zip(a, b, strict=True))


if __name__ == '__main__':
    assert table('T')[3] == ['centre'] and set(table('T')[1]) == {'left', 'right', 'foot'} and set(table('T')) == {1, 2, 3}
    assert set(table('O')) == {1} and set(table('theta')) == {1}
    for straight, ends in (('I', {'top', 'foot'}), ('L', {'top', 'end'})):
        assert set(table(straight)[1]) == ends and set(table(straight)) == {1, 2}
    for looped in 'PA':
        assert set(table(looped)) == {1, 2}
    assert [x for x in table('P')[1] if isinstance(x, str)] == ['nose', 'foot'] and 'joint' in table('P')[2]
    assert {'west', 'east'} <= set(table('A')[2]) and {'left foot', 'right foot', 'peak'} <= set(table('A')[1])
    # all places that leave two pieces are taken out at once
    assert pieces('P', *cuts('P')) == 2 and pieces('A', *cuts('A')) == 4
    # two points: a loop always falls into two, unless the points are neighbours in our drawing with finitely many points
    apart = [(x, y) for x, y in combinations(graph('O'), 2) if y not in graph('O')[x]]
    assert {pieces('O', x, y) for x, y in apart} == {2}
    assert pieces('theta', 'north', 'south') == 1 and pieces('theta', 'west', 'east') == 3 and pieces('theta', (0, 1), (0, 4)) == 2
    assert sorted(WORD) == sorted(CARTER) and [i for i in range(7) if WORD[i] != CARTER[i]] == [4, 5]
    # mixing digits
    assert mix('27', '83') == '0.2873'
    a, b = float(mix('4999', '0000')), float(mix('5000', '0000'))
    assert (a, b) == (.40909090, .5) and round(b - a, 2) == .09
    # Line and plane, open pieces of them, sphere and circle: proved in handbook 4.6.
    print('ok')
