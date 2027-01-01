"""Each number of S3 10.1."""


def top(squares, air):
    """How high a bar reaches, in steps of the scale, when there is this much air between two squares."""
    return squares + (squares - 1) * air


if __name__ == '__main__':
    hens, ducks, geese = 7, 5, 4
    assert top(ducks, .5) == hens and top(ducks, 0) == ducks          # four gaps of half a step are two steps too many
    assert top(hens, 0) == 7 and top(geese, 0) == 4
    assert len([line for line in range(0, hens + 1)]) == 8            # one who counts the lines from the 0 on gets 8 for the hens
    assert 6 - 5 == 1                                                 # one spoon has no square yet
