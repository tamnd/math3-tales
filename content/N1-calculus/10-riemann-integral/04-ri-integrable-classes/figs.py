"""The pictures of N1 10.4: the waste of the cloth in the last strip, and the river with a nose and its two columns."""
import runpy
from itertools import pairwise
from pathlib import Path

from kit import BLUE, GREEN, INK, RED, arrow, cat, line, person, save, text
from sums import nose, pieces, posts, river, stairs

_f = runpy.run_path(str(Path(__file__).parent.parent/'01-ri-area'/'figs.py'), run_name='meadow')
bank, meadow, goat, ULSEMM = (_f[k] for k in ('bank', 'meadow', 'goat', 'ULSEMM'))
LINEN = ('#bfd0f4', '#e4ebfb')


def piece(x, y1, y2, w, fill, edge, extra=''):
    return f'<rect x="{x:.1f}" y="{y1:.1f}" width="{w:.1f}" height="{y2-y1:.1f}" fill="{fill}" stroke="{edge}" stroke-width="1.8" {extra}/>'


# 1: Thursday morning, tidying up
W, H = 640, 430
X, Y = lambda x: 58+x*5, lambda y: 304-y*2.1
p = posts(10)
body = [f'<rect width="{W}" height="{H}" fill="#dfe8d2"/>', f'<rect y="304" width="{W}" height="34" fill="#d9cbb0"/>']+meadow(X, Y, 0)
body += [f'<path d="M0 0 H58 V{Y(20):.1f} H0 Z" fill="#a9cfdd"/><path d="M558 0 H640 V{Y(120):.1f} L558 {Y(120):.1f} Z" fill="#a9cfdd"/>', f'<path d="M{bank(X, Y)}" fill="none" stroke="{BLUE}" stroke-width="4"/>']
for k, (a, b) in enumerate(pairwise(p)):
    lo, hi = river(a), river(b)
    if k < 9:
        body += [piece(X(a), Y(hi), Y(lo), 50, 'none', INK, 'stroke-dasharray="5 4"')]
    body += [piece(X(90), Y(hi), Y(lo), 50, LINEN[k % 2], BLUE)]
    if k in (4, 6, 8):
        body += [arrow(X(b)+4, Y((lo+hi)/2), X(90)-4, Y((lo+hi)/2), INK, 2.4, 9)] if k < 8 else []
body += [line(X(0), Y(0), X(100), Y(0), INK, 3), line(X(0), Y(0), X(0), Y(20), INK, 5), line(X(100), Y(0), X(100), Y(120), INK, 5)]
body += [text(X(0)-8, Y(20)+7, '20', 20, INK, 'end'), text(X(100)+10, Y(20)+7, '20', 20, INK, 'start'), text(X(100)+10, Y(120)+8, '120', 20, INK, 'start')]
body += [person('oliver', 476, 420, .96, 1, 64), person('alice', 402, 420, .94, 1), person(ULSEMM, 582, 420, .96, -1, 30), cat(330, 414, .7), goat(120, 420, .9, 1), person('abel', 234, 420, .9, 1)]
save('1-drawers.svg', W, H, body, 'The meadow from above with ten strips. In nine of them a dashed frame shows where a piece of cloth has lain along the bank. All ten pieces now lie one above another in the last strip, from 20 to 120 metres, without a gap. Oliver, Alice, the professor, Ulsemm and the goat stand on the road')

# 2: the river before the flood
W, H = 640, 360
X, Y = lambda x: 56+x*3.6, lambda y: 316-y*2.3
body = [f'<path d="M{bank(X, Y, f=nose)} L{X(100):.1f} {Y(0)} L{X(0)} {Y(0)} Z" fill="#e7eed3"/>']
up, down = 470, 560
for k, (lo, hi) in enumerate(pieces(nose, 10, 60)):
    fill, edge, x = (('#8fb57f', '#c4dab8')[k % 2], GREEN, up) if k < 6 else (('#eab69a', '#f6dccd')[k % 2], RED, down)
    body += [piece(X(10*k), Y(hi), Y(lo), 36, fill, edge), piece(x, Y(hi), Y(lo), 36, fill, edge)]
body += [f'<path d="M{bank(X, Y, f=nose)}" fill="none" stroke="{INK}" stroke-width="3.6"/>', line(X(0), Y(0), 616, Y(0), INK, 3)]
body += [text(X(0)-8, Y(20)+7, '20', 20, INK, 'end'), text(X(60), Y(120)-10, '120', 20), text(X(100)+8, Y(50)+7, '50', 20, INK, 'start')]
body += [text(up+18, 344, '100 m', 21, GREEN), text(down+18, 344, '70 m', 21, RED), text(X(0), 344, '0', 20), text(X(60), 344, '60', 20), text(X(100), 344, '100', 20)]
save('2-nose.svg', W, H, body, 'A bank that rises from 20 to 120 and then falls to 50. Six green pieces on the way up fill one column of height 100, and four red pieces on the way back fill a second column of height 70')

# the play without a program
W, H = 420, 240
X, Y = lambda x: 24+x*2.8, lambda y: 218-y*1.6
body = []
for k, (lo, hi) in enumerate(pieces(stairs, 10)):
    if hi > lo:
        body += [piece(X(10*k), Y(hi), Y(lo), 28, 'none', INK, 'stroke-dasharray="4 3"'), piece(352, Y(hi), Y(lo), 28, LINEN[hi in (30, 100)], BLUE)]
run = ((0, 13, 20), (13, 37, 30), (37, 62, 85), (62, 88, 100), (88, 100, 120))
for a, b, h in run:
    body += [line(X(a), Y(h), X(b), Y(h), GREEN, 5)]
body += [line(24, 218, 396, 218, INK, 3), arrow(X(40)+10, Y(58), 344, Y(58), INK, 2.6, 10), text(394, Y(70)+8, '?', 34)]
save('play-still.svg', W, H, body, 'A bank like a staircase with four jumps. The pieces at the jumps have been pushed to the right, and there they fill one column. A question mark stands beside it')
