"""What the pictures of the chapter share: coats, hooks, a rail, the attendant and the arrows between two boxes."""
from sheet import BLUE, GREY, INK, PALE, SAND

BRASS, TAG = '#b58b45', '#fbf3df'
RED, FOG, FUR, GREEN, BROWN, NAVY = '#c9604f', '#a9adb3', '#cdb48f', '#7da58a', '#a57f5b', '#7d9cc4'
LOXENN = ('edmund', dict(coat='#7a2f3a', hair='#efece4'))


def rail(s, x1, x2, y, hooks=(), names=None):
    """A brass rail with hooks. The names stand on small tags above the rail."""
    s.line(x1, y, x2, y, BRASS, 7)
    for i, x in enumerate(hooks):
        s.path(f'M{x} {y}v12a6 6 0 1 0 7 7', 'none', GREY, 3)
        if names:
            s.rect(x - 15, y - 35, 30, 24, TAG, BRASS, 1.2, 4)
            s.text(x, y - 18, names[i], bold=True)


def coat(s, x, y, colour, label='', k=1.0, ink=INK, width=1.0):
    """A coat that hangs from (x, y). The label stands on the chest."""
    points = [(-6, 0), (-24, 9), (-33, 56), (-22, 59), (-17, 28), (-20, 84), (20, 84), (17, 28), (22, 59), (33, 56), (24, 9), (6, 0), (0, 7)]
    s.poly([(x + a * k * width, y + b * k) for a, b in points], colour, INK, 1.6)
    s.line(x, y + 7 * k, x, y + 84 * k, INK, 1.1)
    if label != '':
        s.rect(x - 13 * k, y + 30 * k, 26 * k, 24 * k, '#ffffff', INK, 1, 4)
        s.text(x, y + 47 * k, label, ink, size=16 * k, bold=True)


def umbrella(s, x, y, colour, k=1.0):
    """A closed umbrella that hangs from (x, y) by its handle."""
    s.path(f'M{x - 7 * k} {y + 8 * k}a7 7 0 0 1 {14 * k} 0v{14 * k}', 'none', INK, 3)
    points = [(7, 20), (15, 34), (9, 78), (7, 88), (5, 78), (-1, 34)]
    s.poly([(x + a * k, y + b * k) for a, b in points], colour, INK, 1.6)


def drops(s, x, y, n=3, colour=BLUE):
    for i in range(n):
        s.path(f'M{x} {y + 13 * i}c-4 6 -3 9 0 9c3 0 4 -3 0 -9z', colour, 'none', 0)


def arrows(s, left, right, pairs, x1, x2, y, step=38, heads=('', ''), colour=BLUE, w=110, marks=(), dash='', right_y=None, pale=()):
    """Two boxes with things and the arrows between them. `marks` are the things on the right that get a warm ground, `pale` the arrows in grey."""
    ys = [y + 30 + i * step for i in range(len(left))]
    yt = [(right_y if right_y is not None else y) + 30 + i * step for i in range(len(right))]
    for x, col, top, head in ((x1, ys, y, heads[0]), (x2, yt, right_y if right_y is not None else y, heads[1])):
        s.rect(x - w / 2, top, w, len(col) * step + 22, SAND, PALE, 1.5, 12)
        s.text(x, top - 10, head, bold=True)
    for i, word in enumerate(left):
        s.text(x1, ys[i] + 6, word)
    for i, word in enumerate(right):
        if i in marks:
            s.rect(x2 - 20, yt[i] - 14, 40, 28, '#fbe3cc', '#d9730d', 1.4, 6, 1)
        s.text(x2, yt[i] + 6, word)
    for a, b in pairs:
        s.arrow(x1 + w / 2 - 6, ys[a], x2 - w / 2 + 6, yt[b], GREY if (a, b) in pale else colour, 2.4, dash, 11)
    return ys, yt
