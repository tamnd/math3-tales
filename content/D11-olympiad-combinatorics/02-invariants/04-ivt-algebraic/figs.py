"""The pictures of D11 2.4. The dots and the squares are the ones of sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, arrow, cat, line, person, save, text
from sums import DOTS, crank, shown

COATS = ('#4f7f9b', '#d9a41c', '#5f8f6b')


def card(x, y, s, w=62, h=78, size=26, c='#fffdf4', edge=INK):
    """A card with a number; (x, y) is its middle."""
    return f'<rect x="{x-w/2:.1f}" y="{y-h/2:.1f}" width="{w}" height="{h}" rx="6" fill="{c}" stroke="{edge}" stroke-width="2.4"/>'+text(x, y+size*.36, str(s).replace('-', '−'), size)


def prize(x, y, c=GREEN, s=1.0):
    """A lamp of Edmund & Sons on a chain, with a shade and a brown label; (x, y) is the hook."""
    g = f'<path d="M0 0 V22" stroke="{INK}" stroke-width="2.4"/><circle cy="50" r="9" fill="#ffe79a" stroke="{GOLD}"/><path d="M-10 22 H10 L26 50 H-26 Z" fill="{c}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M20 50 L27 64" stroke="{INK}"/><rect x="18" y="62" width="25" height="13" fill="#c08a4e" stroke="{INK}" transform="rotate(12 28 66)"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def changer(x, y, s=1.0, look=1, arm=(40, -66)):
    """The changer: a thin man in a long blue-green coat, with half-moon spectacles low on his nose."""
    ax, ay = arm
    g = '<path d="M-6 -24 V-3 H2 M7 -24 V-3 H15" fill="none" stroke="#3b3a36" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M-11 -104 H11 L17 -20 H-17 Z" fill="#3f6b70" stroke="#3f6b70" stroke-width="5" stroke-linejoin="round"/><path d="M2 -104 L4 -20" stroke="#fff" stroke-width="1.6" opacity=".6"/>'
    g += f'<path d="M6 -98 L{ax} {ay}" stroke="{PAPER}" stroke-width="11.5" stroke-linecap="round"/><path d="M6 -98 L{ax} {ay}" stroke="#3f6b70" stroke-width="8.6" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="4.8" fill="{SKIN}"/>'
    g += f'<ellipse cx="2" cy="-124" rx="14" ry="17" fill="{SKIN}"/><path d="M-12 -120 C-20 -122 -19 -134 -11 -136 C-13 -128 -10 -122 -10 -114 Z" fill="#cfcac0" stroke="#a9a498"/><path d="M15 -126 l7 6 l-7 2 Z" fill="{SKIN}"/><circle cx="6" cy="-128" r="1.7" fill="{INK}"/><circle cx="13" cy="-128" r="1.7" fill="{INK}"/>'
    g += f'<path d="M1 -122 h9 a4.5 4.5 0 0 1 -9 0 Z M12 -122 h9 a4.5 4.5 0 0 1 -9 0 Z" fill="#dff0f5" stroke="{INK}" stroke-width="1.4"/><path d="M1 -122 L-10 -126" stroke="{INK}" stroke-width="1.2"/><path d="M6 -112 q4 2 8 0" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def box(x, y, s=1.0):
    """The box with the crank; (x, y) is the middle of its foot."""
    g = f'<rect x="-66" y="-96" width="132" height="90" rx="6" fill="#a8743f" stroke="{INK}" stroke-width="2.6"/><path d="M-66 -66 H66 M-66 -36 H66" stroke="#8a5a2b" stroke-width="2"/><rect x="-54" y="-101" width="46" height="9" rx="3" fill="{INK}"/><rect x="8" y="-101" width="46" height="9" rx="3" fill="{INK}"/><path d="M-54 -22 H-8 V-8 H-54 Z M8 -22 H54 V-8 H8 Z" fill="#3b2a1c"/>'
    g += f'<path d="M66 -52 H86 V-84" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><circle cx="86" cy="-88" r="8" fill="{RED}" stroke="{INK}" stroke-width="2"/><rect x="-74" y="-6" width="148" height="8" rx="3" fill="#6b4526"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def cells(x, y, w, h, d, c):
    """A field of w times h small squares."""
    return f'<rect x="{x}" y="{y}" width="{w*d}" height="{h*d}" fill="{c}"/><path d="{" ".join(f"M{x+i*d} {y} V{y+h*d}" for i in range(w+1))} {" ".join(f"M{x} {y+i*d} H{x+w*d}" for i in range(h+1))}" stroke="#fff" stroke-width="1.3"/><rect x="{x}" y="{y}" width="{w*d}" height="{h*d}" fill="none" stroke="{INK}" stroke-width="2"/>'


if __name__ == '__main__':
    # ---- 1: the table of the changer
    b = ['<rect width="800" height="450" fill="#efdcb8"/><path d="M0 326 H800 V450 H0 Z" fill="#9a7450"/>', *(line(0, y, 800, y, '#7d5c3e', 1.8) for y in (350, 382, 418))]
    b += ['<path d="M24 34 H150 V212 H24 Z" fill="#22304d" stroke="#8a5a2b" stroke-width="8"/><path d="M24 156 H150 V212 H24 Z" fill="#2f4f6e"/><path d="M87 34 V212 M24 122 H150" stroke="#8a5a2b" stroke-width="5"/><circle cx="60" cy="76" r="11" fill="#f7e9b8"/>', prize(470, 0, '#e9c03a', 1.5)]
    b += [changer(284, 392, 1.86, 1, (34, -72)), '<rect x="236" y="296" width="400" height="16" fill="#b98a55" stroke="#6b4526" stroke-width="2"/><path d="M262 312 V414 M610 312 V414" stroke="#6b4526" stroke-width="12"/>', box(372, 290, .74)]
    b += ['<path d="M446 280 H624 V296 H446 Z" fill="#8a5a2b" stroke="#6b4526" stroke-width="2"/>', *(card(478+57*i, 242, n, 50, 74, 28) for i, n in enumerate((3, 4, 12)))]
    b += [person('oliver', 170, 430, 1.42, 1, 34), person('alice', 706, 432, 1.4, -1, -46), person('abel', 768, 424, 1.18, -1, -64), cat(92, 432, 1.1)]
    save('4-box.svg', 800, 450, b, 'A thin man with half-moon spectacles stands behind a table and puts his hand on a wooden box with a crank. Beside it is a stand with three cards: 3, 4 and 12. A lamp with a yellow shade hangs over the table. Oliver holds out his hand on the left, Alice and the professor look on from the right')

    # ---- 2: the dots and the saucer
    d, cx, cy = 34, 270, 250
    b = [f'<rect x="8" y="8" width="524" height="484" rx="6" fill="#fffdf6" stroke="{SOFT}" stroke-width="2"/>', *(line(cx+d*i, 14, cx+d*i, 486, '#cfd9e2', 1.2) for i in range(-7, 8)), *(line(14, cy+d*i, 526, cy+d*i, '#cfd9e2', 1.2) for i in range(-6, 7))]
    b += [f'<circle cx="{cx}" cy="{cy}" r="{5*d}" fill="#8fb4c8" fill-opacity=".28" stroke="{BLUE}" stroke-width="4"/><circle cx="{cx}" cy="{cy}" r="{3.1*d:.1f}" fill="none" stroke="{BLUE}" stroke-width="1.8" stroke-opacity=".6"/>', line(20, cy, 520, cy, INK, 2.2), line(cx, 20, cx, 480, INK, 2.2)]
    for i, (x, y) in enumerate(DOTS):
        px, py = cx+d*float(x), cy-d*float(y)
        b += [f'<circle cx="{px:.1f}" cy="{py:.1f}" r="8" fill="{RED if i < 5 else "#fff"}" stroke="{RED}" stroke-width="3"/>', text(round(cx+d*1.18*float(x), 1), round(cy-d*1.18*float(y)+(8 if i else -8), 1), i+1, 24, RED)]
    for i, (x, y) in enumerate(DOTS):
        yy = 66+76*i
        b += [text(576, yy+8, i+1, 24, RED), card(640, yy, shown(x), 92, 50, 21), card(740, yy, shown(y), 92, 50, 21)]
    save('4-dots.svg', 800, 500, b, 'On squared paper lies a saucer that one can see through, with its middle on the crossing of two lines. Five red dots and a sixth empty one lie on its rim. On the right stand six pairs of cards: 5 and 0, 3 and 4, -1.4 and 4.8, -4.68 and 1.76, -4.216 and -2.688, -0.3792 and -4.9856')

    # ---- 3: the wheel in the box
    b = ['<rect width="780" height="372" fill="#fbf4e4"/>']
    for mx, p, q in ((198, DOTS[1], None), (582, DOTS[1], DOTS[2])):
        r, my, u = 150, 190, 30
        b += [f'<rect x="{mx-178}" y="12" width="356" height="348" rx="8" fill="#a8743f" stroke="{INK}" stroke-width="2.6"/><circle cx="{mx}" cy="{my}" r="{r+8}" fill="#f3e3c3" stroke="#6b4526" stroke-width="4"/>']
        for pt, strong in ((p, q is None), (q, True)):
            if pt is None: continue
            x, y = mx+u*float(pt[0]), my-u*float(pt[1])
            c = RED if strong else '#b9a88a'
            b += [f'<path d="M{mx} {my} H{x:.1f} V{y:.1f} Z" fill="{c}" fill-opacity=".16" stroke="{c}" stroke-width="2"/>', line(mx, my, round(x, 1), round(y, 1), c, 5), f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{c}"/>', text(round((mx+x)/2, 1), my+24, shown(pt[0]).replace('-', '−'), 21, c if strong else '#7d6b4c'), text(round(x+(20 if x > mx else -24), 1), round((my+y)/2+7, 1), shown(pt[1]), 21, c if strong else '#7d6b4c')]
        b += [f'<circle cx="{mx}" cy="{my}" r="6" fill="{INK}"/>']
    b += [f'<path d="M{582+48:.0f} 62 A 137 137 0 0 0 {582+2:.0f} 53" fill="none" stroke="{BLUE}" stroke-width="4"/><path d="M572 54 l15 -8 l1 15 Z" fill="{BLUE}"/>', arrow(380, 190, 400, 190, INK, 4, 11)]
    save('4-wheel.svg', 780, 372, b, 'The open box, twice. Inside is a round board with a red thread from the middle to a pin. On the left the pin is 3 to the right and 4 up. On the right the board has turned, and the pin is 1.4 to the left and 4.8 up. The thread is as long as before')

    # ---- 4: 169 and 196
    b, u = ['<rect width="800" height="430" fill="#fbf4e4"/><path d="M400 20 V410" stroke="#d8d2c2" stroke-width="3" stroke-dasharray="4 8"/>'], 13
    for x0, nums, n in ((24, (3, 4, 12), 13), (424, (4, 6, 12), 14)):
        x = x0
        for k, m in zip(nums, COATS, strict=True):
            b += [cells(x, 176-k*u, k, k, u, m), text(x+k*u/2, 202, k, 24)]; x += k*u+26
        b += [arrow(x0+110, 214, x0+110, 240, INK, 4, 11)]
        left = [m for k, m in zip(nums, COATS, strict=True) for _ in range(k*k)]
        assert len(left) == n*n
        b += [f'<rect x="{x0+140+u*(i % n)}" y="{218+u*(i//n)}" width="{u-1.2}" height="{u-1.2}" fill="{left[i]}"/>' for i in range(n*n)]
        b += [f'<rect x="{x0+140-1}" y="217" width="{n*u+1}" height="{n*u+1}" fill="none" stroke="{INK}" stroke-width="2.4"/>', text(x0+70, 330, n*n, 38, RED if n == 14 else INK)]
    save('4-squares.svg', 800, 430, b, 'On the left three squares with the sides 3, 4 and 12, and below them all their cells in one square with the side 13: 169. On the right the squares with the sides 4, 6 and 12, and their cells in one square with the side 14: 196')

    # ---- 5: the thread through the room
    b, u, ox, oy = ['<rect width="720" height="292" fill="#fbf4e4"/>'], 45, 40, 236
    P = lambda a, c, h: (ox+u*a+22*c, oy-u*.82*h-13*c)  # noqa: E731
    A, B, C, D = P(0, 0, 0), P(12, 0, 0), P(12, 4, 0), P(0, 4, 0)
    E, G, H, J = P(0, 0, 3), P(12, 0, 3), P(12, 4, 3), P(0, 4, 3)
    path = lambda *q: 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in q)  # noqa: E731
    b += [f'<path d="{path(A, B, C, D)} Z" fill="#e3c9a4"/><path d="{path(A, D, J, E)} Z M{path(D, C, H, J)[1:]} Z" fill="#cfdde6" fill-opacity=".7"/><path d="{path(D, A)} M{path(D, C)[1:]} M{path(D, J)[1:]}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 6"/><path d="{path(A, B, G, E)} Z M{path(B, C, H, G)[1:]} M{path(E, J, H)[1:]}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linejoin="round"/>']
    b += [f'<path d="{path(A, C)}" stroke="#8a5a2b" stroke-width="2.6" stroke-dasharray="3 6"/>', line(*A, *H, RED, 5), *(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{RED}"/>' for x, y in (A, H))]
    b += [text((A[0]+B[0])/2, oy+30, 12, 26), text((B[0]+C[0])/2+24, (B[1]+C[1])/2+18, 4, 26), text(C[0]+24, (C[1]+H[1])/2+8, 3, 26), text(200, 168, 13, 30, RED)]
    save('4-room.svg', 720, 292, b, 'A long box, 12 long, 4 deep and 3 high. A red thread goes through it from the front corner on the left below to the back corner on the right above. It is 13 long')

    # ---- the still picture of the play
    b = ['<rect x="4" y="4" width="410" height="284" rx="8" fill="#e3c9a4" stroke="#6b4526" stroke-width="3"/>', *(card(74+92*i, 54, n, 80, 66, 28, '#fff', RED if i < 2 else INK) for i, n in enumerate((3, 4, 12)))]
    b += ['<rect x="312" y="20" width="92" height="70" rx="6" fill="#c08a4e" stroke="#6b4526" stroke-width="2"/>', *(text(358, 40+21*i, n, 19, '#fff') for i, n in enumerate((0, 5, 12)))]
    mx, my, r = 209, 192, 78
    b += [f'<circle cx="{mx}" cy="{my}" r="{r}" fill="#fffdf6" stroke="{BLUE}" stroke-width="4"/>', line(mx-r, my, mx+r, my, SOFT, 1.6), line(mx, my-r, mx, my+r, SOFT, 1.6)]
    for (x, y), c in ((DOTS[1], '#b9a88a'), (crank(3, 4), RED)):
        px, py = round(mx+r*float(x)/5, 1), round(my-r*float(y)/5, 1)
        b += [line(mx, my, px, py, c, 4), f'<circle cx="{px}" cy="{py}" r="8" fill="{c}"/>']
    save('play-still.svg', 418, 292, b, 'Three cards with the numbers 3, 4 and 12 and a brown label with the numbers 0, 5 and 12. Below is a wheel with two threads of the same length')
