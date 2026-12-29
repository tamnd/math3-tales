"""The pictures of D1 4.3: a counter, a stamp with ten spots, nine days of letters and eighteen tiles."""
from math import hypot

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, cat, line, person, save, text

OAK, DARK, WALL = '#c49a6a', '#3a2c20', '#efe4cc'


def gurrisk(x, y, s=1.0, look=1, arm=-40):
    """The postmaster: small, in a grey coat and a flat cap."""
    return person(('officer', dict(h=112, coat='#7b7f77', hair='#d5d2ca', legs='#4a4a45')), x, y, s, look, arm)


def walnut(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse rx="10" ry="8.5" fill="#b8834a" stroke="#6d4a26" stroke-width="1.4"/>'
            '<path d="M0 -8.5 C3 -4 -3 0 0 8.5 M-6 -4 q3 3 0 7 M6 -4 q-3 3 0 7" fill="none" stroke="#6d4a26" stroke-width="1.2"/></g>')


def fisher(x, y, s=1.0, look=1, c='#c9962c'):
    """A fisherman in oilskins with a wide hat."""
    hat = f'<path d="M-19 -122 C-22 -152 16 -152 17 -123 L27 -118 C10 -121 -14 -120 -30 -112 Z" fill="{c}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>'
    return person(('edmund', dict(h=134, coat=c, hair='#8d8a86')), x, y, s, look) + f'<g transform="translate({x} {y}) scale({s*look} {s})">{hat}</g>'


def baker(x, y, s=1.0, look=1, arm=None):
    """The baker: a white coat and a soft white hat."""
    hat = f'<path d="M-15 -120 C-30 -128 -22 -146 -8 -142 C-2 -154 14 -150 14 -140 C26 -140 26 -124 14 -120 Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M-15 -120 H14" stroke="{INK}" stroke-width="3"/>'
    return person(('edmund', dict(h=130, coat='#f3ecd9', hair='#5a4632')), x, y, s, look, arm) + f'<g transform="translate({x} {y}) scale({s*look} {s})">{hat}</g>'


def barrel(x, y):
    g = f'<path d="M{x-24} {y} C{x-34} {y-24} {x-34} {y-48} {x-24} {y-72} H{x+24} C{x+34} {y-48} {x+34} {y-24} {x+24} {y} Z" fill="#9a6b3c" stroke="{INK}" stroke-width="1.8"/>'
    return g + ''.join(f'<path d="M{x-29} {y-d} H{x+29}" stroke="#5d5a55" stroke-width="5"/>' for d in (17, 55))


def spots(x, y, k):
    """The ten rust spots on a stamp of 30 millimetres, k pixels for each millimetre."""
    return ''.join(f'<circle cx="{x+a*k:.1f}" cy="{y+b*k:.1f}" r="{.62*k:.1f}" fill="#b4531f" stroke="#7c3512" stroke-width="1.5"/>' for a, b in SPOTS)


def stamp(x, y, k):
    """The stamp with the mayor from behind; (x, y) is the corner of the picture without the teeth."""
    w, r = 30*k, k*.72
    n = 12; d = (w+2*k)/n
    holes = ''.join(f'<circle cx="{u:.1f}" cy="{v:.1f}" r="{r:.1f}" fill="{WALL}"/>' for i in range(n+1) for u, v in ((x-k+i*d, y-k), (x-k+i*d, y+w+k), (x-k, y-k+i*d), (x+w+k, y-k+i*d)))
    g = f'<rect x="{x-k}" y="{y-k}" width="{w+2*k}" height="{w+2*k}" fill="#fffdf7" stroke="#d8ccb4"/>{holes}<rect x="{x}" y="{y}" width="{w}" height="{w}" fill="#cfe0d8"/>'
    g += f'<path d="M{x} {y+w*.74} C{x+w*.3} {y+w*.62} {x+w*.7} {y+w*.62} {x+w} {y+w*.74} V{y+w} H{x} Z" fill="#a9c39a"/><path d="M{x+w*.42} {y+w*.68} L{x+w*.24} {y+w} H{x+w*.76} L{x+w*.56} {y+w*.68} Z" fill="#e5d6b1"/>'
    m = f'<path d="M-9 -30 V-2 M9 -30 V-2" stroke="#3b3a36" stroke-width="10" stroke-linecap="round"/><path d="M-20 -98 H20 L30 -22 H2 L0 -56 L-2 -22 H-30 Z" fill="#4a5a78" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/><path d="M-20 -94 L-32 -54 M20 -94 L34 -56" stroke="#4a5a78" stroke-width="10" stroke-linecap="round"/><path d="M36 -56 L46 -2" stroke="#7a5830" stroke-width="4" stroke-linecap="round"/><circle cx="34" cy="-54" r="5" fill="#f0cba8"/>'
    m += '<path d="M-12 -108 C-15 -128 15 -128 12 -108 C8 -98 -8 -98 -12 -108 Z" fill="#b9b2a6"/><path d="M-13 -120 L-14 -152 H14 L13 -120 Z" fill="#2b2a2e"/><path d="M-22 -119 H22" stroke="#2b2a2e" stroke-width="6" stroke-linecap="round"/>'
    return g + f'<g transform="translate({x+w/2} {y+w*.88}) scale({w/215:.3f})" opacity=".75">{m}</g>'


def tile(x, y, n, s=1.0, c=PAPER):
    """A wooden tile with a number."""
    return f'<rect x="{x-20*s:.1f}" y="{y-20*s:.1f}" width="{40*s:.1f}" height="{40*s:.1f}" rx="6" fill="{c}" stroke="#7a5830" stroke-width="2.2"/>' + text(x, y+8*s, n, 24*s, INK)


def arch(x, y, w, h):
    """One hole; (x, y) is the middle of its floor."""
    a = w/2
    return f'<path d="M{x-a} {y} V{y-h+a} C{x-a} {y-h-a*.3} {x+a} {y-h-a*.3} {x+a} {y-h+a} V{y} Z" fill="{DARK}" stroke="#6d4f30" stroke-width="2.4"/>'


def whale(x, y, s=1.0):
    """The stuffed whale with its eyelashes and one seam."""
    g = f'<path d="M-120 6 C-118 -58 -40 -78 40 -58 C84 -48 104 -30 128 -38 C126 -62 144 -76 166 -78 C160 -60 158 -50 150 -42 C164 -40 176 -32 184 -18 C164 -14 146 -16 134 -22 C116 12 60 34 -20 34 C-80 34 -118 30 -120 6 Z" fill="#6f8aa3" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/><path d="M-116 12 C-80 26 -30 24 0 8 C-20 34 -100 40 -116 12 Z" fill="#dfe6ea"/>'
    g += f'<circle cx="-62" cy="-10" r="6" fill="{INK}"/><circle cx="-60" cy="-12" r="2" fill="#fff"/><path d="M-70 -15 l-8 -7 M-65 -18 l-4 -10 M-58 -18 l3 -10 M-53 -14 l8 -6" stroke="{INK}" stroke-width="2" stroke-linecap="round"/><path d="M20 -58 C26 -30 24 0 14 24" fill="none" stroke="#3f5468" stroke-width="2" stroke-dasharray="6 5"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


SPOTS = ((4, 5), (15.5, 3.5), (26, 6), (6, 16), (13, 13), (17.5, 17.5), (27, 15), (3.5, 27), (15, 26), (25, 25.5))
DAYS = (29, 37, 19, 40, 34, 15, 11, 23, 24)
LEFT = [sum(DAYS[:k]) % 9 for k in range(10)]
HOLES = {m: [x for x in (m*2**k for k in range(5)) if x < 19] for m in range(1, 18, 2)}

if __name__ == '__main__':
    # ---- 1: the counter
    b = ['<rect width="800" height="430" fill="#e6f1f5"/><rect width="330" height="372" fill="#d9c7a3"/><rect y="372" width="800" height="58" fill="#cdbb95"/><path d="M330 372 V250 H800 V372 Z" fill="#a9cfdd"/><path d="M330 250 C470 226 640 232 800 246 V262 H330 Z" fill="#bcd0a4"/>']
    b += [line(0, y, 330, y, '#c4ae85', 1.5) for y in range(46, 372, 46)] + [line(x+(23 if r % 2 else 0), r*46, x+(23 if r % 2 else 0), r*46+46, '#c4ae85', 1.5) for r in range(8) for x in range(50, 300, 92) if x+(23 if r % 2 else 0) < 330]
    b += [f'<path d="M34 372 V176 C34 116 150 116 150 176 V372 Z" fill="{DARK}"/>'] + [f'<path d="M{52+i*8} {372-i*24} H150 V{348-i*24} H{52+i*8} Z" fill="{("#8a6f4c", "#7a6142")[i % 2]}"/>' for i in range(7)]
    b += [person('abel', 200, 396, 1.12, 1, -48), '<path d="M172 398 V346 H226 V398 M172 346 V292" fill="none" stroke="#7a5830" stroke-width="6" stroke-linecap="round"/>']
    b += [person('alice', 262, 404, 1.2, 1, -8), person('oliver', 330, 404, 1.22, 1, 8), barrel(262, 416), barrel(388, 416), f'<rect x="222" y="334" width="208" height="13" rx="3" fill="#b98a55" stroke="{INK}" stroke-width="1.8"/>']
    b += [f'<path d="M262 332 L276 316 L290 332 Z" fill="#fffdf7" stroke="{INK}"/>'] + [walnut(366+i*22, 326, .9) for i in range(3)]
    b += [f'<rect x="292" y="352" width="66" height="40" rx="3" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/>', walnut(340, 372, .95), text(312, 381, '1', 27)]
    b += [person(('clara', dict(coat='#7a4a72')), 478, 410, 1.2, -1, -4), '<rect x="420" y="312" width="14" height="14" fill="#cfe0d8" stroke="#3b3a36"/>']
    b += [person(('oliver', dict(h=92, coat='#4d7c5a', hair='#2f2320')), 540, 412, 1.2, -1, -30), fisher(596, 408, 1.14, -1), fisher(654, 412, 1.1, -1, '#7a8a5a')]
    b += [person(('dealer', dict(coat='#5a4a6b', hair='#c9c4b8')), 738, 414, 1.16, -1, -12), f'<rect x="672" y="312" width="38" height="38" rx="3" fill="#d8b98a" stroke="{INK}" stroke-width="1.6"/><path d="M691 312 V350 M672 331 H710" stroke="{RED}" stroke-width="2.4"/>', cat(452, 420, .5, INK, 1)]
    save('3-counter.svg', 800, 430, b, 'A board across two barrels beside a dark door with a stair. Oliver and Alice sit behind it, and three walnuts lie on it. The professor sits in the shade. A woman with a small stamp, a boy, two fishermen and a man with a parcel stand in a queue')

    # ---- 2: the stamp, without and with the four strokes
    K = 10
    b = [f'<rect width="800" height="372" fill="{WALL}"/>', stamp(60, 36, K), spots(60, 36, K)]
    X = 440
    b += [stamp(X, 36, K), f'<rect x="{X+100}" y="136" width="100" height="100" fill="{GOLD}" opacity=".45"/>'] + [line(X+d, 36, X+d, 336, INK, 3) + line(X, 36+d, X+300, 36+d, INK, 3) for d in (100, 200)]
    (p, q), (r, s) = SPOTS[4], SPOTS[5]
    u, v = X+(p+r)/2*K, 36+(q+s)/2*K
    assert hypot(p-r, q-s) < 15
    b += [f'<circle cx="{u}" cy="{v}" r="75" fill="#fff" fill-opacity=".22" stroke="{BLUE}" stroke-width="6"/>', line(u-56, v+56, u-98, v+98, '#6d4f30', 13), spots(X, 36, K)]
    save('3-stamp.svg', 800, 372, b, 'Two large stamps with a man from behind and ten brown spots. On the right one four lines make nine squares. The middle square is yellow, and it has two spots. A round reading glass lies over them')

    # ---- 3: the tiles in their holes
    b = [f'<rect width="800" height="330" fill="{WALL}"/><rect x="14" y="14" width="772" height="302" rx="8" fill="{OAK}" stroke="#7a5830" stroke-width="3"/>']
    for i, (m, xs) in enumerate(HOLES.items()):
        x = 60+i*85
        b += [arch(x, 262, 66, 236)] + [tile(x, 238-k*44, n, .95, '#f3dfa6' if k == 0 else PAPER) for k, n in enumerate(xs)] + [f'<circle cx="{x}" cy="289" r="16" fill="{GOLD}" stroke="#7a5830" stroke-width="1.5"/>', text(x, 296, m, 20)]
    save('3-tiles.svg', 800, 330, b, 'Nine holes in the oak with the odd numbers 1 to 17. In the hole 1 stand the tiles 1, 2, 4, 8 and 16, in the hole 3 the tiles 3, 6 and 12, then 5 and 10, 7 and 14, 9 and 18, and the tiles 11, 13, 15 and 17 are alone')

    # ---- 4: nine days of letters
    b = [f'<rect width="800" height="330" fill="{PAPER}"/>', line(30, 176, 776, 176, INK, 2.5)]
    at = [48+i*78 for i in range(10)]
    b += [f'<rect x="{at[2]}" y="112" width="{at[6]-at[2]}" height="62" fill="{GOLD}" opacity=".35"/>']
    for i, d in enumerate(DAYS):
        x = (at[i]+at[i+1])/2; hot = 2 <= i < 6
        b += [f'<path d="M{x-24} 124 H{x+24} V160 H{x-24} Z M{x-24} 124 L{x} 146 L{x+24} 124" fill="#fffdf7" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>', text(x, 108, d, 26, RED if hot else INK)]
    for i, k in enumerate(LEFT):
        hot = i in (2, 6)
        b += [line(at[i], 170, at[i], 184, INK, 2.5)] + [f'<rect x="{at[i]-13}" y="{304-(j+1)*10}" width="26" height="7" rx="1.5" fill="{RED if hot else "#b9c4cc"}"/>' for j in range(k)] + [text(at[i], 212, k, 27, RED if hot else INK)]
    b += [line(30, 306, 776, 306, '#8a6436', 4), f'<path d="M{at[2]} 78 V64 H{at[6]} V78" fill="none" stroke="{RED}" stroke-width="2.5"/>', text((at[2]+at[6])/2, 50, '108 = 12 · 9', 28, RED)]
    save('3-letters.svg', 800, 330, b, 'Nine letters in a row with the numbers 29, 37, 19, 40, 34, 15, 11, 23 and 24. Below them, between the days, stand the numbers 0, 2, 3, 4, 8, 6, 3, 5, 1 and 7. The two threes are red, and the four days between them make 108, which is 12 times 9')

    # ---- the play, before it starts
    b = [f'<rect width="418" height="290" fill="{WALL}"/>', whale(180, 92, .95)]
    take = (6, 7, 9, 10, 11, 13)
    b += [tile(47+(n-1) % 9*40.5, 180+(n-1)//9*58, n, .86, '#f3dfa6' if n in take else PAPER) for n in range(1, 19)]
    b += [line(20, 272, 398, 272, '#8a6436', 5)] + [f'<rect x="{34+i*36}" y="258" width="26" height="8" rx="3" fill="{GREEN if i < len(take) else "#d8ccb4"}"/>' for i in range(10)]
    save('play-still.svg', 418, 290, b, 'A stuffed whale with eyelashes. Below it lie eighteen wooden tiles with the numbers 1 to 18. Six of them are yellow')
