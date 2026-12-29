"""The pictures of D11 2.2. The states of the cups are the ones of sums.py."""
from itertools import combinations
from math import cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, RED, SKIN, cat, line, person, save, text
from sums import NEW, OLD, ROOMS, SHOW, turn

CUPS = ('#4f7f9b', '#d9a41c', '#8c5a78', '#5f8f6b', '#c26a3a', '#6b6aa0', '#b04a5a')


def cup(x, y, up, c, s=1.0):
    """A cup on the table, upright or upside down; (x, y) is the middle of its foot on the table."""
    if up: g = f'<path d="M26 -56 C52 -58 50 -20 20 -22" fill="none" stroke="{INK}" stroke-width="9"/><path d="M26 -56 C52 -58 50 -20 20 -22" fill="none" stroke="{c}" stroke-width="6"/><path d="M-32 -68 L-19 -3 H19 L32 -68 Z" fill="{c}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><ellipse cy="-68" rx="32" ry="7" fill="#f6efe0" stroke="{INK}" stroke-width="2"/>'
    else: g = f'<path d="M26 -16 C52 -14 50 -52 20 -50" fill="none" stroke="{INK}" stroke-width="9"/><path d="M26 -16 C52 -14 50 -52 20 -50" fill="none" stroke="{c}" stroke-width="6"/><path d="M-32 -3 L-19 -66 H19 L32 -3 Z" fill="{c}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M-13 -66 V-72 H13 V-66" fill="{c}" stroke="{INK}" stroke-width="2"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'


def shelf(x, y, w, n):
    """A shelf with n small cups, no two of them side by side alike."""
    step = w/n
    return f'<rect x="{x}" y="{y}" width="{w}" height="7" fill="#8a5a2b"/>' + ''.join(cup(x+step*(i+.5), y, i % 3 != 1, CUPS[(3*i+int(y)) % 7], .34+.05*(i % 3)) for i in range(n))


def prize(x, y, c=GREEN, s=1.0):
    """A lamp of Edmund & Sons on a chain, with a shade and a brown label; (x, y) is the hook."""
    g = f'<path d="M0 0 V22" stroke="{INK}" stroke-width="2.4"/><circle cy="50" r="9" fill="#ffe79a" stroke="{GOLD}"/><path d="M-10 22 H10 L26 50 H-26 Z" fill="{c}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M20 50 L27 64" stroke="{INK}"/><rect x="18" y="62" width="25" height="13" fill="#c08a4e" stroke="{INK}" transform="rotate(12 28 66)"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def turner(x, y, s=1.0, look=1, arms=((34, -66), (22, -60))):
    """The cup turner: an old man in a brown waistcoat with rolled sleeves."""
    g = '<path d="M-7 -40 V-3 H1 M8 -40 V-3 H16" fill="none" stroke="#4a4a55" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    (ax, ay), (bx, by) = arms
    g += f'<path d="M-6 -92 L{bx} {by}" stroke="#d9d4c6" stroke-width="9" stroke-linecap="round"/><circle cx="{bx}" cy="{by}" r="5" fill="{SKIN}"/>'
    g += '<path d="M-13 -98 H13 L17 -38 H-17 Z" fill="#fff" stroke="#c9c2b0" stroke-width="3" stroke-linejoin="round"/><path d="M-14 -98 H-2 L4 -78 L8 -98 H13 L17 -38 H-17 Z" fill="#7a5230" stroke="#7a5230" stroke-width="3" stroke-linejoin="round"/>'
    g += f'<path d="M8 -92 L{(8+ax)/2:.0f} {(ay-92)/2+6:.0f}" stroke="#c9c2b0" stroke-width="13" stroke-linecap="round"/><path d="M8 -92 L{(8+ax)/2:.0f} {(ay-92)/2+6:.0f}" stroke="#fff" stroke-width="10" stroke-linecap="round"/><path d="M{(8+ax)/2:.0f} {(ay-92)/2+6:.0f} L{ax} {ay}" stroke="{SKIN}" stroke-width="7" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/>'
    g += f'<circle cy="-118" r="16" fill="{SKIN}"/><path d="M-16 -116 C-23 -120 -18 -130 -11 -129 C-10 -122 -11 -115 -14 -110 Z" fill="#e4e1d8" stroke="#bdb8aa"/><circle cx="4" cy="-119" r="1.7" fill="{INK}"/><circle cx="11" cy="-119" r="1.7" fill="{INK}"/><path d="M1 -124 h6 M9 -124 h5" stroke="#bdb8aa" stroke-width="2.4"/><path d="M4 -110 q4 2 8 0" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def arc(x1, x2, y, c=RED, h=30):
    return f'<path d="M{x1} {y} C{x1} {y-h} {x2} {y-h} {x2} {y}" fill="none" stroke="{c}" stroke-width="3.4" stroke-linecap="round"/><circle cx="{x1}" cy="{y}" r="4" fill="{c}"/><circle cx="{x2}" cy="{y}" r="4" fill="{c}"/>'


if __name__ == '__main__':
    # ---- 1: the table of the cup turner
    b = ['<rect width="800" height="440" fill="#efdcb8"/><path d="M0 320 H800 V440 H0 Z" fill="#9a7450"/>', *(line(0, y, 800, y, '#7d5c3e', 1.8) for y in (344, 374, 408))]
    b += [shelf(20, 66, 300, 8), shelf(20, 118, 300, 8), shelf(500, 66, 290, 8), prize(410, 0, BLUE, 1.35)]
    b += ['<rect x="560" y="196" width="240" height="13" fill="#b98a55" stroke="#6b4526" stroke-width="2"/>', *(cup(598+60*i, 196, i in (0, 1, 3), CUPS[i+2], .8) for i in range(4)), '<path d="M590 209 V322" stroke="#6b4526" stroke-width="9"/>']
    b += [turner(404, 330, 1.5, 1, ((42, -78), (-30, -74)))]
    b += ['<rect x="262" y="262" width="290" height="16" fill="#b98a55" stroke="#6b4526" stroke-width="2"/><path d="M286 278 V392 M528 278 V392" stroke="#6b4526" stroke-width="11"/>', *(cup(316+90*i, 262, not NEW[0][i], CUPS[i], 1.0) for i in range(3))]
    b += [f'<ellipse cx="{x}" cy="{y}" rx="8" ry="3.6" fill="#b86b35" stroke="{INK}"/>' for x, y in ((512, 258), (522, 255), (532, 258))]
    b += [person('oliver', 196, 420, 1.42, 1, 30), person('alice', 620, 424, 1.4, -1, -52), person('abel', 716, 418, 1.24, -1, -58), cat(92, 422, 1.1)]
    save('2-table.svg', 800, 440, b, 'An old man in a brown waistcoat stands behind a small table with three cups. The cup in the middle is upside down and the two others stand upright. Over him hangs a lamp with a blue shade and a brown label. Oliver holds out his hand on the left, Alice and the professor look on from the right, and behind them stand some of the large cups')

    # ---- 2: the same three turns twice
    b = ['<rect width="780" height="372" fill="#fbf4e4"/><path d="M20 186 H760" stroke="#d8d2c2" stroke-width="3" stroke-dasharray="4 8"/>']
    for r, seen in enumerate((OLD, NEW)):
        for i, s in enumerate(seen):
            x, y = 28+192*i, 146+182*r
            b += [f'<rect x="{x-8}" y="{y}" width="164" height="7" fill="#b98a55"/>', *(cup(x+20+52*j, y, not s[j], CUPS[j], .66) for j in range(3))]
            if i < 3:
                p, q = SHOW[i]
                b += [arc(x+20+52*(p-1), x+20+52*(q-1), y-62), f'<path d="M{x+160} {y-24} h14" stroke="{INK}" stroke-width="3"/><path d="M{x+181} {y-24} l-10 -6 v12 Z" fill="{INK}"/>']
            b += [text(x+72, y+28, sum(s), 22, GREEN if not sum(s) else INK)]
    save('2-turns.svg', 780, 372, b, 'Two rows with four pictures of three cups. In both rows the first and the second cup are turned, then the first and the third, then the first and the second. The upper row begins with two cups upside down, and the numbers are 2, 2, 2 and 0. The lower row begins with one cup upside down, and the numbers are 1, 1, 1 and 3')

    # ---- 3: the stairs of the seven cups
    b = ['<rect width="780" height="372" fill="#fbf4e4"/>']
    at = {n: (62+94*(7-n), 92+33*(7-n)) for n in range(8)}
    for n, (x, y) in at.items():
        odd = n % 2
        b += [f'<path d="M{x-47} {y} h94 V372 h-94 Z" fill="{"#e2c79c" if odd else "#f1e6d0"}" stroke="#8a5a2b" stroke-width="2"/>', text(x, y+32, n, 26, INK if odd or n == 0 else '#8b9096')]
        if odd: b += [cup(x, y, False, CUPS[(7-n)//2], .5)]
    for n in (7, 5, 3):
        (x, y), (u, v) = at[n], at[n-2]
        b += [f'<path d="M{x+14} {y-42} C{x+60} {y-66} {u-20} {v-84} {u-4} {v-46}" fill="none" stroke="{BLUE}" stroke-width="3.4"/><path d="M{u-3} {v-39} l-9 -9 l12 -4 Z" fill="{BLUE}"/>']
    x, y = at[0]
    b += [f'<circle cx="{x}" cy="{y+24}" r="21" fill="none" stroke="{RED}" stroke-width="4"/><path d="M{x-15} {y+39} l30 -30" stroke="{RED}" stroke-width="4"/>']
    save('2-seven.svg', 780, 372, b, 'Stairs that go down with the numbers 7, 6, 5, 4, 3, 2, 1 and 0. Arrows go from 7 to 5, from 5 to 3 and from 3 to 1, and a cup stands on each of these steps. The last step, 0, has a red ring with a stroke')

    # ---- 4: the two rooms
    b = []
    for r, (room, c) in enumerate(zip(ROOMS, ('#e3ecdf', '#f8e2d2'), strict=True)):
        ox = 14+392*r
        b += [f'<rect x="{ox}" y="14" width="370" height="352" fill="{c}" stroke="#8a5a2b" stroke-width="7"/>']
        states = sorted(room)
        pos = {s: (ox+185+126*cos(pi/4+pi/2*i), 190+108*sin(pi/4+pi/2*i)) for i, s in enumerate(states)}
        for a, d in combinations(states, 2):
            assert any(turn(a, p) == d for p in combinations((1, 2, 3), 2))
            b += [line(*pos[a], *pos[d], '#d3b39c' if r else '#a9b8a2', 4)]
        for s, (x, y) in pos.items():
            goal = not any(s)
            b += [f'<rect x="{x-66:.1f}" y="{y-34:.1f}" width="132" height="66" rx="9" fill="#fffdf7" stroke="{GREEN if goal else INK}" stroke-width="{5 if goal else 1.6}"/>', *(cup(x-42+42*j, y+22, not s[j], CUPS[j], .56) for j in range(3))]
    save('2-rooms.svg', 790, 380, b, 'Two rooms with a wall between them. In each room are four pictures of three cups, and each picture is joined with the three others in its room. On the left, two cups are upside down or none, and the picture with all three upright has a thick frame. On the right, one cup is upside down or all three')

    # ---- the still picture of the play
    b = ['<rect width="418" height="292" fill="#efdcb8"/><rect x="24" y="214" width="370" height="13" fill="#b98a55" stroke="#6b4526" stroke-width="2"/><path d="M52 227 V292 M366 227 V292" stroke="#6b4526" stroke-width="10"/>', *(cup(68+71*i, 214, i not in (1, 2, 4), CUPS[i], .9) for i in range(5))]
    b += [*(arc(68+71*i, 68+71*(i+1), 134, h=26) for i in (0, 2)), text(209, 78, 4, 40, RED)]
    save('play-still.svg', 418, 292, b, 'Five cups on a table, and three of them are upside down. Four cups are turned at a time')
