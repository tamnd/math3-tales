"""The sums of N1 7.1: the cork in the race, the averages round ten seconds, the stopwatch, and the puzzles."""
from fractions import Fraction as F


def s(t):                                      # metres after t seconds
    return F(t)**2/10


def mean(a, h, f=s):
    return (f(F(a)+F(h))-f(a))/F(h)


# the day, the race, and what Oliver writes beside the chalk marks
assert F(43200, 24*60*60) == F(1, 2) and s(10) == 10 and mean(0, 10) == 1
assert [s(t)*10 for t in range(1, 13)] == [1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144]
# the second before the wheel and the second after it
assert mean(10, -1) == F('1.9') and mean(10, 1) == F('2.1') and s(9) == F('8.1') and s(11) == F('12.1')
assert [mean(10, h) for h in ('-.5', '.5', '-.1', '.1', '-.01', '.01')] == [F(x) for x in ('1.95', '2.05', '1.99', '2.01', '1.999', '2.001')]
assert s(F('10.1')) == F('10.201') and s(F('9.9')) == F('9.801') and s(F('10.1'))-10 == F('.201') and 10-s(F('9.9')) == F('.199')
assert all(mean(10, F(k, 1000)) == 2+F(k, 10000) for k in range(-9999, 5000) if k)
# a hand of ten centimetres is over before the watch says 0.1, and 2.0005 is refused with a hundredth of a second or less
assert F('.1')/mean(10, F('.05')) < F('.05') < F('.1') and F('.1')/F('.1') == 1
assert mean(10, F('.001')) == F('2.0001') < F('2.0005') and abs(mean(10, F('.09'))-2) < F('.01') and abs(mean(10, F('-.09'))-2) < F('.01')
# the same at each place, and the cube
assert all(mean(a, h) == F(a, 5)+h/10 for a in range(1, 13) for h in (F(1, 7), F(-1, 9))) and [F(a, 5) for a in (0, 1, 5, 10)] == [0, F('.2'), 1, 2]
cube = lambda x: F(x)**3                       # noqa: E731
assert all(mean(1, h, cube) == 3+3*h+h*h for h in (F(1, 7), F(-1, 9))) and mean(5, F('.1')) == F('1.01') and F(100, 20) == 5
assert all(x**3-(3*x-2) == (x-1)**2*(x+2) for x in range(-5, 6))
print('ok')
