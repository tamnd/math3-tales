"""The drawing kit: lines, arrows, the cat and the people of the tales. A program figs.py of a tale imports it.

Each picture is an SVG file that is drawn from the numbers of the tale. Run: uv run tools/tales.py figs
"""
import os
import sys
from math import atan2, cos, hypot, radians, sin
from xml.parsers import expat

INK, BLUE, RED, GREEN, GOLD = '#3b3a36', '#1d4ed8', '#c2410c', '#4d7c5a', '#c79a2b'
PAPER, SOFT, WOOD = '#fffdf7', '#d8d2c2', '#b08a5b'

def save(name, w, h, body, title):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
         f'font-family="Libertinus Serif, Georgia, serif"><title>{title}</title><rect width="{w}" height="{h}" fill="{PAPER}"/>{"".join(body)}</svg>\n')
    expat.ParserCreate().Parse(s, True)  # a picture that is not correct XML must fail here, not in the reader's browser
    folder = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), 'figs')
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, name), 'w', encoding='utf-8') as out:
        out.write(s)

def line(x1, y1, x2, y2, c=INK, w=1.5, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {extra}/>'
def text(x, y, s, size=13, c=INK, anchor='middle', extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" text-anchor="{anchor}" {extra}>{s}</text>'
def arrow(x1, y1, x2, y2, c=INK, w=2, head=8):
    L = hypot(x2-x1, y2-y1)
    if L < .01: return ''
    a = atan2(y2-y1, x2-x1); head = min(head, L*.6)
    bx, by = x2-head*.8*cos(a), y2-head*.8*sin(a)
    p = [(x2, y2)] + [(x2-head*cos(a+s*.42), y2-head*sin(a+s*.42)) for s in (1, -1)]
    return line(x1, y1, bx, by, c, w) + f'<polygon points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in p)}" fill="{c}"/>'
def paw(x, y, s=1.0, c=INK):
    t = f'<ellipse cx="{x:.1f}" cy="{y+2*s:.1f}" rx="{4.6*s:.1f}" ry="{3.8*s:.1f}" fill="{c}"/>'
    for dx, dy in ((-5.4, -2.2), (-2, -5), (2, -5), (5.4, -2.2)):
        t += f'<ellipse cx="{x+dx*s:.1f}" cy="{y+dy*s:.1f}" rx="{1.7*s:.1f}" ry="{2.2*s:.1f}" fill="{c}"/>'
    return t
def cat(x, y, s=1.0, c=INK, look=1):
    """A sitting cat; (x, y) is the middle of its base."""
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})" fill="{c}">'
    g += '<path d="M-14 0 C-20 -22 -8 -34 0 -36 C10 -34 18 -18 14 0 Z"/><circle cx="2" cy="-43" r="11"/>'
    g += '<path d="M-7 -49 L-6 -62 L2 -53 Z M4 -53 L11 -61 L11 -48 Z"/>'
    g += f'<path d="M-12 -3 C-34 -2 -34 -20 -26 -26" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"/>'
    g += f'<circle cx="6" cy="-44" r="1.6" fill="{PAPER}"/></g>'
    return g

SKIN = '#f0cba8'
def person(who, x, y, s=1.0, look=1, arm=None):
    """One of the cast, standing at (x, y). look is 1 (right) or -1 (left); arm is the angle of the front arm in degrees, 0 = forward.

    who can also be a pair, for a person of one chapter: ('clara', dict(coat='#446', hair='#222')) is drawn like Clara in other colours."""
    who, other = who if isinstance(who, tuple) else (who, {})
    C = dict(oliver=dict(h=118, coat='#2f6f8f', hair='#8a5a2b', legs='#4a4a55'), alice=dict(h=104, coat='#d9a41c', hair='#2f2320', legs='#7a4a2b'),
             abel=dict(h=146, coat='#6b5b8c', hair='#e9e6de', legs='#3b3a36'), bernard=dict(h=134, coat='#7a3b2e', hair='#dcdcdc', legs='#3b3a36'),
             nell=dict(h=136, coat='#2f6b5e', hair='#a8492e', legs='#3b3a36'), sorrel=dict(h=120, coat='#26365e', hair='#26211f', legs='#3b3a36'),
             edmund=dict(h=130, coat='#4a5560', hair='#7b4b2a', legs='#4a4a55'), dealer=dict(h=132, coat='#8a7a55', hair='#5a4632', legs='#5a4632'),
             officer=dict(h=128, coat='#55753a', hair='#8d8a86', legs='#3b3a36'), boris=dict(h=158, coat='#2d4f9e', hair='#26211f', legs='#3b3a36'),
             magnus=dict(h=162, coat='#b8501e', hair='#d9b25a', legs='#4a4a55'), clara=dict(h=124, coat='#7a4a72', hair='#a9a39a', legs='#3b3a36'))[who] | other
    skin = '#b98058' if who == 'sorrel' else SKIN
    h, k = C['h'], C['coat']; top = -h; hy = top+17; sh = top+36; hip = -h*.34 if who in ('oliver', 'alice') else -h*.14
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'
    for dx in (-6, 7): g += f'<path d="M{dx} {hip-4:.1f} L{dx} -3 L{dx+6} -3" fill="none" stroke="{C["legs"]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    if who == 'alice': g += f'<path d="M-9 {sh-2:.1f} L9 {sh-2:.1f} L22 {hip+8:.1f} L-20 {hip+8:.1f} Z" fill="{k}" stroke="{k}" stroke-width="5" stroke-linejoin="round"/>'
    else: g += f'<path d="M-11 {sh:.1f} L11 {sh:.1f} L{15 if who != "oliver" else 12} {hip:.1f} L{-15 if who != "oliver" else -12} {hip:.1f} Z" fill="{k}" stroke="{k}" stroke-width="6" stroke-linejoin="round"/>'
    if who == 'oliver': g += ''.join(f'<line x1="-12" x2="12" y1="{sh+d:.1f}" y2="{sh+d:.1f}" stroke="#fff" stroke-width="3" opacity=".75"/>' for d in (9, 20, 31))
    if who == 'abel': g += f'<line x1="3" y1="{sh:.1f}" x2="4" y2="{hip:.1f}" stroke="#fff" stroke-width="1.5" opacity=".6"/>'
    a = radians(arm if arm is not None else -62); L = 34 if who in ('oliver', 'alice') else 42
    ax, ay = 7+L*cos(a), sh+6-L*sin(a)
    g += f'<line x1="7" y1="{sh+6:.1f}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><line x1="7" y1="{sh+6:.1f}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{k}" stroke-width="8" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.6" fill="{skin}"/>'
    if who == 'alice': g += f'<path d="M-12 {hy-4:.1f} C-26 {hy+6:.1f} -20 {hy+26:.1f} -24 {hy+38:.1f}" fill="none" stroke="{C["hair"]}" stroke-width="8" stroke-linecap="round"/><circle cx="-22" cy="{hy+28:.1f}" r="4" fill="{RED}"/>'
    g += f'<circle cx="0" cy="{hy:.1f}" r="15.5" fill="{skin}"/>'
    if who in ('oliver', 'alice'): g += f'<path d="M-16.5 {hy+3:.1f} C-20 {hy-20:.1f} 12 {hy-26:.1f} 15.5 {hy-4:.1f} C6 {hy-3:.1f} -2 {hy-8:.1f} -6 {hy-9:.1f} C-8 {hy-3:.1f} -11 {hy+2:.1f} -16.5 {hy+3:.1f} Z" fill="{C["hair"]}"/>'
    if who == 'oliver': g += f'<path d="M-4 {hy-18:.1f} l5 -8 l1 8 Z" fill="{C["hair"]}"/>'
    if who == 'nell':
        g += f'<path d="M-2 {sh+16:.1f} L12 {sh+16:.1f} L14 {hip-2:.1f} L-6 {hip-2:.1f} Z" fill="#f3ecd9"/><circle cx="-13" cy="{hy-14:.1f}" r="8" fill="{C["hair"]}"/>'
        g += f'<path d="M-15.5 {hy+4:.1f} C-20 {hy-18:.1f} 12 {hy-24:.1f} 15 {hy-5:.1f} C6 {hy-6:.1f} -4 {hy-8:.1f} -15.5 {hy+4:.1f} Z" fill="{C["hair"]}"/>'
        g += f'<line x1="-14" y1="{hy+2:.1f}" x2="6" y2="{hy-8:.1f}" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/>'
    if who == 'sorrel':
        g += ''.join(f'<circle cx="{x}" cy="{sh+d:.1f}" r="1.8" fill="{GOLD}"/>' for x in (1, 9) for d in (10, 22, 34))
        g += f'<path d="M-16 {hy+6:.1f} C-20 {hy-8:.1f} -14 {hy-14:.1f} -4 {hy-10:.1f} L-7 {hy+2:.1f} C-9 {hy+8:.1f} -13 {hy+10:.1f} -16 {hy+6:.1f} Z" fill="{C["hair"]}"/>'
        g += f'<path d="M-17 {hy-8:.1f} C-18 {hy-24:.1f} 14 {hy-26:.1f} 14 {hy-9:.1f} Z" fill="#fff" stroke="{INK}" stroke-width="1.3"/><path d="M-17 {hy-9:.1f} L20 {hy-7:.1f}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    if who == 'clara':  # the lamp maker: a plum dress, a leather apron and a grey knot of hair
        g += f'<path d="M0 {sh+14:.1f} L12 {sh+14:.1f} L15 {hip-1:.1f} L-5 {hip-1:.1f} Z" fill="#b98a55"/><circle cx="-5" cy="{hy-18:.1f}" r="8" fill="{C["hair"]}"/>'
        g += f'<path d="M-15.5 {hy+5:.1f} C-20 {hy-18:.1f} 12 {hy-24:.1f} 15 {hy-5:.1f} C6 {hy-7:.1f} -5 {hy-8:.1f} -15.5 {hy+5:.1f} Z" fill="{C["hair"]}"/>'
    if who == 'edmund':
        g += f'<path d="M0 {sh+12:.1f} L12 {sh+12:.1f} L15 {hip-1:.1f} L-4 {hip-1:.1f} Z" fill="#f3ecd9"/>'
        g += f'<path d="M-15 {hy+7:.1f} C-21 {hy-2:.1f} -18 {hy-11:.1f} -11 {hy-12:.1f} C-9 {hy-5:.1f} -10 {hy+2:.1f} -15 {hy+7:.1f} Z" fill="{C["hair"]}"/>'
        g += f'<path d="M7 {hy+4:.1f} C2 {hy+3:.1f} -2 {hy+7:.1f} -5 {hy+12:.1f} C1 {hy+12:.1f} 5 {hy+9:.1f} 8 {hy+7:.1f} C11 {hy+9:.1f} 16 {hy+12:.1f} 20 {hy+11:.1f} C18 {hy+6:.1f} 13 {hy+3:.1f} 7 {hy+4:.1f} Z" fill="{C["hair"]}"/>'
    if who == 'officer':  # the customs officer of Topolia: a green coat with brass buttons and a flat cap
        g += ''.join(f'<circle cx="7" cy="{sh+d:.1f}" r="2" fill="{GOLD}"/>' for d in (8, 21, 34, 47))+f'<circle cx="-13" cy="{hy+4:.1f}" r="7" fill="{C["hair"]}"/>'
        g += f'<path d="M-16 {hy+3:.1f} C-19 {hy-8:.1f} -14 {hy-13:.1f} -5 {hy-11:.1f} L-7 {hy+1:.1f} Z" fill="{C["hair"]}"/><path d="M-19 {hy-10:.1f} C-22 {hy-25:.1f} 16 {hy-27:.1f} 17 {hy-10:.1f} Z" fill="{k}" stroke="{INK}" stroke-width="1.3"/>'
        g += f'<path d="M-17 {hy-9:.1f} L22 {hy-7:.1f}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><circle cx="6" cy="{hy-16:.1f}" r="3" fill="{GOLD}"/>'
    if who == 'dealer':  # the man with the suitcases: a waistcoat, a hat and a thin moustache
        g += f'<path d="M0 {sh-2:.1f} L11 {sh-2:.1f} L14 {hip-14:.1f} L-4 {hip-14:.1f} Z" fill="#9b2f3f"/>'+''.join(f'<circle cx="6" cy="{sh+d:.1f}" r="1.8" fill="{GOLD}"/>' for d in (10, 24, 38))
        g += f'<path d="M-15 {hy+4:.1f} C-19 {hy-3:.1f} -16 {hy-9:.1f} -9 {hy-10:.1f} C-8 {hy-4:.1f} -10 {hy+1:.1f} -15 {hy+4:.1f} Z" fill="{C["hair"]}"/>'
        g += f'<path d="M-13 {hy-8:.1f} L-10 {hy-27:.1f} C-4 {hy-31:.1f} 8 {hy-31:.1f} 12 {hy-26:.1f} L13 {hy-8:.1f} Z" fill="{C["hair"]}"/><path d="M-13 {hy-12:.1f} L13 {hy-12:.1f}" stroke="{GOLD}" stroke-width="4"/><path d="M-23 {hy-8:.1f} L23 {hy-8:.1f}" stroke="{C["hair"]}" stroke-width="4.5" stroke-linecap="round"/>'
        g += f'<path d="M0 {hy+8:.1f} C3 {hy+3:.1f} 6 {hy+4:.1f} 8 {hy+6:.1f} C10 {hy+4:.1f} 14 {hy+3:.1f} 18 {hy+7:.1f}" fill="none" stroke="{C["hair"]}" stroke-width="2.6" stroke-linecap="round"/>'
    if who in ('boris', 'magnus'):  # the two giants: broad, one with a black beard and one with a fair moustache
        g += f'<path d="M-15 {hy+2:.1f} C-20 {hy-18:.1f} 10 {hy-24:.1f} 15 {hy-6:.1f} C4 {hy-8:.1f} -6 {hy-9:.1f} -15 {hy+2:.1f} Z" fill="{C["hair"]}"/>'
        g += f'<path d="M-24 {sh+2:.1f} L24 {sh+2:.1f} L18 {sh+48:.1f} L-18 {sh+48:.1f} Z" fill="{k}" stroke="{k}" stroke-width="7" stroke-linejoin="round"/><path d="M-18 {hip-8:.1f} H18" stroke="{INK}" stroke-width="5"/>'
        g += f'<line x1="9" y1="{sh+6:.1f}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{PAPER}" stroke-width="15" stroke-linecap="round"/><line x1="9" y1="{sh+6:.1f}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{k}" stroke-width="12" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="6.4" fill="{skin}"/>'
        if who == 'boris': g += f'<path d="M-13 {hy+1:.1f} C-13 {hy+20:.1f} 0 {hy+27:.1f} 8 {hy+24:.1f} C17 {hy+19:.1f} 16 {hy+9:.1f} 14 {hy+4:.1f} C7 {hy+7:.1f} -4 {hy+7:.1f} -13 {hy+1:.1f} Z" fill="{C["hair"]}"/>'
        else: g += f'<path d="M7 {hy+4:.1f} C2 {hy+3:.1f} -3 {hy+7:.1f} -5 {hy+16:.1f} C2 {hy+14:.1f} 6 {hy+10:.1f} 8 {hy+7:.1f} C11 {hy+10:.1f} 15 {hy+14:.1f} 20 {hy+15:.1f} C19 {hy+7:.1f} 13 {hy+3:.1f} 7 {hy+4:.1f} Z" fill="{C["hair"]}" stroke="#a9873a" stroke-width=".8"/>'
    if who == 'abel': g += f'<path d="M-15 {hy+6:.1f} C-26 {hy+2:.1f} -24 {hy-12:.1f} -15 {hy-12:.1f} C-10 {hy-22:.1f} 4 {hy-20:.1f} 6 {hy-14:.1f} C0 {hy-10:.1f} -8 {hy-8:.1f} -15 {hy+6:.1f} Z" fill="{C["hair"]}" stroke="#bdb8aa"/><path d="M2 {hy+7:.1f} q6 -4 12 1 q-6 3 -12 -1" fill="{C["hair"]}" stroke="#bdb8aa"/>'
    if who == 'bernard': g += f'<path d="M-13 {hy+4:.1f} C-12 {hy+22:.1f} -4 {hy+42:.1f} 4 {hy+44:.1f} C12 {hy+38:.1f} 16 {hy+18:.1f} 14 {hy+5:.1f} C8 {hy+9:.1f} -6 {hy+10:.1f} -13 {hy+4:.1f} Z" fill="{C["hair"]}" stroke="#b5b5b5"/>'
    g += f'<circle cx="4" cy="{hy-1:.1f}" r="1.7" fill="{INK}"/><circle cx="11" cy="{hy-1:.1f}" r="1.7" fill="{INK}"/>'
    if who in ('oliver', 'alice', 'nell', 'sorrel', 'officer', 'clara'): g += f'<path d="M4 {hy+6:.1f} q4 3.5 7 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    if who in ('abel', 'bernard'): g += f'<g fill="none" stroke="{INK}" stroke-width="1.2"><circle cx="3.4" cy="{hy-1:.1f}" r="4"/><circle cx="11.6" cy="{hy-1:.1f}" r="4"/></g>'
    return g+'</g>'

# ---- the harbour of Red Roof Village
HULL = ['#c2410c', '#1d4ed8', '#c79a2b', '#4d7c5a', '#7c3aed', '#be185d']   # red, blue, yellow, green, purple, pink
def boat(x, y, c, s=1.0, flip=1):
    return (f'<g transform="translate({x} {y}) scale({s*flip} {s})"><path d="M-30 0 L30 0 L20 16 L-20 16 Z" fill="{c}"/>'
            f'<line x1="0" y1="0" x2="0" y2="-44" stroke="{INK}" stroke-width="3"/><path d="M3 -42 L3 -7 L25 -7 Z" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
            f'<path d="M-3 -34 L-3 -7 L-19 -7 Z" fill="{c}" opacity=".35"/></g>')
def sea():
    b = ['<rect width="620" height="230" fill="#e6f1f5"/><rect y="118" width="620" height="112" fill="#a9cfdd"/>']
    b += ['<path d="M0 118 C30 96 70 92 96 118 Z" fill="#bcd0a4"/><path d="M520 118 C550 90 600 88 620 100 L620 118 Z" fill="#bcd0a4"/>']
    b += [f'<path d="M34 100 L38 36 L54 36 L58 100 Z" fill="#fff" stroke="{INK}"/><rect x="37" y="60" width="18" height="12" fill="{RED}"/><rect x="38" y="24" width="16" height="12" fill="{GOLD}" stroke="{INK}"/><path d="M34 24 L46 12 L58 24 Z" fill="{RED}"/>']
    b += [f'<rect x="575" y="62" width="9" height="36" fill="{WOOD}"/><circle cx="579" cy="46" r="24" fill="{GREEN}"/><circle cx="562" cy="56" r="14" fill="{GREEN}"/><circle cx="597" cy="56" r="14" fill="{GREEN}"/>']
    b += [f'<path d="M{x} {y} q8 -6 16 0 t16 0" fill="none" stroke="#fff" stroke-width="2"/>' for x, y in ((40, 212), (200, 218), (300, 134), (406, 222), (560, 208), (120, 136))]
    return b

# ---- the suitcase of Bernard in Topolia
def suitcase(x, y, sx=1.0, sy=1.0):
    """The open suitcase with a ring, a marble, a sheet and a string; its box is 460 wide and 250 high."""
    B = '#7a4a2b'
    c = [f'<path d="M190 34 C190 8 270 8 270 34" fill="none" stroke="{B}" stroke-width="9"/>',
         f'<rect x="60" y="34" width="340" height="92" rx="10" fill="{B}"/>', '<rect x="72" y="44" width="316" height="74" rx="6" fill="#e9d9bd"/>',
         f'<rect x="50" y="126" width="360" height="118" rx="10" fill="{B}"/>', '<rect x="64" y="134" width="332" height="96" rx="6" fill="#f4e8d0"/>']
    c += [f'<rect x="{x}" y="118" width="26" height="20" rx="3" fill="{GOLD}"/>' for x in (112, 322)]
    c += [f'<circle cx="112" cy="182" r="30" fill="none" stroke="{GOLD}" stroke-width="7"/>',
          '<circle cx="190" cy="184" r="27" fill="#9cc3d8"/><circle cx="181" cy="174" r="7" fill="#fff" opacity=".8"/>',
          f'<rect x="238" y="156" width="54" height="54" fill="#fff" stroke="{INK}" stroke-width="1.5"/>',
          f'<path d="M314 200 C326 160 338 214 350 180 C356 166 366 170 376 164" fill="none" stroke="{RED}" stroke-width="3.5"/>',
          f'<circle cx="314" cy="200" r="6" fill="{GOLD}"/><circle cx="376" cy="164" r="6" fill="{GOLD}"/>',
          text(314, 221, '0', 13), text(376, 152, '1', 13)]
    return f'<g transform="translate({x} {y}) scale({sx} {sy})">{"".join(c)}</g>'
