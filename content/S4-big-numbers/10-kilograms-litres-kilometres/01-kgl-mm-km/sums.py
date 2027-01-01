"""S4 10.1: every number of the tale, calculated again in millimetres."""

if __name__ == '__main__':
    CM, M, KM = 10, 100 * 10, 1000 * 100 * 10
    assert (CM, M, KM) == (10, 1000, 1000000)
    fives = [5 * u for u in (1, CM, M, KM)]
    assert fives == [5, 50, 5000, 5000000]
    assert fives[1] // fives[0] == 10 and fives[2] // fives[1] == 100 and fives[3] // fives[2] == 1000
    assert 50 * 100 * M == 5 * KM and 10 * 100 * M == KM and 5 * 10 == 50               # the rolls
    assert 5 * 60 // 4 == 75 > 60                                                       # minutes for 5 km at 4 km in an hour
    assert 60 // 4 == 15                                                                # minutes for 1 km
    assert 7 - 2 == 5 and 95 - 90 == 5                                                  # the rubber in cm, the lentil in mm
    assert abs(10000 * KM / 10000000 - M) < 1e-9                                        # North Pole to equator, about 10 000 km
