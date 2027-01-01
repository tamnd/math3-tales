"""S4 10.4: every number of the tale, calculated again in metres, grams and millilitres."""


def small(large, little, step=1000):
    """So many of the large unit and of the little one, all in the little one."""
    assert 0 <= little < step
    return large * step + little


if __name__ == '__main__':
    way, note = small(2, 35), 235
    assert way == 2035 == 2000 + 35 and f'{2}{35:03d}' == '2035'
    assert note < 1000 and way - note == 1800
    assert 1800 * 60 // 3600 == 30                                                  # minutes at 3 km 600 m in an hour
    assert small(2, 35, 100) == 235                                                 # with rope the mistake is no mistake
    assert [small(1, 200), small(4, 70), small(3, 5)] == [1200, 4070, 3005]
    assert small(3, 50) == 3050 and divmod(6008, 1000) == (6, 8) and small(1, 50) == 1050
    assert 1000 * 5 * 296 // 1000 == 1480                                           # Roman mile: 1000 paces of 5 feet of about 296 mm, in metres
