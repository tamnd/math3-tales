"""The numbers of S3 3.3: seven prints with five toes each."""

if __name__ == '__main__':
    prints, each = 7, 5
    # Oliver counts one print two times: his number is forty, and five grains are left over
    assert (prints + 1) * each == 40 and 40 - prints * each == 5
    pairs, alone = divmod(prints, 2)
    assert (pairs, alone) == (3, 1) and pairs * 10 + alone * each == prints * each == 35
    # why an odd number of fives ends in 5
    assert all(n * 5 == n // 2 * 10 + n % 2 * 5 for n in range(200))
    assert all((n * 5) % 10 == (5 if n % 2 else 0) for n in range(200))
    # the other foot; 65 toes; 42 toes
    assert (prints + 1) * each == 35 + 5 == 4 * 10 == 40
    assert (65 // 5) % 2 == 1 and 42 % 5 != 0
    assert 5 * 5 == 2 * 10 + 5 == 25
    print('3.3 holds')
