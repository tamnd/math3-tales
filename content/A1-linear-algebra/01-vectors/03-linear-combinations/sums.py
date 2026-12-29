"""Every number of A1 1.3 that a reader can check. A light is a list: red, green, blue, in slats of a shutter."""
from fractions import Fraction as F
from itertools import product

RED, GREEN, BLUE = (1, 0, 0), (0, 1, 0), (0, 0, 1)
YELLOW = (1, 1, 0)                                           # one slat of the lantern


def mix(*parts):
    """The sum of weight times arrow."""
    return tuple(sum(w * v[i] for w, v in parts) for i in range(len(parts[0][1])))


assert mix((1, RED), (1, GREEN)) == YELLOW
assert mix((3, RED), (1, GREEN)) == (3, 1, 0)                # the orange of the first question
assert mix((2, RED), (1, GREEN), (3, YELLOW)) == mix((5, RED), (4, GREEN)) == (5, 4, 0)
assert mix((1, RED), (0, GREEN), (4, YELLOW)) == (5, 4, 0)   # the same colour again
slats = range(11)
assert all(mix((r, RED), (g, GREEN), (y, YELLOW)) == mix((r + y, RED), (g + y, GREEN)) for r, g, y in product(slats, repeat=3))
assert all(mix((r, RED), (g, GREEN), (y, YELLOW))[2] == 0 for r, g, y in product(slats, repeat=3))
assert mix((1, RED), (1, GREEN), (1, BLUE)) == (1, 1, 1)
assert sum(mix((r, RED), (g, GREEN), (y, YELLOW)) == (5, 4, 0) for r, g, y in product(slats, repeat=3)) == 5

assert mix((255, RED), (180, GREEN), (60, BLUE)) == (255, 180, 60)

assert mix((2, RED), (1, YELLOW)) == (3, 1, 0)               # puzzle 1: with red and yellow only
assert mix((-1, RED), (2, YELLOW)) == (1, 2, 0)              # the second colour needs less than nothing of red
u, v = (2, 1), (1, 3)                                        # puzzle 2
assert mix((3, u), (2, v)) == (8, 9) and mix((1, u), (1, v)) == (3, 4)
assert mix((F(3, 5), u), (F(-1, 5), v)) == (1, 0)
w1, w2, w3 = (1, 0, 1), (0, 1, 1), (1, 1, 2)                 # puzzle 3
assert mix((1, w1), (1, w2)) == w3
assert all(x[2] == x[0] + x[1] for x in (mix((a, w1), (b, w2), (c, w3)) for a, b, c in product(range(-3, 4), repeat=3)))


def screen(light, full):
    """The three numbers from 0 to 255 that a screen needs to show this light, by the sRGB rule."""
    out = []
    for c in light:
        x = c / full
        out.append(round(255 * (12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055)))
    return tuple(out)


assert screen((3, 1, 0), 3) == (255, 156, 0) and screen((5, 4, 0), 5) == (255, 231, 0)
half = ((128 / 255 + 0.055) / 1.055) ** 2.4                  # half of the number is about a fifth of the light
assert 0.21 < half < 0.22
