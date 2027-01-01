"""The sums of S3 6.2, done again by the computer."""


def rounds(heap, baskets):
    """Share one by one, and return what is in each basket."""
    each = [0] * baskets
    for i in range(heap):
        each[i % baskets] += 1
    return each


if __name__ == '__main__':
    assert rounds(18, 6) == [3] * 6 and 18 // 6 == 3 and 6 * 3 == 18
    assert [3 * n for n in range(1, 7)] == [3, 6, 9, 12, 15, 18]
    first = rounds(6, 18)                       # the note of Oliver, done just as it is written
    assert first.count(1) == 6 and first.count(0) == 12
    assert 4 + 3 + 2 + 2 + 1 == 12 == 18 - 6    # flower pots, buckets, boots, mugs, hat
    assert rounds(12, 3) == [4] * 3 and 3 * 4 == 12
    assert rounds(3, 12).count(0) == 9 == 12 - 3
    assert 18 // 6 == 3 and 3 * 6 == 18         # the line on the note of picture 6
    assert 5 * 3 == 15 and 18 - 15 == 3         # one basket is still full
    turned = {'6': '9', '8': '8', '1': '1', ' ': ' ', '/': '/'}
    assert ''.join(turned[c] for c in reversed('6 / 18')) == '81 / 9' and 81 // 9 == 9 and 9 * 9 == 81
    assert 8 % 4 == 0
    print('S3 6.2: the sums are right')
