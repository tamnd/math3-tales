"""The covers of the volumes, one for each language. The title and the colour come from volume.yaml."""
import os
import re
from math import cos, radians, sin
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


def scene_s1(colour):
    """The harbour in the morning: six boats, the lighthouse, and the cat in the blue boat."""
    b = [f'<rect y="560" width="{W}" height="1240" fill="#e6f1f5"/>', '<circle cx="960" cy="720" r="80" fill="#f6d77a"/>', f'<rect y="1010" width="{W}" height="790" fill="#a9cfdd"/>']
    b += ['<path d="M0 1010 C70 930 200 910 330 1010 Z" fill="#bcd0a4"/>']
    b += [f'<path d="M130 960 L146 700 L214 700 L230 960 Z" fill="#fff" stroke="{INK}" stroke-width="3"/>', f'<rect x="141" y="790" width="78" height="50" fill="{RED}"/>',
          f'<rect x="150" y="650" width="60" height="50" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>', f'<path d="M136 650 L180 600 L224 650 Z" fill="{RED}"/>']
    b += [f'<path d="M{x} {y} q30 -22 60 0 t60 0" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>' for x, y in ((420, 1050), (60, 1190), (930, 1230), (520, 1290), (980, 1060))]
    b += [boat(x, y, HULL[c], s, f) for x, y, c, s, f in ((470, 1130, 3, 2.1, 1), (760, 1100, 5, 1.9, -1), (1020, 1160, 4, 2.2, 1), (250, 1290, 0, 2.6, 1), (610, 1330, 1, 3.0, 1), (990, 1350, 2, 2.7, -1))]
    b += [cat(560, 1334, 1.9)]
    b += [f'<rect y="1650" width="{W}" height="46" fill="{WOOD}"/>', f'<rect y="1696" width="{W}" height="104" fill="#efe6d0"/>']
    b += [person('oliver', 210, 1652, 2.1, 1, 30), person('alice', 350, 1652, 2.1, 1, 40), person('abel', 1010, 1652, 2.0, -1, 10)]
    return b


SCENES = {'A1': scene_a1, 'G1': scene_g1, 'S1': scene_s1}


def cover(code, meta, lang, series):
    colour, title = meta['colour'], lines_of(meta['title'][lang], 16)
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
