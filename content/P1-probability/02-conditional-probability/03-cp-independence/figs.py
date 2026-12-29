"""The pictures of P1 2.3: the cat and the evening book, the two squares, the two coins with the cup, and the play."""
import math

from kit import BLUE, GOLD, INK, RED, SKIN, WOOD, cat, line, person, save, text

GREY, LAMP, FOG = '#8b8f98', '#f5cf5b', '#d9dbe0'
YELLOW, TOWN, VIOLET = '#f2c230', '#5b86b8', '#7c3aed'


def fog(x, y, w, h, o=.8):
    return ''.join(f'<ellipse cx="{x+u*w:.1f}" cy="{y+v*h:.1f}" rx="{r*w:.1f}" ry="{.32*h:.1f}" fill="{FOG}" opacity="{o}"/>'
                   for u, v, r in ((.12, .5, .2), (.36, .32, .24), (.62, .6, .28), (.88, .4, .2), (.3, .75, .3), (.75, .8, .3)))


def bodmur(x, y, s=1.0, look=1, arm=-60):
    """The keeper of the hotel: tall, thin and sad, in a dark green tail coat, with his hair combed flat."""
    a = math.radians(arm); ax, ay, k = 5 + 46 * math.cos(a), -128 - 46 * math.sin(a), '#24483c'
    return (f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-5 -52 V-3 H2 M5 -52 V-3 H12" fill="none" stroke="#26262b" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M-8 -134 H7 L9 -62 H2 L-6 -34 L-15 -36 L-11 -70 Z" fill="{k}" stroke="{k}" stroke-width="5" stroke-linejoin="round"/><path d="M4 -136 H9 L7 -108 Z" fill="#fff"/><path d="M4 -133 l7 5 v-6 l-7 4 Z" fill="{RED}"/>'
            f'<line x1="3" y1="-128" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#fff" stroke-width="10" stroke-linecap="round"/><line x1="3" y1="-128" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{k}" stroke-width="7.4" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.6" fill="{SKIN}"/>'
            f'<ellipse cy="-156" rx="12.5" ry="18" fill="{SKIN}"/><path d="M-13 -150 C-16 -180 10 -182 12 -164 C4 -168 -4 -168 -8 -162 C-9 -156 -10 -152 -13 -150 Z" fill="#26211f"/>'
            f'<circle cx="3" cy="-156" r="1.6" fill="{INK}"/><circle cx="9" cy="-156" r="1.6" fill="{INK}"/><path d="M0 -161 l5 -2 M8 -163 l4 2 M3 -145 q4 -4 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/></g>')


def lantern(x, y, s=1.0, lit=True):
    """The old kitchen lantern from the cellar; it hangs at (x, y)."""
    g = f'<circle cy="30" r="34" fill="{LAMP}" opacity=".3"/>' if lit else ''
    return (f'<g transform="translate({x} {y}) scale({s})">{g}<path d="M-9 12 C-9 -4 9 -4 9 12" fill="none" stroke="{INK}" stroke-width="2"/><rect x="-12" y="12" width="24" height="32" rx="3" fill="{LAMP if lit else GREY}" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M-15 12 H15 M-15 44 H15 M-4 12 V44 M4 12 V44" stroke="{INK}" stroke-width="2"/></g>')


def coin(x, y, heads, r=17):
    """A coin: a crown for heads, a wave for tails."""
    m = f'<path d="M-8 5 L-9 -6 L-4 -1 L0 -8 L4 -1 L9 -6 L8 5 Z" fill="{INK}"/>' if heads else f'<path d="M-10 -2 q5 -6 10 0 t10 0 M-10 5 q5 -6 10 0 t10 0" fill="none" stroke="{INK}" stroke-width="2"/>'
    return f'<g transform="translate({x} {y})"><circle r="{r}" fill="{GOLD if heads else "#c9ccd2"}" stroke="{INK}" stroke-width="2"/>{m}</g>'


def cup(x, y, ring, s=1.0):
    k = f'<path d="M-19 -13 H19" stroke="{BLUE}" stroke-width="7"/>' if ring else ''
    return f'<g transform="translate({x} {y}) scale({s})">{k}<path d="M-20 -22 H20 C20 6 13 18 0 18 C-13 18 -20 6 -20 -22 Z" fill="{"none" if ring else "#fff"}" stroke="{INK}" stroke-width="2.2"/><path d="M20 -14 C34 -16 30 6 15 6" fill="none" stroke="{INK}" stroke-width="2.6"/></g>'


def mosaic(x, y, s, a, l, r, c, d, e, g):
    """A square: the left part of width a is filled up to l, the right part up to r."""
    w = s * a
    return [f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{s}" fill="{d}"/><rect x="{x+w:.1f}" y="{y}" width="{s-w:.1f}" height="{s}" fill="{g}"/>',
            f'<rect x="{x}" y="{y+s*(1-l):.1f}" width="{w:.1f}" height="{s*l:.1f}" fill="{c}"/><rect x="{x+w:.1f}" y="{y+s*(1-r):.1f}" width="{s-w:.1f}" height="{s*r:.1f}" fill="{e}"/>',
            f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="none" stroke="{INK}" stroke-width="2.4"/>', line(x + w, y, x + w, y + s, INK, 2.4)]


# ---- 1: the accused
b = ['<rect width="720" height="360" fill="#e6e9ea"/>', f'<rect x="0" y="16" width="226" height="262" fill="#efe6d2" stroke="{INK}" stroke-width="2"/>', f'<rect x="28" y="106" width="78" height="172" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', f'<circle cx="94" cy="198" r="4" fill="{GOLD}"/>',
     f'<rect x="20" y="44" width="186" height="38" rx="3" fill="#fff" stroke="{WOOD}" stroke-width="4"/>', text(113, 69, 'Welcome, probably.', 17, INK), fog(340, 0, 400, 130, .9)]
b += [f'<path d="M226 58 H262" stroke="{INK}" stroke-width="4"/>', lantern(260, 60, 1.05)]
b += ['<rect y="278" width="720" height="82" fill="#c9c3b4"/>', line(0, 278, 720, 278, INK, 1.6)]
b += [f'<rect x="226" y="176" width="252" height="104" fill="#b8a98f" stroke="{INK}" stroke-width="2"/><rect x="218" y="166" width="268" height="12" fill="#d8ccb4" stroke="{INK}" stroke-width="2"/>'] + [f'<path d="M226 {y} H478" stroke="{INK}" stroke-width="1" opacity=".5"/>' for y in (202, 228, 254)] + [line(u, y, u, y + 26, INK, 1) for y, us in ((176, (270, 350, 430)), (202, (310, 390)), (228, (270, 350, 430)), (254, (310, 390))) for u in us]
b += [cat(330, 166, .95, look=-1), bodmur(560, 346, 1.0, -1, 14), person('alice', 432, 350, 1.1, 1, 34), person(('magnus', dict(coat='#6d5b45', hair='#5b4a3a', h=138)), 660, 350, 1.0, -1, 10)]
b += [f'<g transform="translate(494 224) rotate(-4)"><path d="M-40 -26 H0 V28 H-40 Z M0 -26 H40 V28 H0 Z" fill="#fff" stroke="{INK}" stroke-width="2"/>' + ''.join(line(u, v, u + 26, v, GREY, 1.6) for u in (-33, 7) for v in (-16, -7, 2, 11, 20)) + '</g>']
save('3-cat.svg', 720, 360, b, 'A cat sits on the wall under a lantern, and three people look into a large book')

# ---- 2: a cross and a step
b, S = ['<rect width="720" height="330" fill="#faf8f3"/>'], 230
b += mosaic(96, 34, S, .45, .2, .2, '#5b5e68', '#e9c95a', '#8a8d96', '#f7e7a8') + mosaic(430, 34, S, .8, 1, 0, YELLOW, '#fae9ac', YELLOW, '#cfdeec')
b += [cat(96 + S * .225, 314, .56), text(96 + S * .725, 306, '55', 17, GREY), text(96 + S * .225 + 34, 306, '45', 17), text(84, 34 + S * .9 + 6, '20', 17, INK, 'end'), text(84, 34 + S * .4 + 6, '80', 17, INK, 'end')]
b += [text(96 + S * .225, 34 + S * .9 + 6, '9', 18, '#fff'), text(96 + S * .725, 34 + S * .9 + 6, '11', 18, '#fff'), text(96 + S * .225, 34 + S * .4 + 6, '36', 18), text(96 + S * .725, 34 + S * .4 + 6, '44', 18)]
b += [text(430 + S * .4, 34 + S * .5 + 6, '40', 22), text(430 + S * .9, 34 + S * .5 + 6, '10', 22), line(430, 34 + S * .2, 430 + S, 34 + S * .2, RED, 2.6, 'stroke-dasharray="8 6"'), text(430 + S + 10, 34 + S * .2 + 6, '4/5', 17, RED, 'start')]
b += [line(96, 34 + S * .8, 96 + S, 34 + S * .8, INK, 2.4), text(430 + S * .4, 306, '40', 17), text(430 + S * .9, 306, '10', 17)]
save('3-cross.svg', 720, 330, b, 'Two squares; in the left one the lines meet in a cross, in the right one the first part is full and the second part is empty')

# ---- 3: two coins and the ring
b = ['<rect width="720" height="330" fill="#faf8f3"/>']
for i, (p, c) in enumerate(((1, 1), (1, 0), (0, 1), (0, 0))):
    y = 44 + 62 * i
    b += [f'<rect x="60" y="{y-27}" width="270" height="54" rx="5" fill="{"#e2ebf5" if p == c else "#fff"}" stroke="{GREY}" stroke-width="1.4"/>', coin(110, y, p), coin(195, y, c), cup(280, y + 2, p == c, .9)]
b += [line(152, 14, 152, 260, GREY, 1.2, 'stroke-dasharray="4 4"'), line(238, 14, 238, 260, GREY, 1.2, 'stroke-dasharray="4 4"')]
for i, (u, v) in enumerate(((0, 1), (0, 2), (1, 2))):
    y = 58 + 92 * i
    m = (lambda x, y: coin(x, y, 1), lambda x, y: coin(x, y, 1), lambda x, y: cup(x, y + 2, True, .9))
    b += [m[u](420, y), m[v](486, y), text(556, y + 6, '1/4 = 1/2 · 1/2', 17, INK, 'start')]
b += [text(195, 304, '1/4', 20, RED), text(556, 304, '1/8', 20, RED, 'start'), f'<path d="M372 288 L392 308 M392 288 L372 308" stroke="{RED}" stroke-width="3"/>']
save('3-cup.svg', 720, 330, b, 'Four rows with two coins and a cup; the cup has a blue ring if the coins show the same')

# ---- the still picture of the play
b = ['<rect width="640" height="290" fill="#faf8f3"/>', *mosaic(60, 22, 220, .45, 14 / 45, 6 / 55, '#5b5e68', '#e9c95a', '#8a8d96', '#f7e7a8')]
b += [line(60, 22 + 220 * (1 - 14 / 45), 159, 22 + 220 * (1 - 14 / 45), RED, 4), line(159, 22 + 220 * (1 - 6 / 55), 280, 22 + 220 * (1 - 6 / 55), RED, 4), cat(110, 284, .5)]
b += [lantern(400, 60, 1.6, False), cat(520, 160, 1.3), text(460, 236, '14', 44, VIOLET)]
save('play-still.svg', 640, 290, b, 'A square with two pieces of a line at different heights, a dark lantern, a cat, and the number fourteen')
