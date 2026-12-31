"""The washing line of Chapter 7. Each figs.py of the chapter draws its lines with this one function."""
from sheet import BLUE, GREY, INK, PALE, SAND

WOOD = '#d8b98a'


def washing(s, x0, y, cards, step=52, first=0, colour=BLUE, hot=(), hot_colour=None, name='', post=True, mist=True, w=38, h=32, pegs=True, size=16, dim=()):
    """A rope at height y. Peg first is at x0, and the number of each peg is written above it. cards has the words of the cards, None for a peg without a card.
    hot holds the places in the list whose cards are strong, dim the ones that are pale. It returns the place of the peg k of the list."""
    end = x0 + (len(cards) - 1) * step
    left = x0 - step * .62
    s.line(left, y, end + step * (.85 if mist else .6), y, GREY, 2)
    if post:
        s.rect(left - 7, y - 26, 10, 66, WOOD, INK, 1.2)
    if name:
        s.text(left - 14, y + 26, name, at='end', size=16, bold=True)
    for k, words in enumerate(cards):
        x = x0 + k * step
        if words is not None:
            strong = k in hot
            c = (hot_colour or colour) if strong else colour
            s.rect(x - w / 2, y + 9, w, h, '#fff', c, 2.6 if strong else 1.4, 3)
            s.rect(x - w / 2, y + 9, w, h, c, None, 0, 3, .30 if strong else .04 if k in dim else .10)
            s.text(x, y + 9 + h / 2 + size * .35, words, GREY if k in dim else INK, bold=strong, size=size)
        s.rect(x - 4, y - 8, 8, 22, WOOD, INK, 1, 2)
        if pegs:
            s.text(x, y - 14, first + k, INK, size=14)
    if mist:
        for i, (dx, r) in enumerate(((.62, 13), (.84, 17), (1.08, 14))):
            s.add(f'<ellipse cx="{end + step * dx:.1f}" cy="{y + (4, -3, 5)[i]}" rx="{r}" ry="{r * .7:.1f}" fill="{PALE}" fill-opacity=".9"/>')
    return lambda k: x0 + k * step


def key(s, x, y, colour, words, opacity=.3):
    """A small square of a colour with its words."""
    s.rect(x, y - 12, 14, 14, colour, colour, 1, 2, opacity)
    s.text(x + 21, y, words, at='start', size=14)


def note(s, x, y, w, h, colour=SAND, stroke=INK):
    s.rect(x, y, w, h, colour, stroke, 1.3, 6)
