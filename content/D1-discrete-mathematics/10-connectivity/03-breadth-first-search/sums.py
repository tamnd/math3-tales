"""The numbers of D1 10.3: the rumour goes in waves, the waiting list, and the run of Oliver."""
BRIDGES = [('Boat', 'Net'), ('Net', 'Fish'), ('Fish', 'Salt'), ('Salt', 'Boat'), ('Fish', 'Bell'), ('Bell', 'Kite'), ('Kite', 'Fish'),
           ('Bell', 'Shell'), ('Kite', 'Moss'), ('Moss', 'Goat'), ('Goat', 'Mill'), ('Mill', 'Lamp'), ('Lamp', 'Moss')]
ISLANDS = sorted({x for b in BRIDGES for x in b})
NEAR = {u: sorted([b if a == u else a for a, b in BRIDGES if u in (a, b)]) for u in ISLANDS}


def spread(start, near=NEAR):
    """Breadth-first search: the distances, who told whom, and the rows of the table."""
    far, told, queue, rows = {start: 0}, {}, [start], []
    while queue:
        u = queue.pop(0)
        new = [v for v in near[u] if v not in far]
        for v in new:
            far[v], told[v] = far[u] + 1, u
        queue += new
        rows.append((u, new, list(queue)))
    return far, told, rows


FAR, TOLD, ROWS = spread('Fish')
RINGS = [[v for v in FAR if FAR[v] == k] for k in range(5)]
# Oliver always runs on to a new island, and goes back only if there is none
RUN = {'Fish': 0}
ORDER = {'Fish': ['Net', 'Bell'], 'Net': ['Boat'], 'Boat': ['Salt'], 'Bell': ['Kite', 'Shell'],
         'Kite': ['Moss'], 'Moss': ['Goat'], 'Goat': ['Mill'], 'Mill': ['Lamp']}


def run(u):
    for v in ORDER.get(u, []):
        RUN[v] = RUN[u] + 1
        run(v)


run('Fish')


def back(v):
    way = [v]
    while way[-1] in TOLD:
        way.append(TOLD[way[-1]])
    return way


if __name__ == '__main__':
    assert RINGS == [['Fish'], ['Bell', 'Kite', 'Net', 'Salt'], ['Shell', 'Moss', 'Boat'], ['Goat', 'Lamp'], ['Mill']]
    assert [r[0] for r in ROWS] == ['Fish', 'Bell', 'Kite', 'Net', 'Salt', 'Shell', 'Moss', 'Boat', 'Goat', 'Lamp', 'Mill']
    assert ROWS[1] == ('Bell', ['Shell'], ['Kite', 'Net', 'Salt', 'Shell']) and ROWS[2] == ('Kite', ['Moss'], ['Net', 'Salt', 'Shell', 'Moss'])
    assert ROWS[3] == ('Net', ['Boat'], ['Salt', 'Shell', 'Moss', 'Boat']) and ROWS[6] == ('Moss', ['Goat', 'Lamp'], ['Boat', 'Goat', 'Lamp'])
    assert ROWS[8] == ('Goat', ['Mill'], ['Lamp', 'Mill']) and ROWS[10][2] == [] and all(not ROWS[i][1] for i in (4, 5, 7, 9, 10))
    # at any time the list has at most two lengths, in order, and no bridge jumps over a wave
    for _u, _, q in ROWS:
        k = [FAR[v] for v in q]
        assert k == sorted(k) and (not k or k[-1] - k[0] <= 1)
    assert all(abs(FAR[a] - FAR[b]) <= 1 for a, b in BRIDGES)
    assert [b for b in BRIDGES if FAR[b[0]] == FAR[b[1]]] == [('Bell', 'Kite')]
    assert back('Mill') == ['Mill', 'Goat', 'Moss', 'Kite', 'Fish'] and len(TOLD) == 10
    # the distances are the smallest numbers of bridges: compare with all walks, bridge by bridge
    reach, k = {'Fish'}, 0
    while len(reach) < 11:
        assert {v for v in FAR if FAR[v] <= k} == reach
        reach, k = reach | {w for v in reach for w in NEAR[v]}, k + 1
    # Oliver reaches everybody, but his numbers are never smaller and often larger
    assert RUN == dict(Fish=0, Net=1, Boat=2, Salt=3, Bell=1, Kite=2, Moss=3, Goat=4, Mill=5, Lamp=6, Shell=2)
    assert all(RUN[v] >= FAR[v] for v in FAR) and all(v in NEAR[u] for u in ORDER for v in ORDER[u])
    assert sum(RUN[v] > FAR[v] for v in FAR) == 6
    # the distances between all pairs, the triangle inequality and the diameter
    d = {u: spread(u)[0] for u in ISLANDS}
    assert all(d[u][w] <= d[u][v] + d[v][w] and d[u][v] == d[v][u] for u in d for v in d for w in d)
    top = max(d[u][v] for u in d for v in d)
    assert top == 6 and {frozenset((u, v)) for u in d for v in d if d[u][v] == 6} == {frozenset(('Boat', 'Mill'))}
    assert d['Boat']['Lamp'] == 5 == d['Boat']['Fish'] + d['Fish']['Lamp'] and d['Bell']['Kite'] == 1 and d['Lamp']['Mill'] == 1
    # the miller hears from two at once; and if Fish to Kite took five cups of tea, Kite would first hear by way of Bell
    assert [u for u in NEAR['Mill'] if FAR[u] == FAR['Mill'] - 1] == ['Goat', 'Lamp'] and TOLD['Mill'] == 'Goat'
    assert 'Bell' in NEAR['Fish'] and 'Bell' in NEAR['Kite'] and 1 + 1 < 5 and FAR['Kite'] == 1
    # question 1: the rumour begins on Lamp Isle
    assert d['Lamp'] == dict(Lamp=0, Moss=1, Mill=1, Goat=2, Kite=2, Fish=3, Bell=3, Net=4, Salt=4, Shell=4, Boat=5)
    # question 3: a new bridge from Salt to Moss changes no distance from Fish
    more = {u: list(NEAR[u]) for u in NEAR}
    more['Salt'].append('Moss')
    more['Moss'].append('Salt')
    assert spread('Fish', more)[0] == FAR
    assert len(ISLANDS) + 2 * len(BRIDGES) == 37
