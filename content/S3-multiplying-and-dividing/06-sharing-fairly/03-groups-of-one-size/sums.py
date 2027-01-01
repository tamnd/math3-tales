"""The sums of S3 6.3: one division, done in two ways."""


def share(heap, groups):
    """Go round. Returns the size of each group, and the heap must come out even."""
    assert heap % groups == 0
    size = 0
    while heap:
        heap, size = heap - groups, size + 1
    return size


def pack(heap, size):
    """Make groups of one size. Returns how many groups there are."""
    assert heap % size == 0
    groups = []
    while heap:
        heap -= size
        groups.append(size)
    return len(groups)


if __name__ == '__main__':
    assert share(15, 3) == pack(15, 3) == 5
    assert 3 + 2 == 5 and 6 - 3 == 3                    # Oliver: three baskets from the hooks and two without a ribbon
    assert share(12, 3) == pack(12, 3) == 4             # twelve and three
    assert share(18, 3) == pack(18, 3) == 6             # the next order in picture 6, which nobody works out
    assert pack(12, 4) == 3                             # question 1
    assert share(20, 4) == 5 and pack(20, 4) == 5 and 5 != 4   # question 2: teams of 5, and then teams of 4
    assert pack(15, 15) == 1                            # question 3
    for n in range(1, 13):                              # the secret is true for each division that comes out even
        for answer in range(1, 13):
            assert share(n * answer, n) == pack(n * answer, n) == answer
    men = 4 * 36000 + 5 * 3600 + 4 * 600 + 2 * 60 + 51  # the tablet: 4 shar'u, 5 shar, 4 gesh'u, 2 gesh, 51
    assert men == 164571 and men > 160000
