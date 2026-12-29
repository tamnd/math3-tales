"""Check the numbers of A1 6.2: the window gate, the balance of Edmund, the ten balloons, and the line that is not a shadow."""
window = lambda p: (p[0], 0)
balance = lambda p: p[0]+p[1]
add = lambda p, q: (p[0]+q[0], p[1]+q[1])

# the window gate: three rods, one result
assert {window(p) for p in ((3, 1), (3, 5), (3, -100))} == {(3, 0)}
assert window((0, 4)) == (0, 0) and window((0, 0)) == (0, 0)

# the four answers of Edmund, and the step from each one to the first
answers = [(100, 200), (150, 150), (180, 120), (250, 50)]
assert all(balance(p) == 300 for p in answers)
steps = [(p[0]-100, p[1]-200) for p in answers]
assert steps == [(0, 0), (50, -50), (80, -80), (150, -150)] and all(balance(s) == 0 for s in steps)

# full bowls that weigh nothing: tea and ten balloons, two forgotten things together, three times one of them
assert balance((100, -100)) == 0 and balance(add((100, -100), (-30, 30))) == 0 and balance((300, -300)) == 0

# the shadow behind the red gate: feet, head and hand, and what the window gate would leave of it
shadow = [(0, 0), (0, 3), (1, 2)]
red = [(x+1, y) for x, y in shadow]
assert red == [(1, 0), (1, 3), (2, 2)]
flat = sorted(window(p)[0] for p in red)
assert (flat[0], flat[-1]) == (1, 2) != (0, 3)

# puzzle 1: the gate x - y
gate = lambda p: p[0]-p[1]
assert [gate(p) for p in ((5, 0), (6, 1), (12, 7))] == [5, 5, 5] and gate((1, 1)) == 0
# puzzle 2: the lamp straight above
lamp = lambda p: p[:2]
assert lamp((2, 1, 5)) == lamp((2, 1, 9)) == (2, 1) and lamp((0, 0, 7)) == (0, 0)
# puzzle 3: (1, 2) and (4, 3) come out at the same place
assert (4-1, 3-2) == (3, 1) and add((4, 3), (3, 1)) == (7, 4) and (1-3, 2-1) == (-2, 1)

# the play: the streets on the board from -5 to 5
R = range(-5, 6)
maps = {'window': lambda x, y: x, 'balance': lambda x, y: x+y, 'steep': lambda x, y: x+2*y, 'lean': lambda x, y: (x+y, y)}
street = lambda f, t: [(x, y) for x in R for y in R if f(x, y) == t]
assert len(street(maps['window'], 3)) == 11 and len(street(maps['balance'], 3)) == 8 and len(street(maps['steep'], 3)) == 6
assert street(maps['lean'], (3, 1)) == [(2, 1)]
print('ok')
