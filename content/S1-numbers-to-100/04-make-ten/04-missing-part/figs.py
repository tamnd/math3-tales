"""Pictures of "Under the Wing". A duck with eight ducklings, a wing that may not be lifted, and somebody who is no duckling."""
import kit
from landing import DARK, INK, duck, guest, meadow
from sheet import Sheet, both

ALL, OUT, HIDDEN = 8, 5, 3
assert OUT + HIDDEN == ALL
YELLOW, MOTHER, WING = '#f8d94a', '#e6d3b0', '#cfae7c'
# One duckling: x, y of its feet, size, and where it looks.
MORNING = [(70, 250, .66, 1), (150, 312, .72, 1), (222, 236, .64, -1), (292, 306, .72, 1), (364, 242, .66, 1), (436, 318, .74, -1), (500, 248, .66, 1), (122, 384, .76, 1)]
EVENING = [(392, 274, .66, 1), (486, 250, .62, -1), (470, 352, .76, 1), (560, 322, .72, 1), (372, 376, .78, -1)]
LATER = EVENING + [(560, 400, .78, -1), (640, 268, .64, -1), (648, 384, .78, 1)]
assert len(MORNING) == ALL and len(EVENING) == OUT and len(LATER) == ALL
POTATOES, UNDER_BOWL = 8, 2
LYING = [(372, 104), (470, 84), (566, 112), (404, 206), (506, 196), (612, 212)]
assert len(LYING) + UNDER_BOWL == POTATOES

TEXT = {
    'en': dict(
        t1='A duck and her ducklings in front of the duck house',
        t2='The duck sits in the grass. Some ducklings run about, and her wing has a bulge. Enzo stands beside them',
        t3='Five ducklings in the grass with the number 5, the duck with a bulge under her wing, and a hand with three fingers up. Above the fingers stand 6, 7 and 8',
        t4='The duck lifts her wing. Three ducklings stand under it, and five stand in the grass',
        t5='The ducklings are in the grass. The wing of the duck has a bulge again, and something black looks out from behind it',
        t6='The duck lifts her wing, and the cat Euclid sits under it. Eight ducklings look on',
        t7='Potatoes lie on a table beside a large bowl that is upside down'),
    'vi': dict(
        t1='Vịt mẹ và đàn vịt con trước chuồng vịt',
        t2='Vịt mẹ ngồi trên cỏ. Mấy vịt con chạy quanh, còn cánh vịt mẹ phồng lên. Bác Enzo đứng bên cạnh',
        t3='Năm vịt con trên cỏ với số 5, vịt mẹ có một bên cánh phồng lên, và một bàn tay giơ ba ngón. Trên ba ngón tay có các số 6, 7, 8',
        t4='Vịt mẹ nhấc cánh. Ba vịt con đứng ở dưới, năm con đứng trên cỏ',
        t5='Đàn vịt con đứng trên cỏ. Cánh vịt mẹ lại phồng lên, có cái gì đen đen thò ra phía sau',
        t6='Vịt mẹ nhấc cánh, mèo Euclid ngồi ở dưới. Tám vịt con đứng nhìn',
        t7='Mấy củ khoai tây trên bàn, bên cạnh một cái bát to úp ngược'),
}


def mother(x, y, k, wing='down', under=''):
    """The duck sits at (x, y) and looks to the right; with k = 1 she is 300 wide and 230 high. wing: down, bulge or up. under: SVG of those who sit under the wing, in front of her body."""
    g = (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">'
         f'<path d="M-118 -66 Q-142 -104 -152 -126 Q-96 -120 -52 -116 Q16 -128 32 -150 Q0 -226 62 -234 Q126 -226 112 -164 Q138 -80 76 -22 Q40 4 -40 4 Q-96 2 -118 -66 Z" fill="{MOTHER}"/>'
         f'<path d="M110 -202 L160 -184 L108 -168 Z" fill="#e58a2e"/><circle cx="80" cy="-200" r="7" fill="{INK}" stroke="none"/><path d="M70 -218 L92 -212" fill="none" stroke-width="5"/>')
    if wing == 'up':
        g += f'</g>{under}<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">'
        g += f'<path d="M34 -112 Q-20 -150 -76 -214 Q-104 -232 -116 -206 Q-138 -204 -136 -180 Q-156 -170 -146 -148 Q-156 -126 -134 -118 Q-60 -82 22 -92 Q40 -98 34 -112 Z" fill="{WING}"/><path d="M-10 -118 Q-60 -150 -98 -186 M-16 -106 Q-70 -124 -122 -158" fill="none" stroke-width="3"/>'
    elif wing == 'bulge':
        # one large bulge: small bumps would tell how many sit under it
        g += f'<path d="M34 -108 Q-20 -138 -84 -126 Q-150 -108 -154 -56 Q-152 4 -62 8 Q36 8 46 -56 Q48 -94 34 -108 Z" fill="{WING}"/>'
        g += '<path d="M10 -96 Q-20 -110 -62 -106 M16 -78 Q-20 -92 -70 -88" fill="none" stroke-width="3"/>'
        g += '<path d="M-166 -92 q-10 -12 -4 -26 M-172 -38 q-14 -4 -18 -16 M62 -32 q12 -2 18 -14" fill="none" stroke-width="4"/>'
    else:
        g += f'<path d="M34 -104 Q-20 -122 -76 -108 Q-112 -94 -112 -70 Q-96 -66 -92 -52 Q-74 -52 -66 -36 Q-46 -40 -34 -26 Q10 -26 30 -62 Q46 -92 34 -104 Z" fill="{WING}"/>'
    return g + '</g>'


def house(x, y, k=1.0):
    """The duck house: a reed roof and a round door."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="3" stroke-linejoin="round"><rect x="-62" y="-80" width="124" height="80" fill="#b98f5e"/><path d="M-80 -76 L0 -138 L80 -76 Z" fill="#dcc177"/>'
            '<path d="M-26 0 V-34 Q-26 -60 0 -60 Q26 -60 26 -34 V0 Z" fill="#5b4327"/></g>')


def flock(s, places):
    s.add(*(duck(x, y, k, look, YELLOW) for x, y, k, look in places))


def draw(lang, t, num):
    s = Sheet(700, 410)
    meadow(s, 110)
    s.add(house(606, 196, 1), mother(600, 372, .48))
    flock(s, MORNING)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 410)
    meadow(s, 110)
    s.add(guest('enzo', 640, 262, 1.1, -1, arm=-10), mother(206, 372, .98, 'bulge'))
    flock(s, EVENING)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#abc98d')
    small = [(44, 120, .54, 1), (136, 104, .54, 1), (88, 182, .54, 1), (166, 206, .54, 1), (46, 262, .54, 1)]
    assert len(small) == OUT
    flock(s, small)
    s.text(108, 336, OUT, size=56, bold=True)
    s.add(mother(322, 262, .62, 'bulge'))
    dx = 78
    up = [((a + dx, b), (c + dx, d)) for (a, b), (c, d) in (((452, 222), (416, 112)), ((492, 212), (496, 92)), ((532, 222), (578, 112)))]
    words = range(OUT + 1, ALL + 1)
    assert len(up) == HIDDEN == len(words)
    for colour, width, grow in ((INK, 47, 2.5), ('#f0cba8', 42, 0)):
        for (a, b), (c, d) in up:
            s.line(a, b, c, d, colour, width)
        s.add(f'<ellipse cx="{494 + dx}" cy="258" rx="{70 + grow}" ry="{56 + grow}" fill="{colour}"/>')
        s.rect(456 + dx - grow, 290, 76 + 2 * grow, 80, colour)
    s.add(f'<path transform="translate({dx} 0)" d="M428 250 Q438 222 462 238 Q474 252 458 266 M556 246 Q530 232 518 254 Q480 250 478 272 Q510 292 548 276" fill="#f0cba8" stroke="{INK}" stroke-width="2.5"/>')
    for ((_, (x, y)), word) in zip(up, words, strict=True):
        s.text(x + (-10 if word == words[0] else 10 if word == words[-1] else 0), y - 32, word, size=48, bold=True)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 410)
    meadow(s, 110)
    chicks = [(140, 374, .86, 1), (226, 392, .9, 1), (312, 376, .86, 1)]
    assert len(chicks) == HIDDEN
    watching = [(538, 268, .66, -1), (612, 250, .62, -1), (556, 340, .72, -1), (640, 322, .72, -1), (600, 400, .78, -1)]
    assert len(watching) == OUT
    flock(s, watching)
    s.add(mother(300, 372, 1.14, 'up', ''.join(duck(x, y, k, look, YELLOW) for x, y, k, look in chicks)))
    s.save('04', lang, t['t4'])

    s = Sheet(700, 430)
    meadow(s, 110)
    s.path('M80 366 Q34 372 32 330 Q32 300 52 296', stroke='#26241f', width=11, opacity=0, extra='stroke-linecap="round"')
    s.add(mother(206, 372, .98, 'bulge'))
    flock(s, LATER)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 430)
    meadow(s, 110)
    s.add(mother(290, 372, 1.14, 'up', kit.cat(200, 394, 2.05, '#26241f', 1)))
    around = [(526, 250, .6, -1), (592, 246, .6, -1), (654, 256, .6, -1), (520, 322, .68, -1), (588, 326, .68, -1), (654, 334, .68, -1), (530, 402, .76, -1), (620, 410, .76, -1)]
    assert len(around) == ALL
    flock(s, around)
    s.save('06', lang, t['t6'])

    s = Sheet(700, 280)
    s.rect(0, 0, 700, 280, '#dcbb8c')
    for y in (70, 150, 230):
        s.line(0, y, 700, y, '#c9a06c', 2)
    s.path('M44 214 Q50 84 130 72 H206 Q286 84 292 214 Z', fill='#9dbcd0', stroke=INK, width=3)
    s.rect(124, 60, 88, 16, '#7fa3ba', INK, 3, r=6)
    s.rect(34, 206, 268, 18, '#c3d8e4', INK, 3, r=9)
    s.path('M84 176 Q92 118 130 102', stroke='#fff', width=7, opacity=0, extra='stroke-linecap="round" stroke-opacity=".7"')
    for i, (x, y) in enumerate(LYING):
        s.add(f'<g transform="translate({x} {y}) rotate({(-12, 20, 6, 14, -18, 8)[i]})"><path d="M-38 2 Q-36 -26 -6 -25 Q30 -30 38 -4 Q40 24 8 25 Q-34 30 -38 2 Z" fill="#c99a5b" stroke="#7a5a2c" stroke-width="2.5"/>'
              '<path d="M-18 -8 h5 M8 -12 h5 M16 8 h5 M-10 12 h5" stroke="#7a5a2c" stroke-width="3.5" stroke-linecap="round"/></g>')
    s.save('07', lang, t['t7'])


both(draw, TEXT)
