"""Every number of N1 9.4: the four lay-bys, what the later lines are worth, the puzzles, and the sticky runners."""
from math import cos, factorial

corners = {'well': [0, 0, -2, 0, 0], 'bakery': [0, 0, 0, 6, 0], 'church': [0, 0, 0, 0, -24], 'school': [0, 0, 0, 0, 24]}


def ground(card):
    return lambda x: sum(c*x**k/factorial(k) for k, c in enumerate(card))


def kind(card):                                 # the rule of the tale
    if card[1]:
        return 'not level'
    k, c = next((k, c) for k, c in enumerate(card) if k > 1 and c)
    return 'shelf' if k % 2 else 'hollow' if c > 0 else 'hill'


def look(card):                                 # the same by looking, close to the middle
    f = ground(card)
    a, b = (f(s*.05)-f(0) for s in (-1, 1))
    return 'hollow' if a > 0 and b > 0 else 'hill' if a < 0 and b < 0 else 'shelf'


assert {k: kind(c) for k, c in corners.items()} == {'well': 'hill', 'bakery': 'shelf', 'church': 'hill', 'school': 'hollow'}
assert all(kind(c) == look(c) for c in corners.values())
assert all(abs(ground(corners['bakery'])(x)-x**3) < 1e-12 and abs(ground(corners['school'])(x)-x**4) < 1e-12 for x in (-1, -.5, .3, 1))
assert ground(corners['bakery'])(1) == 1 and ground(corners['bakery'])(-1) == -1

# a tenth of a rope is four metres: a centimetre at the well, a millimetre above the bakery
assert round(ground(corners['well'])(.1)*1000) == -10 and round(ground(corners['bakery'])(-.1)*1000) == -1

# the next line, with no floor over 24, against the cube
assert [round(24*x**4/factorial(4)/x**3, 9) for x in (1, .5, .1)] == [1, .5, .1]

# figure 3: half a rope
assert [100*.5**n for n in (2, 3, 4)] == [25, 12.5, 6.25]

# puzzles
f, d, e = (lambda x: x**4-2*x*x), (lambda x: 4*x**3-4*x), (lambda x: 12*x*x-4)
assert [(d(x), e(x), f(x)) for x in (-1, 0, 1)] == [(0, 8, -1), (0, -4, 0), (0, 8, -1)]
assert abs((cos(.001)-1)/.001**2+.5) < 1e-6
third = [7, 0, 0, 0, 0, -120, 720]
assert kind(third) == look(third) == 'shelf' and all(abs(ground(third)(x)-(7-x**5+x**6)) < 1e-12 for x in (-.5, .2, .7)) and ground(third)(.1) < 7

# runners that hold up to one metre in a hundred: the slope in metres for a rope of 40 metres is 0.4
assert abs(2*(8/40)-.4) < 1e-12 and 14.5 < 40*(.4/3)**.5 < 15

# the cards of the play
play = [([0, 0, -2, 0, 0, 0, 0], 'hill'), ([0, 0, 0, 6, 0, 0, 0], 'shelf'), ([5, 0, 3, -6, 0, 0, 0], 'hollow'),
        ([0, 1, 4, 0, 0, 0, 0], 'not level'), ([0, 0, 0, 0, 24, 0, 0], 'hollow'), ([2, 0, 0, 0, 0, -120, 720], 'shelf'), ([0, 0, 0, 0, -24, 0, 720], 'hill')]
assert all(kind(c) == k and (k == 'not level' or look(c) == k) for c, k in play)
assert 47+13 == 60
print('sums ok')
