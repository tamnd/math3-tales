"""Check the numbers of tale 6.6: the two rooms, the frame that undoes the green machine, and the step that is left over."""


def use(m, v):
    return tuple(sum(a*b for a, b in zip(r, v, strict=True)) for r in m)


def add(u, v):
    return tuple(a+b for a, b in zip(u, v, strict=True))


def times(c, v):
    return tuple(c*a for a in v)


G, B = ((2, 1), (1, 1)), ((1, -1), (-1, 2))                 # the green machine and its way back
assert use(G, (1, 0)) == (2, 1) and use(G, (0, 1)) == (1, 1)
assert [use(B, v) for v in ((2, 1), (1, 1), (1, 0), (0, 1))] == [(1, 0), (0, 1), (1, -1), (-1, 2)]
rule = lambda p, q: (p-q, -p+2*q)
assert all(rule(p, q) == use(B, (p, q)) and use(B, use(G, (p, q))) == (p, q) == use(G, use(B, (p, q))) for p in range(-9, 10) for q in range(-9, 10))

# the slate of the lamplighter and the hand of Oliver: feet, from the feet to the head, head
feet, step, head, hand = (2, 1), (3, 3), (5, 4), (6, 4)
assert add(feet, step) == head
light = lambda v, x: sum(a*x**i for i, a in enumerate(v))    # the height of a garland at the square x
assert [light(feet, x) for x in range(7)] == [2, 3, 4, 5, 6, 7, 8] and [light(step, x) for x in range(3)] == [3, 6, 9]
assert all(light(head, x) == light(feet, x)+light(step, x) for x in range(-9, 10))
assert times(3, feet) == (6, 3) and all(light((6, 3), x) == 3*light(feet, x) for x in range(-9, 10))

# the shadow goes through the frame, and one step is left over
assert [use(B, v) for v in (feet, head, hand)] == [(1, 0), (1, 3), (2, 2)]
right = [(0, 0), (0, 3), (1, 2)]
assert [add(v, (1, 0)) for v in right] == [use(B, v) for v in (feet, head, hand)]
assert use(B, (0, 0)) == (0, 0)

# the five frames of the play: which of them pass with 2 + x and which with 1 + x
frames = {'back': B, 'turned': ((-1, 2), (1, -1)), 'first': ((1, -1), (0, 0)), 'second': ((-1, 2), (-1, 2)), 'again': G}
one = {k for k, m in frames.items() if use(m, (2, 1)) == (1, 0)}
two = {k for k, m in frames.items() if use(m, (1, 1)) == (0, 1)}
assert one == {'back', 'first'} and two == {'back'} | {k for k in two if k == 'second'}, (one, two)

# the puzzles
assert add(times(2, (1, 3)), (2, -1)) == (4, 5) and rule(4, 5) == (-1, 6)
odd = lambda a, b: (a, b+1)
assert odd(0, 0) == (0, 1) and add(odd(1, 0), odd(0, 1)) != odd(1, 1)
new, old = (lambda a, b: (a+b, b)), (lambda p, q: (p-q, q))
R = range(-4, 5)
assert all(old(*new(a, b)) == (a, b) and add(new(a, b), new(c, d)) == new(a+c, b+d) for a in R for b in R for c in R for d in R)
assert add(new(2, 1), new(3, 3)) == new(5, 4)

# the game of fifteen: the rows of the square are all the ways to make 15 from three different cards
S = ((2, 7, 6), (9, 5, 1), (4, 3, 8))
lines = [frozenset(r) for r in S]+[frozenset(c) for c in zip(*S, strict=True)]+[frozenset(S[i][i] for i in range(3)), frozenset(S[i][2-i] for i in range(3))]
ways = {frozenset((a, b, 15-a-b)) for a in range(1, 10) for b in range(a+1, 10) if b < 15-a-b < 10}
assert set(lines) == ways and len(ways) == 8
print('sums of 6.6: ok')
