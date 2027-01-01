"""The numbers of the workshop of Chapter 11: beans in cups, a ring of coins, a stuck cap, and the puzzles."""
from fractions import Fraction
from itertools import combinations, pairwise, permutations, product

# three cups: the start, what round buttons alone give, the best, and a way to the best: (button, cup, times)
CUPS = {
    (2, 0, 0): (8, 8, [(1, 0, 2), (1, 1, 4)]),
    (1, 1, 2): (8, 8, [(1, 0, 1), (1, 1, 3)]),
    (2, 1, 1): (11, 14, [(1, 0, 1), (1, 1, 3), (2, 0, 1), (1, 1, 7)]),
    (2, 2, 1): (13, 20, [(1, 1, 2), (2, 0, 1), (1, 1, 5), (2, 0, 1), (1, 1, 10)]),
}
STUCK = (1, 1, 3, 2, 4, 1)  # three red lamps at most, with the cap of step 4 at place 2


def press(s, button, j):
    """Button 1 is round: two new beans in the next cup. Button 2 is square: the next two cups change places."""
    assert s[j] > 0
    t = list(s)
    t[j] -= 1
    if button == 1:
        t[j + 1] += 2
    else:
        t[j + 1], t[j + 2] = t[j + 2], t[j + 1]
    return tuple(t)


def run(s, way):
    out = [s]
    for button, j, times in way:
        for _ in range(times):
            s = press(s, button, j)
        out.append(s)
    return out


def reach(s, buttons=(1, 2)):
    seen, todo = {s}, [s]
    for p in todo:
        for button in buttons:
            for j in range(len(p) - button):
                if p[j] and press(p, button, j) not in seen:
                    seen.add(press(p, button, j))
                    todo.append(press(p, button, j))
    return seen


def lay(n, first=1):
    """Begin with n zeros. Lay the favourite digit if the new word is new, or else the other one, or else stop."""
    row = [0] * n
    words = [tuple(row)]
    while True:
        for digit in (first, 1 - first):
            word = (*row[len(row) - n + 1:], digit)
            if word not in words:
                row.append(digit)
                words.append(word)
                break
        else:
            return ''.join(map(str, row)), [''.join(map(str, w)) for w in words]


def words_of_ring(ring, n):
    return [(ring + ring)[i:i + n] for i in range(len(ring))]


def numbers(reds):
    """Beside each lamp the largest number of red lamps on a walk to it."""
    rows = [[1]]
    for place in reds[1:]:
        old = rows[-1]
        row = [max(old[max(j - 1, 0):j + 1]) for j in range(len(old) + 1)]
        row[place - 1] += 1
        rows.append(row)
    return rows


def seen_first(rows, row=1, place=1):
    """The cap of the next step is put down when one sees where the visitor stands. What she still gets."""
    if row == rows:
        return 0
    return min(max((cap == q) + seen_first(rows, row + 1, q) for q in (place, place + 1)) for cap in range(1, row + 2))


def greedy(share):
    out = []
    while share:
        out.append(-(-share.denominator // share.numerator))
        share -= Fraction(1, out[-1])
    return out


def fewest(coins, total):
    """The fewest coins that pay the total."""
    best = [0] + [None] * total
    for n in range(1, total + 1):
        ways = [best[n - c] for c in coins if c <= n and best[n - c] is not None]
        best[n] = min(ways) + 1 if ways else None
    return best[total]


if __name__ == '__main__':
    for start, (alone, best, way) in CUPS.items():
        assert max(p[2] for p in reach(start, (1,))) == alone == 4 * start[0] + 2 * start[1] + start[2]
        assert max(p[2] for p in reach(start)) == best and run(start, way)[-1] == (0, 0, best)
        print(start, alone, best, run(start, way), len(reach(start)))
    # one bean, b beans and none: round only 4 + 2b, with one swap 4b
    for b in range(1, 12):
        assert run((1, b, 0), [(1, 1, b), (2, 0, 1), (1, 1, 2 * b)])[-1] == (0, 0, 4 * b)
        assert max(p[2] for p in reach((1, b, 0), (1,))) == 4 + 2 * b

    assert lay(3) == ('0001110100', ['000', '001', '011', '111', '110', '101', '010', '100'])
    assert lay(3, 0) == ('000100', ['000', '001', '010', '100'])
    assert lay(4)[0] == '0000111101100101000'
    for n in range(2, 11):
        row, words = lay(n)
        ring = row[:2 ** n]
        assert len(words) == 2 ** n == len(set(words_of_ring(ring, n))) and row[2 ** n:] == ring[:n - 1]
    assert ''.join(reversed('00010111')) in '00011101' * 2  # the ring of tale 11.2, read the other way round

    good = [r for r in product((1,), *(range(1, i + 1) for i in range(2, 7))) if max(numbers(r)[-1]) == 3]
    assert len(good) == 46 and len([r for r in good if r[3] == 2]) == 11 and STUCK in good
    assert numbers(STUCK) == [[1], [2, 1], [2, 2, 2], [2, 3, 2, 2], [2, 3, 3, 3, 2], [3, 3, 3, 3, 3, 2]]

    # puzzles
    bishops = [(1, 1), (1, 2), (1, 3), (1, 4), (4, 2), (4, 3)]
    squares = list(product(range(1, 5), repeat=2))

    def quiet(group):
        return all(abs(a - c) != abs(b - d) for (a, b), (c, d) in combinations(group, 2))

    assert quiet(bishops) and not any(quiet(g) for g in combinations(squares, 7)) and len({r - c for r, c in squares}) == 7
    wheels = ['00', '01', '02', '12', '11', '10', '20', '21', '22']
    assert len(set(wheels)) == 9 and all(sum(abs(int(x) - int(y)) for x, y in zip(a, b, strict=True)) == 1 for a, b in pairwise(wheels))
    near = {a: [b for b in wheels if sum(abs(int(x) - int(y)) for x, y in zip(a, b, strict=True)) == 1] for a in wheels}
    assert not any(all(b in near[a] for a, b in pairwise(('00', *p, '00'))) for p in permutations(wheels[1:]))
    assert greedy(Fraction(4, 5)) == [2, 4, 20] and Fraction(1, 2) + Fraction(1, 3) == Fraction(5, 6)
    assert not [q for q in range(3, 100) if (Fraction(4, 5) - Fraction(1, 2)).numerator == 1]
    assert fewest((1, 7, 10), 14) == 2
    assert [1 + seen_first(n) for n in range(1, 7)] == [1, 2, 2, 2, 2, 2]
    print('ok')
