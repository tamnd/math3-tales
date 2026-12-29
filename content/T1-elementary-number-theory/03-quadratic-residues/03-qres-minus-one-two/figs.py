"""The pictures of T1 3.3: the map, the hall of 43, the strip of thirteen and the map in four colours."""

from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, line, person, save, text

HILL, HILL2, ROCK, ROCK2, DARK, FLOOR = '#7f9a76', '#8fa888', '#9a9084', '#857b70', '#3a3532', '#b8ac98'


def goat(x, y, s=1.0, look=1, c='#f4efe3', old=False):
    """A goat from the side, looking to the right; (x, y) is between its hooves."""
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-20 -22 V0 M-13 -22 V0 M12 -22 V0 M19 -22 V0" stroke="{INK}" stroke-width="5.4"/><path d="M-20 -22 V-3 M-13 -22 V-3 M12 -22 V-3 M19 -22 V-3" stroke="{c}" stroke-width="3.4"/>'
    g += f'<path d="M-24 -40 C-14 -46 8 -45 18 -42 L25 -58 L38 -52 L41 -46 L32 -43 C28 -32 26 -22 20 -19 C4 -15 -12 -16 -23 -20 C-29 -26 -28 -36 -24 -40 Z" fill="{c}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>'
    g += f'<path d="M26 -57 C24 -68 18 -72 12 -72 M30 -56 C29 -67 24 -74 19 -77" fill="none" stroke="#8c7a5c" stroke-width="3.4" stroke-linecap="round"/><path d="M24 -54 l-9 3 l7 4 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><path d="M-26 -38 l-7 -7 l8 2 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><circle cx="32" cy="-51" r="1.7" fill="{INK}"/>'
    return g+(f'<path d="M35 -45 L36 {-26 if old else -35} L31 -43 Z" fill="{"#d8d2c2" if old else c}" stroke="{INK}" stroke-width="1"/></g>')


def heads(*cs):
    return '<defs>'+''.join(f'<marker id="h{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{c}"/></marker>' for c in cs)+'</defs>'


def stone_gate(x, y, k, is_open=False, s=1.0, size=30):
    """A gate of grey stone with its number; (x, y) is the middle of its sill."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 V-62 C-30 -96 30 -96 30 -62 V0 Z" fill="{DARK if is_open else "#c9c2b4"}" stroke="{INK}" stroke-width="2"/>'
    if is_open: g += f'<path d="M-30 0 V-62 C-30 -80 -22 -87 -13 -87 L-17 5 Z" fill="#c9c2b4" stroke="{INK}" stroke-width="1.6"/><path d="M-18 6 l13 0 l-13 -8 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>'
    g += f'<circle cx="0" cy="-104" r="17" fill="{GOLD if is_open else PAPER}" stroke="{INK}" stroke-width="1.8"/></g>'
    return g+text(x, y-104*s+size*.34*s, k, size*.8*s, INK, 'middle', 'font-weight="700"')


def bell_sound(x, y, s=1.0, c='#c79a2b'):
    return f'<path d="M{x-14*s} {y-16*s} q{-10*s} {16*s} 0 {32*s} M{x+14*s} {y-16*s} q{10*s} {16*s} 0 {32*s} M{x-24*s} {y-24*s} q{-16*s} {24*s} 0 {48*s} M{x+24*s} {y-24*s} q{16*s} {24*s} 0 {48*s}" fill="none" stroke="{c}" stroke-width="{2.4*s}" stroke-linecap="round"/>'


def label(x, y, s, size=20, c=INK):
    return text(x, y, s, size, c, 'middle', 'font-weight="700"')


if __name__ == '__main__':
    # ---- the halls: place, back door to, side door to
    place = {17: (92, 200), 29: (214, 96), 43: (330, 300), 23: (366, 82), 37: (300, 190), 31: (520, 118), 19: (470, 346), 11: (470, 36), 13: (640, 60), 41: (654, 256)}
    back = {17: 29, 29: 23, 43: 19, 23: 11, 31: 13}
    side = {17: 43, 29: 37, 43: 41, 23: 31, 31: 41}
    size = {p: 21+p*.38 for p in place}

    def link(p, q, c, w):
        (x, y), (u, v) = place[p], place[q]
        d = ((u-x)**2+(v-y)**2)**.5
        a, e = size[p]+1, size[q]+1
        return f'<path d="M{x+(u-x)*a/d:.1f} {y+(v-y)*a/d:.1f} L{u-(u-x)*e/d:.1f} {v-(v-y)*e/d:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'

    skin = f'<path d="M26 60 C40 16 90 34 130 20 S260 8 330 14 S560 2 640 16 S742 30 734 90 S748 250 736 320 S690 396 600 386 S400 398 300 386 S110 400 60 380 S14 300 24 220 S14 110 26 60 Z" fill="#ead7b6" stroke="{WOOD}" stroke-width="3"/>'
    # ---- 1: the map
    b = [skin]
    b += [link(p, q, INK, 8) for p, q in back.items()]+[link(p, q, INK, 2.4) for p, q in side.items()]
    b += [f'<circle cx="{x}" cy="{y}" r="{size[p]:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'+label(x, y+9, p, 27) for p, (x, y) in place.items()]
    b += [goat(706, 246, .8, -1, old=True), line(60, 330, 104, 330, INK, 8), text(114, 337, 'p - 1', 20, INK, 'start'), line(60, 358, 104, 358, INK, 2.4), text(114, 365, '2', 20, INK, 'start')]
    save('1-map.svg', 760, 400, b, 'A map on a goatskin with ten circles, numbered 17, 29, 43, 23, 37, 31, 19, 11, 13 and 41; thick lines are back doors and thin lines are side doors; the short way goes from 17 over 43 to 41, and at 41 stands the oldest goat')

    # ---- 2: the hall of 43
    b = [f'<rect width="760" height="400" fill="{ROCK2}"/><path d="M0 0 H760 V50 C620 80 500 40 380 60 S140 40 0 66 Z" fill="{DARK}"/><path d="M0 306 H760 V400 H0 Z" fill="#a4988a"/>']
    b += [stone_gate(x, 308, k, False, 1.5) for x, k in ((74, 1), (196, 2), (564, 41), (686, 42))]
    b += [f'<path d="M318 366 l14 -34 l26 -12 l28 8 l22 38 Z" fill="#fff" stroke="{INK}" stroke-width="2"/>']
    b += [goat(300, 340, 1.0, -1, '#c9bda6'), goat(424, 336, 1.0, 1, '#efe6d3'), goat(324, 392, 1.2, 1), goat(432, 392, 1.15, -1, '#d9cdb6')]
    b += [person('alice', 146, 390, 1.1, 1, 40), person('alice', 612, 390, 1.1, 1, 40), bell_sound(214, 216, .8, RED), bell_sound(690, 216, .8, RED)]
    b += [label(262+i*24, 118-(i % 2)*14, k, 26-abs(i), BLUE) for i, k in enumerate(range(7, 19)) if i < 11]
    save('2-hall.svg', 760, 400, b, 'A round stone hall with a lump of salt and four goats in the middle; Alice stands once before gate 2 and once before gate 42, and both gates are shut; above them are the numbers she has called')

    # ---- 3: the strip of thirteen
    def cell(x, y, k, fill='#fffdf6', c=INK): return f'<rect x="{x}" y="{y}" width="48" height="44" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>'+label(x+24, y+31, k, 25, c)
    b = [heads(BLUE, RED)]
    b += [cell(80+50*(k-1), 40, k) for k in range(1, 7)]
    b += [line(380, 28, 380, 218, SOFT, 3)]
    for k in range(1, 7):
        b += [f'<path d="M{104+50*(k-1)} 86 L{104+50*(2*k-1)} 158" stroke="{BLUE}" stroke-width="2.2" marker-end="url(#h{BLUE[1:]})"/>']
    b += [cell(80+50*(k-1), 164, k, ('#cfe3c4' if k < 7 else '#f2cdb8') if k % 2 == 0 else '#efeae0', INK if k % 2 == 0 else '#b3ab9c') for k in range(1, 13)]
    b += [f'<path d="M{104+50*(k-1)} 210 C{104+50*(k-1)} {250+(k-7)*9} {104+50*(12-k)} {262-(k-7)*4} {104+50*(12-k)} 304" fill="none" stroke="{RED}" stroke-width="2.4" marker-end="url(#h{RED[1:]})"/>' for k in (8, 10, 12)]
    b += [cell(80+50*(k-1), 310, k, '#cfe3c4' if k % 2 == 0 else '#f2cdb8') for k in range(1, 7)]
    b += [label(48, 70, 'k', 24), label(44, 194, '2k', 24, BLUE), label(560, 342, '3', 40, RED)]
    save('3-strip.svg', 760, 376, b, 'Above are the numbers 1 to 6; arrows lead to 2, 4, 6, 8, 10 and 12 on a strip of 12; 8, 10 and 12 lie past the fold and are folded back to 5, 3 and 1; below, each of 1 to 6 is there once')

    # ---- 4: the map in four colours
    tint = {1: '#c79a2b', 3: '#9b9488', 5: '#7fb08a', 7: '#8fb0e6'}
    b = [skin]
    way = {(17, 29), (29, 23), (23, 31), (31, 41)}
    for net, good, w in ((back, (1, 5), 8), (side, (1, 7), 2.4)):
        for p, q in net.items():
            can = p % 8 in good
            b.append(link(p, q, RED if (p, q) in way else INK if can else '#c4b08e', max(w, 5) if (p, q) in way else w))
            if not can:
                (x, y), (u, v) = place[p], place[q]
                d = ((u-x)**2+(v-y)**2)**.5
                m, n = x+(u-x)*(size[p]+16)/d, y+(v-y)*(size[p]+16)/d
                b.append(f'<path d="M{m-9:.1f} {n-9:.1f} l18 18 M{m+9:.1f} {n-9:.1f} l-18 18" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/>')
    b += [f'<circle cx="{x}" cy="{y}" r="{size[p]:.1f}" fill="{tint[p % 8]}" stroke="{INK}" stroke-width="2.4"/>'+label(x, y+9, p, 27) for p, (x, y) in place.items()]
    b += [f'<circle cx="{58+i*52}" cy="354" r="17" fill="{c}" stroke="{INK}" stroke-width="1.8"/>'+label(58+i*52, 361, k, 20) for i, (k, c) in enumerate(tint.items())]
    b += [goat(706, 246, .8, -1, old=True)]
    save('4-colours.svg', 760, 400, b, 'The same map in four colours for the remainders 1, 3, 5 and 7 modulo 8; doors that never open have a cross; the red way goes from 17 over 29, 23 and 31 to 41')

    # ---- the still picture of the play
    b = [f'<circle cx="180" cy="62" r="42" fill="#ead7b6" stroke="{INK}" stroke-width="2.4"/>', label(180, 75, 19, 38), line(178.8, 118, 178.8, 196, RED, 2.4)]
    for k in range(1, 19):
        x = 19+(k-1)*18.8
        b += [f'<rect x="{x-8.6:.1f}" y="136" width="17.2" height="34" fill="{"#fffdf6" if k % 2 else "#cfe3c4" if k < 10 else "#f2cdb8"}" stroke="{INK}" stroke-width="1"/>', label(round(x, 1), 159, k, 14)]
    save('play-still.svg', 360, 210, b, 'A hall with the number 19, and below it a strip from 1 to 18; five even numbers lie past the fold')
