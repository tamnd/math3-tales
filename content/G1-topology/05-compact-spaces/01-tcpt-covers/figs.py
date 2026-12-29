"""The pictures of G1 5.1: the suitcase, the rugs that creep towards 0, the finger on the string."""
from kit import *

b = ['<rect y="262" width="760" height="58" fill="#efe6d0"/>']
for i in range(34):                                          # a shelf of books behind them
    hh = 34+(i*37) % 17; b.append(f'<rect x="{8+22*i}" y="{58-hh}" width="17" height="{hh}" fill="{[BLUE, RED, GREEN, GOLD, "#7c3aed", WOOD][(i*5) % 6]}" opacity=".5"/>')
b += [f'<rect y="58" width="760" height="6" fill="{WOOD}"/>', person('oliver', 118, 304, 1.12, 1, 8), person('alice', 56, 306, 1.12, 1),
      person('bernard', 672, 304, 1.15, -1, 6), f'<rect x="196" y="268" width="368" height="10" fill="{WOOD}"/>', suitcase(168, 70, .92, .82)]
save('1-suitcase.svg', 760, 320, b, 'Bernard shows Alice and Oliver an open suitcase that holds a brass ring, a marble, a square sheet of paper and a string with two ends')

X = lambda t: 50+440*t
cols = ['#c2410c', '#d97706', '#4d7c5a', '#1d4ed8', '#7c3aed', '#be185d']
b = [line(X(0), 206, X(1), 206, INK, 3)]
for t in (0, 1): b.append(f'<circle cx="{X(t)}" cy="206" r="5.5" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
b += [text(X(0), 230, '0'), text(X(1), 230, '1')]
for n in range(1, 7):
    y = 182-(n-1)*28; x = X(1/(n+1))
    b.append(f'<rect x="{x:.1f}" y="{y}" width="{X(1)-x:.1f}" height="17" fill="{cols[n-1]}" opacity=".34"/>')
    b.append(line(x, y+17, x, 206, cols[n-1], 1, 'stroke-dasharray="2 4"'))
    b.append(text(x+8, y+13, f'1/{n+1}', 12.5, INK, 'start'))
b.append(text(X(.5)+110, 30, '⋮', 20))
save('2-rugs.svg', 540, 242, b, 'Six rugs that start at 1/2, 1/3, 1/4, 1/5, 1/6 and 1/7 and all end at 1; none reaches 0')

b = [line(X(0), 120, X(1), 120, INK, 3)] + [f'<circle cx="{X(t)}" cy="120" r="6.5" fill="{GOLD}" stroke="{INK}"/>' for t in (0, 1)]
b += [text(X(0), 146, '0'), text(X(1), 146, '1')]
for l, r in ((-.06, .16), (.11, .36), (.31, .52)):
    b.append(f'<rect x="{X(l):.1f}" y="96" width="{(r-l)*440:.1f}" height="17" fill="{GREEN}" opacity=".38"/>')
b.append(f'<rect x="{X(.45):.1f}" y="72" width="{.2*440:.1f}" height="17" fill="{BLUE}" opacity=".42"/>')
fx = X(.52)
b += [f'<path d="M{fx-7} 114 L{fx-7} 34 C{fx-7} 24 {fx+7} 24 {fx+7} 34 L{fx+7} 114 C{fx+5} 121 {fx-5} 121 {fx-7} 114 Z" fill="#f2c9a5" stroke="{INK}" stroke-width="1.5"/>',
      f'<path d="M{fx-4} 110 C{fx-3} 103 {fx+3} 103 {fx+4} 110" fill="none" stroke="{INK}" stroke-width="1"/>',
      arrow(fx+16, 50, fx+62, 50, BLUE, 2.5, 11)]
save('3-finger.svg', 540, 158, b, 'A finger on a string: three rugs cover the part behind it, and a fourth rug reaches past it on both sides')

n = 5; b = [line(X(0), 120, X(1), 120, INK, 3)] + [f'<circle cx="{X(t)}" cy="120" r="5.5" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>' for t in (0, 1)]
for k in range(1, n+1):
    x = X(1/(k+1)); b.append(f'<rect x="{x:.1f}" y="{98-(k-1)*18}" width="{X(1)-x:.1f}" height="12" fill="{GREEN}" opacity=".4"/>')
b += [line(X(0)+6, 120, X(1/6), 120, RED, 6), text(X(0), 145, '0'), text(X(1), 145, '1'), text(X(1/6), 145, '1/6', 13, RED)]
save('play-still.svg', 540, 158, b, 'Five rugs are kept, and the piece from 0 to 1/6 is bare')
