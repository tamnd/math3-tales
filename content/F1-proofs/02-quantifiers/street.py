"""The things of the street that the pictures of F1 Chapter 2 share: doors, padlocks, keys with three teeth, slips of paper and planks.

A figs.py of the chapter takes them with runpy.run_path, because each program runs in the folder of its own tale.
"""
from sheet import GREY, INK, ORANGE, SAND

WOOD, BLUEDOOR, IRON, BRASS, PAPER = '#d9b98c', '#8fb3d9', '#6f7680', '#c79a2b', '#fdf8e8'


def padlock(s, x, y, closed=True, colour=None, k=1.0):
    """A padlock with its middle at (x, y). An open one has its bow lifted and turned away."""
    colour = colour or (ORANGE if closed else GREY)
    d = f'M{x - 6 * k} {y - 3 * k}v{-6 * k}a{6 * k} {6 * k} 0 0 1 {12 * k} 0v{6 * k}' if closed else f'M{x + 6 * k} {y - 3 * k}v{-9 * k}a{6 * k} {6 * k} 0 0 1 {12 * k} 0v{3 * k}'
    s.path(d, stroke=colour, width=3 * k)
    s.rect(x - 10 * k, y - 3 * k, 20 * k, 16 * k, colour if closed else '#fff', colour, 2 * k, r=3)


def door(s, x, y, w, h, words='', fill=WOOD, flap=False, painted=False):
    """A door whose upper left corner is (x, y). Its number stands on it."""
    if painted:
        s.rect(x, y, w, h, '#fff', GREY, 2, r=3)
        s.path(f'M{x + 3} {y + 3}l{w - 6} {h - 6}M{x + w - 3} {y + 3}l{6 - w} {h - 6}', stroke='#dddddd', width=1.5)
    else:
        s.rect(x, y, w, h, fill, INK, 2, r=3)
        for q in (.16, .8):
            s.rect(x - 4, y + h * q, 9, 6, IRON, r=1)
    s.dot(x + w - 9, y + h * .54, BRASS, 4)
    if flap:
        s.path(f'M{x + w / 2 - 10} {y + h - 4}v-12a10 9 0 0 1 20 0v12z', fill='#5b4a35', stroke=INK, width=1.2)
    if words != '':
        s.text(x + w / 2, y + 23, words, bold=True)


def key(s, x, y, teeth, colour=BRASS, label='', long=92, tall=7):
    """A key that lies with its bow at the left. (x, y) is the middle of the bow. The teeth point down, and tooth 1 is the nearest to the bow."""
    s.ring(x, y, 15, colour=colour, width=6, dash='')
    s.rect(x + 15, y - 4, long, 8, colour)
    for i, height in enumerate(teeth):
        s.rect(x + 15 + long - 54 + 18 * i, y + 3, 14, height * tall + 1, colour)
    if label != '':
        s.text(x, y + 5.5, label, bold=True)


def slip(s, x, y, w, h):
    s.poly([(x, y), (x + w - 14, y), (x + w, y + 14), (x + w, y + h), (x, y + h)], PAPER, INK, 1.6)
    s.path(f'M{x + w - 14} {y}v14h14', stroke=INK, width=1.2)


def planks(s, rows, y=14, h=60):
    """What lies on what. rows go from the top to the bottom, and each plank is (x, width, title, line). A plank rests on those under it."""
    for i, row in enumerate(rows):
        for x, w, title, line in row:
            top = y + i * h
            s.rect(x + 2, top, w - 4, h, SAND, INK, 1.8, r=3)
            s.text(x + w / 2, top + (26 if line else h / 2 + 6), title, bold=True)
            if line:
                s.text(x + w / 2, top + 47, line, size=14)
