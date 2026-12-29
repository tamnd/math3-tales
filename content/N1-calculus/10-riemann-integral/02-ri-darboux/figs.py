"""The pictures of N1 10.2: posts of two fences by one meadow, one post more, and the fence with all posts."""
import runpy
from itertools import pairwise
from pathlib import Path

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text
from sums import HIS, OURS, both, river

_f = runpy.run_path(str(Path(__file__).parent.parent/'01-ri-area'/'figs.py'), run_name='meadow')
bank, meadow, box, goat, CLERK, ULSEMM = (_f[k] for k in ('bank', 'meadow', 'box', 'goat', 'CLERK', 'ULSEMM'))


def post(x, y, c, h=34):
    return f'<rect x="{x-3.5:.1f}" y="{y-h}" width="7" height="{h}" fill="{WOOD}" stroke="{INK}" stroke-width="1.3"/><rect x="{x-3.5:.1f}" y="{y-h}" width="7" height="11" fill="{c}" stroke="{INK}" stroke-width="1.3"/>'


# 1: Tuesday morning
W, H = 640, 430
X, Y = lambda x: 40+x*5.6, lambda y: 252-y*1.75
body = [f'<rect width="{W}" height="{H}" fill="#dfe8d2"/>', f'<rect y="252" width="{W}" height="56" fill="#d9cbb0"/>']+meadow(X, Y, 0)
body += [f'<path d="M0 0 H40 V{Y(20):.1f} H0 Z" fill="#a9cfdd"/><path d="M600 0 H640 V{Y(120)+4:.1f} L600 {Y(120):.1f} Z" fill="#a9cfdd"/>', f'<path d="M{bank(X, Y)}" fill="none" stroke="{BLUE}" stroke-width="4"/>']
body += [line(X(0), Y(0), X(100), Y(0), INK, 3), line(X(0), Y(0), X(0), Y(20), INK, 5), line(X(100), Y(0), X(100), Y(120), INK, 5), goat(452, 212, .62, -1)]
body += [post(X(x), 256, PAPER) for x in OURS[1:-1]]+[post(X(x), 256, RED) for x in HIS[1:-2]]
body += [text(X(x), 282, str(x), 20, RED) for x in (18, 36, 54, 72)]+[text(X(90), 282, '90', 20)]
body += [person('edmund', 70, 414, .98, 1, 48), f'<path d="M106 414 V276" stroke="{WOOD}" stroke-width="6"/><circle cx="106" cy="272" r="7" fill="#e7e7e4" stroke="{INK}" stroke-width="2"/>']
body += [person(ULSEMM, 214, 414, .98, -1, 60), f'<rect x="150" y="324" width="34" height="40" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><circle cx="174" cy="354" r="5" fill="{RED}"/>'+line(156, 334, 178, 334, INK, 1.6)+line(156, 342, 178, 342, INK, 1.6)]
body += [person(CLERK, 312, 414, .92, -1), person('alice', 402, 414, .94, -1), person('oliver', 520, 414, .96, 1, 70), cat(586, 410, .7)]
save('1-night.svg', W, H, body, 'The meadow by the river. Along the road stand plain posts and red posts. In front stand Edmund with a measuring rod, Ulsemm with a paper, the clerk, Alice and Oliver')

# 2: one post more in the strip from 90 to 100
W, H = 640, 330
body = []
for k, p in enumerate(([90, 100], [90, 95, 100])):
    X, Y = lambda x, k=k: 66+k*306+(x-90)*21, lambda y: 274-(y-74)*4.7
    for a, b in pairwise(p):
        body += [f'<rect x="{X(a)}" y="{Y(river(b)):.1f}" width="{(b-a)*21}" height="{274-Y(river(b)):.1f}" fill="#bfd0f4" stroke="{BLUE}" stroke-width="2"/>', f'<rect x="{X(a)}" y="{Y(river(a)):.1f}" width="{(b-a)*21}" height="{274-Y(river(a)):.1f}" fill="#8fb57f" stroke="{GREEN}" stroke-width="2"/>']
    body += [f'<path d="M{bank(X, Y, 90, 100)}" fill="none" stroke="{INK}" stroke-width="4"/>', line(X(90)-14, 274, X(100)+14, 274, INK, 3)]+[text(X(x), 302, str(x), 21, RED if x == 95 else INK) for x in p]
    if k:
        body += [f'<rect x="{X(90)}" y="{Y(120)}" width="105" height="{Y(river(95))-Y(120):.1f}" fill="none" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 5"/>', arrow(X(92.5), Y(119), X(92.5), Y(111.5), BLUE, 4), arrow(X(97.5), Y(102), X(97.5), Y(108.6), PAPER, 4), post(X(95), 280, RED, 30)]
    else:
        body += [text(X(92.6), Y(115), '19 × 10', 23, INK), text(X(95), Y(86), '101 × 10', 23, INK)]
save('2-one-post.svg', W, H, body, 'The last strip, before and after one more post at 95 metres. The far half of the green board has grown, and the near half of the blue sheet has shrunk')

# 3: three fences
W, H = 640, 300
body = []
for k, (p, a, b) in enumerate(((OURS, '4\u2009850', '5\u2009850'), (HIS, '4\u2009778', '5\u2009960'), (both(OURS, HIS), '4\u2009958', '5\u2009731'))):
    X, Y = lambda x, k=k: 20+k*208+x*1.84, lambda y: 206-y*1.5
    body += [box(X, Y, u, v, river(v), '#bfd0f4', BLUE) for u, v in pairwise(p)]+[box(X, Y, u, v, river(u), '#8fb57f', GREEN) for u, v in pairwise(p)]
    body += [f'<path d="M{bank(X, Y)}" fill="none" stroke="{INK}" stroke-width="3"/>']
    body += [line(X(x), 206, X(x), 220, RED if x in HIS[1:-2] else INK, 3) for x in p]
    body += [text(X(50), 252, a, 22, GREEN), text(X(50), 280, b, 22, BLUE)]
save('3-three-fences.svg', W, H, body, 'Three small pictures of the meadow with ten strips, with the eight strips of Edmund, and with all posts together. The numbers under them are 4850 and 5850, 4778 and 5960, 4958 and 5731')

# the play without a program
W, H = 420, 240
body = []
for k, p in enumerate(([0, 20, 40, 60, 80, 100], [0, 15, 30, 45, 60, 100])):
    X, Y = lambda x: 40+x*3.4, lambda y, k=k: 104+k*116-y*.78
    body += [box(X, Y, u, v, river(v), '#bfd0f4', BLUE) for u, v in pairwise(p)]+[box(X, Y, u, v, river(u), '#8fb57f', GREEN) for u, v in pairwise(p)]
    body += [f'<path d="M{bank(X, Y)}" fill="none" stroke="{INK}" stroke-width="3"/>']+[f'<circle cx="{X(x)}" cy="{Y(0)}" r="7" fill="{GOLD if k else PAPER}" stroke="{INK}" stroke-width="2"/>' for x in p[1:-1]]
save('play-still.svg', W, H, body, 'The meadow twice, one above the other. Above, four posts stand at equal distances, and below, four posts stand at other places')
