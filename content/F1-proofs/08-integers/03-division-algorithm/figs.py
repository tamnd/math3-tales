"""The pictures of F1 8.3. The heaps and the lines of the book come from sums.py."""
from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, line, person, save, text
from sums import CART, HEAP, book

NIGHT, LIT, MOON = '#2f3a55', '#ffd36b', '#f6efcf'
GRASS, SKY, STONES, FUR = '#b9c49a', '#e6ebee', ['#c9c5ba', '#bdb8ab', '#d2cec3', '#b4afa4'], '#8d857c'
MASON = ('clara', dict(coat='#8a8f96', hair='#c9c6bd', h=128))
JEXVER = ('oliver', dict(h=142, coat='#b7a98a', hair='#d8c48a'))
CARTER = ('bernard', dict(coat='#7a5a3a', hair='#5a4632', h=130))


def stone(x, y, w, h, c='#c3bfb4', sw=1.4, turn=0):
    r = f' transform="rotate({turn} {x+w/2:.1f} {y+h/2:.1f})"' if turn else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2.5" fill="{c}" stroke="{INK}" stroke-width="{sw}"{r}/>'


def donkey(x, y, s=1.0, look=1, load=False, c=FUR):
    """A donkey whose feet are at (x, y); look=1 looks to the right."""
    g = ''.join(f'<path d="M{a} -34 L{a+d} -2 h6" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' for a, d in ((-27, -2), (-18, 1), (17, -1), (26, 2)))
    g += f'<ellipse cx="0" cy="-46" rx="37" ry="19" fill="{c}"/><path d="M24 -54 L42 -84 L54 -78 L40 -40 Z" fill="{c}"/><ellipse cx="57" cy="-78" rx="18" ry="10" fill="{c}" transform="rotate(22 57 -78)"/><ellipse cx="69" cy="-73" rx="7" ry="7" fill="#e4ddd2"/>'
    g += f'<path d="M44 -84 Q36 -108 42 -114 Q50 -106 50 -86 Z M50 -86 Q52 -110 60 -113 Q62 -102 56 -84 Z" fill="{c}" stroke="{INK}" stroke-width=".8"/><circle cx="57" cy="-81" r="2.1" fill="{INK}"/><path d="M26 -62 Q36 -78 42 -88" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M-36 -50 Q-48 -40 -45 -24" stroke="{c}" stroke-width="4" fill="none"/><path d="M-46 -26 l-2 9 l6 -2 Z" fill="{INK}"/>'
    if load: g += '<path d="M-20 -66 Q0 -74 20 -64 L22 -56 Q0 -64 -22 -56 Z" fill="#a35a3a"/>'+stone(-23, -88, 46, 22, STONES[0])
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def cart(x, y, n, s=1.0, slide=False):
    """The cart: its wheels stand on (x, y); n stones lie on it."""
    g = f'<path d="M-66 -34 H66 L62 -22 H-62 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>'+line(62, -28, 128, -40, WOOD, 5)
    at = [(-60, -56), (-20, -56), (20, -56), (-60, -78), (-20, -78), (20, -78)]
    for k in range(n):
        a, b = at[k]
        g += stone(a+(14 if slide and k in (2, 4) else 0), b+(3 if slide and k == 4 else 0), 39, 21, STONES[k % 4], 1.4, 9 if slide and k == 4 else 0)
    for a in (-38, 38): g += f'<circle cx="{a}" cy="-14" r="15" fill="none" stroke="{INK}" stroke-width="4"/>'+''.join(line(a-c, -14-d, a+c, -14+d, INK, 1.6) for c, d in ((13, 0), (0, 13), (9, 9), (9, -9)))+f'<circle cx="{a}" cy="-14" r="3.5" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


# 1. six lie tight, five slide
W, H = 760, 330
b = [f'<rect width="{W}" height="{H}" fill="{SKY}"/><path d="M0 150 L380 126 L760 176 V{H} H0 Z" fill="#cdd6b6"/><path d="M0 268 H400 L760 306 V{H} H0 Z" fill="{GRASS}"/>']
b.append('<path d="M668 150 v-34 h26 v-24 l9 -20 l9 20 v58 Z" fill="#efe7d5" stroke="#3b3a36" stroke-width="1.4"/><path d="M664 118 l17 -14 l13 12" fill="#b4553a" stroke="#3b3a36" stroke-width="1.2"/><rect x="674" y="130" width="11" height="22" fill="#4d7c5a" stroke="#3b3a36"/>'+''.join(f'<path d="M{x} {y} v-16 l12 -10 l12 10 v16 Z" fill="#e6d6bb" stroke="#3b3a36" stroke-width="1.1"/>' for x, y in ((620, 164), (716, 178), (640, 178))))
b.append(cart(126, 270, 6, 1.12)+donkey(292, 270, .98)+text(126, 166, '6', 26, '#4d7c5a'))
b.append(f'<g transform="rotate(6 542 290)">{cart(518, 290, 4, 1.12, True)}</g>'+donkey(680, 304, .92)+stone(430, 254, 42, 23, STONES[1], 1.4, -24)+f'<path d="M482 212 q-22 2 -30 26 M476 232 q-12 4 -14 14" stroke="{INK}" stroke-width="1.6" fill="none"/>'+text(530, 178, '5', 26, RED))
b.append(person(CARTER, 392, 300, 1.0, -1, 8))
save('1-six.svg', W, H, b, 'On the left a cart with six stones that lie tight, and a donkey; on the right a cart with five stones on a slope, where the stones have begun to slide and one is falling; in the valley a village with a small church that has a new green door')

# 2. the line of the carter
W, H = 760, 300
b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
for y, a, lo, hi in ((104, HEAP, 36, 54), (234, -HEAP, -54, -36)):
    u, x0 = 36, 58
    X = lambda v, lo=lo, u=u, x0=x0: x0+(v-lo)*u
    q, r = book(a, CART)
    b.append(line(X(lo)-26, y, X(hi)+26, y, INK, 2.2))
    for v in range(lo, hi+1): b.append(line(X(v), y-(13 if v % CART == 0 else 5), X(v), y+(13 if v % CART == 0 else 5), INK if v % CART == 0 else '#9b978c', 2.6 if v % CART == 0 else 1.4))
    for v in range(lo, hi+1, CART): b.append(text(X(v), y+33, str(v).replace('-', '−'), 16)+text(X(v), y+54, f'{v//CART} · 6'.replace('-', '−'), 13, BLUE if v == q*CART else '#8b877b'))
    b.append(f'<path d="M{X(q*CART)} {y-18} Q{(X(q*CART)+X(a))/2} {y-30-6*r} {X(a)-3} {y-15}" fill="none" stroke="{RED}" stroke-width="2.6"/><path d="M{X(a)-1} {y-11} l-10 -4 l8 -7 Z" fill="{RED}"/>'+text((X(q*CART)+X(a))/2, y-30-3*r, str(r), 19, RED))
    b.append(f'<circle cx="{X(a)}" cy="{y}" r="6.5" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>'+text(X(a)+(8 if a > 0 else 6), y-(20 if a > 0 else 17), str(a).replace('-', '−'), 17, INK, 'start' if a < 0 else 'middle', 'font-weight="700"'))
save('2-line.svg', W, H, b, 'Two pieces of the number line with a long mark at each multiple of 6; 47 lies 5 steps to the right of 42, which is 7 times 6; minus 47 lies 1 step to the right of minus 48, which is minus 8 times 6')

# 3. one stone comes home
W, H, G = 760, 330, 262
b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="1.7" fill="{MOON}"/>' for x, y in ((50, 60), (130, 30), (240, 76), (330, 34), (450, 62), (560, 24), (650, 66), (716, 30)))]
b.append(f'<path d="M0 {G-30} Q260 {G-52} 480 {G-26} T760 {G+6} V{H} H0 Z" fill="#46523f"/>')
b.append(''.join(stone(20+k*62, G-46, 61, 24, ['#8d8a8c', '#9a9698', '#a29ea0'][k % 3]) for k in range(4))+''.join(stone(268, G-22-24*(k+1), 34, 24, ['#8d8a8c', '#9a9698', '#a29ea0'][k % 3]) for k in range(8)))
b.append(''.join(line(20+62*k, G-70, 20+62*k+61, G-70, SOFT, 1.4, 'stroke-dasharray="4 5" opacity=".7"') for k in range(4))+line(20, G-70, 20, G-46, SOFT, 1.4, 'stroke-dasharray="4 5" opacity=".7"'))
b.append(f'<circle cx="556" cy="{G-46}" r="104" fill="{LIT}" opacity=".13"/>'+donkey(582, G+34, 1.08, -1, True, '#a39a90')+person(CARTER, 664, G+40, 1.05, -1, 24)+f'<rect x="616" y="{G-78}" width="14" height="21" rx="3" fill="{LIT}" stroke="{INK}" stroke-width="1.6"/>')
b.append(person(MASON, 90, G+44, 1.05, 1)+person('oliver', 356, G+46, 1.05, 1, 20)+person('alice', 418, G+46, 1.05, 1)+person(JEXVER, 214, G+44, 1.0, 1))
save('3-back.svg', W, H, b, 'Night at the gate; the second row of the wall is gone and only its outline is left; the carter comes up the hill with a lantern and one hand near his donkey, which carries one single stone; Oliver, Alice, Jexver and the mason are waiting')

# the still of the play
W, H = 420, 260
b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/><rect y="0" width="{W}" height="142" fill="{SKY}"/><rect y="118" width="{W}" height="26" fill="{GRASS}"/>', cart(130, 128, 6, 1.0)+donkey(290, 130, .9)]
b.append(line(24, 200, 396, 200, INK, 2)+''.join(line(24+k*62, 189, 24+k*62, 211, INK, 2.4) for k in range(7))+f'<path d="M272 184 Q296 160 321 182" fill="none" stroke="{RED}" stroke-width="2.6"/><circle cx="324" cy="200" r="6.5" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>'+text(296, 164, '5', 17, RED)+text(272, 236, '42', 15)+text(334, 236, '48', 15))
save('play-still.svg', W, H, b, 'A cart with six stones and a donkey; below it a number line with a mark for each full cart, and an arrow of length 5 from 42 to 47')
