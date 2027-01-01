"""The things of Chapter 4 that the shared file figs/lighthouse.py does not have: Yola's night machine, the hatch, the counter, papers, bags,
captains, sailors, the eraser, the ribbon and the money.

A function that returns SVG is for s.add(...). A function whose first parameter is s draws on that Sheet. k is a scale.
No function has a word of a language in it."""
# ruff: noqa: E501  (the drawings are long lines of SVG, as in the figs.py of each tale)

from landing import CREAM, DARK, GOLD, INK, WOOD
from lighthouse import BRASS, LEAF, PAPER, RED

SKINS = ('#f2c9a0', '#c98f62', '#e5b48a', '#8d5f3f')
CAPS = ('#26365e', '#2f6b5e', '#7a3b2e', '#4a5560', '#5b4a7c')


def at(x, y, k, body, turn=0, look=1, line=2):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k * look:.3f} {k:.3f})" stroke="{INK}" stroke-width="{line}" '
            f'stroke-linecap="round" stroke-linejoin="round">{body}</g>')


def table(s, x, y, w, h=70, colour=WOOD):
    """A table with its top at y; things stand on y. It is w wide, and its legs are h high."""
    for u in (x + 16, x + w - 30):
        s.rect(u, y + 10, 14, h, '#a97c48', DARK, 2)
    s.rect(x, y, w, 15, colour, DARK, 2.4, r=4)


def counter(s, x, y, w, h=70):
    """Yola's counter with boards. Things stand on y."""
    s.rect(x + 8, y + 10, w - 16, h, '#cfa36c', DARK, 2.4)
    for i in range(1, int(w / 70)):
        u = x + 8 + i * (w - 16) / int(w / 70)
        s.line(u, y + 12, u, y + h + 8, '#a97c48', 2)
    s.rect(x, y, w, 14, WOOD, DARK, 2.4, r=4)


def machine(x, y, k=1.0, awake=False):
    """The night machine, 190 x 210 times k with its crank. (x, y) is the middle of its foot. Asleep it wears its nightcap."""
    teeth = ''.join(f'<rect x="-5" y="-36" width="10" height="12" rx="2" transform="rotate({i * 45})" fill="{BRASS}" stroke-width="1.6"/>' for i in range(8))
    g = '<path d="M-58 0 H-38 V-14 H-58 Z M38 0 H58 V-14 H38 Z" fill="#5b6a72"/>'
    g += f'<path d="M-30 -150 L-52 -196 H52 L30 -150 Z" fill="{BRASS}"/><path d="M-52 -196 H52" stroke-width="5"/>' if awake else '<path d="M-46 -146 Q-34 -196 22 -204 Q66 -206 82 -166 Q56 -186 46 -146 Z" fill="#7fa8c9"/><path d="M-52 -146 H52" stroke="#fff" stroke-width="13"/><path d="M-52 -153 H52 M-52 -139 H52" stroke-width="1.6"/><circle cx="83" cy="-160" r="10" fill="#fff"/>'
    g += f'<rect x="-68" y="-140" width="136" height="128" rx="14" fill="{PAPER}" stroke-width="3"/><g transform="translate(26 -50)">{teeth}<circle r="27" fill="{BRASS}"/><circle r="9" fill="{CREAM}"/></g>'
    if awake:
        g += '<circle cx="-34" cy="-104" r="12" fill="#fff"/><circle cx="6" cy="-104" r="12" fill="#fff"/><circle cx="-32" cy="-102" r="4.5" fill="#2b2b2b"/><circle cx="8" cy="-102" r="4.5" fill="#2b2b2b"/>'
    else:
        g += '<path d="M-46 -104 q12 10 24 0 M-6 -104 q12 10 24 0" fill="none" stroke="#fff" stroke-width="4"/>'
    g += f'<path d="M-52 -78 q22 14 46 0" fill="none" stroke="#fff" stroke-width="3.4"/><path d="M68 -70 H88 V-100" fill="none" stroke-width="6"/><circle cx="88" cy="-104" r="8" fill="{RED}"/><path d="M-68 -44 L-92 -30 V-12 H-68 Z" fill="#c3d0d6"/>'
    return at(x, y, k, g, line=2.4)


def hatch(s, x, y, words='× 10', w=170, h=190):
    """A piece of wall with the hatch through it: in at the left, out at the right. (x, y) is the middle of its foot; its board is 26 above y.
    Things on their way stand at y - 26, at the left and at the right of the wall."""
    s.rect(x - w / 2, y - h, w, h, '#ead9b6', DARK, 3)
    for i, v in enumerate(range(int(y - h) + 30, int(y) - 4, 30)):
        s.line(x - w / 2, v, x + w / 2, v, '#cdb88c', 1.8)
        for u in range((i % 2) * 28 + 28, int(w), 56):
            s.line(x - w / 2 + u, v - 30, x - w / 2 + u, v, '#cdb88c', 1.8)
    s.rect(x - w / 2 - 40, y - 26, w + 80, 12, WOOD, DARK, 2.4, r=3)
    for side in (-1, 1):
        e = x + side * w / 2
        s.path(f'M{e} {y - 26} V{y - 116} H{e - side * 36} V{y - 26} Z', fill='#4a3b2c', stroke=DARK, width=3)
        s.path(f'M{e} {y - 116} L{e + side * 42} {y - 142} L{e + side * 46} {y - 134} L{e + side * 2} {y - 106} Z', fill=PAPER, stroke=DARK, width=2.4)
    s.rect(x - 42, y - 96, 84, 46, CREAM, BRASS, 5, r=8)
    s.text(x, y - 63, words, size=28, bold=True)


def paper(s, x, y, w, h, lines=(), size=26, colour='#fffdf7', gap=1.3, bold=True):
    """A sheet of paper that is pinned or lies there, with its upper left corner at (x, y)."""
    s.rect(x + 4, y + 5, w, h, '#000', opacity=.1, r=4)
    s.rect(x, y, w, h, colour, INK, 2.2, r=4)
    for i, t in enumerate(lines):
        s.text(x + w / 2, round(y + h / 2 + size * .36 + (i - (len(lines) - 1) / 2) * size * gap, 1), t, size=size, bold=bold)


def bag(x, y, k=1.0, colour='#efe3c6'):
    """A cloth bag with a green band, 60 x 78 times k. (x, y) is the middle of its foot."""
    return at(x, y, k, f'<path d="M-16 -56 C-40 -40 -36 0 -24 0 H24 C36 0 40 -40 16 -56 L24 -76 Q12 -70 0 -76 Q-12 -70 -24 -76 Z" fill="{colour}"/><path d="M-17 -57 H17" stroke="{PAPER}" stroke-width="6"/><path d="M-10 -40 Q-16 -20 -11 -8 M11 -38 Q16 -22 12 -10" fill="none" stroke="#b9a67c" stroke-width="2"/>')


def open_bag(x, y, k=1.0, colour='#efe3c6'):
    """A cloth bag that is open at the top, 60 x 66 times k, and nearly empty: one sees far down the top of one roll. (x, y) is the middle of its foot."""
    return at(x, y, k, f'<path d="M-29 -56 C-38 -36 -36 0 -24 0 H24 C36 0 38 -36 29 -56 Z" fill="{colour}"/><ellipse cy="-56" rx="29" ry="10" fill="#4a3b2c"/><path d="M-9 -49 L-12 -54 H12 L9 -49 Q0 -46 -9 -49 Z" fill="{PAPER}" stroke="none"/><path d="M-14 -36 Q-18 -18 -12 -8 M14 -36 Q18 -18 12 -8" fill="none" stroke="#b9a67c" stroke-width="2"/>')


def captain(x, y, k=1.0, n=0, mood=0, down=False):
    """The head of a captain with a peaked cap, 56 x 74 times k. (x, y) is the middle of the chin. mood: 1 glad, 0 puzzled, -1 cross. down: he looks down."""
    hair = ('#e9e6de', '#8a5a2b', '#33261f', '#a8492e', '#8d8a86')[(n * 3) % 5]
    beard = f'<path d="M-20 -24 Q-22 4 0 4 Q22 4 20 -24 Q10 -15 0 -16 Q-10 -15 -20 -24 Z" fill="{hair}"/>' if n % 3 != 1 else f'<path d="M-9 -15 Q0 -21 9 -15 Q5 -10 0 -13 Q-5 -10 -9 -15 Z" fill="{hair}"/>'
    mouth = {1: '<path d="M-6 -10 q6 6 12 0" fill="none"/>', 0: '<circle cx="0" cy="-8" r="3.2" fill="#7a2f26"/>', -1: '<path d="M-6 -6 q6 -6 12 0" fill="none"/>'}[mood]
    brow = {1: '', 0: '<path d="M-12 -37 l8 -3 M4 -40 l8 3" stroke-width="2.4"/>', -1: '<path d="M-12 -39 l8 4 M12 -39 l-8 4" stroke-width="2.4"/>'}[mood]
    eyes = ''.join(f'<circle cx="{u}" cy="-28" r="4.6" fill="#fff" stroke-width="1.2"/><circle cx="{u}" cy="-25.6" r="2.2" fill="{INK}" stroke="none"/><path d="M{u - 5} -29 h10" stroke-width="2.2"/>' for u in (-8, 8)) if down else f'<circle cx="-7" cy="-29" r="2.3" fill="{INK}"/><circle cx="7" cy="-29" r="2.3" fill="{INK}"/>'
    g = f'<circle cx="0" cy="-26" r="20" fill="{SKINS[n % 4]}"/>{beard}{eyes}{"" if down else brow}{mouth}'
    g += f'<path d="M-22 -42 Q-30 -62 0 -64 Q30 -62 22 -42 Z" fill="{CAPS[n % 5]}"/><path d="M-22 -45 H22" stroke="{GOLD}" stroke-width="4"/><path d="M-20 -41 Q0 -33 20 -41 Z" fill="{INK}"/><circle cy="-54" r="4" fill="{GOLD}" stroke-width="1"/>'
    return at(x, y, k, g, line=1.8)


def sailor(x, y, k=1.0, n=0):
    """The head of a sailor with a round white cap and a blue collar, 52 x 70 times k. (x, y) is the middle of the collar."""
    hair = ('#33261f', '#8a5a2b', '#d9b25a', '#a8492e')[(n * 3) % 4]
    skin = SKINS[(n * 7 + n // 4) % 4]
    g = f'<path d="M-22 4 Q-20 -12 0 -12 Q20 -12 22 4 Z" fill="#fff"/><path d="M-20 0 Q0 -12 20 0" fill="none" stroke="#2f63a8" stroke-width="4"/><path d="M-17 -27 Q-19 -44 0 -45 Q19 -44 17 -27 Z" fill="{hair}"/><circle cy="-26" r="17" fill="{skin}"/>'
    g += '<path d="M-5 -17 q5 5 10 0" fill="none"/>'
    g += f'<circle cx="-6" cy="-28" r="2" fill="{INK}"/><circle cx="6" cy="-28" r="2" fill="{INK}"/><path d="M-17 -35 Q-18 -56 0 -57 Q18 -56 17 -35 Z" fill="#fff"/><path d="M-18 -36 Q0 -43 18 -36" fill="none" stroke="#2f63a8" stroke-width="4.5"/><circle cy="-57" r="3.6" fill="{RED}" stroke-width="1"/>'
    return at(x, y, k, g, line=1.7)


def in_boots(x, y, k=1.0, n=0):
    """A whole sailor, 150 high times k, with a striped shirt and big boots. (x, y) is the floor between the boots."""
    g = '<path d="M-9 -34 V-14 M9 -34 V-14" stroke="#26365e" stroke-width="11"/>'
    g += ''.join(f'<path d="M{u - 8} -26 H{u + 7} V-11 Q{u + 17} -10 {u + 17} 0 H{u - 8} Z" fill="#8a5a2b"/><path d="M{u - 9} -26 H{u + 8}" stroke-width="4"/>' for u in (-10, 9))
    g += '<rect x="-19" y="-80" width="38" height="50" rx="7" fill="#fffdf7"/><path d="M-18 -67 H18 M-18 -54 H18 M-18 -41 H18" stroke="#2f63a8" stroke-width="4.5"/>'
    return at(x, y, k, g, line=1.8) + sailor(x, y - 78 * k, k, n)


def sailor_side(x, y, k=1.0, n=0):
    """The head of a sailor from the side, looking to the right, with something round in the cheek. 50 x 70 times k. (x, y) is the middle of the collar."""
    hair = ('#33261f', '#8a5a2b', '#d9b25a', '#a8492e')[(n * 3) % 4]
    skin = SKINS[(n * 7 + n // 4) % 4]
    g = f'<path d="M-20 4 Q-18 -12 0 -12 Q18 -12 20 4 Z" fill="#fff"/><path d="M-18 0 Q0 -12 18 0" fill="none" stroke="#2f63a8" stroke-width="4"/><path d="M16 -30 Q24 -27 22 -23 L15 -22 Z" fill="{skin}"/><circle cy="-26" r="17" fill="{skin}"/>'
    g += f'<path d="M-17 -34 H-3 Q-3 -24 -9 -18 Q-17 -20 -17 -34 Z" fill="{hair}" stroke="none"/><circle cx="8" cy="-30" r="2.1" fill="{INK}"/><circle cx="9" cy="-17.5" r="7.6" fill="{skin}"/><path d="M6 -20 q2 -3 5 -2.4" fill="none" stroke="#fff" stroke-width="2"/>'
    g += f'<path d="M-17 -35 Q-18 -56 0 -57 Q18 -56 17 -35 Z" fill="#fff"/><path d="M-18 -36 Q0 -43 18 -36" fill="none" stroke="#2f63a8" stroke-width="4.5"/><circle cy="-57" r="3.6" fill="{RED}" stroke-width="1"/>'
    return at(x, y, k, g, line=1.7)


def rower(x, y, k=1.0, n=0):
    """The head of a rower with a knitted cap and a coat, 50 x 70 times k. (x, y) is the middle of the collar."""
    cap = ('#c23b2e', '#3f78b5', '#edc03e', '#5f8f5b', '#8161ab')[(n * 2 + n // 10) % 5]
    coat = CAPS[(n * 3 + 1) % 5]
    skin = SKINS[(n * 3 + n // 10) % 4]
    g = f'<path d="M-23 4 Q-21 -13 0 -13 Q21 -13 23 4 Z" fill="{coat}"/><circle cy="-27" r="17" fill="{skin}"/><circle cx="-6" cy="-27" r="2" fill="{INK}"/><circle cx="6" cy="-27" r="2" fill="{INK}"/><path d="M-5 -18 q5 5 10 0" fill="none"/>'
    g += f'<path d="M-16 -37 Q-14 -62 0 -62 Q14 -62 16 -37 Z" fill="{cap}"/><rect x="-19" y="-42" width="38" height="9" rx="4" fill="{cap}"/><path d="M-11 -41 v7 M-4 -41 v7 M4 -41 v7 M11 -41 v7" stroke-width="1.2"/>'
    return at(x, y, k, g, line=1.7)


def eraser(x, y, k=1.0, turn=0, length=78):
    """An eraser in two colours, length x 30 times k. (x, y) is its middle. A short one has been used often."""
    a = length / 2
    return at(x, y, k, f'<rect x="{-a}" y="-15" width="{length}" height="30" rx="7" fill="#e79a8a"/><path d="M{-a + length * .38:.1f} -15 H{a - 7:.1f} Q{a} -15 {a} -8 V8 Q{a} 15 {a - 7:.1f} 15 H{-a + length * .38:.1f} Z" fill="#7fa8c9"/>', turn)


def reel(x, y, k=1.0):
    """A small roll of green ribbon that stands on its edge, 84 wide with its loose end. (x, y) is the middle of its foot."""
    return at(x, y, k, f'<path d="M0 -3 H62 L55 -12 L62 -21 H18 Z" fill="#5aa873"/><circle cy="-32" r="31" fill="{PAPER}"/><circle cy="-32" r="23" fill="none" stroke="{LEAF}" stroke-width="2"/><circle cy="-32" r="16" fill="none" stroke="{LEAF}" stroke-width="2"/><circle cy="-32" r="9" fill="{CREAM}"/>')


def note(x, y, k=1.0, words='100'):
    """A paper note, 62 x 36 times k, with its middle at (x, y)."""
    shell = ('<path d="M-3.5 7 H3.5 L5 11 H-5 Z M0 8 L-4 7 L-10.5 -1 Q-12 -6 -7.6 -6.6 Q-6.6 -10.6 -2.8 -9.4 Q0 -12.6 2.8 -9.4 Q6.6 -10.6 7.6 -6.6 Q12 -6 10.5 -1 L4 7 Z" fill="#f7d3c0" stroke-width="1.5"/>'
             '<path d="M-1.6 6 L-7 -5.6 M-.6 6 L-2.7 -8.4 M.6 6 L2.7 -8.4 M1.6 6 L7 -5.6" fill="none" stroke-width="1"/>')
    return at(x, y, k, f'<rect x="-31" y="-18" width="62" height="36" rx="3" fill="#bcd9e6"/><g transform="translate(-20 0) scale(.82)">{shell}</g><text x="10" y="7" text-anchor="middle" font-size="20" font-weight="600" fill="{INK}" stroke="none">{words}</text>', line=1.8)


def coin(x, y, k=1.0, words='10'):
    """A coin, 26 wide times k, with its middle at (x, y)."""
    return at(x, y, k, f'<circle r="12.5" fill="{GOLD}"/>' + (f'<text y="5" text-anchor="middle" font-size="14" font-weight="600" fill="{INK}" stroke="none">{words}</text>' if words else '<circle r="7" fill="none" stroke-width="1.4"/>'), line=1.5)


def desk(s, y, h=170, inset=60):
    """A large table seen from above its front edge: things lie free on it from y to y + h. It is as wide as the sheet."""
    s.poly([(inset, y), (s.w - inset, y), (s.w - 12, y + h), (12, y + h)], fill='#dcbb8c', stroke=DARK, width=2.6)
    s.rect(12, y + h, s.w - 24, 18, '#a97c48', DARK, 2.6, r=3)


def thought(s, x, y, w, h, head):
    """What somebody thinks: a round cloud with its upper left corner at (x, y), and two small circles on the way to the head."""
    cx, cy = max(x + 40, min(x + w - 40, head[0])), y + h if head[1] > y + h else y + h / 2
    edge = (x if head[0] < x else x + w if head[0] > x + w else cx, cy)
    for t, r in ((.35, 7), (.72, 11)):
        s.add(f'<circle cx="{head[0] + (edge[0] - head[0]) * t:.1f}" cy="{head[1] + (edge[1] - head[1]) * t:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.4"/>')
    s.rect(x, y, w, h, '#fff', INK, 2.6, r=min(w, h) / 3)


def tiny_boat(x, y, k=1.0, colour=RED):
    """A boat of the harbour seen from far away, 30 x 34 times k. (x, y) is the middle of its water line."""
    return at(x, y, k, f'<path d="M0 -6 V-34" stroke-width="2"/><path d="M2 -32 L14 -9 H2 Z" fill="#fffdf7"/><path d="M-2 -28 L-11 -9 H-2 Z" fill="{colour}"/><path d="M-15 -6 H15 L10 2 H-10 Z" fill="{WOOD}"/>', line=1.5)
