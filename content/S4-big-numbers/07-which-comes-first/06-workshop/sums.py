"""The numbers of the workshop: the play, the twelve cards for twenty-four, the strip and the puzzles."""
from fractions import Fraction
from itertools import product

STEPS = {'×': lambda a, b: a * b, '÷': lambda a, b: a / b, '+': lambda a, b: a + b, '−': lambda a, b: a - b}


def value(line):
    """The value of a line, worked out as the chapter says: brackets, then × and ÷ from the left, then + and − from the left."""
    parts = line.replace('(', '( ').replace(')', ' )').split() if isinstance(line, str) else list(line)
    while ')' in parts:
        end = parts.index(')')
        start = max(i for i in range(end) if parts[i] == '(')
        parts[start:end + 1] = [value(parts[start + 1:end])]
    parts = [p if p in STEPS else Fraction(p) for p in parts]
    for signs in ('×÷', '+−'):
        while (i := next((i for i, p in enumerate(parts) if isinstance(p, str) and p in signs), 0)):
            parts[i - 1:i + 2] = [STEPS[parts[i]](parts[i - 1], parts[i + 1])]
    return parts[0]


CARDS = {(1, 2, 3, 4): '1 × 2 × 3 × 4', (2, 5, 7, 10): '2 + 5 + 7 + 10', (6, 6, 6, 6): '6 + 6 + 6 + 6', (1, 7, 8, 9): '(7 + 8 + 9) × 1',
         (1, 3, 5, 6): '1 + 5 + 3 × 6',
         (3, 3, 4, 4): '3 × 4 + 3 × 4', (2, 3, 6, 9): '2 × 6 + 3 + 9', (2, 2, 4, 8): '8 + 2 × 2 × 4', (1, 4, 5, 8): '8 + 4 × (5 − 1)',
         (2, 4, 5, 6): '6 + 2 × (4 + 5)',
         (2, 3, 3, 7): '2 × 3 × (7 − 3)', (2, 2, 3, 10): '2 × (3 + 10) − 2'}

if __name__ == '__main__':
    assert len(CARDS) == 12
    for numbers, line in CARDS.items():
        used = ''.join(c if c.isdigit() else ' ' for c in line).split()
        assert value(line) == 24 and sorted(map(int, used)) == sorted(numbers), line
    assert [value(x) for x in ('2 + 3 × 4', '(2 + 3) × 4', '2 + (3 × 4)')] == [14, 20, 14]
    assert [value(x) for x in ('2 × 3 + 4', '(2 × 3) + 4', '2 × (3 + 4)')] == [10, 10, 14]
    assert [value(x) for x in ('5 + 2 × 3', '(5 + 2) × 3', '5 + (2 × 3)')] == [11, 21, 11]
    assert [value(x) for x in ('4 × 2 + 1', '(4 × 2) + 1', '4 × (2 + 1)')] == [9, 9, 12]
    assert [value(x) for x in ('24 − 12 ÷ 4 + 2', '(24 − 12) ÷ 4 + 2', '24 − (12 ÷ 4 + 2)', '24 − 12 ÷ (4 + 2)')] == [23, 5, 19, 22]
    assert value('24 − (12 ÷ 4) + 2') == value('(24 − 12 ÷ 4) + 2') == 23
    assert [value(x) for x in ('4 + 2 × 3', '(4 + 2) × 3', '4 × 2 + 3')] == [10, 18, 11]
    assert [value(x) for x in ('(3 + 5) × 2', '18 − (9 + 3)', '12 ÷ (2 + 4)', '5 × (6 − 4)')] == [16, 6, 2, 10]
    assert [value(x) for x in ('3 + 5 × 2', '18 − 9 + 3', '12 ÷ 2 + 4', '5 × 6 − 4')] == [13, 12, 10, 26]
    assert [value(x) for x in ('18 − 6 − 4', '18 − 6 + 4', '24 ÷ 6 × 2', '7 + 3 × 5')] == [8, 16, 8, 22]
    assert [value(x) for x in ('(3 × 4) + 5', '3 × (4 + 5)', '(9 − 4) − 2', '9 − (4 − 2)')] == [17, 27, 3, 7]
    assert 3 * 4 + 5 == 17 and 3 * 4 + 5 != 27 and 9 - 4 - 2 == 3
    assert value('5 × (1 + 2) − 3') == value('(5 − 1) × (1 + 2)') == 12
    assert [value(x) for x in ('5 × 3 + 2', '5 + 3 × 2', '(5 + 3) × 2', '20 − 4 − 3', '20 − 4 × 3', '(20 − 4) × 3')] == [17, 11, 16, 13, 8, 48]
    found = {}
    for a, b in product('+−×÷', repeat=2):
        found.setdefault(value(f'9 {a} 3 {b} 2'), []).append(a + b)
    assert [found[n] for n in (15, 8, 25, 1)] == [['+×'], ['−+'], ['×−'], ['÷−']]
    assert [value(x) for x in ('2 + 3 × 4', '(2 + 3) × 4', '2 × 3 + 4', '2 × (3 + 4)')] == [14, 20, 10, 14]
    assert 4 * 6 == 24 and [(n, 24 // n) for n in range(1, 25) if 24 % n == 0] == list(zip((1, 2, 3, 4, 6, 8, 12, 24), (24, 12, 8, 6, 4, 3, 2, 1), strict=True))
