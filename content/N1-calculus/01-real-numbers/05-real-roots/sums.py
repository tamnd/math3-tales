"""Every number of N1 1.5 that a reader can check. A field is 100 metres each way, and the garden has two fields."""
from fractions import Fraction as F
from math import sqrt

GARDEN = 20000                                                                   # square metres
assert F(7, 5) * 100 == 140 and GARDEN - 140 ** 2 == 400 and GARDEN - 141 ** 2 == 119
assert GARDEN - F('141.4') ** 2 == F('6.04') and 142 ** 2 - GARDEN == 164
assert .4 < 100 * sqrt(2) - 141 < .45 and .02 < 100 * sqrt(2) - 141.4 < .022     # two boots, then a finger
assert F('1.41') ** 2 == F('1.9881') and F('1.42') ** 2 == F('2.0164')
assert F('1.73') ** 2 == F('2.9929') and F('1.74') ** 2 == F('3.0276')
assert F(5, 4) ** 3 == F('1.953125') and F('1.26') ** 3 == F('2.000376')
assert F('1.49') ** 2 == F('2.2201') and F(3, 2) ** 2 == F(9, 4) == F('2.25')
assert 2 ** 3 == 8                                                               # the first idea about the flour box
assert 2 - F('1.414') ** 2 == F('0.000604') and F('1.4142') ** 2 == F('1.99996164') < 2      # puzzle 1
assert F(1, 2) ** 2 == F(1, 4) and round(4 ** (1 / 3), 3) == 1.587               # puzzles 2 and 3
assert not any(F(p, q) ** 3 == 4 for q in range(1, 200) for p in range(q, 2 * q))
assert round(10 * sqrt(2), 1) == 14.1
assert round(12 + sqrt(128) - 5 - sqrt(8), 9) == round(7 + sqrt(72), 9)          # the example of Rudolff

for k in range(1, 400):                                                          # the two halves of the proof for y * y = 2
    y = F(k, 200)
    if y * y < 2:
        h = min(F(1, 2), (2 - y * y) / (2 * (2 * y + 1)))
        assert h > 0 and (y + h) ** 2 < 2
    else:
        h = (y * y - 2) / (2 * y)
        assert 0 < h < y and (y - h) ** 2 > y * y - 2 * y * h >= 2
for n in (2, 3, 4, 10):                                                          # the general step of the handbook
    for x in (F(2), F(3), F(7), F(1, 4)):
        for k in range(1, 60):
            y = F(k, 20)
            if y ** n < x:
                h = min(F(1, 2), (x - y ** n) / (2 * n * (y + 1) ** (n - 1)))
                assert (y + h) ** n < x
            elif y ** n > x:
                assert (y - (y ** n - x) / (n * y ** (n - 1))) ** n >= x

T = 2 * 10 ** 14                                                                 # the play: sides in thousandths of a centimetre
for cm, small in ((14000, True), (14200, False), (14140, True), (14143, False)):
    side = cm * 1000
    assert (side * side < T) == small
    assert (side + 1000) ** 2 < T if small else (side - 100) ** 2 >= T           # a move of 1 cm or of 1 mm wins
assert (142 - 141.4213) * 100 < 57.9 and round(F('141.43') ** 2 - GARDEN, 4) == F('2.4449')
