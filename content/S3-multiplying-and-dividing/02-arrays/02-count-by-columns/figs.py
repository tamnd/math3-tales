"""The pictures of S3 2.2: a market tray, four long red threads over its rows, six short blue threads over its columns, and the egg in the corner.

threads() lays one thread over each row or column that it gets. NOT_TIED are the eggs that have no thread when only the edge is tied.
"""
from math import hypot

import kit
from market import INK, MARKET, cloth, egg_box, guest, hall, table, tray
from sheet import Sheet, both

RED, BLUE = '#cf3a2c', '#2f6fb3'
ROWS, COLUMNS = MARKET
K = 1.45
EGGS = {(r, c) for r in range(1, ROWS + 1) for c in range(1, COLUMNS + 1)}
EDGE = {(1, c) for c in range(1, COLUMNS + 1)} | {(r, 1) for r in range(1, ROWS + 1)}
NOT_TIED = EGGS - EDGE

assert len(EGGS) == 4 * 6 == 6 * 4 == 24
assert COLUMNS + ROWS == 10 and len(EDGE) == 9 and len(NOT_TIED) == 15     # the corner egg has two threads, and it is one egg


def wool(s, x1, y1, x2, y2, colour, k=1.0):
    """A thread of wool from edge to edge, with two short tails at each end, so that no end looks like the red dot of the tray. Red wool is plain, and blue wool has white flecks."""
    s.line(x1, y1, x2, y2, '#fff', 9 * k)
    s.line(x1, y1, x2, y2, colour, 5.6 * k)
    if colour == BLUE:
        s.line(x1, y1, x2, y2, '#dbe8f2', 2 * k, '5 9')
    long = hypot(x2 - x1, y2 - y1)
    a, b = (x2 - x1) / long * 11 * k, (y2 - y1) / long * 11 * k
    for x, y, way in ((x1, y1, -1), (x2, y2, 1)):
        for side in (-.8, .8):
            s.line(x, y, x + way * a - side * b, y + way * b + side * a, colour, 4.4 * k)


def threads(s, at, rows=(), columns=(), last=MARKET, out=44, k=1.0):
    for r in rows:
        (x1, y), (x2, _) = at(r, 1), at(r, last[1])
        wool(s, x1 - out, y, x2 + out, y, RED, k)
    for c in columns:
        (x, y1), (_, y2) = at(1, c), at(last[0], c)
        wool(s, x, y1 - out, x, y2 + out, BLUE, k)


def ball(x, y, colour, k=1.0):
    white = '#fff' if colour == RED else '#dbe8f2'
    return (f'<g transform="translate({x} {y}) scale({k})" stroke-linecap="round"><path d="M24 22 Q48 44 70 30 T104 40" fill="none" stroke="{colour}" stroke-width="5"/><circle r="36" fill="{colour}" stroke="{INK}" stroke-width="2.4"/>'
            f'<path d="M-26 -18 Q4 -30 28 -14 M-33 -4 Q2 -18 34 2 M-31 12 Q0 -4 30 16 M-20 26 Q-30 0 -12 -30 M-4 32 Q-16 4 6 -32" fill="none" stroke="{white}" stroke-width="2.2" stroke-opacity=".8"/></g>')


TEXT = {
    'en': dict(tray='A market tray full of eggs, a ball of red wool and a ball of blue wool', red='Red threads run across the tray, one over each row', blue='Blue threads run down the tray, one over each column',
               both='Red and blue threads on the same tray, and each egg lies where two threads cross', edge='One red thread over the top row and one blue thread over the first column',
               cat='The black cat lies on the workbench with red and blue wool round him; Nora, Oliver and Alice look at him', home='An open egg box with threads of red and blue wool over its cups'),
    'vi': dict(tray='Một khay chợ đầy trứng, một cuộn len đỏ và một cuộn len xanh', red='Len đỏ căng ngang khay, mỗi hàng một sợi', blue='Len xanh căng dọc khay, mỗi cột một sợi',
               both='Len đỏ và len xanh trên cùng một khay, quả trứng nào cũng nằm ở chỗ hai sợi len bắt chéo', edge='Một sợi len đỏ trên hàng đầu, một sợi len xanh trên cột đầu',
               cat='Mèo đen nằm trên bàn thợ, mình quấn len đỏ và len xanh; cô Nora, Oliver và Alice đứng nhìn', home='Hộp trứng mở nắp, có len đỏ và len xanh căng qua các ổ'),
}


def draw(lang, t, num):
    # 1: the tray and the wool
    s = Sheet(700, 400)
    cloth(s)
    tray(s, 270, 200, *MARKET, k=K)
    s.add(ball(572, 120, RED), ball(572, 268, BLUE))
    s.save('01', lang, t['tray'])

    # 2, 3, 4, 5: threads
    for name, title, rows, columns in (('02', 'red', range(1, 5), ()), ('03', 'blue', (), range(1, 7)), ('04', 'both', range(1, 5), range(1, 7)), ('05', 'edge', (1,), (1,))):
        s = Sheet(700, 420)
        cloth(s)
        at = tray(s, 350, 210, *MARKET, k=K)
        threads(s, at, rows, columns, out=52)
        s.save(name, lang, t[title])

    # 6: the cat in the wool
    s = Sheet(700, 430)
    hall(s, 350, behind=False)
    s.add(kit.person('oliver', 110, 362, 1.75, 1, -62), kit.person('alice', 236, 362, 1.75, 1, -50), guest('nora', 590, 362, 1.65, -1, -50))
    table(s, 350, 410, 670, 120)
    s.add(kit.cat(412, 291, 2.4, '#26241f', -1))
    for colour, way in ((RED, 'M330 282 Q346 292 368 274 Q410 292 454 270'), (BLUE, 'M500 282 Q478 292 446 242 Q412 262 376 240')):   # one thread of each colour goes round him
        s.path(way, stroke='#fff', width=9, opacity=0, extra='stroke-linecap="round"')
        s.path(way, stroke=colour, width=6, opacity=0, extra='stroke-linecap="round"')
    for x, colour in ((322, RED), (508, BLUE)):
        s.add(f'<circle cx="{x}" cy="272" r="17" fill="{colour}" stroke="{INK}" stroke-width="2"/><path d="M{x - 12} 264 Q{x} 258 {x + 12} 268 M{x - 15} 274 Q{x} 266 {x + 14} 278" fill="none" stroke="#fff" stroke-width="1.8"/>')
    s.save('06', lang, t['cat'])

    # 7: at home
    s = Sheet(700, 400)
    cloth(s, '#e9d7e6')
    at = egg_box(s, 350, 250, 2.1, eggs=set())
    threads(s, at, (1, 2), (1, 2, 3), (2, 3), out=78)
    s.save('07', lang, t['home'])


both(draw, TEXT)
