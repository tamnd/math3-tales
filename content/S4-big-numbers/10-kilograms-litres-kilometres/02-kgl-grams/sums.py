"""S4 10.2: every number of the tale, calculated again in grams."""

if __name__ == '__main__':
    KG = 1000
    line = KG // 10
    cat = 4 * KG + 4 * line
    assert line == 100 and cat == 4400 == 4000 + 400
    assert [line * i for i in range(1, 5)] == [100, 200, 300, 400]
    assert 4 < line // 2                                                    # the button cannot bring the needle to another line
    assert 5 * KG - cat == 600 and 600 // line == 6
    buttons = next(n for n in range(1, 100) if n * 4 == line)
    assert buttons == 25
    step = KG // 5
    assert step == 200 and KG + 3 * step == 1600                            # the pumpkin
    assert 4 * 250 == KG
