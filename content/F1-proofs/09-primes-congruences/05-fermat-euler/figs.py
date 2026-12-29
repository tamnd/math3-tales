"""The pictures of F1 9.5: ten walks, the letters that change places, the stops of the secret number, the First Reader, the still of the play."""
from math import cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

HUES = (BLUE, RED, GREEN, '#c98f3a', '#7a4a72')


def at(x, y, r, k, n): return round(x+r*sin(2*pi*k/n), 1), round(y-r*cos(2*pi*k/n), 1)


def letter(x, y, n, c, s=1.0): return f'<g transform="translate({x} {y}) scale({s})"><rect x="-27" y="-18" width="54" height="36" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/><path d="M-27 -16 L0 -1 L27 -16" fill="none" stroke="{INK}" stroke-width="1"/>{text(0, 12, str(n), 17, c)}</g>'


def tin(x, y, lid, times, tag, s=1.0):
    """A tea tin with a lid number, a wheel and a tag on a string. The middle of its foot is at (x, y)."""
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-52" y="-84" width="104" height="84" rx="6" fill="#9fb0b8" stroke="{INK}" stroke-width="2.2"/><rect x="-58" y="-100" width="116" height="24" rx="5" fill="#b9c6cc" stroke="{INK}" stroke-width="2.2"/><circle cy="-40" r="19" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><circle cy="-40" r="9" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>{text(-22, -82, str(lid), 19, INK)}{text(26, -82, "× "+str(times), 17, INK)}<path d="M52 -58 q22 -4 30 14" fill="none" stroke="{INK}" stroke-width="1.6"/><path d="M66 -44 h32 v38 h-32 z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>{text(82, -16, str(tag), 25, RED)}</g>'


def ring(x, y, r, n, e, held, size=20, first=GOLD):
    """A ring with n stops. The tag stands at stop e, and the arrows go e stops on. `held` are the numbers one has in hand."""
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>'; stops = [(e*(i+1)-1) % n+1 for i in range(len(held))]
    for a, b in zip(stops, stops[1:], strict=False):
        p, q = at(x, y, r*.93, a, n), at(x, y, r*.93, b, n)
        g += arrow(*(round(v, 1) for v in (p[0]+(q[0]-p[0])*.13, p[1]+(q[1]-p[1])*.13, p[0]+(q[0]-p[0])*.87, p[1]+(q[1]-p[1])*.87)), BLUE, 2.2)
    for k in range(1, n+1):
        p, q = at(x, y, r, k, n), at(x, y, r+size*1.75, k, n); on = k in stops
        g += f'<circle cx="{p[0]}" cy="{p[1]}" r="{size*.86:.1f}" fill="{first if k == 1 else PAPER}" stroke="{BLUE if on else INK}" stroke-width="{3 if on else 1.6}"/>'
        g += text(q[0], round(q[1]+size*.3, 1), str(k), round(size*.9), INK)+(text(p[0], round(p[1]+size*.35, 1), str(held[stops.index(k)]), size, RED) if on else '')
    return g


def reader(x, y, s=1.0, look=1, arm=None):
    """Rulvenna, the First Reader: thin, a white apron, black sleeves, one pair of glasses on her nose and one on her forehead."""
    g = person(('nell', dict(h=130, coat='#2b2a2e', hair='#a9a39a', legs='#3b3a36')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})" fill="none" stroke="{INK}" stroke-width="1.6"><circle cx="3" cy="-113" r="4.6"/><circle cx="13" cy="-113" r="4.2"/><path d="M-13 -115 L-2 -113"/><g stroke="{GOLD}"><circle cx="1" cy="-124" r="4.4"/><circle cx="11" cy="-123" r="4"/></g></g>'


if __name__ == '__main__':
    # ---- 1: the ten walks
    b = [f'<rect width="760" height="430" fill="{PAPER}"/>', f'<rect x="672" y="10" width="62" height="412" rx="10" fill="{GOLD}" fill-opacity=".28"/>']
    for i, a in enumerate(range(1, 11)):
        y = 40+i*39.5; c = HUES[i % 5]
        b += [f'<circle cx="52" cy="{y-7}" r="17" fill="{c}"/>', text(52, y, str(a), 21, PAPER), line(80, y-7, 728, y-7, '#e4dac5', 1.4)]
        for k in range(1, 11):
            v = pow(a, k, 11); x = 55+k*64.8
            b += [f'<circle cx="{x:.1f}" cy="{y-7}" r="{16 if v == 1 else 14}" fill="{GOLD if v == 1 else PAPER}"'+(f' stroke="{INK}" stroke-width="1.6"/>' if v == 1 else '/>'), text(round(x, 1), y, str(v), 21, INK)]
    save('1-walks.svg', 760, 430, b, 'A table with ten rows. Each row begins with a number from 1 to 10 and shows its powers on the clock with eleven hours. The ones are marked. In the tenth column there are only ones')

    # ---- 2: ten letters change places
    b = [f'<rect width="760" height="380" fill="{PAPER}"/>']
    for k in range(1, 11):
        x, z, c = 22+k*68, 22+(4*k % 11)*68, HUES[k % 5]
        b += [text(x, 34, str(k), 24, INK), letter(x, 68, k, c), arrow(x, 92, z, 280, c, 2.6), letter(z, 306, k, c), text(z, 360, str(4*k % 11), 24, INK)]
    b += [f'<rect x="18" y="164" width="68" height="36" rx="8" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', text(52, 189, '· 4', 23, INK)]
    save('2-letters.svg', 760, 380, b, 'Above ten letters lie on the places 1 to 10. Arrows lead each letter to four times its place on the clock with eleven hours. Below there is again one letter on each of the ten places')

    # ---- 3: the stops of the secret number
    b = ['<rect width="760" height="430" fill="#e9e2d2"/>', ring(250, 215, 150, 10, 3, (2, 4, 8, 5, 10, 9, 7), 23)]
    b += [tin(580, 330, 11, 3, 2, 1.35), f'<rect x="440" y="330" width="300" height="12" rx="3" fill="{WOOD}"/>', text(590, 76, '2 · 2 · 2 · 2 · 2 · 2 · 2', 26, BLUE), text(590, 116, '3 · 7   =   21', 26, BLUE)]
    save('3-stops.svg', 760, 430, b, 'A ring with ten stops. The tag 2 stands at the third stop. Arrows go three stops on, to 6, 9, 2, 5, 8 and 1, and at the first stop one holds a 7. Beside it a tin with 11 on the lid and a tag with a 2')

    # ---- 4: the First Reader with the notebook
    b = ['<rect width="760" height="430" fill="#e9e2d2"/><rect y="350" width="760" height="80" fill="#c9bda6"/>']
    b += ['<rect x="116" y="0" width="26" height="150" fill="#4a4a50"/><rect x="66" y="150" width="126" height="206" rx="8" fill="#3b3a40" stroke="#26211f" stroke-width="2"/><rect x="84" y="232" width="90" height="66" rx="6" fill="#26211f"/><path d="M96 292 q-4 -26 14 -42 q2 18 12 14 q-4 -18 12 -26 q0 22 14 24 q14 14 6 30 Z" fill="#d9762c"/><path d="M112 292 q0 -16 12 -24 q14 10 10 24 Z" fill="#f0c24a"/>']
    b += ['<path d="M100 150 q2 -30 28 -30 q26 0 28 30 Z" fill="#8fa3ad" stroke="#26211f" stroke-width="2"/><path d="M156 138 q16 -2 20 -16" fill="none" stroke="#8fa3ad" stroke-width="7" stroke-linecap="round"/>']
    b += [reader(268, 396, 1.75, 1, 4), f'<g transform="rotate(-10 372 246)"><path d="M338 226 L372 232 L406 226 V266 L372 272 L338 266 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><path d="M372 232 V272" stroke="{INK}" stroke-width="1.6"/><path d="M345 238 l20 3 M345 246 l20 3 M345 254 l20 3 M379 241 l20 -3 M379 249 l20 -3" stroke="{BLUE}" stroke-width="1.6"/><path d="M379 260 l20 -3" stroke="{RED}" stroke-width="3"/></g>']
    b += [f'<rect x="424" y="296" width="150" height="12" rx="3" fill="{WOOD}"/><rect x="438" y="308" width="10" height="90" fill="{WOOD}"/><rect x="550" y="308" width="10" height="90" fill="{WOOD}"/><rect x="446" y="232" width="106" height="64" rx="5" fill="#5b5f66" stroke="{INK}" stroke-width="2.4"/><rect x="440" y="220" width="118" height="18" rx="4" fill="#747982" stroke="{INK}" stroke-width="2.4"/>', text(499, 275, '3233', 31, PAPER)]
    b += [person('alice', 632, 398, 1.25, -1), person('oliver', 706, 398, 1.2, -1), cat(40, 408, 1.0, 1)]
    save('4-reader.svg', 760, 430, b, 'Beside a stove with a kettle a thin woman with black sleeves and two pairs of glasses reads an open notebook, and its last line is red. On a table stands the iron box with the number 3233. Alice and Oliver are looking at her')

    # ---- the still of the play
    b = ['<rect width="420" height="236" fill="#e9e2d2"/>', ring(118, 118, 76, 10, 3, (2, 4, 8), 13), tin(296, 184, 11, 3, 2, 1.15), f'<rect x="210" y="184" width="200" height="9" rx="3" fill="{WOOD}"/>', text(118, 124, '2 · 2 · 2', 17, BLUE)]
    save('play-still.svg', 420, 236, b, 'A ring with ten stops, on which one has come from the third to the sixth and the ninth, and a tin with 11 on the lid and a tag with a 2')
