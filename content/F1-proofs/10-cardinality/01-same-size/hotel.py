"""The things of the hotel that several tales of the chapter draw: doors, guests and the night porter.

A program figs.py of another tale loads it with runpy, as the tales of A1 Chapter 14 load each other.
"""
import kit

WOOD, DARK, LAMP, GREEN = '#d8b98a', '#8a6a3f', '#ffe9a8', '#4f7f52'
PORTER = ('officer', dict(coat='#8a3340', hair='#9b978f'))
NIGHT = '#33415c'


def door(s, x, y, number, w=54, h=86, free=False, size=16):
    """A door whose left top corner is at (x, y). A free room is an open door with light in it."""
    s.rect(x, y, w, h, LAMP if free else WOOD, DARK, 1.8, r=3)
    if free:
        s.poly([(x, y), (x - 13, y + 9), (x - 13, y + h + 7), (x, y + h)], WOOD, DARK, 1.6)
    else:
        s.dot(x + w - 9, y + h * .58, DARK, 3)
    if number != '':
        s.text(x + w / 2, y + 24, number, size=size, bold=True)


def guest(s, x, y, words='', colour='#2a6fbb', r=9):
    """A small guest that stands at (x, y), with a word on the chest."""
    s.path(f'M{x - r - 3} {y}c0 {-2.6 * r} {2 * r + 6} {-2.6 * r} {2 * r + 6} 0z', fill=colour)
    s.dot(x, y - 2.45 * r, '#f0cba8', r * .72)
    if words != '':
        s.text(x, y - 3, words, '#fff', size=14, bold=True)


def porter(s, x, y, size=1.0, look=1, arm=None):
    s.add(kit.person(PORTER, x, y, size, look, arm))


def box(s, x, y, w, h, title, words='', fill='#f5f1e8', stroke='#2b2b2b', width=1.8):
    """A box of the last picture of a tale, with a title and one or two short lines."""
    s.rect(x, y, w, h, fill, stroke, width, r=9)
    rows = [words] if isinstance(words, str) else list(words)
    rows = [r for r in rows if r]
    top = y + (h - 20 * len(rows)) / 2 + 6
    s.text(x + w / 2, top, title, bold=True)
    for i, r in enumerate(rows):
        s.text(x + w / 2, top + 20 * (i + 1), r, size=14)


def sheets(pictures, t, num, lang):
    """Draw and save the pictures of a tale as 01, 02 and so on, each with its title."""
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)
