"""The sums of T1 5.7: the visitors of the office, their mean, and the day of sixty."""
from math import log


def divs(n): return [d for d in range(1, n+1) if n % d == 0]


cups, total = [0], [0]
for n in range(1, 5050):
    cups.append(sum(1+(d*d < n) for d in range(1, int(n**.5)+1) if n % d == 0)); total.append(total[-1]+cups[-1])
# the diary of the tea girl and the means of Oliver
assert (total[10], total[100], total[1000], total[5038], total[5039], total[5040]) == (27, 482, 7069, 43714, 43716, 43776)
assert [round(total[n]/n, 2) for n in (10, 100, 1000, 5038, 5039, 5040)] == [2.7, 4.82, 7.07, 8.68, 8.68, 8.69] and round(43716/5039, 1) == 8.7
# the week, and who stood there on which day
assert [cups[n] for n in range(5034, 5041)] == [8, 8, 6, 8, 8, 2, 60] and divs(5039) == [1, 5039]
assert divs(5037)[:3] == [1, 3, 23] and [n for n in range(5030, 5041) if n % 4 == 0] == [5032, 5036, 5040]
assert [n for n in range(5030, 5041) if n % 5 == 0] == [5030, 5035, 5040]
assert all(5040 % d == 0 for d in range(1, 11)) and [d for d in range(1, 15) if 5040 % d] == [11, 13]
assert 5040 % 360 == 0 and 14*360 == 5040 and 5035 % 360 and 5036 % 360
assert 5040 == 2**4*3**2*5*7 and 5*3*2*2 == 60 == len(divs(5040)) and max(cups[1:5040]) == 48 and cups[2520] == 48
assert 5040-4680 == 360 == 5040-13*360 and 2*5039 == 10078
# the long run
for n, v in ((10, .397), (100, .215), (1000, .161), (5040, .161)): assert abs(total[n]/n-log(n)-v) < .0006
assert abs(2*0.57721566-1-0.1544) < .0001 and 8.52 < log(5040) < 8.53
# the sheet of the kitchen: a month of 30 days
assert total[30] == 111 and 111/30 == 3.7 and [n for n in range(1, 31) if cups[n] == 8] == [24, 30] and sum(1 for n in range(1, 31) if cups[n] in (3, 4)) == 12
# puzzles
assert divs(5041) == [1, 71, 5041] and total[5041] == 43779 and 0.0101 < total[5040]/5040-total[5039]/5039 < 0.0103
assert min(n for n in range(1, 5041) if all(n % d == 0 for d in range(1, 11))) == 2520
print('T1 5.7 ok')
