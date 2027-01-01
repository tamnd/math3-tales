"""The pictures of S4 11.3: a pile of newspapers in bundles of a hundred, eight boys and girls, and a written division. The numbers come from sums.py."""
import sys
from pathlib import Path

import kit
from landing import RUST
from lighthouse import room, stairs
from sheet import INK, Sheet, both
from sums import FRIENDS, HOME, PAPERS, PEOPLE, WRONG, packed

sys.path.append(str(Path(__file__).parents[1]))
from office import LINES, bag, bundle, cat, eleanor, grid, loose, sheet

TEXT = {
    'en': dict(loose='{} loose', each='{} for each', titles=('A pile of 24 bundles and 16 loose newspapers, with a cat on top', 'Eight boys and girls go down the stairs with light bags', 'The pile has 21 bundles and 60 loose newspapers now', "Alice's written division with the quotient 32", 'Eight children, each with three bundles and two loose newspapers', 'The right written division with the quotient 302', 'The floor is free, and a piano stands at the wall', '35 bundles and 28 loose newspapers')),
    'vi': dict(loose='{} tờ lẻ', each='mỗi bạn {} tờ', titles=('Chồng báo có 24 bó và 16 tờ lẻ, trên cùng có một con mèo', 'Tám bạn nhỏ đi xuống cầu thang với những chiếc túi nhẹ tênh', 'Chồng báo bây giờ có 21 bó và 60 tờ lẻ', 'Phép chia của Alice có thương là 32', 'Tám bạn, mỗi bạn có ba bó và hai tờ lẻ', 'Phép chia đúng có thương là 302', 'Sàn nhà đã trống, sát tường có một cây đàn piano', '35 bó và 28 tờ lẻ')),
}
CHILDREN = [('oliver', '#b5533c', '#2f2320'), ('alice', '#4d7c5a', '#a8492e'), ('oliver', '#8a6fb0', '#d9b25a'), ('alice', '#c2557a', '#5a4632'),
            ('alice', '#3f78b5', '#d9b25a'), ('oliver', '#4d7c5a', '#3a2418'), ('alice', '#b5533c', '#26211f'), ('oliver', '#c79a2b', '#7b4b2a')]
assert len(CHILDREN) == PEOPLE


def child(i, x, y, k, look=1, arm=None):
    who, coat, hair = CHILDREN[i]
    return kit.person((who, dict(coat=coat, hair=hair)), x, y, k, look, arm)


def pile(s, t, n, x, y, k=.96, cat_on=True):
    """n newspapers: columns of at most four bundles, and the loose ones at the right."""
    bundles, single = packed(n)
    columns = [4] * (bundles // 4) + ([bundles % 4] if bundles % 4 else [])
    if n < PAPERS:
        columns = [4, 4, 4, 3, 3, 3]
    assert sum(columns) == bundles and len(columns) == 6
    for c, high in enumerate(columns):
        for r in range(high):
            s.add(bundle(x + c * 94 * k, y - r * 35 * k, k))
    u = x + 6 * 94 * k + 8
    s.add(loose(u, y, single, k, 3.2) if single < 40 else loose(u, y, single, k, 2.2, '#8f897b'))
    s.text(u, y + 32, t['loose'].format(single), size=22, bold=True)
    if cat_on:
        s.add(cat(x + 94 * k, y - 4 * 35 * k + 2, 1.25))


def divide(s, lang, x, y, quotient):
    """2416 : 8 on a sheet of paper, as each language writes it. quotient: '3 2' has an empty place."""
    p, size, step = 40, 46, 52
    sheet(s, x - 14 * (lang == 'vi'), y, 340 + 28 * (lang == 'vi'), 320)
    if lang == 'en':
        u, v = x + 126, y + 112
        grid(s, u, v, [str(PAPERS), '24', '  16', '  16', '   0'], p, 50, size)
        grid(s, u + p, v - 62, [quotient], p, step, size, {(0, 0): RUST, (0, 1): RUST, (0, 2): RUST})
        s.text(u - 62, v, PEOPLE, size=size, bold=True)
        s.path(f'M{u - 36} {v + 12} q16 -28 0 -54 H{u + 4 * p - 8}', stroke=INK, width=4)
        s.line(u - 18, v + 62, u + 58, v + 62, INK, 3)
        s.line(u + 62, v + 162, u + 138, v + 162, INK, 3)
    else:
        u, v = x + 48, y + 74
        grid(s, u, v, [str(PAPERS), ' 01', '  16', '   0'], p, 56, size)
        s.line(u + 3 * p + 30, y + 30, u + 3 * p + 30, y + 250, INK, 4)
        s.line(u + 3 * p + 30, v + 18, x + 336, v + 18, INK, 4)
        s.text(u + 3 * p + 64, v, PEOPLE, size=size, bold=True)
        grid(s, u + 3 * p + 64, v + 66, [quotient.replace(' ', '')], p, step, size, {(0, 0): RUST, (0, 1): RUST, (0, 2): RUST})


def piano(s, x, y, k=1.0):
    """An upright piano from the front, 210 x 138 times k. (x, y) is the middle of its base."""
    g = f'<rect x="-104" y="-138" width="208" height="138" rx="5" fill="#6a3f2a" stroke="{INK}" stroke-width="3"/><rect x="-90" y="-126" width="180" height="42" rx="3" fill="#7d4c33" stroke="{INK}" stroke-width="1.6"/>'
    g += f'<rect x="-112" y="-76" width="224" height="26" fill="#fff" stroke="{INK}" stroke-width="2.6"/>' + ''.join(f'<path d="M{-112 + 16 * i} -76 V-50" stroke="{INK}" stroke-width="1.4"/>' for i in range(1, 14))
    g += ''.join(f'<rect x="{-117 + 16 * i}" y="-76" width="9" height="15" fill="{INK}"/>' for i in range(1, 14) if i % 7 not in (3, 0))
    g += f'<path d="M-112 -50 H112 V-40 H-112 Z" fill="#6a3f2a" stroke="{INK}" stroke-width="2"/><path d="M-20 -8 h14 M6 -8 h14" stroke="#d9a63a" stroke-width="6"/>'
    s.add(f'<g transform="translate({x} {y}) scale({k})">{g}</g>')


def draw(lang, t, num):
    title = iter(t['titles'])

    s = Sheet(700, 360)
    room(s, 700, 230, None)
    pile(s, t, PAPERS, 76, 300)
    s.save('01', lang, next(title))

    s = Sheet(700, 420)
    at = stairs(s, 8, 392, 690, 700, 62, 21, [700], body=26)
    for i in range(PEOPLE):
        x, y = at(691 + i)
        s.add(child(i, x, y, .98, -1), bag(x + 13, y - 24, .72))
    s.save('02', lang, next(title))

    s = Sheet(700, 360)
    room(s, 700, 230, None)
    pile(s, t, PAPERS - PEOPLE * WRONG, 76, 300)
    s.save('03', lang, next(title))

    for name, quotient in (('04', '3 2'), ('06', '302')):
        s = Sheet(700, 360)
        s.rect(0, 0, 700, 360, '#ece6dc')
        divide(s, lang, 180, 18, quotient)
        s.add(kit.person('alice', 620, 346, 1.5, -1, 30) if name == '06' else cat(618, 344, 1.3, -1))
        if name == '04':
            fourth, s4 = next(title), s
            s4.save('04', lang, fourth)
            five = Sheet(700, 360)
            room(five, 700, 190, None)
            for i in range(PEOPLE):
                x = 48 + 86.3 * i
                five.add(child(i, x, 196, .98, 1 if i < 4 else -1))
                for r in range(3):
                    five.add(bundle(x, 292 - r * 33 * .88, .88))
                for u in (x - 38, x + 3):
                    five.rect(u, 306, 35, 26, '#fffdf7', INK, 1.8)
                    five.line(u + 6, 315, u + 29, 315, LINES, 3)
                    five.line(u + 6, 323, u + 22, 323, LINES, 3)
            five.save('05', lang, next(title))
        else:
            s.save('06', lang, next(title))

    s = Sheet(700, 360)
    room(s, 700, 230, (560, 70))
    piano(s, 300, 296, .96)
    s.add(cat(316, 223, 1.25), eleanor(600, 334, 1.2, -1, 30), kit.person('alice', 90, 334, 1.15))
    s.save('07', lang, next(title))

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#cfe2e3')
    bundles, single = packed(HOME)
    assert bundles == 35 and FRIENDS * 5 == bundles
    for i in range(bundles):
        r, c = divmod(i, 10)
        s.add(bundle(44 + 68 * c, 50 + 40 * r, .68, ''))
    for i in range(single):
        r, c = divmod(i, 10)
        s.rect(20 + 68 * c, 192 + 40 * r, 46, 26, '#fffdf7', INK, 1.8)
        s.line(27 + 68 * c, 201 + 40 * r, 58 + 68 * c, 201 + 40 * r, '#b9b4a6', 3)
    s.save('08', lang, next(title))


both(draw, TEXT)
