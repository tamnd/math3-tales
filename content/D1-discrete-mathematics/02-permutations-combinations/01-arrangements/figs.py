"""The pictures of D1 2.1. The signals are made of the six flags of the drawer, and all 120 of them are computed."""
from itertools import permutations

from kit import GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text

NAVY, BLUE, YELLOW, BLACK, BROWN = '#26365e', '#1d4ed8', '#e3b21c', '#2b2a2e', '#8a5a2b'
SEA, SKY = '#a9cfdd', '#e6f1f5'


def flag(x, y, w, h, k, edge=1.4):
    """Flag number k of the drawer; (x, y) is the corner at the top left."""
    g = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{(RED, BLUE, YELLOW, "#fff", BLACK, GREEN)[k]}" stroke="{INK}" stroke-width="{edge}"/>'
    if k == 5: g += f'<rect x="{x+edge/2:.1f}" y="{y+h*.3:.1f}" width="{w-edge:.1f}" height="{h*.4:.1f}" fill="#6fa8dc"/><rect x="{x+w*.42:.1f}" y="{y+h*.2:.1f}" width="{w*.16:.1f}" height="{h*.6:.1f}" fill="{BROWN}"/>'
    return g


def hoist(x, y, ks, w=66, h=44, gap=8, top=20, tail=16):
    """A rope with flags, one under the other."""
    end = y+top+len(ks)*(h+gap)+tail
    return line(x, y, x, end, '#8a6a3c', 3) + ''.join(flag(x, y+top+i*(h+gap), w, h, k) for i, k in enumerate(ks))


def fendrisk(x, y, s=1.0, look=1, arm=-50):
    """The officer of the flags: a thin man in a long blue coat with a flat cap."""
    return person(('officer', dict(h=146, coat=NAVY, hair='#d9d4c8', legs='#3b3a36')), x, y, s, look, arm)


def cabinet(x, y, s=1.0, full=(0,)):
    """The cabinet with twelve drawers, in four rows of three; (x, y) is the middle of the foot."""
    g = f'<rect x="-66" y="-132" width="132" height="132" rx="4" fill="{WOOD}" stroke="#6d4f30" stroke-width="3"/>'
    for i in range(12):
        u, v = -58+40*(i % 3), -124+31*(i//3)
        g += f'<rect x="{u}" y="{v}" width="36" height="26" fill="{"#e9d3a8" if i in full else "#c79a63"}" stroke="#6d4f30" stroke-width="1.6"/><circle cx="{u+18}" cy="{v+15}" r="3" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def waves(spots):
    return [f'<path d="M{x} {y} q7 -6 14 0 t14 0" fill="none" stroke="#fff" stroke-width="2"/>' for x, y in spots]


def sail(x, y, c, s=1.0, ks=()):
    """A sailing boat, with a signal on the mast if there is one."""
    g = f'<path d="M-34 0 H34 L24 17 H-24 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><path d="M0 0 V-66" stroke="{INK}" stroke-width="3"/><path d="M-4 -60 V-7 H-28 Z" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
    g += ''.join(flag(2, -65+18*i, 22, 15, k, 1) for i, k in enumerate(ks))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


if __name__ == '__main__':
    # ---- 1: the platform of the tower
    b = [f'<rect width="800" height="470" fill="{SKY}"/><rect y="176" width="800" height="240" fill="{SEA}"/>', '<path d="M0 176 C60 150 130 150 190 176 Z" fill="#bcd0a4"/><path d="M640 176 C690 142 760 142 800 158 V176 Z" fill="#bcd0a4"/>']
    b += waves(((20, 206), (240, 200), (350, 230), (560, 256), (640, 260), (480, 196), (120, 212)))
    b += [sail(76, 238, RED, .8), sail(300, 206, GOLD, .5), sail(610, 222, GREEN, .7), sail(716, 200, BLUE, .5)]
    b += ['<path d="M0 372 C200 340 600 340 800 372 V470 H0 Z" fill="#cbbfa8" stroke="#8c8274" stroke-width="3"/>', *(f'<path d="M{x} {366-22*(1-((x-400)/400)**2):.0f} L{400+(x-400)*1.25:.0f} 470" stroke="#a89c86" stroke-width="1.6"/>' for x in range(40, 800, 90))]
    b += ['<path d="M0 300 C200 270 600 270 800 300" fill="none" stroke="#6d4f30" stroke-width="7"/>', *(f'<path d="M{x} {299-23*(1-((x-400)/400)**2):.0f} V{372-23*(1-((x-400)/400)**2):.0f}" stroke="#6d4f30" stroke-width="5"/>' for x in range(20, 800, 76))]
    b += ['<path d="M392 430 V0" stroke="#7a5a3a" stroke-width="13"/><path d="M392 60 H470" stroke="#7a5a3a" stroke-width="7"/><path d="M466 60 V420" stroke="#8a6a3c" stroke-width="3"/>']
    b += [cabinet(286, 432, 1.05), fendrisk(706, 428, 1.22, -1, 48)]
    b += [flag(616, 214, 46, 34, 0), '<path d="M664 210 L656 296" stroke="#6d4f30" stroke-width="4" stroke-linecap="round"/>']
    b += [person('abel', 62, 432, 1.18, 1), person('alice', 136, 436, 1.25, 1, -40), person('oliver', 552, 440, 1.25, 1, -36), cat(200, 438, 1.1)]
    save('1-tower.svg', 800, 470, b, 'A round platform high over the harbour, with a mast and a cabinet with twelve drawers. A thin man in a blue coat stands at the railing with a red flag. Alice, Oliver, the professor and the cat have come up to him')

    # ---- 2: the same flags, upside down
    b = [f'<rect width="760" height="380" fill="{SKY}"/><rect y="286" width="760" height="94" fill="{SEA}"/>', *waves(((90, 330), (330, 350), (700, 322), (470, 346), (180, 356)))]
    for x, ks, c in ((60, (0, 1, 2), GREEN), (430, (2, 1, 0), GOLD)):
        b += [f'<path d="M{x} 20 V330" stroke="#7a5a3a" stroke-width="10"/><path d="M{x} 30 H{x+46}" stroke="#7a5a3a" stroke-width="6"/>', hoist(x+42, 30, ks, 84, 56, 10, 18, 60)]
        b += [sail(x+232, 316, c, .95), f'<rect x="{x+134}" y="112" width="182" height="62" rx="16" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><path d="M{x+210} 173 L{x+226} 210 L{x+236} 173 Z" fill="{PAPER}"/><path d="M{x+210} 174 L{x+226} 210 L{x+236} 174" fill="none" stroke="{INK}" stroke-width="2"/>']
        b += [f'<path d="M{x+186} 144 l14 15 l28 -34" fill="none" stroke="{GREEN}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" transform="translate(18 1)"/>' if x < 100 else text(x+225, 160, '?', 48, RED)]
    b += [line(380, 24, 380, 270, SOFT, 2)]
    save('1-upside.svg', 760, 380, b, 'Two masts with the same three flags. On the left red is over blue and blue over yellow, and a boat answers with a tick. On the right yellow is at the top and red at the bottom, and the boat answers with a question mark')

    # ---- 3: the drawer gets emptier
    b = []
    for r, (gone, n) in enumerate((((), 6), ((2,), 5), ((2, 0), 4))):
        y = 20+118*r
        b += [f'<path d="M20 {y} H516 V{y+92} H20 Z" fill="#c79a63" stroke="#6d4f30" stroke-width="3"/><path d="M30 {y+10} H506 V{y+82} H30 Z" fill="#f4e8d0" stroke="#6d4f30" stroke-width="1.5"/>']
        for k in range(6):
            x = 42+78*k
            b += [flag(x, y+23, 66, 46, k)] if k not in gone else [f'<rect x="{x}" y="{y+23}" width="66" height="46" fill="none" stroke="#a5835a" stroke-width="2" stroke-dasharray="6 6"/>']
        b += [text(566, y+63, n, 50), f'<path d="M604 {y+46} h42 m-12 -9 l12 9 l-12 9" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>']
    b += [line(668, 10, 668, 366, '#8a6a3c', 4)] + [flag(668, 34+118*r, 84, 58, k) for r, k in enumerate((2, 0, 4))]
    save('1-drawer.svg', 770, 376, b, 'Three times the same drawer. First it has six flags, then the yellow one is gone, and then the red one as well. The numbers 6, 5 and 4 stand beside it, and the rope has yellow, red and black')

    # ---- 4: six orders
    b = []
    for i, ks in enumerate(permutations(range(3))):
        b += [hoist(34+122*i, 8, ks, 74, 50, 8, 18, 14)]
    save('1-six.svg', 760, 226, b, 'Six ropes with a red, a blue and a yellow flag. The order of the three flags is different on each rope')

    # ---- 5: all 120 signals
    b = []
    for i, ks in enumerate(permutations(range(6), 3)):
        x, y = 16+39*(i % 20)-1, 16+82*(i//20)
        if list(ks) == sorted(ks): b += [f'<rect x="{x-5}" y="{y-7}" width="36" height="74" rx="4" fill="#f3dfa6" stroke="{INK}" stroke-width="2"/>']
        b += [flag(x, y+21*j, 26, 18, k, 1) for j, k in enumerate(ks)]
    save('1-all.svg', 800, 506, b, 'All 120 signals in six rows of twenty. In each row the top flag stays the same. Twenty signals have a yellow frame, ten of them in the first row')

    # ---- the play, before it starts
    b = [f'<rect width="418" height="250" fill="{SKY}"/><rect y="196" width="418" height="54" fill="{SEA}"/>', *waves(((30, 226), (330, 220), (250, 240)))]
    b += ['<path d="M40 8 V214" stroke="#7a5a3a" stroke-width="9"/><path d="M40 16 H74" stroke="#7a5a3a" stroke-width="5"/>', hoist(70, 16, (2, 1), 72, 42, 8, 8, 60)]
    b += [f'<rect x="78" y="124" width="72" height="42" fill="none" stroke="{SOFT}" stroke-width="2.5" stroke-dasharray="6 6"/>']
    b += [f'<path d="M232 196 H384 L362 230 H254 Z" fill="{GREEN}" stroke="{INK}" stroke-width="2"/><path d="M308 196 V60" stroke="{INK}" stroke-width="4"/><path d="M302 72 V188 H246 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>', text(308, 222, '47', 28, '#fff')]
    save('play-still.svg', 418, 250, b, 'A boat with the number 47 on its side. The rope of the tower has a yellow and a blue flag, and the third place is free')
