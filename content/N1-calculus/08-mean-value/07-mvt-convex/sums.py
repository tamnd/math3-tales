"""The numbers of N1 8.7: the drive with the flour, and the rope that sags.

Run: python3 sums.py
"""
from fractions import Fraction as F

ROAD, DOWN, UP = 9, 15, 10                                                     # kilometres, kilometres an hour
START, SHUT = 16*60, 17*60+27                                                  # minutes after midnight


def per_km(v):
    """Minutes for a kilometre at v kilometres an hour: this is the rope."""
    return F(60)/v


def rope(v):
    return 60/v


if __name__ == '__main__':
    mean = F(DOWN+UP, 2)
    assert mean == F(25, 2) and 2*ROAD*per_km(mean) == F(864, 10) and START+F(864, 10) < SHUT and round(float(SHUT-START-F(864, 10))*60) == 36
    down, up = ROAD*per_km(DOWN), ROAD*per_km(UP)
    assert (down, up, down+up) == (36, 54, 90) and START+90-SHUT == 3
    # what the watchman hears: ten minutes, five minutes and three minutes before the end
    assert [round(m*UP*1000/60) for m in (10, 5, 3)] == [1667, 833, 500]
    # the rope: poles of six and four metres, the string in the middle at five, the lamp at four metres eighty
    assert (per_km(UP), per_km(DOWN), (per_km(UP)+per_km(DOWN))/2, per_km(mean)) == (6, 4, 5, F(48, 10))
    assert F(2, 10)*60 == 12 and 2*ROAD*F(2, 10) == F(36, 10) == 90-F(864, 10)
    assert 2*F(ROAD)/(F(90, 60)) == 12                                          # the true mean of the whole drive
    # the slope of the rope grows from pole to pole
    slope = lambda v: -F(60)/v**2                                              # noqa: E731
    assert slope(10) == -F(6, 10) and slope(mean) == -F(384, 1000) and round(float(slope(15)), 2) == -.27
    assert all(slope(F(a, 4)) < slope(F(a+1, 4)) for a in range(40, 60))
    # puzzles
    assert round(float(ROAD/((F(864, 10)-36)/60)), 1) == 10.7
    assert 2/(F(1, 20)+F(1, 5)) == 8
    assert 12**2 <= 3*(4**2*3) == 144 and min(a*a+b*b+(12-a-b)**2 for a in range(13) for b in range(13-a)) == 48
    print('ok')
