"""The pictures of P1 1.5: two nights on 25 squares, the round window, the steps to one, and the hall of the hotel."""
import math

from kit import GOLD, INK, RED, SKIN, WOOD, cat, line, person, save, text

VIOLET, GREY, LAMP, FOG = '#7c3aed', '#8b8f98', '#f5cf5b', '#d9dbe0'
seen = [1 - .8**n for n in range(40)]


def window(x, y, r, n, c='#8fb8d4'):
    """The round window after n nights: the areas of the clear discs are the chances."""
    b = [f'<circle cx="{x}" cy="{y}" r="{r+11}" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="{r}" fill="#f4f5f7" stroke="{INK}" stroke-width="2"/>']
    b += [f'<circle cx="{x}" cy="{y}" r="{r*math.sqrt(seen[k]):.2f}" fill="{c}" stroke="#fff" stroke-width="{2.4 if k < 6 else 1.2}"/>' for k in range(n, 0, -1)]
    return ''.join(b)


def bodmur(x, y, s=1.0, look=1, arm=-60):
    """The keeper of the hotel: tall, thin and sad, in a dark green tail coat, with his hair combed flat."""
    a = math.radians(arm); ax, ay, k = 5 + 46 * math.cos(a), -128 - 46 * math.sin(a), '#24483c'
    return (f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-5 -52 V-3 H2 M5 -52 V-3 H12" fill="none" stroke="#26262b" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M-8 -134 H7 L9 -62 H2 L-6 -34 L-15 -36 L-11 -70 Z" fill="{k}" stroke="{k}" stroke-width="5" stroke-linejoin="round"/><path d="M4 -136 H9 L7 -108 Z" fill="#fff"/><path d="M4 -133 l7 5 v-6 l-7 4 Z" fill="{RED}"/>'
            f'<line x1="3" y1="-128" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#fff" stroke-width="10" stroke-linecap="round"/><line x1="3" y1="-128" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{k}" stroke-width="7.4" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.6" fill="{SKIN}"/>'
            f'<ellipse cy="-156" rx="12.5" ry="18" fill="{SKIN}"/><path d="M-13 -150 C-16 -180 10 -182 12 -164 C4 -168 -4 -168 -8 -162 C-9 -156 -10 -152 -13 -150 Z" fill="#26211f"/>'
            f'<circle cx="3" cy="-156" r="1.6" fill="{INK}"/><circle cx="9" cy="-156" r="1.6" fill="{INK}"/><path d="M0 -161 l5 -2 M8 -163 l4 2 M3 -145 q4 -4 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/></g>')


# ---- 1: two evenings
S, X, Y = 50, 235, 62
b = ['<rect width="720" height="336" fill="#faf8f3"/>']
for i in range(5):
    for j in range(5):
        c = VIOLET if i == j == 0 else '#c9b7ee' if 0 in (i, j) else '#fff'
        b += [f'<rect x="{X+i*S}" y="{Y+j*S}" width="{S}" height="{S}" fill="{c}" stroke="{INK}" stroke-width="1.4"/>']
b += [text(X + i * S + S / 2, Y - 12, i + 1, 18, VIOLET if i == 0 else GREY) + text(X - 18, Y + i * S + 32, i + 1, 18, VIOLET if i == 0 else GREY) for i in range(5)]
b += [text(X + 25, Y + 33, '2×', 19, '#fff'), text(560, 178, '9/25', 30, VIOLET), text(560, 214, '= 0.36', 22), person('oliver', 120, 316, 1.2, 1, 34), cat(660, 312, .85, look=-1)]
save('5-square.svg', 720, 336, b, 'A square with 25 fields; the first column and the first row are violet, nine fields in all, and the corner is counted twice')

# ---- 2: the round window
b = ['<rect width="720" height="392" fill="#ece6d8"/>', '<rect y="352" width="720" height="40" fill="#cdbfa6"/>', window(360, 176, 142, 8)]
b += [f'<rect x="196" y="328" width="328" height="13" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']
m = [0] + [142 * math.sqrt(p) for p in seen[1:7]]
b += [text(360, 176 - (m[k] + m[k + 1]) / 2 + s * .35, k + 1, s, '#fff') for k, s in ((1, 19), (2, 14), (3, 11))] + [text(360, 150, 1, 24, '#fff')]
b += [cat(360, 328, .82), person('alice', 160, 374, 1.45, 1, 66), person('oliver', 588, 374, 1.45, -1, 20)]
save('5-window.svg', 720, 392, b, 'A round window with white mist; clear rings lie round each other, each narrower than the last, and the cat sits before it')

# ---- 3: the steps
X, Y, H, W = 60, 300, 236, 28
b = ['<rect width="720" height="350" fill="#faf8f3"/>', f'<path d="M{X-14} {Y-H} H690" stroke="{RED}" stroke-width="2.4" stroke-dasharray="8 6"/>', text(X - 26, Y - H + 6, '1', 20, RED)]
for n in range(1, 22):
    x = X + (n - 1) * W
    b += [f'<rect x="{x}" y="{Y-H*seen[n]:.1f}" width="{W-3}" height="{H*(seen[n]-seen[n-1]):.1f}" fill="{VIOLET}"/>']
    b += [f'<rect x="{x}" y="{Y-H*seen[n-1]:.1f}" width="{W-3}" height="{H*seen[n-1]:.1f}" fill="#c9b7ee"/>' if n > 1 else '']
    if n in (1, 2, 3, 4, 5, 10, 15, 21): b += [text(x + W / 2 - 1.5, Y + 22, n, 15)]
b += [line(X - 14, Y, 690, Y, INK, 2), text(X + 4.8 * W, Y - H * seen[5] - 9, '0.672', 15, VIOLET, 'end'), text(668, Y - H - 12, '0.991', 15, VIOLET)]
save('5-steps.svg', 720, 350, b, 'Twenty-one bars that rise towards a red line at one; the violet piece on top of each bar gets thinner each night')

# ---- 4: the hall
b = ['<rect width="720" height="390" fill="#6b4a38"/>', '<rect y="338" width="720" height="52" fill="#4c342a"/>', f'<rect y="40" width="720" height="92" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']


def key(x, y, s=1.0, a=0, c=GOLD):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({s:.3f})"><circle cy="8" r="7" fill="none" stroke="{c}" stroke-width="3.6"/><path d="M0 15 V38 M0 36 H8 M0 29 H6" fill="none" stroke="{c}" stroke-width="3.6"/></g>'


x, w = 34, 50.0
while x < 712:
    b += [f'<circle cx="{x:.1f}" cy="64" r="{max(1, w/14):.1f}" fill="{INK}"/>']
    x += w; w *= .93
b += [f'<circle cx="560" cy="34" r="54" fill="{LAMP}" opacity=".25"/><circle cx="560" cy="34" r="32" fill="{LAMP}" opacity=".45"/><path d="M560 0 V18 M544 40 L552 18 H568 L576 40 Z" fill="{LAMP}" stroke="{INK}" stroke-width="2"/>']
R = (400, 214, 60)
b += [bodmur(312, 344, 1.2, -1, -20)]
b += [f'<circle cx="{R[0]}" cy="{R[1]}" r="{R[2]}" fill="none" stroke="{GREY}" stroke-width="7"/><circle cx="{R[0]}" cy="{R[1]}" r="{R[2]}" fill="none" stroke="{INK}" stroke-width="1.4"/>']
b += [key(R[0] + R[2] * math.cos(t), R[1] + R[2] * math.sin(t), .92, -14 + 28 * ((k * 7) % 5) / 4) for k in range(26) for t in [math.radians(-50 + 11 * k)]]
b += [f'<rect x="248" y="266" width="236" height="14" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="262" y="280" width="208" height="84" fill="#8f6a48" stroke="{INK}" stroke-width="2"/>']
b += [person('oliver', 178, 372, 1.18, 1, 44), person('alice', 104, 372, 1.18, 1), cat(40, 370, .8)]
b += [f'<path d="M590 238 V362 M590 306 H660 M656 306 V362" fill="none" stroke="{WOOD}" stroke-width="8"/>']
b += [person(('edmund', dict(coat='#39424e', hair='#b9b5ab', legs='#39424e', h=142)), 622, 322, 1.1, -1), '<path d="M622 300 L588 304 L588 364 L576 364" fill="none" stroke="#2d2d33" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>']
b += ['<g transform="translate(592 288)"><ellipse rx="25" ry="6" fill="#1f1f24"/><path d="M-16 0 C-16 -24 16 -24 16 0 Z" fill="#1f1f24"/></g>']
save('5-hall.svg', 720, 390, b, 'A thin man with a key ring as large as a wheel stands at a desk; a row of hooks gets smaller and smaller; a gentleman sits on the only chair')

# ---- the still picture of the play
b = ['<rect width="640" height="290" fill="#faf8f3"/>', window(170, 145, 118, 5), f'<rect x="352" y="60" width="240" height="26" fill="#f4f5f7" stroke="{INK}" stroke-width="1.6"/><rect x="352" y="60" width="{240*seen[5]:.1f}" height="26" fill="#8fb8d4" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<path d="M{352+240*.9} 48 V98" stroke="{RED}" stroke-width="3"/>', text(352 + 216, 42, '0.9', 16, RED), text(352 + 240 * seen[5] / 2, 79, '0.672', 16), text(472, 170, '5', 60, VIOLET), cat(560, 262, .9, look=-1)]
save('play-still.svg', 640, 290, b, 'A round window with five clear rings, and beside it a bar that has not yet reached the red mark')
