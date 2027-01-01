"""The numbers of P1 13.8: two pages of 200 throws, 1000 honest pages, the tea without boxes, and an old machine."""
from math import comb, exp, log, sqrt

WHEEL, TIMES, GONG = 2_147_483_647, 16_807, 2100
OLD_WHEEL, OLD_TIMES, OLD_START = 2**31, 65_539, 2101
BOXES = ('HH', 'HT', 'TH', 'TT')
INVENTED = ('HHTTTHTHHTTTTHTHTTTTHTHHHHTTTHTTHHHTTHHTHTHTTTTHTHTHTTTTHTTHTHTHHHHTHTHTTHTHTHHHTHHTTTHTHHTHHTTHTHHHTHTHHTHTTHTHHHTT'
            'HHHTTTTHTTHTHTHTHTHTTHHTTHTHHTHTTTHHTHTHTTHTHHTHHTHTTHTTHTHHHTHTHHHTHHHTHHTHTHHTTHHT')


def fair(start, turns, times=TIMES, wheel=WHEEL):
    out, x = [], start
    for _ in range(turns):
        x = times * x % wheel
        out.append(x / wheel)
    return out


def coins(numbers):
    return ''.join('H' if u < .5 else 'T' for u in numbers)


def boxes(page):
    two = [page[k:k + 2] for k in range(0, len(page), 2)]
    return [two.count(b) for b in BOXES]


def gap(counts):
    """The sum of the squared gaps, each divided by the expected number, for boxes of equal chance."""
    e = sum(counts) / len(counts)
    return sum((c - e) ** 2 for c in counts) / e


def changes(page):
    return sum(a != b for a, b in zip(page, page[1:], strict=False))


def longest(page):
    best = run = 1
    for a, b in zip(page, page[1:], strict=False):
        run = run + 1 if a == b else 1
        best = max(best, run)
    return best


def largest(times, law):
    """The largest gap between the staircase of a sample and the curve of a law, and the place where it is."""
    n, out = len(times), (0, 0)
    for k, x in enumerate(sorted(times)):
        out = max(out, ((k + 1) / n - law(x), x), (law(x) - k / n, x))
    return out


def tea(x):
    return 1 - exp(-x / 10)


def tens(numbers):
    out = [0] * 10
    for u in numbers:
        out[int(10 * u)] += 1
    return out


def hundred(numbers):
    out = [0] * 100
    for k in range(0, len(numbers), 2):
        out[10 * int(10 * numbers[k]) + int(10 * numbers[k + 1])] += 1
    return out


NUMBERS = fair(GONG, 200 * 1001)
THROWN = coins(NUMBERS[:200])
HONEST = [coins(NUMBERS[200 * k:200 * k + 200]) for k in range(1, 1001)]
GAPS = [gap(boxes(p)) for p in HONEST]
WAITS = [-10 * log(1 - u) for u in NUMBERS[:100]]
EVEN = [20 * u for u in NUMBERS[:100]]
OLD = fair(OLD_START, 100_000, OLD_TIMES, OLD_WHEEL)

if __name__ == '__main__':
    assert len(INVENTED) == 200 and INVENTED.count('H') == 100 and THROWN.count('H') == 104
    assert boxes(THROWN) == [27, 27, 23, 23] and boxes(INVENTED) == [16, 34, 34, 16]
    assert round(gap(boxes(THROWN)), 2) == .64 and round(gap(boxes(INVENTED)), 2) == 12.96
    assert (longest(THROWN), changes(THROWN)) == (10, 99) and (longest(INVENTED), changes(INVENTED)) == (4, 125)
    print('usual deviation of the changes', sqrt(199 / 4), (125 - 99.5) / sqrt(199 / 4))
    # one thousand honest pages
    print('mean', sum(GAPS) / 1000, 'above 7.81', sum(a > 7.81 for a in GAPS), 'at least 12.96', sum(a >= 12.96 for a in GAPS))
    print('at least six alike', sum(longest(p) >= 6 for p in HONEST), 'at most four', sum(longest(p) <= 4 for p in HONEST), max(changes(p) for p in HONEST))
    assert round(sum(GAPS) / 1000, 2) == 2.89 and sum(a > 7.81 for a in GAPS) == 47 and sum(a >= 12.96 for a in GAPS) == 2
    assert sum(longest(p) >= 6 for p in HONEST) == 962 and all(longest(p) > 4 for p in HONEST)
    # each box: 100 trials with the chance 1/4
    assert 4 * (100 * (1 / 4) * (3 / 4)) / 25 == 3
    print('all four boxes 25', comb(100, 25) * comb(75, 25) * comb(50, 25) / 4**100, sum(a == 0 for a in GAPS))
    # the exact tail of the law with three free boxes
    from math import erfc, pi
    tail = {x: erfc(sqrt(x / 2)) + sqrt(2 * x / pi) * exp(-x / 2) for x in (.352, 7.815, 12.96)}
    print('tails', tail)
    assert round(tail[7.815], 3) == .05 and round(tail[12.96], 4) == .0047 and round(tail[.352], 2) == .95
    # the tea without boxes
    print('tea', largest(WAITS, tea), 'Oliver', largest(EVEN, tea), 'bound', 1.36 / 10)
    assert round(largest(WAITS, tea)[0], 3) == .1 and round(largest(EVEN, tea)[0], 3) == .161
    # the old machine
    print([round(u, 4) for u in OLD[:6]], tens(OLD[:1000]))
    row = [round(gap(tens(OLD[:1000])), 2), round(gap(hundred(OLD[:2000])), 1), round(gap(boxes(coins(OLD[:200]))), 2)]
    ours = [round(gap(tens(NUMBERS[:1000])), 2), round(gap(hundred(NUMBERS[:2000])), 1), round(GAPS[0], 2)]  # the new page: numbers 201 to 400
    print(row, ours)
    assert row == [10.78, 100.4, .72] and ours == [14.12, 82, 3.36]
    assert OLD_TIMES**2 == 4_295_360_521 == 2 * OLD_WHEEL + 6 * OLD_TIMES - 9
    at = [round(u * OLD_WHEEL) for u in OLD[:2]]
    assert at == [137_697_439, 826_165_725] and at[1] == 6 * at[0] - 9 * OLD_START
    floors = [9 * a - 6 * b + c for a, b, c in zip(OLD, OLD[1:], OLD[2:], strict=False)]
    assert all(f == round(f) for f in floors) and {round(f) for f in floors[:2000]} == set(range(-5, 10))
    print([(round(9 * a, 4), round(6 * b, 4), round(c, 4), f) for a, b, c, f in zip(OLD, OLD[1:], OLD[2:], floors[:4], strict=False)])
    near = [9 * a - 6 * b + c for a, b, c in zip(NUMBERS, NUMBERS[1:], NUMBERS[2:], strict=False)]
    print('ours near a whole number', sum(abs(f - round(f)) < .01 for f in near) / len(near))
    print('longer rows', [round(gap(tens(OLD[:n])), 2) for n in (10_000, 100_000)])
    # the puzzles
    assert gap([8, 12, 9, 11, 14, 6]) == 4.2 and round(100 / 145, 2) == .69
