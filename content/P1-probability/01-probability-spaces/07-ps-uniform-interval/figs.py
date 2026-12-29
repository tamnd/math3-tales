"""The pictures of P1 1.7: the hour under two lenses, the kitchen with the strip, and the keys on the strip."""
import math

from kit import GOLD, INK, PAPER, RED, SKIN, WOOD, line, person, save, text

VIOLET, LIGHT, GREY, LAMP, COPPER = '#7c3aed', '#c9b7ee', '#8b8f98', '#f5cf5b', '#c77b45'


def bodmur(x, y, s=1.0, look=1, arm=-60):
    """The keeper of the hotel: tall, thin and sad, in a dark green tail coat, with his hair combed flat."""
    a = math.radians(arm); ax, ay, k = 5 + 46 * math.cos(a), -128 - 46 * math.sin(a), '#24483c'
    return (f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-5 -52 V-3 H2 M5 -52 V-3 H12" fill="none" stroke="#26262b" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M-8 -134 H7 L9 -62 H2 L-6 -34 L-15 -36 L-11 -70 Z" fill="{k}" stroke="{k}" stroke-width="5" stroke-linejoin="round"/><path d="M4 -136 H9 L7 -108 Z" fill="#fff"/><path d="M4 -133 l7 5 v-6 l-7 4 Z" fill="{RED}"/>'
            f'<line x1="3" y1="-128" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#fff" stroke-width="10" stroke-linecap="round"/><line x1="3" y1="-128" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{k}" stroke-width="7.4" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.6" fill="{SKIN}"/>'
            f'<ellipse cy="-156" rx="12.5" ry="18" fill="{SKIN}"/><path d="M-13 -150 C-16 -180 10 -182 12 -164 C4 -168 -4 -168 -8 -162 C-9 -156 -10 -152 -13 -150 Z" fill="#26211f"/>'
            f'<circle cx="3" cy="-156" r="1.6" fill="{INK}"/><circle cx="9" cy="-156" r="1.6" fill="{INK}"/><path d="M0 -161 l5 -2 M8 -163 l4 2 M3 -145 q4 -4 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/></g>')


def lying(x0, x1, y):
    """Euclid at his full length, from x0 to x1, on the line y."""
    w, k = x1 - x0, '#3a3a36'
    return (f'<g fill="{k}"><path d="M{x0+8} {y} C{x0-2} {y-10} {x0+4} {y-30} {x0+.3*w:.1f} {y-30} C{x0+.5*w:.1f} {y-36} {x1-34} {y-30} {x1-20} {y-14} L{x1} {y-5} V{y} Z"/><circle cx="{x1-24}" cy="{y-29}" r="13"/>'
            f'<path d="M{x1-36} {y-34} l1 -17 l10 8 Z M{x1-22} {y-41} l9 -9 l3 15 Z"/></g><path d="M{x0+10} {y-5} C{x0-14} {y+2} {x0-6} {y+22} {x0+6} {y+18}" fill="none" stroke="{k}" stroke-width="6" stroke-linecap="round"/>'
            f'<circle cx="{x1-18}" cy="{y-31}" r="1.8" fill="{GOLD}"/><path d="M{x1-31} {y-30} h5" stroke="{GOLD}" stroke-width="1.4"/>')


def pin(x, y, c=RED, s=1.0):
    return f'<path d="M{x} {y} V{y-13*s:.1f}" stroke="{INK}" stroke-width="1.4"/><circle cx="{x}" cy="{y-15*s:.1f}" r="{3.6*s:.1f}" fill="{c}"/>'


# ---- 1: two lenses
b = ['<rect width="720" height="330" fill="#faf8f3"/>']
X, W = 40, 640
rows = [(76, 12, ('8.00', '9.00'), 23 / 60, 1 / 60), (190, 12, ('8.23.00', '8.24.00'), 17 / 60, 1 / 60), (304, 10, ('8.23.17', '8.23.18'), None, None)]
for k, (y, n, (l, r), p, w) in enumerate(rows):
    b += [f'<rect x="{X}" y="{y-26}" width="{W}" height="26" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>']
    b += [line(X + W * i / n, y - (12 if i % (n // 2) else 26), X + W * i / n, y, GREY, 1.2) for i in range(1, n)]
    b += [text(X, y - 34, l, 16, INK, 'start'), text(X + W, y - 34, r, 16, INK, 'end')]
    if p is not None:
        x0, x1, y1 = X + W * p, X + W * (p + w), rows[k + 1][0] - 26
        b += [f'<path d="M{x0:.1f} {y} L{X} {y1} H{X+W} L{x1:.1f} {y} Z" fill="{LIGHT}" opacity=".3"/>', f'<rect x="{x0:.1f}" y="{y-26}" width="{x1-x0:.1f}" height="26" fill="{VIOLET}"/>']
b += [pin(X + W * .39, 278, RED, 1.7), f'<path d="M{X+W*.39} 278 V304" stroke="{RED}" stroke-width="1.6"/>', text(X + W * 23.5 / 60, 42, '1/60', 20, VIOLET), text(X + W * 17.5 / 60, 156, '1/3600', 20, VIOLET), text(X + W * .39 + 20, 262, '0', 22, RED)]
save('7-zoom.svg', 720, 330, b, 'A strip for the hour; one minute of it is drawn as long as the whole hour, and one second of that minute again; a pin stands in the second')

# ---- 2: the kitchen
b = ['<rect width="720" height="400" fill="#e9dcc3"/>', '<rect y="346" width="720" height="54" fill="#b9a383"/>']
for k in range(64):
    x, y = 40 + (k * 71 + 13) % 436, 30 + (k * 29) % 124
    b += [f'<rect x="{x+3}" y="{y-2}" width="17" height="10" fill="{PAPER}" stroke="{GREY}" stroke-width=".8" transform="rotate({(k*7)%17-8} {x} {y})"/>', f'<circle cx="{x}" cy="{y}" r="2.8" fill="{[RED, VIOLET, GOLD][k%3]}"/>']
b += [f'<rect x="560" y="236" width="128" height="122" fill="#4d5159" stroke="{INK}" stroke-width="2"/><path d="M660 236 V0 H686 V236" fill="#4d5159" stroke="{INK}" stroke-width="2"/><rect x="582" y="276" width="70" height="44" rx="4" fill="#2b2d31"/><path d="M596 316 q-4 -18 8 -26 q0 10 8 12 q0 -14 12 -20 q-2 14 8 18 q6 6 2 16 Z" fill="#f08a3c"/>']
b += [f'<path d="M574 234 C560 176 586 160 608 160 C630 160 656 176 642 234 Z" fill="{COPPER}" stroke="{INK}" stroke-width="2"/><path d="M578 200 C556 196 556 178 546 172" fill="none" stroke="{COPPER}" stroke-width="10"/><path d="M582 168 C580 128 636 128 634 168" fill="none" stroke="{INK}" stroke-width="5"/><circle cx="608" cy="156" r="5" fill="{INK}"/>']
b += [f'<path d="M608 151 C540 96 330 190 {60+440*.32:.1f} 262" fill="none" stroke="{INK}" stroke-width="1.1"/>']
b += [person('oliver', 292, 356, 1.22, -1, 30), person('alice', 374, 356, 1.22, -1, 52), bodmur(456, 356, 1.16, -1, -40)]
b += [f'<rect x="24" y="300" width="508" height="14" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><path d="M44 314 V384 M512 314 V384" stroke="{WOOD}" stroke-width="13"/>', f'<rect x="60" y="291" width="440" height="9" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>']
b += [text(46, 298, '8', 19), text(514, 298, '9', 19), lying(60 + 440 * 5 / 60, 60 + 440 * 25 / 60, 293), f'<path d="M{60+440*.32:.1f} 254 V292" stroke="{RED}" stroke-width="3"/>', pin(60 + 440 * 23 / 60 + 26, 291), pin(60 + 440 * .7, 291, GOLD)]
save('7-kitchen.svg', 720, 400, b, 'A kitchen with a copper kettle and a wall full of pins; on the long table lies a strip from eight to nine, and a black cat lies on a third of it')

# ---- 3: the keys on the strip
b = ['<rect width="720" height="352" fill="#faf8f3"/>']
X, W, Y, H = 36, 648, 60, 56


def keys(x, w, y, h, lo, hi, first, last, small):
    """The stretches of the keys first to last, on a strip that shows the part lo to hi of the hour."""
    r = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ece8df"/>']
    for n in range(first, last + 1):
        a, c = max(lo, 1 - 1 / n), min(hi, 1 - 1 / (n + 1))
        if c <= a: continue
        xa, xc = x + w * (a - lo) / (hi - lo), x + w * (c - lo) / (hi - lo)
        r += [f'<rect x="{xa:.2f}" y="{y}" width="{xc-xa:.2f}" height="{h}" fill="{"#e0762e" if n == 12 else VIOLET if n % 2 else LIGHT}"/>']
        if xc - xa > small: r += [text(xa + (xc - xa) * (.8 if n == 12 else .5), y + h / 2 + 7, n, 20 if xc - xa > 28 else 13, '#fff' if n % 2 or n == 12 else INK)]
    return r + [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="2"/>']


b += keys(X, W, Y, H, 0, 1, 1, 90, 14)
b += [text(X + W * p, Y - 12, s, 15, INK, a) for p, s, a in ((0, '8.00', 'start'), (.5, '8.30', 'middle'), (2 / 3, '8.40', 'middle'), (.75, '8.45', 'middle'), (1, '9.00', 'end'))]
lo, hi, Y2 = 54 / 60, 57 / 60, 226
b += [f'<path d="M{X+W*lo:.1f} {Y+H} L{X} {Y2} H{X+W} L{X+W*hi:.1f} {Y+H} Z" fill="{LIGHT}" opacity=".35"/>'] + keys(X, W, Y2, H, lo, hi, 9, 21, 16)
u = X + W * ((55 + 14 / 60) / 60 - lo) / (hi - lo)
b += [f'<path d="M{u:.1f} {Y2-34} V{Y2+H+8}" stroke="{INK}" stroke-width="4"/><circle cx="{u:.1f}" cy="{Y2-38}" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>']
b += [text(X + W * p, Y2 + H + 26, s, 15, INK, a) for p, s, a in ((0, '8.54', 'start'), (1 / 3, '8.55', 'middle'), (2 / 3, '8.56', 'middle'), (1, '8.57', 'end'))]
save('7-keys.svg', 720, 352, b, 'The strip of the hour is cut into stretches for the keys 1, 2, 3 and so on; three minutes near the end are drawn larger, and a needle stands in the stretch of key 12')

# ---- the still picture of the play
b = ['<rect width="640" height="250" fill="#faf8f3"/>']
b += [f'<rect x="{40+560*k/12:.1f}" y="110" width="{560/12:.1f}" height="44" fill="{VIOLET if k in (1, 2, 8) else PAPER}" stroke="{INK}" stroke-width="1.4"/>' for k in range(12)]
b += [f'<circle cx="{40+560*((k*.6180339+.21)%1):.1f}" cy="{168+(k%4)*8}" r="3" fill="{RED}"/>' for k in range(70)]
b += [text(40, 100, '8', 20), text(600, 100, '9', 20), text(320, 70, '3/12 = 1/4', 28, VIOLET)]
save('play-still.svg', 640, 250, b, 'A strip with twelve parts, three of them violet, and red dots below it where the kettle sang')
