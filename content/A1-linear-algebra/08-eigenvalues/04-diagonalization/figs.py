"""The pictures of A1 8.4: the great winch, one winch on two maps, the long way and the short way."""
from kit import *

UP, DOWN = 1.01, .99


def end(a, b, n=100):
    s, c = (a+b)/2*UP**n, (a-b)/2*DOWN**n
    return s+c, s-c


def path(P, a, b, c, w=3):
    p = ' '.join('{:.1f},{:.1f}'.format(*P(*end(a, b, n))) for n in range(101))
    return f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'


def dot(p, c, r=6):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{c}" stroke="#fff" stroke-width="1.5"/>'

# ---- 1. the winch at night: tower and stone, two drums, two ropes, the barge in the mud
b = ['<rect width="760" height="430" fill="#2b3a55"/>', f'<circle cx="596" cy="62" r="26" fill="{PAPER}"/><circle cx="606" cy="56" r="24" fill="#2b3a55"/>']
b += [f'<circle cx="{x}" cy="{y}" r="1.6" fill="{PAPER}"/>' for x, y in ((60, 40), (210, 30), (330, 60), (420, 34), (500, 90), (690, 40), (720, 120), (545, 140), (30, 110))]
b += ['<rect y="258" width="760" height="172" fill="#1d5066"/>', '<path d="M0 430 L0 400 C120 388 230 404 330 396 C420 384 470 402 560 392 C640 384 700 400 760 392 L760 430 Z" fill="#6b5236"/>']
b += [f'<path d="M{x} 266 q9 -6 18 0 t18 0" fill="none" stroke="#7fb0c2" stroke-width="2"/>' for x in (54, 156, 254, 364, 486, 590, 690)]
b += ['<rect x="0" y="232" width="350" height="16" fill="#8d6b43"/>'] + [f'<rect x="{x}" y="248" width="14" height="182" fill="#6d5233"/>' for x in (20, 120, 220, 326)]
# tower and stone
b += [f'<path d="M36 232 L46 52 L134 52 L144 232 Z" fill="#cdbb95" stroke="{INK}" stroke-width="2"/><path d="M34 54 L90 14 L146 54 Z" fill="{RED}" stroke="{INK}" stroke-width="2"/>', '<rect x="64" y="66" width="52" height="160" fill="#3a332b"/>']
b += [line(90, 66, 90, 86, '#d8d2c2', 4), f'<path d="M70 92 L82 84 L102 86 L111 98 L108 122 L92 130 L74 124 Z" fill="#a9a59b" stroke="{INK}" stroke-width="2"/>']
# winch: frame, two drums, small wheels
b += [line(172, 232, 184, 160, WOOD, 9), line(318, 232, 306, 160, WOOD, 9), line(116, 178, 316, 178, '#8a8a90', 6)]
for x, c, n in ((190, BLUE, 6), (258, RED, 3)):
    b += [f'<rect x="{x}" y="156" width="44" height="44" rx="5" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>'] + [line(x+5+6*i, 157, x+5+6*i, 199, c, 4.5) for i in range(n)]
b += [f'<circle cx="246" cy="{y}" r="10" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><circle cx="246" cy="{y}" r="3" fill="{INK}"/>' for y in (168, 188)]
# beam with two wheels, ropes and hooks down to the barge
b += [line(318, 226, 330, 112, WOOD, 11), line(330, 112, 700, 112, WOOD, 11), line(330, 170, 420, 112, WOOD, 7)]
b += ['<path d="M212 157 L470 124 L470 336" fill="none" stroke="#6f93ff" stroke-width="3.5"/>', '<path d="M278 157 L664 124 L664 376" fill="none" stroke="#ef7a4d" stroke-width="3.5"/>']
b += [f'<circle cx="{x}" cy="124" r="10" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>' for x in (470, 664)]
b += ['<g transform="translate(566 366) rotate(11.5)"><path d="M-122 -14 L122 -14 L102 22 L-108 22 Z" fill="#5a3b25" stroke="#1c1712" stroke-width="2.5"/>'] + [f'<rect x="{-86+22*i}" y="{-26-8*(i % 2)}" width="20" height="{12+8*(i % 2)}" fill="{RED}" stroke="#7a2a0b"/>' for i in range(8)] + ['</g>']
b += ['<rect x="330" y="258" width="430" height="138" fill="#1d5066" opacity=".28"/>']
b += ['<circle cx="300" cy="190" r="62" fill="#ffe59a" opacity=".3"/>', f'<g transform="translate(0 -12)">{person("alice", 24, 244, .78, 1, 30)}</g>', person('oliver', 158, 232, .78, 1, -40), person('sorrel', 338, 232, .8, -1, 35), f'<rect x="298" y="150" width="13" height="18" rx="3" fill="#ffe59a" stroke="{INK}" stroke-width="2"/>', cat(276, 233, .56, look=-1)]
save('1-winch.svg', 760, 430, b, 'A pier at night: a tower with a large stone in its shaft, a winch with two drums, and two ropes over a beam down to a barge that lies crooked in the mud')

# ---- 2. one winch, two maps
u = 4.3; b = []
for ox, new in ((46, False), (386, True)):
    P = lambda x, y, ox=ox: (ox+u*x, 306-u*y)
    b += [f'<rect x="{ox}" y="{306-u*66:.1f}" width="{u*66:.1f}" height="{u*66:.1f}" fill="#fff" stroke="{SOFT}"/>']
    c = '#f1ecdf' if new else '#ddd5c0'
    b += [line(*P(10*i, 0), *P(10*i, 66), c, 1.2) for i in range(1, 7)] + [line(*P(0, 10*i), *P(66, 10*i), c, 1.2) for i in range(1, 7)]
    if new:
        for k in range(10, 70, 10):      # straight part k: a street that crosses the diagonal
            t = min(k, 66-k)
            b += [line(*P(k-t, k+t), *P(k+t, k-t), '#e9b7a2', 1.5)]
        for k in range(-60, 70, 10):     # crooked part k: a street along the diagonal
            if k: b += [line(*P(max(2*k, 0), max(-2*k, 0)), *P(min(66, 66+2*k), min(66, 66-2*k)), '#aebfef', 1.5)] if abs(2*k) < 66 else []
        b += [line(*P(0, 0), *P(66, 66), BLUE, 2.5)]
        m = end(30, 10); s = (30+10)/2*UP**100
        b += [arrow(*P(0, 0), *P(20, 20), BLUE, 5, 13), arrow(*P(20, 20), *P(30, 10), RED, 5, 13), arrow(*P(20.8, 20.8), *P(s, s), BLUE, 3, 12), arrow(*P(s, s), *P(*m), RED, 4, 9)]
        b += [text(P(9, 15)[0], P(9, 15)[1], '20', 18, BLUE), text(P(28.5, 17)[0], P(28.5, 17)[1], '10', 18, RED), text(P(44, 50)[0], P(44, 50)[1], '54.1', 18, BLUE), text(P(60, 45)[0], P(60, 45)[1], '3.66', 16, RED)]
    else:
        b += [path(P, 30, 10, INK, 3)] + [dot(P(*end(30, 10, n)), GOLD, 4.5) for n in range(10, 100, 10)]
        b += [text(P(30, 4)[0], P(30, 4)[1], '30 · 10', 16), text(P(56, 60)[0]-12, P(56, 60)[1]+8, '57.8 · 50.4', 16)]
    b += [dot(P(30, 10), INK), dot(P(*end(30, 10)), GREEN, 7), f'<circle cx="{P(0, 0)[0]}" cy="{P(0, 0)[1]}" r="4" fill="{INK}"/>']
    b += [text(P(33, 0)[0], 328, '→', 20, BLUE if not new else SOFT), text(ox-14, P(0, 33)[1], '↑', 20, RED if not new else SOFT)]
save('2-maps.svg', 690, 338, b, 'Left: the ropes start at 30 and 10 and bend to 57.8 and 50.4 on a net of squares. Right: the same two points on streets that lie at an angle, 20 straight and 10 crooked become 54.1 straight and 3.66 crooked')

# ---- 3. the long way and the short way
b = [f'<path d="M104 78 L536 78" stroke="{SOFT}" stroke-width="3"/>'] + [f'<circle cx="{108+4.28*i:.1f}" cy="{78+(3 if i % 2 else -3)}" r="2.6" fill="{GOLD}"/>' for i in range(100)] + [text(320, 58, '100', 22, GOLD)]
def card(x, y, t1, t2, c1, c2):
    return f'<rect x="{x-52}" y="{y-36}" width="104" height="72" rx="10" fill="#fff" stroke="{INK}" stroke-width="2"/>' + text(x, y-6, t1, 22, c1) + text(x, y+23, t2, 22, c2)
b += [card(56, 78, '30', '10', INK, INK), card(588, 78, '57.8', '50.4', INK, INK), card(140, 236, '20', '10', BLUE, RED), card(504, 236, '54.1', '3.66', BLUE, RED)]
b += [arrow(66, 122, 108, 192, INK, 3, 13), arrow(200, 236, 444, 236, INK, 3, 13), arrow(536, 192, 578, 122, INK, 3, 13)]
b += [text(322, 218, '× 2.7048', 19, BLUE), text(322, 266, '× 0.366', 19, RED)]
b += [text(60, 172, 'P⁻¹', 22), text(322, 296, 'D¹⁰⁰', 22), text(588, 172, 'P', 22)]
save('3-steps.svg', 644, 310, b, 'Above: a hundred small steps from 30 and 10 to 57.8 and 50.4. Below: change the map to 20 and 10, multiply once each to 54.1 and 3.66, change the map back')

# ---- the still picture of the play: the start, the hundred turns and the goal
u = 3.5; P = lambda x, y: (40+u*x, 246-u*y)
b = [f'<rect x="40" y="{246-u*66:.1f}" width="{u*66:.1f}" height="{u*66:.1f}" fill="#fff" stroke="{SOFT}"/>'] + [line(*P(0, 0), *P(66, 66), '#aebfef', 2)]
x, y = P(54, 60); b += [f'<rect x="{x}" y="{y}" width="{6*u}" height="{6*u}" fill="#cfe0c8" stroke="{GREEN}" stroke-width="2"/>', path(P, 30, 10, INK, 2.5), dot(P(30, 10), INK), dot(P(*end(30, 10)), RED)]
for k, (h, v, c) in enumerate(((20, '20', BLUE), (54.1, '54.1', BLUE), (10, '10', RED), (3.66, '3.7', RED))):
    X = 322+44*k+(16 if k > 1 else 0)
    b += [f'<rect x="{X}" y="{216-3*h:.1f}" width="32" height="{3*h:.1f}" fill="{c}" opacity="{1 if k % 2 else .45}"/>', text(X+16, 238, v, 16, c)]
save('play-still.svg', 530, 262, b, 'The ropes start at 30 and 10 feet. After a hundred turns they miss the small green square between 54 and 60 feet. The straight part has grown from 20 to 54.1 and the crooked part has shrunk from 10 to 3.7')
