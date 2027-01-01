"""The sums of the S3 workshop 6."""

if __name__ == '__main__':
    oliver, abel = 0, 0
    for turn in range(1, 5):                    # "two for you" gives one cherry, "one, two for me" gives two
        oliver, abel = oliver + 1, abel + turn
    assert (oliver, abel) == (4, 10) and (oliver + abel) // 2 == 7 == abel - 3 == oliver + 3
    cases = {(e, n): e // n for e in (12, 18) for n in (2, 3, 6) if e % n == 0}
    assert cases == {(12, 2): 6, (12, 3): 4, (12, 6): 2, (18, 2): 9, (18, 3): 6, (18, 6): 3}
    assert set(cases.values()) == {2, 3, 4, 6, 9}                     # the buttons of the play
    for (e, n), q in cases.items():
        shared, heap = [0] * n, e
        while heap:                             # in rounds
            shared, heap = [s + 1 for s in shared], heap - n
        packed = len(range(0, e, n))            # basket by basket
        assert set(shared) == {q} and packed == q
    assert 3 * 6 == 18 and 18 // 6 == 3 and 5 * 6 == 30 and 2 * 9 == 18
    assert sum((6, 2, 4, 4)) // 4 == 4 == 6 - 2 == 2 + 2
    assert 24 // 6 == 4 and 30 // 6 - 1 == 4
    assert 18 // 3 == 6 and 4 * 5 == 20 and 28 // 7 == 4
    assert sorted((7 // 1, 0 // 7, 7 // 7)) == [0, 1, 7]
    assert 12 // 4 + 1 == 12 // 3 == 4 and 0 * 5 == 0 * 8 == 0
    assert 13 % 4 and max(a * b for a in range(1, 7) for b in range(1, 7)) == 36
    for a in range(1, 7):                       # the back of a card: four facts, or two for equal numbers
        for b in range(1, 7):
            assert len({(a, b, '*'), (b, a, '*'), (a * b, a, '/'), (a * b, b, '/')}) == (2 if a == b else 4)
