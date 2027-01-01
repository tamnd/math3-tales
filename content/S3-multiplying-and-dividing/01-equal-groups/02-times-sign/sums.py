"""The numbers of S3 1.2: seven hens with 2 scoops each, what stands on the front wall, and what Oliver brings when he reads a plus."""
HENS, SCOOPS = 7, 2
FRONT = 5                                # so many twos have room on the front wall
ALL = HENS * SCOOPS
SEEN = FRONT * SCOOPS                    # what Alice reads
PLUS = HENS + SCOOPS                     # what Oliver reads


def heaps(scoops):
    """How the scoops lie when each hen gets two and then the next one comes."""
    out = []
    for _ in range(HENS):
        out.append(min(SCOOPS, scoops))
        scoops -= out[-1]
    return out


if __name__ == '__main__':
    assert ALL == 14 == sum([2] * 7) and SEEN == 10 and PLUS == 9
    assert len({ALL, SEEN, PLUS}) == 3
    assert heaps(SEEN) == [2, 2, 2, 2, 2, 0, 0] and heaps(PLUS) == [2, 2, 2, 2, 1, 0, 0] and heaps(ALL) == [2] * 7
    assert list(range(2, 15, 2)) == [2, 4, 6, 8, 10, 12, 14]
    assert 4 * 2 == 8 and 3 * 2 == 2 + 2 + 2 == 6 and 2 + 2 == 2 * 2
    assert 5 + 5 + 3 == 2 * 5 + 3 == 13                  # question 2
    print('S3 1.2: the numbers are right')
