"""The numbers of S3 3.1: eight eggs with two yolks each."""

if __name__ == '__main__':
    eggs, yolks = 8, 2
    suns = [(egg, side) for egg in range(eggs) for side in ('left', 'right')]
    left = [s for s in suns if s[1] == 'left']
    right = [s for s in suns if s[1] == 'right']
    assert len(left) == len(right) == 8 and len(suns) == eggs * yolks == 8 + 8 == 16
    # the wrong way: ten suns are enough for five eggs, and three eggs get none
    assert eggs + yolks == 10 and divmod(10, yolks) == (5, 0) and eggs - 5 == 3
    # now you: six sheets with two spoons; the wrong way would give another number
    assert 6 * 2 == 6 + 6 == 12 != 6 + 2
    # think about it: nine eggs; the bowl for the label 10; no bowl has fifteen suns
    assert 9 * 2 == 16 + 2 == 18 and [n for n in range(50) if 2 * n == 10] == [5]
    assert 15 not in [2 * n for n in range(50)]
    # the shop of the Sheep, in farthings (four make a penny): one egg 5 1/4 pence, two eggs 2 pence
    assert 5 * 4 + 1 > 2 * 4
    print('3.1 holds')
