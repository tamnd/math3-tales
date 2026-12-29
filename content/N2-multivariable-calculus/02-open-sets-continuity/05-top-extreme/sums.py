"""Checks each number of N2 2.5: the heights on the meadow, the highest place, the way of the old ewe, the puzzles and the play."""
from math import cos, hypot, pi, sin


def height(x, y, bump=20):
    """The height in metres above the post. x and y count lengths of a hundred metres to the east and to the north."""
    return 9*y+bump/(1+4*((x+1)**2+(y-.5)**2))-bump/6


TURN = [k*pi/20000 for k in range(-20000, 20000)]
assert abs(height(0, 0)) < 1e-12
hill, hx, hy = max((height(-1+i/200, .5+j/200), -1+i/200, .5+j/200) for i in range(-20, 21) for j in range(-20, 21))
assert round(hill) == 21 and round(hill, 1) == 21.4 and hx == -1 and abs(hy-.5) < .07  # the top of the hill
assert round(100*hypot(1, .5)) == 112
edge, turn = max((height(3*sin(t), 3*cos(t)), t) for t in TURN)
assert round(edge) == 24 and round(300*sin(turn)) == -6  # the highest place of the fence is six metres to the west of the north
assert round(edge, 1) == round(height(0, 3), 1) == 24.3
low = min(height(-1, y/100) for y in range(56, 280))
assert round(low) == 14  # between the hill and the fence the ground goes down

# the table: the way to the north, in metres and centimetres
rows = [(d, round(height(0, d), 2)) for d in (2, 2.9, 2.99, 2.999, 3)]
assert rows == [(2, 16.1), (2.9, 23.48), (2.99, 24.25), (2.999, 24.32), (3, 24.33)]
assert all(height(0, a/1000) < height(0, (a+3000)/2000) for a in range(2000, 3000))  # halfway to the wire it is higher

# the places that are higher than the hill form a strip at the fence
strip = [(x/100, y/100) for x in range(-300, 301) for y in range(-300, 301) if x*x+y*y <= 90000 and height(x/100, y/100) > hill]
assert min(y for _, y in strip) > 2.6 and round(max(x for x, _ in strip)-min(x for x, _ in strip), 1) == 2.7
assert height(1, 2.6) < hill  # stone two lies a little lower than the strip

# one step for the whole meadow: nowhere is it steeper than 35 in a hundred, so 28 centimetres of way change the height by less than ten
steep = max(hypot(height(x+1e-5, y)-height(x-1e-5, y), height(x, y+1e-5)-height(x, y-1e-5))/2e-5
            for x in (i/40 for i in range(-120, 121)) for y in (j/40 for j in range(-120, 121)) if x*x+y*y <= 9)
assert 34.5 < steep < 35 and .28*35 < 10

# forty sheep, three hundred steps of the ewe in halves
assert [300-300/2**k for k in range(1, 4)] == [150, 225, 262.5]
assert 725 == round(2380*.3048) and 137 == round(448*.3048)  # the card

# the puzzles: x*x+y*y on a square, and x/(1+x) on a strip without an end
assert max(x*x+y*y for x in range(0, 11) for y in range(0, 11)) == 200
assert all(k/(1+k) < (k+1)/(2+k) < 1 for k in range(1000))

# the play: in the third meadow the hill is higher than each place of the fence
big = max(height(-1+i/100, .5+j/100, 40) for i in range(-9, 10) for j in range(-9, 10))
assert big > 37 and max(height(3*sin(t), 3*cos(t), 40) for t in TURN[::50]) < 23
print('N2 2.5: all numbers are right')
