"""The sums of S3 9.4: 12 square centimetres for an egg, 20 square metres for a floor."""
from math import pi

if __name__ == '__main__':
    assert 3 * 4 == 12                                 # the felt for the egg, in cm2
    patch = 15 * 20                                    # what Oliver covers in a morning, in cm2
    assert patch == 300
    plate = pi * 10 ** 2                               # a plate 20 cm across
    assert abs(plate - patch) < 15                     # "almost the same"
    floor = 4 * 5
    assert floor == 20                                 # in m2
    small = 100 * 100                                  # 1 m2 in cm2
    assert small == 10_000
    years = floor * small / patch / 365
    assert 1.8 < years < 2                             # "in about two years", if he works every morning
    assert 660 < floor * small / patch < 700           # "almost seven hundred plates"
    assert 4 * 6 == 24 and 5 * 6 == 30                 # Now you 2, Think about it 1
    assert 2 * .1 == .2                                # History: two sheets of paper, 0.1 mm each
