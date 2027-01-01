"""The sums of S3 9.2: fourteen squares stay fourteen squares."""

if __name__ == '__main__':
    hen, boat = 1 + 4 + 5 + 4, 2 + 8 + 4           # the squares of each row, from top to bottom
    assert hen == boat == 14
    assert 9 + 5 == hen                            # nine are back in the chalk line, and five places are empty
    assert 14 - 1 == 13                            # the snake after the visit of the brown hen
    assert 2 + 4 + 6 + 2 == 2 + 5 + 7 == 14        # the dog and the whale
    assert 2 + 1 + 1 + 5 + 2 + 2 == 13             # the giraffe
    assert 7 * 2 == 14                             # Think about it 1
    assert 3 * 4 == 12 > 11                        # 2
    assert 5 + 1 + 1 == 7                          # the pieces of a tangram
