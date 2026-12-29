"""The pictures of P1 3.6: the coins on the quay, the fee sorted by coins, nine coins on the sill, the square as a machine, and the play."""
from math import sqrt

from kit import BLUE, GOLD, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text
from sums import STEPS, below, thick

GREY, WATER, STONE, LAMP = '#8b8f98', '#b9c9cf', '#cfc6b4', '#f5cf5b'
MASTER = ('sorrel', dict(coat='#2b3a4a', hair='#9a9a9a'))


def coin(x, y, r=9):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r*.55:.1f}" fill="none" stroke="{INK}" stroke-width="1"/>'


def bollard(x, y):
    return f'<path d="M{x-11} {y} V{y-30} H{x+11} V{y} Z" fill="#4a4f55" stroke="{INK}" stroke-width="2"/><rect x="{x-17}" y="{y-40}" width="34" height="13" rx="6" fill="#5d636a" stroke="{INK}" stroke-width="2"/>'


def ruler(x, y, turn):
    return f'<rect x="{x}" y="{y}" width="8" height="66" rx="1" transform="rotate({turn} {x+4} {y+64})" fill="#d3a93f" stroke="{INK}" stroke-width="1.4"/>'


if __name__ == '__main__':
    # ---- 1: the quay
    def X(m): return 360 + 5.35 * m
    b = ['<rect width="720" height="390" fill="#e4ebec"/>', f'<rect y="318" width="720" height="72" fill="{WATER}"/>', f'<rect y="196" width="720" height="122" fill="{STONE}" stroke="{INK}" stroke-width="2"/>', *(line(x, 292, x, 318, '#a59b86', 1.6) for x in range(30, 720, 60)), line(0, 292, 720, 292, '#a59b86', 1.6)]
    b += [line(X(-60), 246, X(60), 246, '#fff', 4), *(line(X(m), 238 if m % 10 else 232, X(m), 254 if m % 10 else 260, '#fff', 1.6 if m % 10 else 3) for m in range(-60, 61))]
    b += [bollard(360, 238), *(coin(X(m), 246, 8.6) for m in STEPS[1:]), cat(X(9.5), 240, .62)]
    b += [text(X(m), 284, s, 17, INK) for m, s in ((-60, '11.00'), (-30, '11.30'), (0, '12.00'), (30, '12.30'), (60, '13.00'))]
    b += [person('oliver', 640, 224, .98, -1, 30), person('alice', 530, 224, .98, -1, 45), text(X(-30), 212, '?', 44, RED, extra=' font-weight="700"')]
    b += [f'<path d="M{X(0)} 338 V348 H{X(19)} V338" fill="none" stroke="{RED}" stroke-width="2.4"/>', text(X(9.5), 370, '19', 19, RED), f'<path d="M{X(57)} 338 V348 H{X(60)} V338" fill="none" stroke="{RED}" stroke-width="2.4"/>', text(X(58.5), 370, '3', 19, RED)]
    b += [f'<path d="M{x} {y} q9 -6 18 0 t18 0" fill="none" stroke="#fff" stroke-width="2"/>' for x, y in ((40, 350), (190, 372), (530, 352))]
    save('6-quay.svg', 720, 390, b, 'A chalk line on the quay with noon in the middle; to the right ten coins lie on it, the first one after nineteen steps, the last ones close together; the cat lies in the first gap, and to the left there is nothing')

    # ---- 2: the fees
    def U(z): return 96 + 57 * z
    def V(d): return 330 - 640 * d
    b = ['<rect width="720" height="400" fill="#faf8f3"/>']
    for k in range(10):
        h = below(k + 1) - below(k)
        b += [f'<rect x="{U(k)}" y="{V(h):.1f}" width="57" height="{330-V(h):.1f}" fill="{LAMP if k < 4 else "#d9dbe0"}" stroke="{INK}" stroke-width="1.8"/>']
    curve = 'M' + ' L'.join(f'{U(z/40):.1f} {V(thick(z/40)):.1f}' for z in range(5, 401))
    b += [f'<path d="{curve}" fill="none" stroke="{RED}" stroke-width="3.4"/>', line(U(0), V(.1), U(10), V(.1), BLUE, 3, ' stroke-dasharray="9 6"')]
    b += [arrow(U(0), 330, 704, 330, INK, 2, 9), arrow(U(0), 330, U(0), 24, INK, 2, 9), *(line(U(0) - 6, V(d), U(0) + 6, V(d), INK, 2) + text(U(0) - 12, V(d) + 6, s, 18, INK, 'end') for d, s in ((.1, '1/10'), (.2, '2/10'), (.3, '3/10'), (.4, '4/10')))]
    b += [text(U(k), 354, k, 18, INK) for k in range(11)]
    b += [coin(U(k + .5), 376, 7) for k in range(10)]
    save('6-fees.svg', 720, 400, b, 'Ten columns, one for each coin of the fee: the first is higher than three tenths, and they fall to one twentieth; a dashed line at one tenth, and a red curve that shoots up at nought')

    # ---- 3: nine coins
    b = ['<rect width="720" height="400" fill="#dfe0d6"/>', '<rect y="352" width="720" height="48" fill="#cfc6b4"/>', line(0, 352, 720, 352, INK, 2)]
    b += [f'<rect x="40" y="24" width="440" height="216" fill="#3f4a55" stroke="{INK}" stroke-width="3"/>', person(MASTER, 300, 280, 1.3, 1, 40), ruler(356, 84, 24), '<rect x="40" y="240" width="440" height="112" fill="#dfe0d6"/>', line(0, 352, 720, 352, INK, 2), f'<rect x="20" y="226" width="480" height="18" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']
    b += [f'<circle cx="112" cy="104" r="46" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>', *(f'<path d="M112 64 v7" stroke="{INK}" stroke-width="2.4" transform="rotate({30*k} 112 104)"/>' for k in range(12)), f'<path d="M112 104 V82" stroke="{INK}" stroke-width="5" stroke-linecap="round" transform="rotate(331.5 112 104)"/><path d="M112 104 V70" stroke="{INK}" stroke-width="3" stroke-linecap="round" transform="rotate(18 112 104)"/>', text(112, 176, '11.03', 21, '#fff')]
    b += [coin(70 + 47 * k, 214, 12) for k in range(9)]
    b += [person('oliver', 560, 374, 1.15, -1, 40), person('alice', 660, 374, 1.15, -1), *(coin(66 + 34 * k, 376, 10) for k in range(5))]
    save('6-nine.svg', 720, 400, b, 'At the window of the harbour office nine coins lie in a row on the sill, the clock stands at three minutes past eleven, and the harbour master holds her ruler; five coins lie apart')

    # ---- 4: the machine
    def A(x): return 390 + 270 * x
    def B(z): return 330 - 28 * z
    r2, r4 = sqrt(.2), sqrt(.4)
    para = 'M' + ' L'.join(f'{A(k/50):.1f} {B(10*(k/50)**2):.1f}' for k in range(-50, 51))
    b = ['<rect width="720" height="400" fill="#faf8f3"/>', f'<rect x="{A(-1)}" y="{B(4)}" width="{A(r4)-A(-1):.1f}" height="{B(2)-B(4)}" fill="{LAMP}" opacity=".6"/>']
    b += [f'<rect x="{x0:.1f}" y="{B(4)}" width="{A(r4)-A(r2):.1f}" height="{330-B(4)}" fill="{LAMP}" opacity=".6"/>' for x0 in (A(-r4), A(r2))]
    b += [line(A(-1), 330, A(1), 330, INK, 2.2), line(A(-1), 330, A(-1), 34, INK, 2.2), line(A(0), 330, A(0), 60, GREY, 1.4, ' stroke-dasharray="4 5"')]
    b += [line(A(-1) - 6, B(z), A(-1) + 6, B(z), INK, 2) + text(A(-1) - 14, B(z) + 6, z, 18, INK, 'end') for z in (0, 2, 4, 6, 8, 10)]
    b += [text(A(x), 356, s, 18, INK) for x, s in ((-1, '11.00'), (-.5, '11.30'), (0, '12.00'), (.5, '12.30'), (1, '13.00'))]
    b += [f'<path d="{para}" fill="none" stroke="{BLUE}" stroke-width="4"/>', line(A(-1), B(2), A(-1), B(4), RED, 8), *(line(x0, 330, x1, 330, RED, 8) for x0, x1 in ((A(-r4), A(-r2)), (A(r2), A(r4))))]
    for s in (-1, 1):
        b += [arrow(A(s * .54), 268, A(s * .54), 318, RED, 2.6, 9)]
    b += [coin(66, 42, 11), arrow(A(-1) + 12, B(3), A(-.62), B(3), RED, 2.6, 9), arrow(A(-.5), B(3), A(.5), B(3), RED, 2.6, 9)]
    save('6-map.svg', 720, 400, b, 'The fee over the delay is a bowl; the window from two to four coins on the left edge comes from two stretches on the ground, one before noon and one after noon')

    # ---- the play
    def P(k): return 320 + 28 * k
    para = 'M' + ' L'.join(f'{P(k/5):.1f} {196-1.5*(k/5)**2:.1f}' for k in range(-50, 51))
    b = ['<rect width="640" height="260" fill="#faf8f3"/>', f'<rect x="{P(-10)}" y="{196-1.5*49}" width="560" height="{1.5*33}" fill="{LAMP}" opacity=".5"/>', f'<path d="{para}" fill="none" stroke="{BLUE}" stroke-width="3.4"/>']
    b += [f'<rect x="{P(k)}" y="200" width="28" height="26" fill="{LAMP if 4 <= k < 7 else PAPER}" stroke="{INK}" stroke-width="1.6"/>' for k in range(-10, 10)]
    b += [text(P(-5.5), 220, '?', 24, RED, extra=' font-weight="700"'), text(320, 250, '12.00', 18, INK), coin(320, 30, 12)]
    save('play-still.svg', 640, 260, b, 'Twenty boxes for the delays with the bowl of the fee above them; three boxes on the right are marked, and on the left stands a question mark')
