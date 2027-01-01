"""Each number of S4 1.3."""

if __name__ == '__main__':
    lumps = {'row': 10, 'layer': 10 * 10, 'box': 10 * 10 * 10}                       # lumps of 1 cm in a box of 10 cm
    assert lumps == {'row': 10, 'layer': 100, 'box': 1000}
    fits = 100 // 10                                                                # a box of 10 cm along a stick of 1 m
    row, layer, cube = fits * 1000, fits * fits * 1000, fits ** 3 * 1000
    assert (row, layer, cube) == (10000, 100000, 1000000) and cube == 100 ** 3 == 1000 * 1000
    assert [fits ** k for k in range(4)] == [1, 10, 100, 1000]                       # boxes in a box, a row, a layer, the cube
    assert 10 * layer == cube and 1000 * 1000 == cube and str(cube) == '1' + 6 * '0' and str(cube)[:-3] == '1000'
    days = cube // 2                                                                # two lumps each day
    assert days == 500000 and 1300 < days / 365.25 < 1400
    assert 3 * layer == 300000 and 4 * 1000 == 4000 and 10000 - 4000 == 6000
    assert (200 // 100) ** 3 == 8 == 4 + 4                                          # the corner of 2 m has room for eight millions
    assert [cube // 10 ** k for k in range(4)] == [1000000, 100000, 10000, 1000]
