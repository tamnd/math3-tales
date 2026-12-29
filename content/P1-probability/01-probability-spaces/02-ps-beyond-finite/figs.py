"""The pictures of P1 1.2: the porter and his coin, the strip, the even pieces under the odd ones, and the list without an end."""
from kit import BLUE, GOLD, INK, RED, SOFT, WOOD, cat, line, person, save, text

VIOLET, GREY, LAMP, FOG = '#7c3aed', '#8b8f98', '#f5cf5b', '#d9dbe0'
ODD, EVEN = '#c9b7ee', LAMP


def lamp(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><circle r="46" fill="{LAMP}" opacity=".22"/><circle r="28" fill="{LAMP}" opacity=".35"/>'
            f'<path d="M-9 -14 H9 L12 12 H-12 Z" fill="{LAMP}" stroke="{INK}" stroke-width="2"/><path d="M-6 -14 C-6 -26 6 -26 6 -14 M-14 13 H14" fill="none" stroke="{INK}" stroke-width="2.4"/></g>')


def case(x, y, w, h, c):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{c}" stroke="{INK}" stroke-width="1.6"/><path d="M{x+w/2-11} {y} q11 -13 22 0" fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x+w*.2} {y} V{y+h} M{x+w*.8} {y} V{y+h}" stroke="{INK}" stroke-width="1.2" opacity=".6"/>')


def officer(x, y, s=1.0, look=1, arm=None):
    return person(('officer', dict(coat='#74757f', hair='#5b3f2c')), x, y, s, look, arm)


# ---- 1: the porter rests on a suitcase, and the coin is in the air
b = ['<rect width="720" height="320" fill="#ece6d8"/>', '<rect y="268" width="720" height="52" fill="#cdbfa6"/>']
b += [f'<rect x="520" y="52" width="150" height="130" fill="{FOG}" stroke="{WOOD}" stroke-width="9"/>', line(595, 52, 595, 182, WOOD, 5), line(520, 117, 670, 117, WOOD, 5), lamp(360, 56, 1.15)]
b += [case(286, 236, 70, 46, '#4d7c5a'), case(66, 226, 84, 56, '#9b2f3f')]
P = ('edmund', dict(h=150, coat='#7a2f3d', hair='#4a3426'))
b += [person(P, 206, 238, 1.08, 1, 40), case(168, 216, 104, 66, '#7a4a2b'), '<path d="M206 216 L256 220 L258 280 L272 280" fill="none" stroke="#4a4a55" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>']
b += ['<path d="M184 92 C184 70 226 70 228 91 L236 95 L183 96 Z" fill="#7a2f3d" stroke="#3b3a36"/>']
b += [f'<path d="M262 140 C282 60 322 50 340 128" fill="none" stroke="{GREY}" stroke-width="2" stroke-dasharray="3 6"/><ellipse cx="302" cy="80" rx="17" ry="10" fill="{GOLD}" stroke="{INK}" stroke-width="2" transform="rotate(-24 302 80)"/>']
b += [person('oliver', 470, 290, 1.05, -1, 10), person('alice', 540, 290, 1.05, -1), cat(640, 284, .95, look=-1)]
save('2-porter.svg', 720, 320, b, 'The porter sits on a suitcase and throws a coin, and the children look on')

# ---- 2: the strip: 1/2, 1/4, 1/8, ..., and the cat on the rest
L, X, Y = 640, 36, 150
b, x = [line(X, Y - 22, X + L, Y - 22, GREY, 1.4), line(X, Y - 28, X, Y - 16, GREY, 1.4), line(X + L, Y - 28, X + L, Y - 16, GREY, 1.4), text(X + L / 2, Y - 30, '1', 20)], X
for n in range(1, 8):
    w = L / 2**n
    b += [f'<rect x="{x+1:.2f}" y="{Y}" width="{max(w-2, 1):.2f}" height="64" fill="{ODD if n % 2 else EVEN}" stroke="{INK}" stroke-width="1.2"/>']
    if n < 6: b += [text(x + w / 2, Y + 40, n, (30, 28, 24, 18, 12)[n - 1])]
    if n < 5: b += [text(x + w / 2, Y + 90, f'1/{2**n}', (20, 20, 18, 14)[n - 1])]
    x += w
b += [cat(X + L - 10, Y + 64, .62, look=-1), line(20, Y + 66, 700, Y + 66, WOOD, 3)]
save('2-strip.svg', 720, 260, b, 'A strip that is cut into a half, a quarter, an eighth and so on, with a cat on the last bit')

# ---- 3: each even piece under the odd piece before it
b, x, y = [], 40, 50
for k in range(4):
    a, c = L / 2**(2 * k + 1) * .92, L / 2**(2 * k + 2) * .92
    s = (28, 22, 12, 0)[k]
    b += [f'<rect x="{x:.1f}" y="{y}" width="{a:.1f}" height="56" fill="{ODD}" stroke="{INK}" stroke-width="1.2"/>', f'<rect x="{x:.1f}" y="{y+72}" width="{c:.1f}" height="56" fill="{EVEN}" stroke="{INK}" stroke-width="1.2"/>']
    b += [f'<path d="M{x+c:.1f} {y+58} V{y+128}" stroke="{RED}" stroke-width="1.6" stroke-dasharray="4 4"/>']
    if s: b += [text(x + a / 2, y + 37, 2 * k + 1, s), text(x + c / 2, y + 109, 2 * k + 2, s)]
    x += a + 26
b += [text(660, y + 36, '2/3', 26, VIOLET), text(660, y + 108, '1/3', 26, '#9a7414')]
save('2-pairs.svg', 720, 220, b, 'The pieces 2, 4, 6 lie under the pieces 1, 3, 5, and each is half as long')

# ---- 4: the list without an end
b = ['<rect width="720" height="380" fill="#ece6d8"/>', '<path d="M0 214 H720 V240 H0 Z" fill="#a98a66"/>', '<rect y="240" width="720" height="140" fill="#8f7352"/>']
b += [officer(120, 340, 1.5, 1, 16), '<path d="M0 230 H232 V380 H0 Z" fill="#a98a66"/>']
b += ['<path d="M262 18 H470 V330 C470 356 440 346 430 358 C414 372 300 372 262 352 Z" fill="#fff" stroke="#b9b2a2" stroke-width="2"/>', line(372, 26, 372, 344, INK, 2)]
for i, (u, v) in enumerate((('1', '1/2'), ('2', '1/4'), ('3', '1/8'), ('4', '1/16'), ('5', '1/32'))):
    b += [text(318, 50 + 40 * i, u, 22), text(420, 50 + 40 * i, v, 20, BLUE), line(268, 62 + 40 * i, 464, 62 + 40 * i, SOFT, 1.2)]
b += [f'<circle cx="{u}" cy="{v}" r="3" fill="{INK}"/>' for u in (318, 420) for v in (240, 256, 272)]
b += [f'<circle cx="318" cy="312" r="13" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M309 321 L327 303" stroke="{INK}" stroke-width="2.4"/>', text(420, 320, '0', 24, RED), line(268, 288, 464, 288, SOFT, 1.2)]
b += [person('alice', 560, 340, 1.5, -1, 24), person('oliver', 650, 340, 1.4, -1)]
save('2-list.svg', 720, 380, b, 'A long list with the lines 1, 2, 3, dots, and a last line for never with the weight nought')

# ---- the still of the play
b = [line(40, 220, 420, 220, INK, 2)]
for n, c in enumerate((29, 16, 7, 4, 2, 1, 1), 1):
    b += [f'<rect x="{52*n-4}" y="{220-c*6}" width="36" height="{c*6}" fill="{ODD if n % 2 else EVEN}" stroke="{INK}"/>', text(52 * n + 14, 242, n, 17)]
for x, c in ((470, '#fff'), (524, '#fff')):
    b += [f'<path d="M{x-17} 180 H{x+17} C{x+17} 206 {x+8} 214 {x} 214 C{x-8} 214 {x-17} 206 {x-17} 180 Z" fill="{c}" stroke="{INK}" stroke-width="2"/><path d="M{x+16} 186 q14 2 -3 16" fill="none" stroke="{INK}" stroke-width="2.4"/>']
b += [f'<ellipse cx="470" cy="181" rx="15" ry="4" fill="#5a3a22"/><ellipse cx="524" cy="181" rx="15" ry="4" fill="{GOLD}"/>', f'<circle cx="496" cy="96" r="26" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/><circle cx="496" cy="96" r="18" fill="none" stroke="{INK}" stroke-width="1.2"/>']
save('play-still.svg', 570, 256, b, 'Sixty mornings in columns, by the throw of the first head, and two cups')
