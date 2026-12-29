"""The pictures of P1 4.2: thirty-six evenings and a wedge, the stretches of the long wall, the mole at eight o'clock, and the play."""
from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text
from sums import HALVES, STRETCHES, beyond, share

GREY, LAMP, WALL, GREEN = '#8b8f98', '#f5cf5b', '#e3dfe6', '#3f6b57'
BOLD = ' font-weight="700"'


def edmund(x, y, s=1.0, look=1, arm=None):
    """Edmund of the Branch for Perhaps, in his grey coat."""
    return person(('edmund', dict(coat=GREY)), x, y, s, look, arm) + (
        f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M0 -82 L12 -82 L15 -19.2 L-4 -19.2 Z" fill="{GREY}"/><path d="M4 -92 V-20" stroke="{INK}" stroke-width="1.4"/>'
        + ''.join(f'<circle cx="8" cy="{v}" r="1.8" fill="{PAPER}"/>' for v in (-82, -66, -50)) + '</g>')


def customer(x, y, s=1.0, look=1, arm=None):
    """The lady with the string bag: small and upright, white hair, a green hat."""
    return person(('clara', dict(h=112, coat=GREEN, hair='#e9e6de')), x, y, s, look, arm) + (
        f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M0 -62 L12 -62 L15 -16.7 L-5 -16.7 Z" fill="{GREEN}"/><path d="M-15 -103 C-16 -122 13 -123 14 -103 Z" fill="#2f5a3a" stroke="{INK}" stroke-width="1.4"/>'
        f'<path d="M-22 -102 H21" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><path d="M-4 -118 q-12 -10 -14 -2 q4 6 14 4" fill="{RED}"/></g>')


def bag(x, y, s=1.0):
    """A string bag that hangs from (x, y)."""
    b = f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 C-4 10 -12 12 -12 24 C-12 44 12 44 12 24 C12 12 4 10 0 0" fill="{PAPER}" stroke="{WOOD}" stroke-width="2"/>'
    return b + ''.join(f'<path d="M{-11+u} 20 L{-3+u} 38 M{11-u} 20 L{3-u} 38" stroke="{WOOD}" stroke-width="1.2"/>' for u in (0, 7)) + '</g>'


def hand(x, y, s=1.0):
    """A finger from below, with its tip at (x, y)."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-6 8 C-6 -3 6 -3 6 8 V30 H-6 Z" fill="#f0cba8" stroke="{INK}" stroke-width="1.8"/><path d="M-13 30 H13 V46 H-13 Z" fill="{SOFT}" stroke="{INK}" stroke-width="1.8"/></g>'


def fog(x, y, w, h, c='#d9dbe0', o=.8):
    return ''.join(f'<ellipse cx="{x+u*w:.1f}" cy="{y+v*h:.1f}" rx="{r*w:.1f}" ry="{.32*h:.1f}" fill="{c}" opacity="{o}"/>' for u, v, r in ((.12, .5, .2), (.36, .32, .24), (.62, .6, .28), (.88, .4, .2), (.3, .75, .3), (.75, .8, .3)))


if __name__ == '__main__':
    # ---- 1: the heaps on the rod, and the wedge under them
    def X(t): return 190 + 120 * t
    b = [f'<rect width="720" height="470" fill="{WALL}"/>', '<rect y="430" width="720" height="40" fill="#b8a98f"/>']
    y = 208
    b += [line(X(0) - 20, y, X(3) + 20, y, INK, 10), line(X(0) - 20, y, X(3) + 20, y, WOOD, 6.4)]
    for i, n in enumerate(HALVES):
        for k in range(n):
            u, v = X(i / 2) + (14 if k % 2 == 0 and k < n - 1 else 30 if k == n - 1 else 46), y - 13 - 23 * (k // 2)
            b += [f'<circle cx="{u:.1f}" cy="{v}" r="8.4" fill="none" stroke="{INK}" stroke-width="6.4"/><circle cx="{u:.1f}" cy="{v}" r="8.4" fill="none" stroke="{GOLD}" stroke-width="3.6"/>']
        b += [text(X(i / 2) + 30, y - 34 - 23 * ((n - 1) // 2), n, 18, BLUE, extra=BOLD)]
    b += [line(X(k / 2), y - 5, X(k / 2), y + 5, PAPER, 2) for k in range(7)] + [text(X(k), y + 28, f'{6+k}.00', 17, INK) for k in (0, 1, 3)] + [hand(X(2), y + 7, .9), text(X(2) + 38, y + 40, '8.00', 20, RED, extra=BOLD)]
    y = 372
    b += [f'<path d="M{X(0)} {y} L{X(3)} {y} V{y-84} Z" fill="{WOOD}" stroke="{INK}" stroke-width="2.8" stroke-linejoin="round"/>', *(f'<path d="M{X(a)} {y-9-28*a+d} L{X(3)-2} {y-30-28*2+d+14}" stroke="#8d6a40" stroke-width="1.4"/>' for a, d in ((1.2, 14), (1.8, 26)))]
    b += [hand(X(2), y + 3, .9), *(line(X(k), y, X(k), y + 8, INK, 2) for k in range(4)), *(text(X(k), y + 28, k, 17, INK) for k in (0, 1, 3)), text(X(2) + 30, y + 36, '2', 24, RED, extra=BOLD)]
    b += [edmund(76, 432, 1.2, 1, 12), person('alice', 640, 432, 1.15, -1, 40), person('oliver', 690, 434, 1.1, -1), cat(130, 432, .7)]
    save('2-wedge.svg', 720, 470, b, 'Above, thirty-six rings stand in heaps of 1, 3, 5, 7, 9 and 11 on a rod from six to nine and balance at eight o clock; below, a wooden wedge of the same slope, three hands long, balances at two hands')

    # ---- 2: the stretches all pull the same
    b = ['<rect width="720" height="380" fill="#faf8f3"/>', line(30, 262, 690, 262, INK, 2.4)]
    for i, (lo, hi) in enumerate(STRETCHES):
        x, h, dots = 40 + 160 * i, 118 * share(lo, hi), round(400 * (beyond(lo) - beyond(hi)))
        b += [f'<rect x="{x}" y="{262-h:.1f}" width="146" height="{h:.1f}" fill="#f3dfa0" stroke="{INK}" stroke-width="2"/>', text(x + 73, 262 - h - 12, '1¼' if i == 0 else '1½', 24, RED, extra=BOLD)]
        b += [f'<circle cx="{x+12+(k%14)*9.4:.1f}" cy="{252-9.2*(k//14):.1f}" r="2.8" fill="{INK}"/>' for k in range(dots)]
        b += [line(x, 262, x, 270, INK, 2), text(x, 292, f'{lo}', 17, INK)] + ([text(x + 146 + 14, 292, f'{hi}', 17, INK)] if i == 3 else [])
        b += [text(x + 73, 330, '1 : ' + str(round(1 / (beyond(lo) - beyond(hi)))), 19, BLUE)]
    b += [text(690, 210, '...', 30, INK, 'end')]
    save('2-stretches.svg', 720, 360, b, 'Four boxes for the stretches from 1 to 10 ropes, 10 to 100, 100 to 1000 and 1000 to 10000; the dots for the evenings become ten times fewer from box to box, but the boxes stay equally high at about one and a half coins')

    # ---- 3: the mole in the evening
    b = ['<rect width="720" height="420" fill="#5c6a78"/>', '<rect y="330" width="720" height="90" fill="#46545f"/>', f'<rect x="0" y="130" width="720" height="150" fill="#8c8f93" stroke="{INK}" stroke-width="2.4"/>']
    b += [line(0, v, 720, v, '#777b80', 1.5) for v in (168, 206, 244)] + [line(u + (30 if k % 2 else 0), 130 + 38 * k, u + (30 if k % 2 else 0), 168 + 38 * k if k < 3 else 280, '#777b80', 1.5) for k in range(4) for u in range(20, 720, 62)]
    b += [f'<path d="M0 280 H720 V332 H0 Z" fill="#a29a8c" stroke="{INK}" stroke-width="2"/>', f'<ellipse cx="540" cy="200" rx="48" ry="40" fill="{LAMP}" opacity=".5"/><ellipse cx="540" cy="200" rx="32" ry="28" fill="#fff3b8"/>', f'<path d="M302 356 L510 178 L562 226 Z" fill="{LAMP}" opacity=".28"/>']
    b += [f'<path d="M300 420 V368" stroke="{INK}" stroke-width="8"/><circle cx="300" cy="356" r="15" fill="#fff3b8" stroke="{INK}" stroke-width="3"/><path d="M285 344 L300 330 L315 344 Z" fill="{INK}"/><path d="M300 330 V286" stroke="{PAPER}" stroke-width="2" stroke-dasharray="6 5"/>']
    b += [line(300, 118, 300, 130, PAPER, 3), line(420, 118, 420, 130, PAPER, 3), line(540, 118, 540, 130, PAPER, 3), line(180, 118, 180, 130, PAPER, 3), *(text(u, 108, s, 19, PAPER, extra=BOLD) for u, s in ((180, '1'), (300, '0'), (420, '1'), (540, '2')))]
    b += [person(('boris', dict(h=140, coat='#3d4a5c')), 540, 324, .86, -1), f'<path d="M566 324 V302 H590 V324 M562 302 H594" fill="none" stroke="{WOOD}" stroke-width="4"/>', edmund(120, 330, .92, 1, -10), person('oliver', 156, 330, .9, 1), person('alice', 200, 330, .9, 1, 30), person('abel', 78, 330, .9, 1)]
    b += [f'<path d="M352 330 V312 C350 302 390 302 388 312 V330 Z" fill="#4a4a55" stroke="{INK}" stroke-width="2"/>', customer(370, 318, .84, 1, -50), bag(394, 266, .8), fog(-60, 60, 260, 240, '#a7afb6', .42), fog(560, 70, 260, 240, '#a7afb6', .5)]
    save('2-mole.svg', 720, 420, b, 'Evening fog; a lamp on a post throws its spot on the long wall two ropes from the middle, the watchman stands in the light, and the lady with the green hat sits on a bollard while Edmund, Alice, Oliver and the professor look on')

    # ---- the play
    b = ['<rect width="640" height="270" fill="#faf8f3"/>', f'<path d="M50 150 H270 V84 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round" transform="rotate(5 160 150)"/>', hand(160, 156, .9), text(160, 232, '?', 28, RED, extra=BOLD)]
    b += [f'<rect x="330" y="50" width="310" height="26" fill="#8c8f93" stroke="{INK}" stroke-width="2"/>', f'<path d="M470 200 L560 76 L600 76 Z" fill="{LAMP}" opacity=".5"/><ellipse cx="580" cy="64" rx="24" ry="13" fill="#fff3b8" stroke="{INK}" stroke-width="1.4"/><circle cx="470" cy="200" r="15" fill="#fff3b8" stroke="{INK}" stroke-width="3"/>', line(470, 184, 470, 80, SOFT, 2, ' stroke-dasharray="6 5"')]
    save('play-still.svg', 640, 270, b, 'On the left a wooden wedge tips on a finger, on the right a lamp throws its light far along a wall')
