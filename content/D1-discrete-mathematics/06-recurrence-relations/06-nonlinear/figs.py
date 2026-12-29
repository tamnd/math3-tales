"""The pictures of D1 6.6: the folded rope, the square of twenty-five beams, and the walk that sings."""
from kit import GOLD, INK, RED, SKIN, WOOD, cat, line, person, save, text

OIL, HEMP, WALL, GRASS, EARTH, SKY, DARK, SLATE, OAK = '#d8b13c', '#b8955a', '#efe4cc', '#b9cc9c', '#8a6a4a', '#e6f1f5', '#4f3a27', '#8f9ba6', '#5f4326'
PLANK = {1: '#f0d9ae', 2: '#e2bf87', 4: '#cda468', 8: '#b48850', 16: '#97703f', 32: '#7f5c33'}
TUNE = (8, 4, 2, 1, 1, 16)


def saw(n):
    return [(n,)] + ([] if n == 1 else [a+b for a in saw(n//2) for b in saw(n//2)])


def beam(p, x, y, u, h):
    """The planks p, one after the other; u is the length of one step."""
    g = ''
    for k in p:
        g += f'<rect x="{x+.9:.1f}" y="{y}" width="{k*u-1.8:.1f}" height="{h}" rx="{min(3, h/6):.1f}" fill="{PLANK[k]}" stroke="{INK}" stroke-width="1.5"/>'
        x += k*u
    return g


def lommisk(x, y, s=1.0, look=1):
    """The head of the laundry. The basket hides her face."""
    g = person(('clara', dict(h=126, coat='#5f86a8', hair='#5a4632')), 0, 0, 1, 1, 6)
    pile = ''.join(f'<path d="M{16+i%2*3} {-92-i*13} q26 {-9-i%3*2} 56 0 q5 7 0 13 q-28 5 -56 0 q-5 -7 0 -13 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/>' for i, c in enumerate(('#fff', '#dfe9f0', '#fff', '#f3e3c4', '#fff', '#d9e4ec')))
    basket = f'<path d="M10 -96 H80 L72 -52 H18 Z" fill="#c9a06a" stroke="{INK}" stroke-width="2"/><path d="M12 -84 H78 M14 -72 H76 M16 -62 H74" stroke="#8a6436" stroke-width="2"/><path d="M8 -96 H82" stroke="#8a6436" stroke-width="6" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}{pile}{basket}<circle cx="42" cy="-72" r="5" fill="{SKIN}"/></g>'


def clerk(x, y, s=1.0, look=1):
    """The clerk who signs for the mayor, with a form."""
    return person(('edmund', dict(h=128, coat='#2b2a2e', hair='#b9a27a')), x, y, s, look, -10) + f'<g transform="translate({x} {y}) scale({s*look} {s})"><rect x="0" y="-84" width="13" height="66" fill="#2b2a2e"/><path d="M-13 -86 L12 -34" stroke="{GOLD}" stroke-width="4"/><rect x="38" y="-98" width="26" height="34" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.3" transform="rotate(8 50 -80)"/><path d="M43 -86 H59 M43 -79 H59" stroke="{INK}" stroke-width="1.4"/></g>'


def rabbit(x, y, s=1.0, c='#8a6a4c', look=1):
    """A sitting rabbit; (x, y) is the middle of its base."""
    g = f'<path d="M3 -33 C-2 -54 4 -60 7 -57 C11 -50 10 -40 9 -32 Z M10 -32 C10 -52 17 -58 20 -54 C22 -46 17 -36 15 -30 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><circle cx="-19" cy="-7" r="6.5" fill="#fff" stroke="{INK}" stroke-width="1"/>'
    g += f'<path d="M-17 0 C-24 -18 -10 -30 2 -25 C10 -18 13 -8 12 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><circle cx="11" cy="-26" r="10.5" fill="{c}" stroke="{INK}" stroke-width="1.2"/><path d="M4 0 h11 M-14 0 h13" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/><circle cx="14" cy="-28" r="1.8" fill="{INK}"/><circle cx="21" cy="-25" r="1.8" fill="#d98a8a"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


def brennisk(x, y, s=1.0, look=1, arm=None):
    """The bridge master in oilskins, with a rope as a belt, the hammer in it and the seal of the ropemaker at the end."""
    g = person(('clara', dict(h=112, coat=OIL, hair='#7b4b2a')), x, y, s, look, arm)
    hat = f'<path d="M-19 -100 C-22 -132 15 -130 16 -101 L25 -96 C10 -99 -14 -98 -27 -91 Z" fill="{OIL}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>'
    coat = f'<path d="M-2 -62 L13 -62 L16 -16 L-7 -16 Z" fill="{OIL}"/><path d="M3 -74 L4 -17" stroke="{INK}" stroke-width="1.1"/>'
    hammer = '<path d="M-10 -52 L-14 -24" stroke="#8a6a48" stroke-width="4" stroke-linecap="round"/><rect x="-18" y="-58" width="17" height="8" rx="2" fill="#6b7280"/>'
    belt = f'<path d="M-14 -44 H15 M9 -44 C12 -36 9 -32 12 -26" stroke="{HEMP}" stroke-width="5" fill="none"/><path d="M-14 -44 H15" stroke="#8a6a3c" stroke-width="5" stroke-dasharray="1.5 4"/><circle cx="12" cy="-22" r="6" fill="{RED}" stroke="{INK}"/>'
    front = person(('clara', dict(h=112, coat=OIL, hair='#7b4b2a')), 0, 0, 1, 1, arm)
    a = front[front.index('<line x1="7" y1="-70.0"'):front.index('<circle cx="0"')]
    return g + f'<g transform="translate({x} {y}) scale({s*look} {s})">{coat}{hammer}{belt}{a}{hat}</g>'


if __name__ == '__main__':
    # ---- 1: the folded rope, and the five patterns of four steps
    b = ['<rect width="800" height="470" fill="#fffdf7"/>', f'<rect y="238" width="800" height="14" fill="{GRASS}"/>']
    X, W, Y = 200, 400, 150
    b += [brennisk(124, 244, 1.3, 1, -4), person(('edmund', dict(coat='#4a5560')), 700, 244, 1.3, -1, -20)]
    b += [f'<path d="M{X+40} 240 L{X+56} {Y+24} L{X+72} 240 M{X+W-72} 240 L{X+W-56} {Y+24} L{X+W-40} 240" fill="none" stroke="{OAK}" stroke-width="8" stroke-linejoin="round"/>']
    b += [f'<rect x="{X}" y="{Y}" width="{W}" height="24" rx="3" fill="{PLANK[4]}" stroke="{INK}" stroke-width="2"/><path d="M{X+20} {Y+9} H{X+170} M{X+230} {Y+14} H{X+380}" stroke="#a77d44" stroke-width="1.5"/>']
    b += [f'<path d="M{X} {Y-10} H{X+W/2-14} a9 9 0 0 0 0 -18 H{X}" fill="none" stroke="#8a6a3c" stroke-width="8" stroke-linecap="round"/><path d="M{X} {Y-10} H{X+W/2-14} a9 9 0 0 0 0 -18 H{X}" fill="none" stroke="{HEMP}" stroke-width="5" stroke-linecap="round" stroke-dasharray="7 3"/>']
    b += [line(X+W/2, Y-46, X+W/2, Y+34, RED, 3.4, 'stroke-dasharray="9 5"')]
    b += [f'<path d="M658 160 v10" stroke="{INK}" stroke-width="2"/><rect x="647" y="170" width="22" height="28" rx="4" fill="#f4d67a" stroke="{INK}" stroke-width="2"/>']
    p, u = saw(4), 54
    for i, q in enumerate(p):
        x, y = [(292, 282), (150, 346), (434, 346), (150, 410), (434, 410)][i]
        b += [beam(q, x, y, u, 34)]
    save('6-saw.svg', 800, 470, b, 'Brennisk stands beside a long plank on two trestles. A rope lies on it, folded once, and a red line at the fold shows the middle. Edmund holds a lamp. Below are the five patterns of a beam of four steps: whole, two halves, and the three in which one half or both are cut again')

    # ---- 2: five times five and one more
    b, u, h = ['<rect width="800" height="470" fill="#fffdf7"/>'], 15.5, 22
    X0, Y0, DX, DY = 160, 76, 126, 58
    for j, q in enumerate(p):
        b += [f'<rect x="{X0+j*DX}" y="14" width="{DX}" height="48" fill="#e3edf4"/>', beam(q, X0+j*DX+(DX-4*u)/2, 27, u, h), f'<rect x="40" y="{Y0+j*DY}" width="106" height="{DY}" fill="#f7e6df"/>', beam(q, 40+(106-4*u)/2, Y0+j*DY+(DY-h)/2, u, h)]
    v = 14
    for i, q in enumerate(p):
        for j, r in enumerate(p):
            x, y = X0+j*DX, Y0+i*DY
            b += [f'<rect x="{x}" y="{y}" width="{DX}" height="{DY}" fill="#fff" stroke="#cfc6b2" stroke-width="1.5"/>', beam(q+r, x+(DX-8*v)/2, y+(DY-h)/2, v, h), line(x+DX/2, y+10, x+DX/2, y+DY-10, RED, 2.6)]
    y = Y0+5*DY+30
    b += [text(300, y+32, '5 · 5', 32), text(372, y+32, '+', 32), beam((8,), 404, y+8, v, 28), text(560, y+32, '= 26', 32, RED)]
    save('6-square.svg', 800, 470, b, 'A square with five rows and five columns. Each row has one of the five patterns for the left half, each column one for the right half, and each field shows the beam that they make together. Under the square stands: five times five plus one uncut beam is 26')

    # ---- 3: the walk
    G, B = 300, 262
    b = [f'<rect width="800" height="480" fill="{SKY}"/><rect y="{G}" width="800" height="{480-G}" fill="{EARTH}"/><rect y="{G-5}" width="800" height="13" fill="{GRASS}"/>']
    b += [f'<rect x="716" y="40" width="84" height="{G-40}" fill="{WALL}" stroke="{INK}" stroke-width="2"/><rect x="734" y="{G-160}" width="60" height="144" fill="#5f86a8" stroke="{INK}" stroke-width="2"/><circle cx="745" cy="{G-84}" r="4.5" fill="{GOLD}"/>']
    b += [f'<path d="M716 62 C520 92 240 84 0 40" fill="none" stroke="{INK}" stroke-width="2.4"/><circle cx="716" cy="62" r="5" fill="{INK}"/>']
    cloth = [(60, 51, '#fff'), (134, 61, '#dfe9f0'), (392, 80, '#fff'), (560, 77, '#f3e3c4')]
    b += [f'<path d="M{x} {y} h46 v46 q-23 8 -46 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/><path d="M{x+6} {y-6} v11 M{x+40} {y-6} v11" stroke="{WOOD}" stroke-width="4" stroke-linecap="round"/>' for x, y, c in cloth]
    rooms = [(120, 392, 60, 34), (300, 412, 62, 34), (478, 392, 60, 34), (650, 412, 60, 34)]
    b += [f'<path d="M120 392 L300 412 L478 392 L650 412" fill="none" stroke="{DARK}" stroke-width="24"/>', f'<path d="M478 392 C500 340 520 330 520 {G-4}" fill="none" stroke="{DARK}" stroke-width="22"/>']
    b += [f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{DARK}"/>' for x, y, rx, ry in rooms]
    b += [rabbit(106, 416, .8), rabbit(146, 416, .55, '#e6d3b5', -1), rabbit(290, 436, .8, '#b08a62'), rabbit(330, 436, .7, '#8a6a4c', -1), rabbit(468, 416, .8, '#8a6a4c'), rabbit(504, 416, .55, '#e6d3b5', -1), rabbit(640, 436, .8, '#b08a62'), rabbit(678, 436, .55, '#e6d3b5', -1)]
    X, u = 60, 19.2
    b += [f'<rect x="0" y="{B+13}" width="{X+14}" height="{G-B-8}" fill="{SLATE}" stroke="{INK}" stroke-width="2"/><path d="M{X+32*u-14} {G+6} V{B+24} H716 V{G+6} Z" fill="{SLATE}" stroke="{INK}" stroke-width="2"/>']
    b += [f'<rect x="{X-6}" y="{B+11}" width="{32*u+12}" height="13" fill="{PLANK[32]}" stroke="{INK}" stroke-width="1.8"/>']
    x = X
    for k in (0, *TUNE):
        x += k*u
        b += [f'<rect x="{x-5:.1f}" y="{B+4}" width="10" height="8" fill="{OAK}"/>']
    b += [beam(TUNE, X, B-6, u, 11)]
    b += [person(('edmund', dict(coat='#4a5560')), 690, B+20, 1.12, -1), person('oliver', 634, B-6, 1.02, -1), person('alice', 584, B-6, 1.02, -1), lommisk(238, B-6, 1.08, 1), clerk(34, B+12, 1.1, 1), cat(424, B-6, .8)]
    for x, y, s, c in ((330, 214, 26, INK), (356, 196, 22, INK), (386, 172, 18, INK)):
        b += [f'<ellipse cx="{x}" cy="{y}" rx="{s*.28:.1f}" ry="{s*.2:.1f}" fill="{c}" transform="rotate(-18 {x} {y})"/><path d="M{x+s*.25:.1f} {y-2} V{y-s*1.2:.1f} q{s*.4:.0f} 4 {s*.3:.0f} {s*.5:.0f}" fill="none" stroke="{c}" stroke-width="2.4"/>']
    save('6-walk.svg', 800, 480, b, 'The yard of the laundry, cut open. A beam lies from the kerb on the left to the old doorstep on the right, with planks of 8, 4, 2, 1, 1 and 16 steps on it. Lommisk walks over it behind her basket, and notes rise from the planks. The clerk stands at the lane, the cat sits on the planks, and Alice, Oliver and Edmund wait at the door. Rabbits listen in their rooms below. Over the yard runs a washing line that leaves the picture')

    # ---- the play, before it starts
    b = ['<rect width="420" height="150" fill="#fffdf7"/>', beam((4, 2, 1, 1), 34, 72, 44, 34), f'<rect x="28" y="110" width="364" height="13" fill="{PLANK[32]}" stroke="{INK}" stroke-width="1.6"/>']
    b += [line(210, 34, 210, 132, RED, 3, 'stroke-dasharray="8 5"'), f'<path d="M226 58 L330 24 l4 12 L230 64 Z" fill="#c9d2d8" stroke="{INK}" stroke-width="1.6"/><path d="M330 20 q26 -8 24 12 q-6 12 -20 6 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>']
    save('play-still.svg', 420, 150, b, 'A beam with planks of four, two, one and one step. A saw lies over a dashed red line in the middle')
