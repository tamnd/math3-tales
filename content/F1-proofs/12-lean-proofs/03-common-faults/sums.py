"""Numbers of F1 12.3: the converse with 4, the numbers n*n + n + 41, the missing case, hats and heads, and a cancelled 0."""

STONES = [(n, n * n + n + 41) for n in (0, 1, 2, 3, 38, 39, 40)]
HEADS = (52, 55, 58, 61)  # centimetres round the head; a hat fits when its size is the same


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))


if __name__ == '__main__':
    # the converse: with 4 the page is right and the claim is false
    assert all((4 * k) ** 2 % 4 == 0 for k in range(100)) and 6 * 6 % 4 == 0 and 6 % 4 == 2
    assert all((2 * k) ** 2 == 2 * (2 * k * k) for k in range(100)) and [n * n for n in (2, 4, 6, 8)] == [4, 16, 36, 64]
    assert (-1) ** 2 == 1**2
    assert [(2 * k) ** 2 for k in range(1, 41)][-1] == 6400 and all((x + y) * (x - y) == x * x - y * y for x in range(-9, 9) for y in range(-9, 9))
    # forty good stones, and then one that breaks
    assert STONES == [(0, 41), (1, 43), (2, 47), (3, 53), (38, 1523), (39, 1601), (40, 1681)]
    assert all(is_prime(n * n + n + 41) for n in range(40)) and 1681 == 41 * 41 and not is_prime(1681)
    # the missing case
    assert -3 < 1 and (-3) ** 2 > 1**2 and (-3) * (-3) == 9 > (-3) * 1
    assert all(x * x < y * y for x in range(30) for y in range(x + 1, 30))
    # quantifiers: each head has a hat, no hat is for all
    assert all(any(hat == head for hat in HEADS) for head in HEADS) and not any(all(hat == head for head in HEADS) for hat in HEADS)
    # division by 0, with a = b = 3
    a = b = 3
    assert a * a == a * b and (a + b) * (a - b) == b * (a - b) == 0 and a + b == 6 != b
    assert [x for x in range(-50, 50) if x * x == 4 * x] == [0, 4]
    assert [p for p in range(100) if is_prime(p) and p % 2 == 0] == [2]
    print('F1 12.3: all numbers of the tale are right')
