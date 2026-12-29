"""The pictures of P1 2.1: the lamp on the steps, the seventy-two cards, the two ways, and the play."""
import math

from kit import GOLD, GREEN, INK, RED, SKIN, SOFT, WOOD, arrow, cat, person, save, text
from sums import CABS

GREY, LAMP, FOG = '#8b8f98', '#f5cf5b', '#d9dbe0'
YELLOW, TOWN = '#f2c230', '#5b86b8'


def fog(x, y, w, h, o=.8):
    return ''.join(f'<ellipse cx="{x+u*w:.1f}" cy="{y+v*h:.1f}" rx="{r*w:.1f}" ry="{.32*h:.1f}" fill="{FOG}" opacity="{o}"/>'
                   for u, v, r in ((.12, .5, .2), (.36, .32, .24), (.62, .6, .28), (.88, .4, .2), (.3, .75, .3), (.75, .8, .3)))


def cab(x, y, s=1.0, c=YELLOW, lamp='round'):
    """A cab with pedals, a bell and one lamp in front; the wheels stand on (x, y)."""
    w = ''.join(f'<circle cx="{u}" cy="-20" r="20" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="{u}" cy="-20" r="4" fill="{INK}"/>'
                + ''.join(f'<path d="M{u-a} {-20-b} L{u+a} {-20+b}" stroke="{INK}" stroke-width="1.2"/>' for a, b in ((19, 0), (0, 19), (13, 13), (13, -13))) for u in (-48, 48))
    head = f'<circle cx="82" cy="-52" r="10" fill="{LAMP}" stroke="{INK}" stroke-width="2.4"/>' if lamp == 'round' else f'<rect x="72" y="-62" width="20" height="20" fill="{LAMP}" stroke="{INK}" stroke-width="2.4"/>'
    return (f'<g transform="translate({x} {y}) scale({s})">{w}<path d="M-72 -34 V-112 Q-72 -122 -62 -122 H14 Q24 -122 28 -112 L44 -72 H66 Q74 -72 74 -62 V-34 Z" fill="{c}" stroke="{INK}" stroke-width="2.6"/>'
            f'<path d="M-60 -76 V-108 H-24 V-76 Z M-14 -76 V-108 H14 L27 -76 Z" fill="#eef3f5" stroke="{INK}" stroke-width="1.8"/><path d="M-18 -34 V-122" stroke="{INK}" stroke-width="1.4"/>'
            f'<circle cx="0" cy="-18" r="9" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M-10 -8 L10 -28 M-16 -8 H-6 M4 -28 H16" stroke="{INK}" stroke-width="2.6"/>'
            f'<path d="M48 -74 a8 8 0 0 1 16 0 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>{head}</g>')


def corlod(x, y, s=1.0, look=1, arm=None):
    return person(('sorrel', dict(coat='#b3563c', hair='#6a4a2c')), x, y, s, look, arm) + f'<path d="M-14 -88 Q0 -78 13 -88 L14 -78 Q0 -70 -4 -72 L-8 -40 H-18 L-14 -76 Z" fill="{YELLOW}" stroke="{INK}" stroke-width="1.4" transform="translate({x} {y}) scale({s*look} {s})"/>'


def bodmur(x, y, s=1.0, look=1, arm=-60):
    """The keeper of the hotel: tall, thin and sad, in a dark green tail coat, with his hair combed flat."""
    a = math.radians(arm); ax, ay, k = 5 + 46 * math.cos(a), -128 - 46 * math.sin(a), '#24483c'
    return (f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-5 -52 V-3 H2 M5 -52 V-3 H12" fill="none" stroke="#26262b" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M-8 -134 H7 L9 -62 H2 L-6 -34 L-15 -36 L-11 -70 Z" fill="{k}" stroke="{k}" stroke-width="5" stroke-linejoin="round"/><path d="M4 -136 H9 L7 -108 Z" fill="#fff"/><path d="M4 -133 l7 5 v-6 l-7 4 Z" fill="{RED}"/>'
            f'<line x1="3" y1="-128" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#fff" stroke-width="10" stroke-linecap="round"/><line x1="3" y1="-128" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{k}" stroke-width="7.4" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.6" fill="{SKIN}"/>'
            f'<ellipse cy="-156" rx="12.5" ry="18" fill="{SKIN}"/><path d="M-13 -150 C-16 -180 10 -182 12 -164 C4 -168 -4 -168 -8 -162 C-9 -156 -10 -152 -13 -150 Z" fill="#26211f"/>'
            f'<circle cx="3" cy="-156" r="1.6" fill="{INK}"/><circle cx="9" cy="-156" r="1.6" fill="{INK}"/><path d="M0 -161 l5 -2 M8 -163 l4 2 M3 -145 q4 -4 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/></g>')


def card(x, y, c, w=30, h=36, up=True, gone=False):
    """One card of the register; a turned card shows its grey back."""
    k, lamp, _ = c
    if not up:
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{FOG}" stroke="{GREY}" stroke-width="1" opacity="{.45 if gone else 1}"/>'
    f = YELLOW if k == 'yellow' else TOWN
    m = f'<circle cx="{x+w/2}" cy="{y+h/2}" r="{w*.24:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.4"/>' if lamp == 'round' else f'<rect x="{x+w*.28:.1f}" y="{y+h/2-w*.22:.1f}" width="{w*.44:.1f}" height="{w*.44:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{f}" stroke="{INK}" stroke-width="1.4"/>{m}'


def wall(x, y, keep, w=30, h=36, gap=5, cols=18):
    """All cards in rows, yellow ones first."""
    return [card(x + (i % cols) * (w + gap), y + (i // cols) * (h + gap), c, w, h, keep(c)) for i, c in enumerate(CABS)]


if __name__ == '__main__':
    # ---- 1: the lamp on the steps
    b = ['<rect width="720" height="370" fill="#e6e9ea"/>', f'<rect x="0" y="20" width="200" height="270" fill="#efe6d2" stroke="{INK}" stroke-width="2"/>', f'<rect x="30" y="112" width="76" height="178" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', f'<circle cx="94" cy="206" r="4" fill="{GOLD}"/>',
         f'<rect x="8" y="44" width="184" height="38" rx="3" fill="#fff" stroke="{WOOD}" stroke-width="4"/>', text(100, 69, 'Welcome, probably.', 17, INK)]
    b += [fog(330, 20, 400, 130, .9), '<rect y="290" width="720" height="80" fill="#c9c3b4"/>', f'<path d="M0 290 H720" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<g transform="rotate(7 262 300)"><rect x="253" y="92" width="18" height="212" fill="{GREEN}" stroke="{INK}" stroke-width="2"/><path d="M262 92 V74 H238" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="262" cy="236" r="7.5" fill="none" stroke="#e9f2e6" stroke-width="3.4"/></g>']
    b += [f'<circle cx="402" cy="126" r="58" fill="{GREEN}" stroke="{INK}" stroke-width="2.4"/><circle cx="402" cy="126" r="33" fill="none" stroke="#e9f2e6" stroke-width="9"/>', f'<path d="M279 236 L352 160" stroke="{INK}" stroke-width="1.6" stroke-dasharray="5 5"/>']
    b += [f'<path d="M{x} {y} l{p} {-q} l{q} {p} Z" fill="#fff6d2" stroke="{INK}" stroke-width="1.4"/>' for x, y, p, q in ((286, 322, 9, 15), (312, 334, 14, 8), (336, 318, 7, 12), (300, 352, 12, 12), (352, 344, 6, 9))]
    b += [f'<path d="M226 344 l8 -26 h22 l10 26 Z" fill="none" stroke="{INK}" stroke-width="3"/>']
    b += [bodmur(150, 354, .98, 1, 6), cab(598, 330, 1.12), corlod(440, 356, 1.12, -1), cat(376, 362, .62)]
    save('1-lamp.svg', 720, 370, b, 'The broken lamp lies before the hotel, in the green paint of the post there is a round mark, and a yellow cab stands beside it')

    # ---- 2: the cards, and two strips
    b = ['<rect width="720" height="368" fill="#efe9dc"/>', *wall(47, 18, lambda c: c[1] == 'round')]
    X, W = 90, 540
    for y, f in ((204, .5), (290, 1)):
        b += [f'<rect x="{X}" y="{y}" width="{W}" height="36" fill="{FOG}" stroke="{INK}" stroke-width="1.4"/>',
              f'<rect x="{X}" y="{y}" width="{W*f/4}" height="36" fill="{YELLOW}" stroke="{INK}" stroke-width="1.6"/><rect x="{X+W*f/4}" y="{y}" width="{W*f*3/4}" height="36" fill="{TOWN}" stroke="{INK}" stroke-width="1.6"/>']
    b += [text(X + W / 16, 228, '9/72', 16, INK), text(X + W * 5 / 16, 228, '27/72', 16, '#fff'), text(X + W / 8, 314, '1/4', 18, INK), text(X + W * 5 / 8, 314, '3/4', 18, '#fff')]
    b += [f'<path d="M{X+W/8} 242 L{X+W/4} 288 M{X+W/2} 242 L{X+W} 288" stroke="{RED}" stroke-width="2" stroke-dasharray="6 5"/>', f'<path d="M{X} 334 v8 H{X+W} v-8" fill="none" stroke="{INK}" stroke-width="1.6"/>', text(X + W / 2, 361, '1', 18, INK)]
    save('1-cards.svg', 720, 368, b, 'Seventy-two cards, half of them turned; nine yellow and twenty-seven blue are left and are stretched until they fill the whole strip')

    # ---- 3: two ways to the same thirty cards
    def small(x, y, keep):
        return [f'<rect x="{x-7}" y="{y-7}" width="172" height="104" rx="5" fill="#fff" stroke="{WOOD}" stroke-width="3"/>', *wall(x, y, keep, 11, 12, 2.2, 12)]
    rnd, out = (lambda c: c[1] == 'round'), (lambda c: c[2] == 'out')
    b = ['<rect width="720" height="352" fill="#faf8f3"/>', *small(24, 128, lambda c: True), *small(282, 30, rnd), *small(282, 220, out), *small(540, 128, lambda c: rnd(c) and out(c))]
    b += [text(103, 246, '24/72 = 1/3', 17, INK), text(361, 148, '9/36 = 1/4', 17, INK), text(361, 338, '20/60 = 1/3', 17, INK), text(619, 246, '5/30 = 1/6', 17, RED)]
    b += [arrow(196, 150, 268, 98, INK), arrow(196, 198, 268, 252, INK), arrow(454, 98, 526, 150, INK), arrow(454, 252, 526, 198, INK)]
    def ring(x, y):
        return f'<circle cx="{x}" cy="{y}" r="9" fill="{LAMP}" stroke="{INK}" stroke-width="2.2"/>'
    def shed(x, y):
        return f'<path d="M{x-14} {y+10} V{y-4} L{x} {y-14} L{x+14} {y-4} V{y+10} Z" fill="{SOFT}" stroke="{INK}" stroke-width="2.2"/><rect x="{x-5}" y="{y-1}" width="10" height="11" fill="{WOOD}"/>'
    b += [ring(222, 102), shed(222, 250), shed(500, 98), ring(500, 254)]
    save('1-ways.svg', 720, 352, b, 'From seventy-two cards one way goes over thirty-six, the other over sixty, and both end at the same thirty cards')

    # ---- the still picture of the play
    b = ['<rect width="640" height="290" fill="#efe9dc"/>', *wall(8, 14, lambda c: rnd(c) and out(c))]
    b += [f'<rect x="90" y="196" width="460" height="32" fill="{TOWN}" stroke="{INK}" stroke-width="1.8"/><rect x="90" y="196" width="{460/6:.1f}" height="32" fill="{YELLOW}" stroke="{INK}" stroke-width="1.8"/>', text(128, 218, '1/6', 17, INK)]
    b += [f'<path d="M320 186 V238" stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 5"/>', text(320, 258, '1/2', 16, RED), ring(46, 212), shed(594, 214)]
    save('play-still.svg', 640, 290, b, 'The wall with the cards, most of them turned, and below it a strip with one sixth in yellow')
