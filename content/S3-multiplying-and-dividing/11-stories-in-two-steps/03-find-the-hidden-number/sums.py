"""The numbers of S3 11.3."""
if __name__ == '__main__':
    age, boxes, size, broken = 61, 5, 6, 7
    assert age + boxes + size + broken == 79 and 79 > boxes * size
    first = boxes * size
    left = first - broken
    assert (first, left) == (30, 23) and broken == size + 1
    assert divmod(left, size) == (3, 5)                       # three full boxes, and one with five eggs
    assert boxes + size + broken == 18 and boxes + size - broken == 4        # other wrong ways give other numbers
    assert 3 * 4 - 5 == 7 and 2 * 5 - 4 == 6 and 61 + 5 == 66 and 61 + 5 + 6 + 7 - 61 == 18
    assert 8 + 3 + 4 + 5 == 20 and 3 + 4 - 5 == 2             # the same wrong ways at home
