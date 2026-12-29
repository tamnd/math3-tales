"""The pictures of N1 3.2: the glass pipe of the savings bank, the fair sharing, the two rows, and the ice with the gull."""
from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text

SNOW, STONE, WATER, BRASS, ICE = '#eef1f4', '#b9b4a8', '#8fb7c9', '#d3a637', '#cfe6ef'
SHADES = ['#8fb7c9', '#e9c46a', '#b7d3b0', '#e3b39d', '#cfc3e6']


def pipe(x, base, unit, n, w=54, extra=False):
    """The glass pipe at bell n: one metre of loan, and n parts, each counted from what is there."""
    c, h = [f'<rect x="{x}" y="{base-unit:.1f}" width="{w}" height="{unit:.1f}" fill="{SHADES[0]}" stroke="{INK}" stroke-width="1"/>'], 1.0
    for k in range(n+(1 if extra else 0)):
        a = h/n
        c.append(f'<rect x="{x}" y="{base-(h+a)*unit:.1f}" width="{w}" height="{a*unit:.1f}" fill="{SHADES[1+k % 4] if k < n else RED}" stroke="{INK}" stroke-width="1"/>')
        h += a
    return c, h


# 1: the first four bells
W, H = 640, 372
base, unit = 330, 112
body = [f'<rect width="{W}" height="{H}" fill="#efe3cb"/>', f'<rect x="0" y="{base+6}" width="{W}" height="{H-base-6}" fill="{WOOD}"/>', f'<rect x="0" y="{base}" width="{W}" height="9" fill="#6d4c2f"/>']
body += [line(150, base-m*unit, 636, base-m*unit, SOFT, 1, 'stroke-dasharray="3 5"')+text(142, base-m*unit+6, str(m), 17, INK, 'end') for m in (1, 2)]
for i, n in enumerate((1, 2, 3, 4)):
    x = 178+118*i
    c, h = pipe(x, base, unit, n)
    body += [f'<rect x="{x-5}" y="22" width="64" height="{base-22}" rx="8" fill="#fff" opacity=".55" stroke="{INK}" stroke-width="2"/>']+c
    body += [f'<rect x="{x-9}" y="{base-10}" width="72" height="12" fill="{BRASS}" stroke="{INK}" stroke-width="1.4"/>', f'<rect x="{x-9}" y="16" width="72" height="10" fill="{BRASS}" stroke="{INK}" stroke-width="1.4"/>']
    body += [text(x+27, base-h*unit-9, ('2', '2.25', '2.370', '2.441')[i], 16), f'<circle cx="{x+27}" cy="{base+24}" r="13" fill="{PAPER}" stroke="{INK}"/>', text(x+27, base+30, str(n), 16)]
body += [person(('edmund', dict(h=140, coat='#5b6b52', hair='#8c8881')), 74, base, 1.3, 1, 30), cat(28, base, .6)]
save('1-pipe.svg', W, H, body, 'Four glass pipes with one metre of water each, filled up with one, two, three and four parts, and the parts get larger towards the top')

# 2: three parts and an empty one, and four equal parts
W, H = 640, 236
body = [f'<rect width="{W}" height="{H}" fill="{SNOW}"/>']


def weights(x, parts, labels):
    c = [line(x-8, 170, x+252, 170, WOOD, 7)]
    for i, (p, s) in enumerate(zip(parts, labels, strict=True)):
        h, cx = p*230, x+28+i*64
        if p: c += [f'<path d="M{cx-22} 166 L{cx-18} {166-h:.1f} H{cx+18} L{cx+22} 166 Z" fill="{BRASS}" stroke="{INK}" stroke-width="2"/>', f'<circle cx="{cx}" cy="{166-h-7:.1f}" r="7" fill="{BRASS}" stroke="{INK}" stroke-width="2"/>']
        else: c += [f'<rect x="{cx-21}" y="128" width="42" height="38" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="4 4"/>']
        c += [text(cx, 196, s, 17)]
    return c


body += weights(40, (1/3, 1/3, 1/3, 0), ('1/3', '1/3', '1/3', '0'))+weights(348, (1/4,)*4, ('1/4',)*4)
body += [f'<path d="M196 72 C212 40 236 44 246 104" fill="none" stroke="{RED}" stroke-width="3.4"/>', f'<path d="M236 96 L247 109 L253 92" fill="none" stroke="{RED}" stroke-width="3.4"/>']
body += [f'<path d="M300 130 h32 m-11 -9 l11 9 l-11 9" fill="none" stroke="{INK}" stroke-width="3.4"/>', text(160, 224, '4/3 · 4/3 · 4/3 · 1 = 2.370', 16), text(468, 224, '5/4 · 5/4 · 5/4 · 5/4 = 2.441', 16)]
save('2-shares.svg', W, H, body, 'Three brass weights and one empty place on the left, and four equal weights on the right')

# 3: the two rows and the sill
W, H = 640, 360


def px(n):
    return 66+n*11.4


def py(m):
    return 318-(m-2)*205 if m < 3.4 else 318-1.4*205


body = [f'<rect width="{W}" height="{H}" fill="{SNOW}"/>', line(56, py(2.75), W-10, py(2.75), '#8d8778', 4), line(56, 22, 56, 318, INK, 2), line(56, 318, W-10, 318, INK, 2)]
body += [text(48, py(m)+5, s, 16, INK, 'end') for m, s in ((2, '2'), (2.75, '2.75'), (3, '3'))]+[line(50, py(m), 60, py(m), INK, 2) for m in (2, 2.75, 3)]
body += [text(px(n), 338, str(n), 14) for n in (1, 10, 20, 30, 42, 47)]
body += [f'<path d="M{px(47):.1f} {py((1+1/47)**48):.1f} H{W-10} V{py((1+1/47)**47):.1f} H{px(47):.1f} Z" fill="{GOLD}" opacity=".35"/>']
for n in range(1, 48):
    e, f = (1+1/n)**n, (1+1/n)**(n+1)
    body += [f'<circle cx="{px(n):.1f}" cy="{py(e):.1f}" r="4" fill="{BLUE}"/>']
    if f < 3.4: body += [f'<circle cx="{px(n):.1f}" cy="{py(f):.1f}" r="4" fill="{PAPER}" stroke="{RED}" stroke-width="2.2"/>']
body += [line(px(42), py(2.75)-46, px(42), py(2.75)-10, INK, 2), f'<path d="M{px(42)-6:.1f} {py(2.75)-18:.1f} l6 9 l6 -9" fill="none" stroke="{INK}" stroke-width="2"/>', text(px(42), py(2.75)-53, '42', 17)]
save('3-late.svg', W, H, body, 'Filled dots that climb from 2 and hollow dots that come down from above, with a stone sill at 2.75 that the hollow dots pass at bell 42')

# 4: the ice and the gull
W, H = 640, 300
body = [f'<rect width="{W}" height="{H}" fill="#cbd6df"/>', f'<rect x="0" y="206" width="{W}" height="94" fill="{STONE}"/>']+[line(0, 228+24*i, W, 228+24*i, '#9d978a', 1.2) for i in range(3)]


def crate(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="0" y="-38" width="46" height="38" fill="{ICE}" stroke="{INK}" stroke-width="1.6"/><path d="M0 -38 h46 M0 -26 h46 M0 -12 h46" stroke="{WOOD}" stroke-width="5"/><path d="M8 -20 l8 -4 M28 -6 l8 -3" stroke="#fff" stroke-width="2"/></g>'


body += [crate(6+48*i, 206-38*r) for r, k in enumerate((5, 4, 2)) for i in range(k)]
body += [person('oliver', 356, 206, 1.4, 1, 56), person(('edmund', dict(h=140, coat='#5b6b52', hair='#8c8881')), 290, 206, 1.22, -1, 34)]
body += [f'<g transform="translate(500 206)"><path d="M-8 0 V-20 M6 0 V-20" stroke="{RED}" stroke-width="3.4"/><path d="M-46 -34 C-30 -62 14 -66 26 -50 C30 -72 56 -72 58 -54 C58 -34 34 -18 0 -18 C-18 -18 -34 -24 -46 -34 Z" fill="#fff" stroke="{INK}" stroke-width="2"/><path d="M-50 -34 C-34 -56 -4 -58 12 -46 C0 -32 -26 -28 -50 -34 Z" fill="#9aa5ad" stroke="{INK}" stroke-width="1.6"/><path d="M57 -58 L76 -52 L56 -48 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/><circle cx="46" cy="-58" r="2.6" fill="{INK}"/></g>']
body += [f'<g transform="translate(571 154) rotate(-58)"><path d="M-26 0 H20" stroke="{INK}" stroke-width="9"/><path d="M-26 0 H20" stroke="{BRASS}" stroke-width="5.5"/><path d="M34 -10 A12 12 0 1 0 34 10" fill="none" stroke="{INK}" stroke-width="9"/><path d="M34 -10 A12 12 0 1 0 34 10" fill="none" stroke="{BRASS}" stroke-width="5.5"/></g>']
save('4-gull.svg', W, H, body, 'Crates of ice on a wall, a boy who blows on his fingers, a thin man with a book, and a gull with a small brass spanner in her beak')

# the play on paper
W, H = 620, 220
c, h = pipe(70, 206, 62, 5, 62, True)
body = [f'<rect x="64" y="10" width="74" height="198" rx="8" fill="#fff" stroke="{INK}" stroke-width="2"/>']+c+[line(40, 206-2.75*62, 580, 206-2.75*62, INK, 4)]
y1, y2 = 206-62*1.2**5, 206-62*1.2**6
body += [line(300, 16, 300, 206, INK, 3), f'<rect x="300" y="{y2:.1f}" width="250" height="{y1-y2:.1f}" fill="{GOLD}" opacity=".45"/>', line(290, y1, 550, y1, BLUE, 4), line(290, y2, 550, y2, RED, 4), text(425, (y1+y2)/2+8, '?', 24)]
save('play-still.svg', W, H, body, 'A glass pipe with five parts and one more, a sill, and a scale with two marks that hold a question mark between them')
