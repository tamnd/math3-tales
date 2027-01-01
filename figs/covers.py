"""The covers of the volumes, one for each language. The title and the colour come from volume.yaml."""
import os
import re
from math import cos, pi, radians, sin
from pathlib import Path

import yaml
from kit import BLUE, GOLD, GREEN, HULL, INK, PAPER, RED, WOOD, arrow, boat, cat, line, paw, person, suitcase

ROOT = Path(__file__).resolve().parent.parent
W, H = 1200, 1800
FONT = 'font-family="Libertinus Serif, Georgia, serif"'


def lines_of(text, width):
    """The words of a title in lines of at most `width` characters."""
    out = [""]
    for word in text.split():
        if len(out[-1]) + len(word) + 1 > width and out[-1]:
            out.append("")
        out[-1] = (out[-1] + " " + word).strip()
    return out


def title_lines(text, width=16):
    """The title in as few lines as `width` permits, and the lines as equal as possible."""
    count = len(lines_of(text, width))
    return next(out for out in (lines_of(text, w) for w in range(1, width + 1)) if len(out) == count)


def scene_a1(colour):
    """The rubber sheet as a hill of arrows, with the cat on the one arrow that does not turn."""
    b = [f'<rect y="1290" width="{W}" height="510" fill="#efe6d0"/>']
    cx, cy = 600, 1290
    for k in range(1, 24):
        a = radians(7.5 * k)
        far = 560 if k != 6 else 700
        c, w = (colour, 14) if k == 6 else ('#c9c1ad', 6)
        b.append(arrow(cx, cy, cx + far * cos(a), cy - far * sin(a), c, w, 40 if k == 6 else 24))
    b += [person('abel', 960, 1640, 2.7, -1, -20), person('oliver', 250, 1640, 2.7, 1, 30), person('alice', 440, 1650, 2.7, 1, 40)]
    b += [cat(660, 1650, 2.0)] + [paw(x, y, 2.2) for x, y in ((740, 1700), (800, 1672), (860, 1705))]
    return b


def scene_a2(colour):
    """The hall of Number Eight: eight dials come out of the dark where the lamp shines, and the rest stays dark."""
    b = [f'<rect y="640" width="{W}" height="1160" fill="#1e1b3a"/>']
    b += [f'<path d="M{x} 640 v{d} l14 22 l14 -22 v-{d} Z" fill="#2b2752"/>' for x, d in ((70, 60), (330, 34), (640, 80), (905, 44), (1090, 70))]
    b.append(f'<path d="M150 1500 V980 C150 700 1050 700 1050 980 V1500 Z" fill="#2b2752" stroke="{colour}" stroke-width="6" opacity=".9"/>')
    b += [f'<circle cx="420" cy="1490" r="{r}" fill="#f7e7b0" opacity=".07"/>' for r in (150, 290, 420, 560)]
    turns = (90, 90, 90, 90, 0, 90, -30, 210)
    for k in range(8):
        x, y = 270 + 220 * (k % 4), 950 + 250 * (k // 4)
        lit = k in (0, 1, 2, 4, 5, 6)
        face, ink = ('#fdf6df', INK) if lit else ('#4a4580', '#1e1b3a')
        b.append(f'<circle cx="{x}" cy="{y}" r="88" fill="{face}" stroke="{GOLD if lit else "#5d5796"}" stroke-width="10"/>')
        for j in range(12):
            a = radians(30 * j)
            b.append(line(x + 66 * cos(a), y - 66 * sin(a), x + 76 * cos(a), y - 76 * sin(a), ink, 5))
        a = radians(turns[k])
        b += [line(x, y, x + 56 * cos(a), y - 56 * sin(a), RED if lit else ink, 9), f'<circle cx="{x}" cy="{y}" r="10" fill="{ink}"/>']
    b += [f'<path d="M600 640 V730" stroke="{GOLD}" stroke-width="5"/>', f'<rect x="545" y="728" width="110" height="112" fill="#fdf6df" stroke="{GOLD}" stroke-width="5"/>', f'<rect x="545" y="728" width="110" height="28" fill="{RED}"/>']
    b += [f'<circle cx="{567 + 22 * (j % 4)}" cy="{775 + 20 * (j // 4)}" r="5" fill="{INK}"/>' for j in range(11)]
    b += [f'<rect y="1500" width="{W}" height="300" fill="#efe6d0"/>', f'<rect y="1494" width="{W}" height="14" fill="{WOOD}"/>']
    b += [person('oliver', 200, 1660, 2.4, 1, 20), person('alice', 350, 1665, 2.4, 1, 50), person('abel', 1010, 1660, 2.4, -1, 10)]
    b += [f'<path d="M403 1476 h34 l8 46 h-50 Z" fill="#fff3b8" stroke="{INK}" stroke-width="4"/>', f'<path d="M405 1476 C405 1450 435 1450 435 1476" fill="none" stroke="{INK}" stroke-width="5"/>', '<circle cx="420" cy="1500" r="9" fill="#f59e0b"/>']
    b += [cat(650, 1665, 2.0)] + [paw(x, y, 2.2) for x, y in ((740, 1700), (800, 1672), (860, 1700))]
    return b


def scene_g1(colour):
    """The suitcase on the platform, the four worlds inside it, and the last coach under a hill of rugs."""
    b = [f'<rect y="1290" width="{W}" height="510" fill="#efe6d0"/>']
    for k, c in enumerate((RED, GOLD, GREEN, BLUE, '#7c3aed')):       # the rugs: each one overlaps the next
        x, y = 60 + 215 * k, 830 - (70 if k % 2 else 0)
        b.append(f'<ellipse cx="{x + 110}" cy="{y}" rx="165" ry="62" fill="{c}" opacity=".3"/>')
        b.append(f'<ellipse cx="{x + 110}" cy="{y}" rx="165" ry="62" fill="none" stroke="{c}" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>')
    b += [f'<rect x="270" y="1310" width="660" height="22" fill="{WOOD}"/>', f'<rect x="310" y="1332" width="24" height="230" fill="{WOOD}"/>', f'<rect x="866" y="1332" width="24" height="230" fill="{WOOD}"/>']
    b += [suitcase(270, 940, 1.44, 1.52)]
    b += [person('bernard', 1050, 1640, 2.7, -1, 10), person('oliver', 250, 1640, 2.7, 1, 24), person('alice', 110, 1650, 2.7, 1)]
    b += [cat(610, 1655, 2.0)] + [paw(x, y, 2.2) for x, y in ((700, 1700), (760, 1672), (820, 1705))]
    return b


VILLAGE_BOATS = dict(red='#cf4a3c', blue='#3f78b5', yellow='#edc03e', white='#ffffff', purple='#8161ab', pink='#ee9dba')     # the six boats of S1, from the lighthouse to the oak


def village_boat(name, x, y, s):
    """One of the six boats of Red Roof Village, with its sign on the sail. (x, y) is the middle of its water line."""
    c, grey = VILLAGE_BOATS[name], '#7d8790'
    sign = {
        'red': f'<path d="M0 8 C-16 -4 -8 -14 0 -6 C8 -14 16 -4 0 8 Z" fill="{c}"/>',
        'blue': f'<path d="M-11 0 C-5 -8 5 -8 9 0 C5 8 -5 8 -11 0 Z M7 0 L15 -6 V6 Z" fill="{c}"/><circle cx="-5" cy="-1.5" r="1.5" fill="#fff"/>',
        'yellow': f'<circle r="6" fill="{c}"/>' + ''.join(f'<path d="M{8.5 * cos(radians(45 * k)):.1f} {8.5 * sin(radians(45 * k)):.1f} L{12 * cos(radians(45 * k)):.1f} {12 * sin(radians(45 * k)):.1f}" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/>' for k in range(8)),
        'white': f'<path d="M-11 -4 Q-5 -11 0 -2 Q5 -11 11 -4 Q5 -6 0 4 Q-5 -6 -11 -4 Z" fill="{grey}"/>',
        'purple': f'<path d="M3 -11 A11 11 0 1 0 9 7 A9 9 0 0 1 3 -11 Z" fill="{c}"/>',
        'pink': ''.join(f'<circle cx="{6.5 * cos(radians(72 * k - 90)):.1f}" cy="{6.5 * sin(radians(72 * k - 90)):.1f}" r="4.6" fill="{c}"/>' for k in range(5)) + f'<circle r="3.4" fill="{GOLD}"/>',
    }[name]
    edge = grey if name == 'white' else '#8a6238'
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 4 V-84" stroke="#8a6238" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M4 -76 Q46 -46 36 -12 H4 Z" fill="#fffaf0" stroke="{edge}" stroke-width="1.5" stroke-linejoin="round"/>'
            f'<path d="M-4 -66 Q-24 -36 -26 -12 H-4 Z" fill="{c}" stroke="{edge}" stroke-width="1.5" stroke-linejoin="round" opacity=".85"/>'
            f'<g transform="translate(20 -33)">{sign}</g>'
            f'<path d="M-42 -4 H42 Q36 22 22 22 H-22 Q-36 22 -42 -4 Z" fill="{c}" stroke="{edge}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-40 3 H40" stroke="#fff" stroke-width="2.5" opacity=".65"/>'
            f'<path d="M-50 21 q12.5 -7 25 0 t25 0 t25 0 t25 0" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".9"/></g>')


def scene_s1(colour):
    """The landing in the morning: the lighthouse, the red roofs, the oak, six boats in their order, and the cat on the landing."""
    b = [f'<rect y="560" width="{W}" height="1240" fill="#e6f1f5"/>', '<circle cx="985" cy="690" r="72" fill="#f6d77a"/>', f'<rect y="1010" width="{W}" height="790" fill="#a9cfdd"/>']
    b += ['<path d="M0 1010 C70 930 200 910 330 1010 Z" fill="#bcd0a4"/>', f'<path d="M420 1010 C560 880 940 860 {W} 950 V1010 Z" fill="#bcd0a4"/>']
    for x, y, s in ((560, 950, 1.0), (690, 920, 1.15), (830, 925, .95)):                # the village: walls, a red roof, a door and a window
        b.append(f'<g transform="translate({x} {y}) scale({s})"><rect x="-42" y="-56" width="84" height="60" fill="#fffaf0" stroke="{INK}" stroke-width="3"/><path d="M-54 -54 L0 -104 L54 -54 Z" fill="{colour}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
                 f'<rect x="-26" y="-34" width="22" height="38" fill="{WOOD}"/><rect x="10" y="-38" width="20" height="20" fill="#f6d77a" stroke="{INK}" stroke-width="2"/></g>')
    b += [f'<rect x="1046" y="850" width="26" height="110" fill="{WOOD}"/>', *(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GREEN}"/>' for x, y, r in ((1059, 800, 72), (1000, 832, 44), (1118, 832, 46)))]
    b += [f'<path d="M130 960 L146 700 L214 700 L230 960 Z" fill="#fff" stroke="{INK}" stroke-width="3"/>', f'<rect x="141" y="790" width="78" height="50" fill="{RED}"/>',
          f'<rect x="150" y="650" width="60" height="50" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>', f'<path d="M136 650 L180 600 L224 650 Z" fill="{RED}"/>']
    b += [f'<path d="M{x} {y} q30 -22 60 0 t60 0" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>' for x, y in ((90, 1090), (470, 1060), (850, 1085), (480, 1470), (760, 1540), (60, 1570))]
    places = [(125 + 190 * i, 1215 if i % 2 else 1345, 2.05) for i in range(6)]
    b += [village_boat(name, *place) for name, place in zip(VILLAGE_BOATS, places, strict=True)]
    b += [f'<rect y="1650" width="{W}" height="46" fill="{WOOD}"/>', f'<rect y="1696" width="{W}" height="104" fill="#efe6d0"/>']
    b += [person('oliver', 210, 1652, 2.1, 1, 30), person('alice', 350, 1652, 2.1, 1, 40), cat(640, 1652, 1.9), person('abel', 1010, 1652, 2.0, -1, 10)]
    return b


def scene_s2(colour):
    """The lane with its sign of two baskets, one apple on the way, and the counting table: three hundreds, a cat, five rods."""
    b = [f'<rect y="620" width="{W}" height="1180" fill="#eef4e2"/>', '<path d="M0 1180 C200 1080 420 1100 600 1160 C800 1090 1020 1080 1200 1170 V1800 H0 Z" fill="#cfdcae"/>', f'<rect y="1560" width="{W}" height="240" fill="#efe6d0"/>']
    b += [f'<rect x="70" y="660" width="34" height="920" fill="{WOOD}"/>', f'<rect x="1096" y="660" width="34" height="920" fill="{WOOD}"/>', f'<rect x="40" y="660" width="1120" height="36" rx="10" fill="{WOOD}"/>']
    for x, w, h, count in ((340, 290, 170, 7), (860, 220, 230, 4)):       # the round basket and the tall one
        b += [line(x - w / 2 + 14, 880, x, 696, INK, 6), line(x + w / 2 - 14, 880, x, 696, INK, 6)]
        b += [f'<circle cx="{x + (k - (count - 1) / 2) * w / (count + 1):.0f}" cy="{874 - 22 * (k % 2)}" r="30" fill="{RED}" stroke="{INK}" stroke-width="3"/>' for k in range(count)]
        b.append(f'<path d="M{x - w / 2} 880 H{x + w / 2} L{x + w / 2 - 34} {880 + h} H{x - w / 2 + 34} Z" fill="#d9b277" stroke="{INK}" stroke-width="4"/>')
        b += [f'<path d="M{x - w / 2 + 12 + 6 * j:.0f} {905 + 34 * j} q{(w - 24 - 12 * j) / 8:.1f} 16 {(w - 24 - 12 * j) / 4:.1f} 0 t{(w - 24 - 12 * j) / 4:.1f} 0 t{(w - 24 - 12 * j) / 4:.1f} 0 t{(w - 24 - 12 * j) / 4:.1f} 0" fill="none" stroke="{WOOD}" stroke-width="6"/>' for j in range(h // 36)]
    b += [f'<path d="M478 820 Q600 700 728 812" fill="none" stroke="{colour}" stroke-width="7" stroke-dasharray="4 20" stroke-linecap="round"/>', f'<circle cx="603" cy="764" r="31" fill="{RED}" stroke="{INK}" stroke-width="3"/>', f'<path d="M603 734 q4 -18 18 -24" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>']
    b += [person('abel', 1030, 1400, 2.3, -1, 10), person('oliver', 440, 1400, 2.4, 1, 24), person('alice', 745, 1400, 2.5, -1, 20)]
    b.append(f'<path d="M130 1400 H1070 V1610 {"q-29 34 -58.75 0 " * 16}Z" fill="#a9bf74" stroke="{INK}" stroke-width="3"/>')       # the cloth
    b += [f'<rect x="110" y="1380" width="980" height="36" rx="8" fill="{WOOD}"/>', f'<rect x="160" y="1628" width="34" height="48" fill="{WOOD}"/>', f'<rect x="1006" y="1628" width="34" height="48" fill="{WOOD}"/>']
    for x, c in ((140, '#3b6fb0'), (460, RED), (780, '#c9b48a')):       # the three trays
        b += [f'<path d="M{x} 1330 H{x + 280} L{x + 262} 1384 H{x + 18} Z" fill="{c}" stroke="{INK}" stroke-width="4"/>']
    for k in range(3):       # a hundred: a raft of ten bundles with a blue band
        x = 166 + 80 * k
        b += [f'<rect x="{x + 7 * j}" y="1206" width="7" height="132" rx="3" fill="#a9b86a" stroke="{INK}" stroke-width="1.5"/>' for j in range(10)]
        b += [f'<rect x="{x - 3}" y="1232" width="76" height="10" fill="{RED}"/>', f'<rect x="{x - 4}" y="1262" width="78" height="22" rx="4" fill="#3b6fb0" stroke="{INK}" stroke-width="2"/>']
    b += [f'<rect x="{808 + 38 * j}" y="1206" width="9" height="132" rx="4" fill="#a9b86a" stroke="{INK}" stroke-width="1.5"/>' for j in range(5)]
    b.append(cat(600, 1334, 2.0))
    return b


def scene_s3(colour):
    """The market hall on a Friday morning: six baskets on a beam, the Hundred Tray on the wall, and the market tray of 4 rows of 6 eggs on the turning table, with the cat."""
    b = [f'<rect y="620" width="{W}" height="1180" fill="#eef3ea"/>', '<rect x="60" y="850" width="1080" height="560" fill="#fbf3dc"/>']
    b += [f'<path d="M0 850 L150 640 H1050 L{W} 850 Z" fill="{RED}"/>', f'<path d="M0 850 H{W}" stroke="#8f2f1f" stroke-width="10"/>']
    b += [line(150 + 75 * k, 646, 100 * k, 846, '#8f2f1f', 3) for k in range(1, 12)]
    b += [f'<rect x="{x}" y="854" width="34" height="570" fill="{WOOD}"/>' for x in (44, 1122)]
    b += [line(78, 900, 1122, 900, WOOD, 16)]
    for k, c in enumerate((RED, BLUE, GREEN, GOLD, colour, '#7b5ea7')):
        x = (150, 260, 370, 830, 940, 1050)[k]
        b += [line(x, 900, x, 930, INK, 5), f'<path d="M{x - 34} 985 Q{x} 888 {x + 34} 985" fill="none" stroke="#a9763a" stroke-width="7"/>',
              f'<path d="M{x - 42} 985 H{x + 42} L{x + 30} 1040 H{x - 30} Z" fill="#d6a562" stroke="{INK}" stroke-width="3"/>', f'<path d="M{x - 40} 1000 H{x + 40}" stroke="{c}" stroke-width="10"/>']
    b += [f'<rect x="452" y="930" width="296" height="296" rx="12" fill="#d9b27a" stroke="{INK}" stroke-width="4"/>']
    b += [f'<circle cx="{478 + 27.1 * c:.1f}" cy="{956 + 27.1 * r:.1f}" r="10" fill="{"#fffaf0" if c % 2 else "#a9763a"}"/>' for r in range(10) for c in range(10)]
    b += [f'<rect y="1410" width="{W}" height="390" fill="#efe6d0"/>', f'<rect y="1404" width="{W}" height="12" fill="{WOOD}"/>']
    b += [f'<path d="M560 1460 H640 L670 1660 H530 Z" fill="{WOOD}" stroke="{INK}" stroke-width="4"/>', f'<ellipse cx="600" cy="1425" rx="330" ry="128" fill="#8a5a2c" stroke="{INK}" stroke-width="4"/>', f'<ellipse cx="600" cy="1400" rx="330" ry="128" fill="#c99757" stroke="{INK}" stroke-width="4"/>']
    b += [f'<path d="M452 1316 H728 L792 1480 H388 Z" fill="#ecd3a2" stroke="{INK}" stroke-width="4"/>', f'<path d="M388 1480 H792 V1496 H388 Z" fill="#c99757" stroke="{INK}" stroke-width="4"/>', f'<circle cx="462" cy="1326" r="6" fill="{RED}"/>']
    for r in range(4):
        y, half, s = 1346 + 35 * r, 112 + 14 * r, 1 + .11 * r
        for c in range(6):
            x = 600 + half * (c - 2.5) / 2.5
            b += [f'<ellipse cx="{x:.1f}" cy="{y + 6 * s:.1f}" rx="{17 * s:.1f}" ry="{8 * s:.1f}" fill="#b98a4e"/>', f'<ellipse cx="{x:.1f}" cy="{y - 5 * s:.1f}" rx="{12.5 * s:.1f}" ry="{16 * s:.1f}" fill="{"#fffaf0" if (r + c) % 2 else "#e0a56f"}" stroke="{INK}" stroke-width="2"/>']
    b += [cat(850, 1420, 1.9, look=-1)]
    b += [person('oliver', 170, 1665, 2.5, 1, 50), person('alice', 330, 1672, 2.5, 1, 30), person('abel', 1050, 1665, 2.4, -1)]
    return b


def scene_f1(colour):
    """The twelve gates on the only line, one behind the other, with a reason in chalk under the first."""
    b = [f'<rect y="1230" width="{W}" height="570" fill="#efe6d0"/>', f'<rect y="620" width="{W}" height="610" fill="#ece8f3"/>']
    cx, eye = 600, 1170
    b.append(f'<path d="M{cx - 6} {eye + 20} L{cx - 250} 1640 L{cx + 250} 1640 L{cx + 6} {eye + 20} Z" fill="#dccfb2"/>')
    for k in range(16, -1, -1):
        s = 0.8 ** k
        y = eye + 20 + 430 * s
        b.append(line(cx - 235 * s, y, cx + 235 * s, y, WOOD, 26 * s + 1))
    b += [line(cx - 4, eye + 20, cx - 175, 1640, INK, 9), line(cx + 4, eye + 20, cx + 175, 1640, INK, 9)]
    for k in range(11, -1, -1):
        s = 0.77 ** k
        foot, half, thick, spring = eye + 330 * s, 400 * s, 62 * s, eye - 150 * s
        outer, inner = half, half - thick
        fill = colour if k in (0, 11) else ('#a78bda' if k % 2 else '#c4b1e6')
        b.append(f'<path d="M{cx - outer:.1f} {foot:.1f} V{spring:.1f} A{outer:.1f} {outer * .8:.1f} 0 0 1 {cx + outer:.1f} {spring:.1f} V{foot:.1f} H{cx + inner:.1f} '
                 f'V{spring:.1f} A{inner:.1f} {inner * .76:.1f} 0 0 0 {cx - inner:.1f} {spring:.1f} V{foot:.1f} Z" fill="{fill}" stroke="{INK}" stroke-width="{1 + 2 * s:.1f}"/>')
    b += [person('abel', 1010, 1650, 2.5, -1, 10), person('oliver', 190, 1650, 2.6, 1, 60), person('alice', 350, 1660, 2.6, 1, 30)]
    b += [cat(800, 1660, 2.0)]
    return b


def scene_n1(colour):
    """The river from its source, and a stake at each half of the way that is left."""
    b = [f'<rect y="620" width="{W}" height="1180" fill="#e9f1f6"/>']
    b += [f'<path d="M{x - w} 960 L{x} {top} L{x + w} 960 Z" fill="#b9c7d3"/><path d="M{x - w * .3:.0f} {top + (960 - top) * .3:.0f} L{x} {top} L{x + w * .3:.0f} {top + (960 - top) * .3:.0f} L{x + w * .1:.0f} {top + (960 - top) * .22:.0f} L{x - w * .1:.0f} {top + (960 - top) * .34:.0f} Z" fill="#fff"/>'
          for x, top, w in ((210, 720, 280), (980, 700, 300), (620, 660, 330))]
    b.append(f'<path d="M0 960 Q600 880 {W} 960 V1800 H0 Z" fill="#f6f4ea"/>')

    def middle(r):
        return 580 - 210 * r * sin(4.2 * r), 930 + 700 * r

    left, right = [], []
    for i in range(61):
        r = 1.25 * i / 60
        x, y = middle(r)
        left.append(f'{x - 4 - 190 * r:.1f} {y:.1f}')
        right.append(f'{x + 4 + 190 * r:.1f} {y:.1f}')
    b.append(f'<path d="M{" L".join(left + right[::-1])} Z" fill="{colour}" opacity=".8"/>')
    for r, dx in ((1.0, -.3), (.86, .35), (.7, -.2), (.55, .3), (.4, -.1)):
        x, y = middle(r)
        b.append(f'<path d="M{x + dx * 190 * r - 40 * r:.1f} {y:.1f} q{20 * r:.1f} {-16 * r:.1f} {40 * r:.1f} 0 t{40 * r:.1f} 0" fill="none" stroke="#fff" stroke-width="{7 * r:.1f}" stroke-linecap="round"/>')
    for k in range(8):
        r = .8 * .5 ** k
        x, y = middle(r)
        x += 14 + 225 * r
        b += [line(x, y, x, y - 14 - 240 * r, WOOD, 2 + 18 * r), f'<path d="M{x:.1f} {y - 14 - 240 * r:.1f} l{8 + 90 * r:.1f} {4 + 26 * r:.1f} l{-8 - 90 * r:.1f} {4 + 26 * r:.1f} Z" fill="{RED}"/>']
    b += [person('oliver', 130, 1640, 2.6, 1, 50), person('alice', 285, 1655, 2.6, 1, 20), person('abel', 1110, 1660, 2.4, -1, 10)]
    b += [cat(450, 1665, 1.9)]
    return b


def crane(x, y, s, flip=1):
    """A crane in flight; (x, y) is the middle of its body."""
    g = f'<g transform="translate({x} {y}) scale({s * flip} {s})" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round">'
    g += '<path d="M-14 1 L-44 7 M-14 3 L-43 11" fill="none"/><path d="M-16 0 C-6 -8 8 -8 16 -3 L44 -9 L46 -7 L17 3 C6 9 -8 8 -16 0 Z" fill="#fff"/>'
    g += f'<path d="M44 -9 L58 -10 L46 -6 Z" fill="{GOLD}"/><circle cx="43" cy="-9" r="3.4" fill="{RED}" stroke="none"/>'
    return g + '<path d="M-9 -4 C-18 -26 -34 -40 -52 -44 C-34 -20 -20 -8 8 -4 Z" fill="#fff"/><path d="M-6 -4 C0 -26 14 -42 32 -48 C28 -28 20 -12 12 -4 Z" fill="#fff"/><path d="M-52 -44 L-40 -30 M32 -48 L27 -32" stroke-width="4"/></g>'


def scene_n2(colour):
    """The ridge around the white patch with its eight stones, a cloud inside, and a crane on its way there."""
    b = [f'<rect y="560" width="{W}" height="1240" fill="#dcecf2"/>', '<path d="M0 960 L170 740 L300 880 L470 650 L640 860 L800 690 L960 880 L1100 730 L1200 840 V1300 H0 Z" fill="#a9c1cf"/>']
    b += [f'<path d="M{x} {y} l{-w} {h} l{w * .5} {-h * .25} l{w * .45} {h * .3} l{w * .5} {-h * .3} l{w * .45} {h * .2} Z" fill="#fff"/>' for x, y, w, h in ((170, 740, 52, 66), (470, 650, 62, 84), (800, 690, 62, 74), (1100, 730, 56, 66))]
    b.append('<path d="M0 1110 C160 1000 260 960 420 930 C560 905 760 905 880 940 C1010 975 1110 1020 1200 1090 V1520 H0 Z" fill="#7fa389"/>')
    b.append(f'<ellipse cx="600" cy="1160" rx="452" ry="196" fill="#b98f5e"/><ellipse cx="600" cy="1148" rx="430" ry="178" fill="#e9dcc0" stroke="{colour}" stroke-width="7" stroke-dasharray="22 14"/>')
    b.append('<ellipse cx="600" cy="1156" rx="372" ry="138" fill="#fff"/>')
    b += [f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>' for x, y, rx, ry, c in ((420, 1130, 150, 74, '#eef4f7'), (590, 1098, 190, 92, '#f7fafb'), (770, 1130, 156, 76, '#eef4f7'), (520, 1180, 200, 70, '#fff'), (700, 1186, 190, 66, '#fff'))]
    for k in range(8):
        a = radians(45 * k - 90 + 12)
        x, y = 600 + 430 * cos(a), 1148 - 178 * sin(a)
        b.append(f'<path d="M{x - 17:.0f} {y + 12:.0f} L{x - 12:.0f} {y - 40:.0f} Q{x:.0f} {y - 56:.0f} {x + 12:.0f} {y - 40:.0f} L{x + 17:.0f} {y + 12:.0f} Z" fill="#8a8f98" stroke="{INK}" stroke-width="3.5"/>')
    b += [f'<path d="{d}" fill="none" stroke="#4f9fc4" stroke-width="{w}" stroke-linecap="round"/>' for d, w in (('M250 1290 C220 1360 260 1400 200 1500', 13), ('M620 1334 C660 1390 600 1430 640 1500', 16), ('M960 1284 C1010 1350 960 1410 1010 1500', 13))]
    b += [crane(790, 800, 2.6, -1), crane(960, 690, 1.5, -1)]
    b += [f'<rect y="1500" width="{W}" height="300" fill="#efe6d0"/>', f'<rect y="1494" width="{W}" height="14" fill="{WOOD}"/>']
    b += [person('oliver', 220, 1660, 2.4, 1, 50), person('alice', 380, 1665, 2.4, 1, 20), person('abel', 1000, 1660, 2.4, -1, 10)]
    b += [cat(640, 1665, 2.0)] + [paw(x, y, 2.2) for x, y in ((730, 1700), (790, 1672), (850, 1700))]
    return b


def bell(x, y, s, c):
    """A bell that hangs from the point (x, y)."""
    return (f'<path d="M{x} {y} c{-16 * s:.1f} 0 {-20 * s:.1f} {14 * s:.1f} {-20 * s:.1f} {28 * s:.1f} q0 {14 * s:.1f} {-9 * s:.1f} {20 * s:.1f} h{58 * s:.1f} q{-9 * s:.1f} {-6 * s:.1f} {-9 * s:.1f} {-20 * s:.1f} '
            f'c0 {-14 * s:.1f} {-4 * s:.1f} {-28 * s:.1f} {-20 * s:.1f} {-28 * s:.1f} Z" fill="{c}" stroke="{INK}" stroke-width="{2 * s:.1f}"/><circle cx="{x}" cy="{y + 53 * s:.1f}" r="{5.5 * s:.1f}" fill="{INK}"/>')


def scene_t1(colour):
    """Twelve hills in the evening: eleven bells in the open, and one door with a long number."""
    b = [f'<rect y="620" width="{W}" height="1180" fill="#fbead0"/>', '<circle cx="930" cy="790" r="74" fill="#f2b45f"/>']
    rows = [(930, .8, '#cdbf9a', (110, 350, 600, 850, 1090)), (1130, 1.05, '#b9b183', (220, 480, 740, 1000)), (1330, 1.35, '#a3a56f', (130, 1070))]
    for top, s, c, xs in rows:
        for x in xs:
            w = 230 * s
            b.append(f'<path d="M{x - w:.0f} 1560 C{x - w * .55:.0f} 1560 {x - w * .5:.0f} {top} {x} {top} S{x + w * .55:.0f} 1560 {x + w:.0f} 1560 Z" fill="{c}" stroke="#8a8456" stroke-width="2"/>')
            h = 96 * s
            b += [line(x - 36 * s, top + 8, x - 36 * s, top - h, WOOD, 7 * s), line(x + 36 * s, top + 8, x + 36 * s, top - h, WOOD, 7 * s),
                  f'<path d="M{x - 52 * s:.0f} {top - h:.0f} L{x} {top - h - 36 * s:.0f} L{x + 52 * s:.0f} {top - h:.0f} Z" fill="{colour}" stroke="{INK}" stroke-width="2"/>', bell(x, top - h + 2, s, GOLD)]
    b.append('<path d="M250 1560 C390 1560 400 1190 600 1190 S810 1560 950 1560 Z" fill="#8d935c" stroke="#6f7446" stroke-width="3"/>')
    b += [f'<path d="M500 1560 V1370 A100 100 0 0 1 700 1370 V1560 Z" fill="{WOOD}" stroke="{INK}" stroke-width="5"/>', line(600, 1272, 600, 1560, INK, 3),
          f'<rect x="512" y="1366" width="176" height="56" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>', f'<text x="600" y="1406" font-size="37" text-anchor="middle" fill="{INK}">2021027</text>']
    b.append(f'<rect y="1545" width="{W}" height="255" fill="#efe6d0"/>')
    b += [person('oliver', 210, 1660, 2.5, 1, 60), person('alice', 380, 1665, 2.5, 1, 20), person('abel', 960, 1660, 2.5, -1, 20)]
    b += [cat(790, 1668, 2.0)]
    return b


def scene_d1(colour):
    """The town from the air: four parts, seven bridges on the map, the eighth one, and twenty outer islands."""
    b = [f'<rect y="620" width="{W}" height="1180" fill="#cfe3e8"/>']
    for k in range(20):
        a = radians(18 * k + 9)
        x, y = 600 + 520 * cos(a), 1030 - 355 * sin(a)
        b.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="42" ry="25" fill="#dfe7bf" stroke="#7d8a55" stroke-width="3"/>')
        b.append(f'<path d="M{x - 13:.0f} {y + 5:.0f} v-20 l13 -14 l13 14 v20 Z" fill="{(RED, GOLD, BLUE, GREEN)[k % 4]}" stroke="{INK}" stroke-width="2"/>')
    parts = {'market': (500, 1040, 125, 62), 'upper': (560, 830, 220, 58), 'lower': (560, 1250, 220, 58), 'garden': (850, 1040, 95, 72)}
    walks = [(440, 990, 440, 878), (560, 990, 560, 885), (440, 1090, 440, 1202), (560, 1090, 560, 1195), (615, 1040, 765, 1040), (720, 862, 815, 982), (720, 1218, 815, 1098)]
    for x1, y1, x2, y2 in walks:
        b += [line(x1, y1, x2, y2, INK, 30), line(x1, y1, x2, y2, '#e2c48f', 22)]
    b.append(f'<path d="M352 852 C190 940 190 1140 352 1228" fill="none" stroke="{colour}" stroke-width="16" stroke-dasharray="26 16"/>')
    for name, (x, y, rx, ry) in parts.items():
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{"#b7cf8e" if name == "garden" else "#efe6d0"}" stroke="{WOOD}" stroke-width="5"/>')
        n = max(2, rx // 42)
        for i in range(n):
            hx = x + (i - (n - 1) / 2) * 62
            if name == 'garden':
                b += [line(hx, y + 26, hx, y, WOOD, 7), f'<circle cx="{hx:.0f}" cy="{y - 16}" r="26" fill="{GREEN}"/>']
            else:
                b.append(f'<path d="M{hx - 20:.0f} {y + 26} v-34 l20 -24 l20 24 v34 Z" fill="{(RED, BLUE, GOLD)[i % 3]}" stroke="{INK}" stroke-width="2.5"/>')
    b += [f'<rect y="1500" width="{W}" height="300" fill="#efe6d0"/>', f'<rect y="1494" width="{W}" height="14" fill="{WOOD}"/>']
    b += [person('oliver', 220, 1660, 2.4, 1, 50), person('alice', 380, 1665, 2.4, 1, 20), person('abel', 1000, 1660, 2.4, -1, 10)]
    b += [cat(640, 1665, 2.0)] + [paw(x, y, 2.2) for x, y in ((730, 1700), (790, 1672), (850, 1700))]
    return b


def scene_p1(colour):
    """The town at nine in the evening: the gong, five gates with the same sign, fog, and a trail of large prints."""
    b = [f'<rect y="620" width="{W}" height="1180" fill="#4b3f72"/>', '<circle cx="930" cy="790" r="84" fill="#fdf0c4"/>', '<circle cx="930" cy="790" r="140" fill="#fdf0c4" opacity=".12"/>']
    b += [f'<path d="M{x} 1300 V{y} L{x + w / 2} {y - r} L{x + w} {y} V1300 Z" fill="#352c57"/>' for x, y, w, r in ((-20, 1010, 190, 90), (180, 960, 130, 130), (760, 1000, 170, 70), (950, 940, 120, 150), (1080, 1020, 150, 80))]
    b += [f'<rect x="{x}" y="{y}" width="24" height="34" fill="{GOLD}"/>' for x, y in ((50, 1050), (100, 1050), (232, 1010), (820, 1060), (996, 1000), (1130, 1070))]
    b += [f'<path d="M440 1160 V770 H700 V1160" fill="none" stroke="{WOOD}" stroke-width="22" stroke-linejoin="round"/>', f'<path d="M415 770 C500 735 640 735 725 770" fill="none" stroke="{RED}" stroke-width="20" stroke-linecap="round"/>']
    b += [line(525, 778, 520, 850, PAPER, 5), line(615, 778, 620, 850, PAPER, 5), f'<circle cx="570" cy="925" r="106" fill="{GOLD}" stroke="{INK}" stroke-width="6"/>', '<circle cx="570" cy="925" r="78" fill="none" stroke="#8a5a12" stroke-width="5"/>', '<circle cx="570" cy="925" r="28" fill="#8a5a12"/>']
    b += [f'<path d="M{570 + s * r * .72:.0f} {925 - r * .7:.0f} Q{570 + s * r * 1.16:.0f} 925 {570 + s * r * .72:.0f} {925 + r * .7:.0f}" fill="none" stroke="#fdf0c4" stroke-width="6" stroke-linecap="round" opacity=".7"/>' for r in (145, 180) for s in (-1, 1)]
    b += [f'<rect y="{y}" width="{W}" height="{h}" fill="#e9e4f3" opacity="{o}"/>' for y, h, o in ((1080, 420, .25), (1150, 350, .3), (1230, 270, .35))]
    b += [f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#f3f0f9" opacity=".6"/>' for x, y, rx, ry in ((130, 1140, 240, 46), (520, 1180, 300, 50), (960, 1130, 290, 52), (760, 1240, 330, 46), (220, 1260, 280, 50))]
    for k in range(5):
        x = 130 + 235 * k
        b += [line(x - 62, 1500, x - 62, 1275, WOOD, 13), line(x + 62, 1500, x + 62, 1275, WOOD, 13), f'<path d="M{x - 74} 1282 Q{x} 1210 {x + 74} 1282" fill="none" stroke="{WOOD}" stroke-width="13" stroke-linecap="round"/>']
        b += [f'<rect x="{x - 48}" y="1290" width="96" height="72" rx="6" fill="{PAPER}" stroke="{colour}" stroke-width="5"/>', paw(x, 1331, 4.2, colour), line(x - 34, 1352, x + 34, 1300, RED, 6)]
    b += [f'<rect y="1500" width="{W}" height="300" fill="#efe6d0"/>', f'<rect y="1494" width="{W}" height="14" fill="{WOOD}"/>']
    b += [paw(x, y, 5.6, '#b48a4a') for x, y in ((520, 1560), (640, 1590), (770, 1552), (890, 1584), (1110, 1560))]
    b += [person('oliver', 220, 1660, 2.4, 1, 20), person('alice', 380, 1665, 2.4, 1, 50), person('abel', 1010, 1660, 2.4, -1, 10), cat(690, 1690, 2.0)]
    return b


def scene_d11(colour):
    """The door of the arcade on the pier: twelve lamps with only the fifth one dark, ten levers, and a board with a stripe of paint."""
    b = [f'<rect y="620" width="{W}" height="1180" fill="#2c2350"/>', '<circle cx="1010" cy="700" r="46" fill="#fdf0c4"/>']
    b += [f'<circle cx="{x}" cy="{y}" r="4" fill="#fdf0c4" opacity=".8"/>' for x, y in ((90, 690), (210, 660), (330, 712), (860, 668), (1120, 800), (60, 850), (1150, 930))]
    b += [f'<path d="M0 {y} q50 -22 100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 V1500 H0 Z" fill="{c}"/>' for y, c in ((1280, '#27406f'), (1340, '#1f3460'))]
    b += [f'<path d="M130 1500 V860 Q600 640 1070 860 V1500 Z" fill="{colour}"/>', f'<path d="M100 872 Q600 640 1100 872" fill="none" stroke="{GOLD}" stroke-width="18" stroke-linecap="round"/>']
    b += [f'<path d="M{160 + 160 * k} 1500 V1130 H{240 + 160 * k} V1500 Z" fill="#fff" opacity=".12"/>' for k in range(6)]
    b += [f'<rect x="150" y="868" width="900" height="96" rx="14" fill="{INK}"/>']
    for k in range(12):
        x = 194 + 74 * k
        if k == 4:
            b += [f'<circle cx="{x}" cy="916" r="25" fill="#3b3b52" stroke="#8b8ba0" stroke-width="4"/>']
        else:
            b += [f'<circle cx="{x}" cy="916" r="38" fill="#ffd866" opacity=".28"/>', f'<circle cx="{x}" cy="916" r="25" fill="#ffd866" stroke="#fff3c4" stroke-width="4"/>']
    for k in range(10):
        x = 268 + 74 * k
        b += [line(x, 1040, x + (14 if k % 2 else -14), 988, '#d8d3e6', 8), f'<circle cx="{x + (14 if k % 2 else -14)}" cy="986" r="11" fill="{RED}"/>', f'<rect x="{x - 15}" y="1034" width="30" height="16" rx="5" fill="{INK}"/>']
    b += ['<path d="M430 1500 V1200 Q600 1090 770 1200 V1500 Z" fill="#ffe9b0"/>', line(600, 1146, 600, 1500, '#e2c57a', 5)]
    b += [f'<rect x="800" y="1130" width="220" height="220" rx="10" fill="{PAPER}" stroke="{WOOD}" stroke-width="10"/>']
    b += [line(830, y, x, y, INK, 9) for y, x in ((1170, 985), (1204, 940))]
    b += [f'<path d="M812 1244 H1008 V1326 q-24 18 -40 0 t-50 2 t-56 -2 t-50 0 Z" fill="{BLUE}"/>', line(1020, 1350, 1020, 1500, WOOD, 12), line(800, 1350, 800, 1500, WOOD, 12)]
    b += [f'<rect y="1500" width="{W}" height="300" fill="#efe6d0"/>', f'<rect y="1494" width="{W}" height="14" fill="{WOOD}"/>']
    b += [line(x, 1508, x - (600 - x) * .35, 1800, '#d9caa6', 5) for x in range(30, 1200, 114)]
    b += [person('oliver', 220, 1660, 2.4, 1, 60), person('alice', 380, 1665, 2.4, 1, 20), person('abel', 1010, 1660, 2.4, -1, 10), cat(690, 1690, 2.0)]
    return b


def goat(x, y, s, flip=1):
    """Zita the goat with a post bag. The feet stand at (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({s * flip} {s})" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round">'
            '<path d="M-17 -18 V0 M-10 -18 V0 M10 -18 V0 M17 -18 V0" fill="none" stroke-width="4"/>'
            '<path d="M-20 -34 Q0 -42 18 -34 L30 -50 Q42 -52 47 -40 L36 -35 Q32 -20 20 -16 L-18 -16 Q-25 -24 -20 -34 Z" fill="#fff"/>'
            '<path d="M33 -51 Q28 -64 18 -64 M37 -51 Q34 -66 24 -69 M41 -37 q1 8 -3 11 M-20 -32 q-8 -4 -7 -10" fill="none" stroke-width="2.4"/>'
            f'<circle cx="38" cy="-44" r="1.6" fill="{INK}"/><rect x="-11" y="-35" width="20" height="16" rx="2" fill="{BLUE}"/><path d="M-11 -35 L-1 -26 L9 -35" fill="none" stroke="#fff"/></g>')


def scene_s4(colour):
    """The white lighthouse, open in front: five turns with exactly ten steps each, and the lamp on top."""
    b = [f'<rect y="540" width="{W}" height="1260" fill="#dcebf0"/>', f'<rect y="1290" width="{W}" height="510" fill="#a9cfdd"/>']
    b += ['<path d="M640 715 L-10 560 V800 Z M640 715 L1210 560 V800 Z" fill="#fbe9b0"/>']
    b += [f'<path d="M{x} {y} q30 -22 60 0 t60 0" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>' for x, y in ((60, 1380), (190, 1480), (980, 1360), (1040, 1500))]
    b += [boat(190, 1340, HULL[1], 1.9, 1), boat(1080, 1420, HULL[3], 1.7, -1)]
    b += [f'<path d="M345 1610 L425 860 H855 L935 1610 Z" fill="#fff" stroke="{INK}" stroke-width="5"/>', '<path d="M430 1610 V885 H850 V1610 Z" fill="#f6ead0"/>']
    b += [f'<rect x="400" y="836" width="480" height="26" fill="{RED}" stroke="{INK}" stroke-width="4"/>', f'<rect x="520" y="630" width="240" height="206" fill="#fff8dc" stroke="{INK}" stroke-width="5"/>',
          f'<path d="M490 630 L640 535 L790 630 Z" fill="{RED}" stroke="{INK}" stroke-width="5"/>', f'<circle cx="640" cy="720" r="50" fill="{GOLD}" stroke="{INK}" stroke-width="4"/>', line(640, 770, 640, 836, INK, 8)]
    for k in range(5):  # a turn of ten steps, 30 wide and 14 high; the next turn goes the other way
        y, left = 1600 - 140 * k, k % 2 == 0
        pts = [(490 + 30 * i, y - 14 * (i + 1)) for i in range(10)]
        d = f'M490 {y}' + ''.join(f' V{b_} h30' for _, b_ in pts) + f' V{y - 118} L510 {y} Z'
        flip = '' if left else ' transform="translate(1280 0) scale(-1 1)"'
        b += [f'<path d="{d}" fill="{WOOD}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"{flip}/>']
        x = 790 if left else 430
        b += [f'<rect x="{x}" y="{y - 140}" width="60" height="14" fill="{WOOD}" stroke="{INK}" stroke-width="2.5"/>'] + [f'<path d="M{x + 14} {y - 166} v-34 q16 -22 32 0 v34 Z" fill="#a9d3e6" stroke="{INK}" stroke-width="3"/>'] * (k < 4)
    b += [f'<rect y="1610" width="{W}" height="190" fill="#efe6d0"/>', line(0, 1610, W, 1610, INK, 4)]
    b += [person('abel', 300, 1700, 2.0, 1, 20), person('alice', 595, 1544, 1.0, 1, 40), person('oliver', 745, 1432, 1.0, -1, 30)]
    b += [goat(600, 1264, 1.0), cat(700, 1124, 0.9)]
    return b


def scene_s5(colour):
    """The long counter with its brass nails: a cake with a gap between nail 0 and nail 1, a whole one behind it, and the eight wire frames on the wall."""
    b = [f'<rect y="540" width="{W}" height="1260" fill="#fbe7dc"/>', f'<path d="M0 540 h{W} v70 ' + ' '.join('a60 46 0 0 1 -120 0' for _ in range(10)) + f' Z" fill="{colour}" stroke="{INK}" stroke-width="4"/>']
    b += [f'<path d="M{x} 540 h120 v70 a60 46 0 0 1 -120 0 Z" fill="#fff" stroke="{INK}" stroke-width="4"/>' for x in range(120, W, 240)]
    for k, n in enumerate((2, 3, 4, 5, 6, 8, 10, 12)):  # the frames, each with its wires
        x, y, a = 72 + 276 * (k % 4), 700 + 262 * (k // 4), 228
        b += [f'<rect x="{x}" y="{y}" width="{a}" height="{a - 24}" fill="#fff8ee" stroke="{WOOD}" stroke-width="14"/>', f'<rect x="{x - 7}" y="{y - 7}" width="{a + 14}" height="{a - 10}" fill="none" stroke="{INK}" stroke-width="3"/>']
        b += [line(round(x + 7 + (a - 14) * i / n, 1), y + 7, round(x + 7 + (a - 14) * i / n, 1), y + a - 31, INK, 2.5) for i in range(1, n)]
    top, left, unit = 1440, 90, 480  # the counter; one tray is 480 wide
    b += [person('alice', 300, 1565, 3.0, 1, 40), person('oliver', 900, 1570, 3.05, -1, 40)]
    b += [f'<rect y="{top}" width="{W}" height="46" fill="#c98f4e" stroke="{INK}" stroke-width="5"/>', f'<rect x="-5" y="{top + 46}" width="{W + 10}" height="224" fill="{WOOD}" stroke="{INK}" stroke-width="5"/>']
    b += [line(x, top + 52, x, top + 266, '#8a5a2b', 3) for x in range(60, W, 120)]

    def slice_(x, w):
        return [f'<rect x="{x}" y="{top - 62}" width="{w}" height="60" fill="#f2c879" stroke="{INK}" stroke-width="4"/>', f'<rect x="{x}" y="{top - 36}" width="{w}" height="10" fill="{RED}"/>', f'<path d="M{x} {top - 62} h{w} v14 q-{w / 8} 16 -{w / 4} 0 t-{w / 4} 0 t-{w / 4} 0 t-{w / 4} 0 Z" fill="#fff" stroke="{INK}" stroke-width="3"/>', f'<circle cx="{x + w / 2}" cy="{top - 72}" r="11" fill="{RED}" stroke="{INK}" stroke-width="3"/>']
    for k in (0, 1, 2):  # three of four quarters; the gap is the last one
        b += slice_(left + unit * k // 4, unit // 4)
    b += [f'<rect x="{left + unit * 3 // 4 + 2}" y="{top - 10}" width="{unit // 4 - 4}" height="8" fill="#fff" stroke="{INK}" stroke-width="2"/>']
    for k in range(5):
        b += slice_(left + unit + unit * k // 5, unit // 5)
    for k in range(3):
        x = left + unit * k
        b += [f'<circle cx="{x}" cy="{top + 23}" r="15" fill="{GOLD}" stroke="{INK}" stroke-width="4"/>', f'<text x="{x}" y="{top + 120}" text-anchor="middle" font-size="62" font-weight="bold" fill="#fff8ee">{k}</text>']
    b += [f'<rect y="1710" width="{W}" height="90" fill="#efe6d0"/>', line(0, 1710, W, 1710, INK, 4)]
    b += [cat(960, 1765, 2.3, INK, -1)]
    return b


def scene_s6(colour):
    """One hump of the Penny Bridge: a hundred planks, a lamp after each ten, and the square board with 45 pennies on it."""
    def deck(t):  # the top of the deck; t = 0 and t = 1 are the two stone piers
        u = t % 1
        return 130 + 940 * t, 1160 - 190 * 4 * u * (1 - u)

    def quad(t, s, depth, fill, width):
        (x1, y1), (x2, y2) = deck(t), (deck(s)[0], deck(s - 1e-9)[1])
        return f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f} V{y2 + depth:.1f} L{x1:.1f} {y1 + depth:.1f} Z" fill="{fill}" stroke="{INK}" stroke-width="{width}"/>'

    b = [f'<rect y="540" width="{W}" height="1260" fill="#fdebd6"/>', '<circle cx="960" cy="640" r="62" fill="#fff3c4"/>']
    b += ['<path d="M-10 1290 V1150 Q160 1085 330 1150 T700 1130 T1210 1140 V1290 Z" fill="#c9d9b8"/>', f'<rect y="1290" width="{W}" height="510" fill="#a9cfdd"/>']
    b += [f'<path d="M{x} {y} q30 -22 60 0 t60 0" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>' for x, y in ((300, 1400), (420, 1500), (800, 1380), (760, 1490))]
    b += [boat(600, 1400, HULL[1], 1.7, 1)]
    for x in (130, 1070):
        b += [f'<path d="M{x - 52} 1560 L{x - 40} 1150 H{x + 40} L{x + 52} 1560 Z" fill="#cfc8b8" stroke="{INK}" stroke-width="5"/>']
        b += [line(x - 42, y, x + 42, y, INK, 2.5) for y in (1270, 1340, 1410, 1480)]
    for k in range(-14, 114):  # one plank is a hundredth of the hump
        b += [quad(k / 100, (k + 1) / 100, 30, WOOD if k % 2 else '#d9a866', 1.2)]
    for k in range(-1, 12):  # a lamp after each ten planks; on the piers the lamp hangs on a stone post
        x, y = deck(k / 10)
        pier = k % 10 == 0
        b += [line(x, y, x, y - 150, '#6b6257' if pier else INK, 16 if pier else 6), f'<circle cx="{x:.1f}" cy="{y - 164:.1f}" r="{20 if pier else 15}" fill="{GOLD}" stroke="{INK}" stroke-width="4"/>']
    for x, n in ((130, 1), (1070, 2)):
        b += [f'<circle cx="{x}" cy="1218" r="30" fill="#fff" stroke="{INK}" stroke-width="4"/>', f'<text x="{x}" y="1232" font-size="40" font-weight="bold" text-anchor="middle" fill="{INK}">{n}</text>']
    b += [person('oliver', *deck(0.45), 1.05, 1, 40), person('alice', *deck(0.6), 1.05, -1, 20), person('abel', *deck(0.24), 1.1, -1, 20), cat(deck(0.77)[0], deck(0.77)[1], 0.9)]
    b += [f'<rect y="1560" width="{W}" height="240" fill="#efe6d0"/>', line(0, 1560, W, 1560, INK, 4)]
    side, x0, y0 = 20, 900, 1578
    b += [f'<rect x="{x0 - 8}" y="{y0 - 8}" width="{10 * side + 16}" height="{10 * side + 16}" rx="6" fill="{WOOD}" stroke="{INK}" stroke-width="4"/>']
    for c in range(10):  # four dimes and five pennies
        for r in range(10):
            b += [f'<rect x="{x0 + side * c}" y="{y0 + side * (9 - r)}" width="{side}" height="{side}" fill="{"#c8743a" if c < 4 or (c == 4 and r < 5) else "#fffdf6"}" stroke="{INK}" stroke-width="1.2"/>']
    return b


def star(x, y, r, fill, turn=0, w=4):
    """A star biscuit with five points; turn is a part of the full turn."""
    pts = ((x + (r if k % 2 == 0 else r * .5) * sin(2 * pi * (k / 10 + turn)), y - (r if k % 2 == 0 else r * .5) * cos(2 * pi * (k / 10 + turn))) for k in range(10))
    return f'<polygon points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in pts)}" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'


def wheel(x, y, r):
    """A cart wheel with eight spokes."""
    b = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f6ead0" stroke="{INK}" stroke-width="{r * .3:.1f}"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{WOOD}" stroke-width="{r * .2:.1f}"/>'
    b += ''.join(line(x, y, x + r * .88 * cos(k * pi / 4), y + r * .88 * sin(k * pi / 4), INK, r * .08) for k in range(8))
    return b + f'<circle cx="{x}" cy="{y}" r="{r * .18:.1f}" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>'


def scene_s7(colour):
    """The tile yard: the sign OTTO, which a mirror does not change, a star biscuit above its hole, and the tortoise on the edge of 15 tiles."""
    b = [f'<rect y="560" width="{W}" height="1240" fill="#f3e3c4"/>', f'<rect y="820" width="{W}" height="490" fill="#f8efdb"/>']
    b += [f'<path d="M0 850 V690 L70 610 H1130 L1200 690 V850 Z" fill="{colour}" stroke="{INK}" stroke-width="5"/>']
    for k in range(4):  # the roof tiles: four rows, each half a tile further
        b += [f'<path d="M{x} {660 + 48 * k} v26 a30 22 0 0 0 60 0 v-26" fill="{RED}" stroke="{INK}" stroke-width="3"/>' for x in range(60 - 30 * (k % 2) - 60 * (k > 0), 1200 if k else 1100, 60)]
    b += [f'<rect x="{x}" y="862" width="34" height="450" fill="{WOOD}" stroke="{INK}" stroke-width="4"/>' for x in (20, 590, 1146)]
    b += [f'<rect y="846" width="{W}" height="22" fill="{WOOD}" stroke="{INK}" stroke-width="4"/>']
    # the sign of the wheel shed: the same from the left and from the right
    b += [line(190, 868, 190, 905, INK, 5), line(450, 868, 450, 905, INK, 5), f'<rect x="68" y="905" width="504" height="140" rx="12" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>']
    b += [wheel(122, 975, 32), wheel(518, 975, 32), wheel(400, 1205, 98), f'<path d="M220 1008 V946 M192 946 H248" transform="translate(66 0)" stroke="{INK}" stroke-width="13" fill="none"/>', f'<path d="M220 1008 V946 M192 946 H248" transform="translate(134 0)" stroke="{INK}" stroke-width="13" fill="none"/>']
    b += [f'<ellipse cx="{x}" cy="977" rx="25" ry="31" fill="none" stroke="{INK}" stroke-width="13"/>' for x in (217, 423)]
    # the warm wall with the dough: the biscuit is a fifth of a turn away from its hole
    b += [f'<path d="M654 {y} H1146" stroke="#dcc9a2" stroke-width="5"/>' for y in (930, 1000, 1070, 1140)]
    b += [f'<path d="M{x} {y} v70" stroke="#dcc9a2" stroke-width="5"/>' for y, xs in ((930, (760, 900, 1040)), (1000, (690, 830, 970, 1110)), (1070, (760, 900, 1040))) for x in xs]
    b += [f'<rect x="660" y="1236" width="470" height="26" fill="{WOOD}" stroke="{INK}" stroke-width="4"/>']
    b += [f'<path d="M0 1310 H{W} V1800 H0 Z" fill="#efe6d0"/>', line(0, 1310, W, 1310, INK, 4)]
    b += [f'<path d="M700 1262 V1420 M1090 1262 V1420" stroke="{INK}" stroke-width="16"/><path d="M700 1264 V1418 M1090 1264 V1418" stroke="{WOOD}" stroke-width="9"/>']
    b += [f'<rect x="790" y="1010" width="230" height="226" rx="22" fill="#f0d9a8" stroke="{INK}" stroke-width="4"/>', star(905, 1130, 84, '#8a5a2b'), star(905, 1130, 72, PAPER, 0, 2)]
    # the patch of 5 by 3 tiles; the depth is drawn with two slanting sides
    far, near, top, low = (330, 870), (210, 990), 1470, 1668
    def at(u, v):
        y = top + (low - top) * v
        left, right = (far[i] + (near[i] - far[i]) * v for i in (0, 1))
        return left + (right - left) * u, y
    tones = (RED, '#d9774a', colour)
    for i in range(5):
        for j in range(3):
            pts = [at((i + a) / 5, (j + c) / 3) for a, c in ((0, 0), (1, 0), (1, 1), (0, 1))]
            b += [f'<polygon points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in pts)}" fill="{tones[(i + 2 * j) % 3]}" stroke="{PAPER}" stroke-width="6" stroke-linejoin="round"/>']
    return b + [tortoise(560, 1690, 1.5), person('abel', 150, 1560, 2.3, 1, 20), person('alice', 1085, 1600, 2.5, -1, 62), person('oliver', 625, 1450, 2.3, 1, 62), star(712, 1126, 72, '#e0a95c', .1), cat(430, 1440, 1.8)]


def tortoise(x, y, s):
    """The tortoise without a name; (x, y) is the ground below her middle. She looks to the right."""
    g = f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round">'
    g += ''.join(f'<path d="M{u} -14 v11 q0 3 4 3 h9 v-14 Z" fill="#a9a36a"/>' for u in (-34, 16)) + '<path d="M-44 -14 l-14 6 l15 1 Z" fill="#a9a36a"/>'
    g += '<path d="M38 -16 C52 -18 50 -40 64 -42 C80 -42 80 -24 68 -20 C58 -16 54 -8 38 -8 Z" fill="#a9a36a"/><path d="M-48 -12 C-46 -62 42 -62 46 -12 Z" fill="#8a6a3c"/>'
    g += '<path d="M-20 -49 L-12 -30 L14 -30 L20 -48 M-12 -30 L-22 -12 M14 -30 L24 -12" fill="none"/></g>'
    return g + f'<circle cx="{x + 68 * s:.1f}" cy="{y - 33 * s:.1f}" r="{2.2 * s:.1f}" fill="{INK}"/>'


def scene_s8(colour):
    """The Long Fence: red, blue, red, yellow two times and then white boards. Behind it houses and the storehouse with the two baskets, and in front the cat, who has walked through the yellow paint."""
    b = [f'<rect y="620" width="{W}" height="1180" fill="#eaf1f4"/>', f'<path d="M0 1010 Q420 900 {W} 800 V1420 H0 Z" fill="#cfdcb4"/>']
    for x, y, w, h, roof, wall in ((60, 850, 190, 330, GREEN, '#fbf3dc'), (330, 800, 200, 380, colour, '#f6e7d2'), (610, 770, 190, 400, BLUE, '#fbf3dc')):
        b += [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{wall}" stroke="{INK}" stroke-width="4"/>', f'<path d="M{x - 24} {y} L{x + w / 2} {y - 110} L{x + w + 24} {y} Z" fill="{roof}" stroke="{INK}" stroke-width="4"/>']
        b += [f'<rect x="{x + d}" y="{y + 50}" width="46" height="62" fill="#bcd6df" stroke="{INK}" stroke-width="3"/><path d="M{x + d + 23} {y + 50} v62 M{x + d} {y + 81} h46" stroke="{INK}" stroke-width="2"/>' for d in (28, w - 74)]
    b += [f'<rect x="880" y="740" width="250" height="450" fill="#dcb98a" stroke="{INK}" stroke-width="4"/>', f'<path d="M850 740 L1005 650 L1160 740 Z" fill="{RED}" stroke="{INK}" stroke-width="4"/>']
    b += [f'<path d="M880 {y} H1130" stroke="#b98f5c" stroke-width="3"/>' for y in range(790, 1180, 50)]
    b += [line(950, 790, 950, 930, INK, 4), line(1060, 790, 1060, 930, INK, 4), f'<circle cx="1005" cy="790" r="55" fill="none" stroke="{INK}" stroke-width="9"/><circle cx="1005" cy="790" r="10" fill="{INK}"/>']
    b += [f'<path d="M{x - 42} 975 L{x} 925 L{x + 42} 975" fill="none" stroke="{INK}" stroke-width="3"/><path d="M{x - 46} 975 H{x + 46} L{x + 34} 1030 H{x - 34} Z" fill="#d6a562" stroke="{INK}" stroke-width="3"/>' for x in (950, 1060)]
    b += [f'<circle cx="{x}" cy="965" r="13" fill="#5d6770" stroke="{INK}" stroke-width="2"/>' for x in (928, 952, 976, 1082)] + [f'<path d="M1022 975 Q1020 938 1042 938 Q1064 938 1062 975 Z" fill="{PAPER}" stroke="{INK}" stroke-width="3"/><path d="M1034 938 l-8 -14 M1050 938 l8 -14" stroke="{INK}" stroke-width="4"/>']
    b += [f'<rect y="1400" width="{W}" height="400" fill="#efe6d0"/>']
    b += [f'<rect y="{y}" width="{W}" height="26" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>' for y in (1170, 1340)]
    paint = [RED, BLUE, RED, GOLD] * 2 + ['#fffdf6'] * 5
    b += [f'<path d="M{18 + 90 * k} 1430 V1140 L{55 + 90 * k} 1085 L{92 + 90 * k} 1140 V1430 Z" fill="{c}" stroke="{INK}" stroke-width="4"/>' for k, c in enumerate(paint)]
    for x, c in ((590, RED), (790, GOLD)):
        b += [f'<path d="M{x - 52} 1560 V1660 A52 16 0 0 0 {x + 52} 1660 V1560 Z" fill="#c9d0d4" stroke="{INK}" stroke-width="4"/><ellipse cx="{x}" cy="1560" rx="52" ry="16" fill="{c}" stroke="{INK}" stroke-width="4"/>', f'<path d="M{x - 30} 1573 v44 q7 12 14 0 v-34 q8 8 16 0 v20 q7 12 14 0 v-34 Z" fill="{c}"/>']
    b += [paw(x, y, 1.9, GOLD) for x, y in ((850, 1700), (905, 1674), (960, 1704), (1015, 1676))]
    b += [person('oliver', 690, 1665, 2.5, -1, 60), person('alice', 180, 1672, 2.5, 1, 40), person('abel', 400, 1665, 2.4, 1, 10), cat(1110, 1690, 2.1, look=-1)]
    return b


SCENES = {'A1': scene_a1, 'A2': scene_a2, 'D1': scene_d1, 'D11': scene_d11, 'F1': scene_f1, 'G1': scene_g1, 'N1': scene_n1, 'N2': scene_n2, 'P1': scene_p1, 'S1': scene_s1, 'S2': scene_s2, 'S3': scene_s3, 'S4': scene_s4, 'S5': scene_s5, 'S6': scene_s6, 'S7': scene_s7, 'S8': scene_s8, 'T1': scene_t1}


def cover(code, meta, lang, series):
    colour, title = meta['colour'], title_lines(meta['title'][lang])
    b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>'] + SCENES[code](colour)
    b += [f'<rect width="{W}" height="26" fill="{colour}"/>', f'<text x="90" y="150" font-size="44" fill="{colour}">{series["title"][lang]} · {code}</text>']
    b += [f'<text x="90" y="{290 + 118 * i}" font-size="112" font-weight="bold" fill="{INK}">{t}</text>' for i, t in enumerate(title)]
    b += [line(90, 230 + 118 * len(title), 290, 230 + 118 * len(title), GOLD, 8)]
    b += [f'<text x="90" y="1755" font-size="38" fill="{INK}">{series["author"]}</text>']
    name = f'{code}: {meta["title"][lang]}'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" {FONT}>'
            f'<title>{name}</title>{"".join(b)}</svg>\n')


if __name__ == '__main__':
    series = yaml.safe_load((ROOT / 'content/series.yaml').read_text(encoding='utf-8'))
    out = ROOT / 'figs/covers'
    os.makedirs(out, exist_ok=True)
    for path in sorted((ROOT / 'content').glob('*/volume.yaml')):
        code = re.match(r'[A-Z]\d+', path.parent.name)[0]
        meta = yaml.safe_load(path.read_text(encoding='utf-8'))
        for lang in ('en', 'vi'):
            (out / f'{code}-{lang}.svg').write_text(cover(code, meta, lang, series), encoding='utf-8')
