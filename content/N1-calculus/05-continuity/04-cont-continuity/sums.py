"""The sums of N1 5.4: the wheel at the pond, the bet at three places, Wednesday's eight centimetres and the bill for the boots."""
from math import ceil, isclose, sqrt


def pond(x):
    return 10*sqrt(x)


def stays(a, d, e, f=pond):                    # each opening nearer than d to a gives water nearer than e
    xs = [a+d*j/4000*s for j in range(4000) for s in (-1, 1) if a+d*j/4000*s >= 0]
    return all(abs(f(x)-f(a)) < e for x in xs)


# the table on the post
assert [round(pond(x)) for x in (0, 25, 100, 225, 400)] == [0, 50, 100, 150, 200] and 140+pond(100) == 240
# at 100 notches: eight are too many, three will do for a finger, one for half a finger, a half for a quarter
assert isclose(pond(108), 103.92, abs_tol=.005) and not stays(100, 8, 2) and stays(100, 3, 2) and stays(100, 1, 1) and stays(100, .5, .5)
assert isclose(pond(103), 101.49, abs_tol=.005) and isclose(pond(97), 98.49, abs_tol=.005)
assert all(abs(pond(100+h)-100) < abs(h) for h in [k/10 for k in range(-999, 5001) if k])   # as many notches as centimetres
# the largest numbers of notches for a finger, .4 sqrt(a) - .04, and .04 at nought
for a, d in ((1, .36), (100, 3.96), (576, 9.56)):
    assert isclose(.4*sqrt(a)-.04, d, abs_tol=1e-9) and stays(a, d, 2) and not stays(a, d*1.01, 2)
assert isclose(23.8**2, 566.44) and isclose(24.2**2, 585.64) and pond(576) == 240 and stays(576, 9, 2) and not stays(576, 10, 2) and 40+240 < 300
# the gate is shut: three notches make 17 cm, one makes 10, and a notch is 25 cm of the rim
assert isclose(pond(3), 17.32, abs_tol=.005) and pond(1) == 10 > 8 and stays(0, .04, 2) and not stays(0, .041, 2)
assert isclose(.04*25, 1) and stays(0, .01, 1) and .01*25 == .25 and stays(0, .0025, .5) and isclose(.0025*250, .625)
assert all(abs(pond(a+h)-pond(a)) < 2 for a in [k/50 for k in range(30001)] for h in (.0399, .02))   # 0.04 is good at each place
# times: a notch takes a quarter of a minute, eight notches are a turn, and the gate is shut in 25 minutes
assert 100/4 == 25 and 8*25 == 200 and 3*15 == 45
need = 10.8**2-100
assert isclose(need, 16.64) and isclose(need*15/60, 4.16) and need/8 > 2 and 1.2 < 2 and 2*2 == 4     # 2 cm of water are 4 mm of paper
# the boots, from 10:45: at 12:15 six crowns, at 12:16 eight
assert [2*ceil(t/30) for t in (1, 30, 31, 90, 91)] == [2, 2, 4, 6, 8] and 12*60+16-(10*60+45) == 91
# puzzles
assert isclose(.6/3, .2) and stays(100, .9975, .5) and not stays(100, 1.0, .5) and isclose(9.95**2, 99.0025)
print('ok')
