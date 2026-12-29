"""The pictures of S1 1.2: six boats counted twice, the cat in the blue boat, the empty bucket."""
from kit import *

xs = [70, 166, 262, 358, 454, 550]
for name, order, t in (('1-oliver', [1, 2, 3, 4, 5, 6], 'Six boats counted from left to right'), ('2-alice', [6, 5, 4, 3, 2, 1], 'The same six boats counted from right to left')):
    b = sea() + [boat(x, 168, c) for x, c in zip(xs, HULL, strict=True)]
    b += [f'<circle cx="{x}" cy="202" r="13" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' + text(x, 207.5, n, 17, INK, 'middle', 'font-weight="bold"') for x, n in zip(xs, order, strict=True)]
    b += [person('oliver', 92, 114, .5, 1, 20 if name[0] == '1' else None), person('alice', 540, 114, .5, -1, 20 if name[0] == '2' else None)]
    save(name+'.svg', 620, 230, b, t)
pos = [(300, 150, 0, 1), (500, 196, 1, 1), (190, 190, 2, -1), (90, 158, 3, 1), (395, 188, 4, 1), (480, 142, 5, -1)]
b = sea() + [boat(x, y, HULL[c], 1 if y > 165 else .85, f) for x, y, c, f in sorted(pos, key=lambda p: p[1])]
b += [cat(484, 197, .62)]
b += [f'<path d="M{535+dx} {188-dy} q3 -9 8 -10" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>' for dx, dy in ((0, 0), (9, 5), (18, 1))]
b += [person('oliver', 92, 114, .5, 1, 60), person('alice', 540, 114, .5, -1)]
save('3-cat.svg', 620, 230, b, 'The six boats have changed places, and a cat sits in the blue boat')
b = ['<rect width="620" height="230" fill="#e6f1f5"/><rect y="128" width="620" height="102" fill="#a9cfdd"/>', '<circle cx="470" cy="52" r="24" fill="#f6d77a"/>']
b += [f'<path d="M{x} {y} q8 -6 16 0 t16 0" fill="none" stroke="#fff" stroke-width="2"/>' for x, y in ((420, 160), (520, 184), (450, 212), (560, 146))]
b += [f'<rect y="166" width="352" height="13" fill="{WOOD}"/>'] + [f'<rect x="{x}" y="179" width="11" height="51" fill="{WOOD}"/>' for x in (30, 130, 230, 330)]
b += [person('alice', 176, 166, 1.02, 1, 5), person('oliver', 118, 166, 1.02, 1), person('abel', 300, 166, 1.0, 1, 8), line(346, 60, 440, 24, INK, 3), line(440, 24, 440, 156, INK, 1)]
b += [f'<circle cx="440" cy="158" r="5" fill="{RED}"/>', '<path d="M222 140 L250 140 L246 166 L226 166 Z" fill="#8fa3ad"/>', cat(48, 166, .8)]
save('4-bucket.svg', 620, 230, b, 'The professor fishes from the landing; Alice looks into an empty bucket; the cat waits')
