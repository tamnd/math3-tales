"""The sums of S3 9.1: two felts under cards of one size."""

if __name__ == '__main__':
    scarf, pillow = 2 * 9, 4 * 5                       # rows times small cards in a row
    assert (scarf, pillow) == (18, 20)
    assert pillow - scarf == 2                         # "by two small cards"
    small = 1
    large = pillow / 4                                 # four large cards cover the wide felt
    assert large == 5 * small                          # a large card hides much more than a small one
    assert 18 > 4 and 18 * small < 4 * large           # the numbers 18 and 4 point to the wrong felt
    assert 2 * 11 > pillow                             # Think about it 3: a long felt of 2 rows of 11 covers more
    assert 2 ** 5 == 32                                # a sheet folded in half five times
    red, blue = 7 * 3, 5 * 5                           # the small cards on the two books of the home picture
    assert (red, blue) == (21, 25) and blue > red
    # History: a mat is twice as long as it is wide
    kyoto, tokyo = 6 * 191 * 95.5, 6 * 176 * 88
    assert kyoto > tokyo
