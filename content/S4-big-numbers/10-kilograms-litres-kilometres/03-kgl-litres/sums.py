"""S4 10.3: every number of the tale, calculated again in millilitres, and the heights of the milk in the two jugs."""
from math import pi

if __name__ == '__main__':
    L, glass = 1000, 200
    tall, fat = 2 * glass, 3 * glass
    assert (tall, fat) == (400, 600) and fat > tall
    height = lambda ml, width: ml / (pi * width * width / 4)        # in centimetres; 1 mL is 1 cubic centimetre
    assert height(tall, 6) > 2 * height(fat, 11)                    # more than twice as high, and less milk
    assert height(glass, 6) > height(glass, 11)
    assert [glass * i for i in range(1, 6)] == [200, 400, 600, 800, 1000] and tall + fat == 5 * glass == L
    assert 2 * L // glass == 10 and L // glass == 5
    assert 40 * 5 == glass
    assert 5 < glass < L < 10 * L                                   # spoon, glass, carton, bucket
