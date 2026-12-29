"""The pictures of F1 5.7: coat and umbrella as neighbours, the clerk with two tickets, the cups of the third act, and two umbrellas on the road."""
from kit import GOLD, INK, PAPER, RED, SKIN, line, person, save, text

RAIL, WALL, FLOOR, OAK = '#8a5a33', '#e9dcc3', '#b08a5b', '#6b4a32'
COLS = ['#7a4a3a', '#5b6b4a', '#3f5f8f', '#6b5b8c']


def hook(x, y, c=INK, s=1.0): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 v7 q0 7 6 7 q6 0 5 -6" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/><circle r="2.6" fill="{c}"/></g>'


def coat(x, y, s=1.0, c='#7a4a3a', turn=0, pin=False, ink=False, fur=False):
    """A coat; (x, y) is the loop at its collar, from which it hangs. It is about 60 wide and 100 high."""
    g = f'<path d="M-9 4 L-24 12 L-31 58 L-20 61 L-15 34 L-19 100 H19 L15 34 L20 61 L31 58 L24 12 L9 4 Q0 12 -9 4 Z" fill="{c}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M0 10 V100 M-15 34 L-14 26 M15 34 L14 26" stroke="{INK}" stroke-width="1.2" fill="none"/>'
    g += ''.join(f'<circle cx="5" cy="{v}" r="2.3" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>' for v in (30, 46, 62, 78))
    if fur: g += f'<path d="M-13 6 Q-18 16 -9 20 Q-3 24 0 16 Q3 24 9 20 Q18 16 13 6 Q0 18 -13 6 Z" fill="#efe6d2" stroke="{INK}" stroke-width="1.4"/>'
    if pin: g += f'<path d="M-9 13 l2 5 l5 .4 l-4 3.4 l1.4 5 l-4.4 -2.8 l-4.4 2.8 l1.4 -5 l-4 -3.4 l5 -.4 Z" fill="#f4f1e8" stroke="{INK}" stroke-width="1"/>'
    if ink: g += '<path d="M22 49 q5 -4 7 1 q3 3 -1 5 q-4 4 -6 0 q-4 -3 0 -6 Z" fill="#14161c"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({s})">{g}</g>'


def director(x, y, s=1.0, look=1, arm=None):
    """The director of the opera: large, in black, with a red scarf."""
    g = person(('bernard', dict(h=140, coat='#33343c', hair='#5a4632')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-13 -108 Q0 -98 13 -107 L14 -99 Q0 -90 -13 -100 Z M-10 -101 L-17 -62 L-8 -61 L-3 -98 Z" fill="{RED}" stroke="{INK}" stroke-width="1"/></g>'


def fireman(x, y, s=1.0, look=1, arm=None):
    """The officer of the fire brigade: a dark blue coat, a brass helmet, a whistle on a cord."""
    g = person(('bernard', dict(h=128, coat='#2f4168', hair='#5a4632')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-17 -112 Q-17 -132 3 -132 Q21 -132 21 -112 L26 -108 H-20 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><path d="M-12 -128 Q2 -142 18 -126" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="4" cy="-119" r="4" fill="{RED}" stroke="{INK}" stroke-width="1"/></g>'


def cup(x, y, s=1.0, c='#fffdf7', broken=False):
    """A cup on its saucer; a broken one has a crack and no handle."""
    g = '' if broken else f'<path d="M14 -10 C28 -14 26 8 11 6" fill="none" stroke="{INK}" stroke-width="5.4"/><path d="M14 -10 C28 -14 26 8 11 6" fill="none" stroke="{c}" stroke-width="2.6"/>'
    top = 'M-16 -14 H16' if not broken else 'M-16 -14 L-6 -14 L-2 -5 L3 -10 L7 -3 L10 -14 L16 -14'
    g += f'<path d="{top} C15 6 9 14 0 14 C-9 14 -15 6 -16 -14 Z" fill="{c}" stroke="{INK}" stroke-width="1.7" stroke-linejoin="round"/>'
    if broken: g += f'<path d="M-2 -5 L-5 3 L1 6 L-2 13" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}<ellipse cx="0" cy="16" rx="21" ry="3.6" fill="{c}" stroke="{INK}" stroke-width="1.4"/></g>'


def window(x, y, w, h, bars=5, stamp=None):
    """The small window: a green shade, two hands in grey sleeves, a grille and a slot. stamp = height of the stamp over the desk."""
    m, d = x+w/2, y+h-14
    g = f'<rect x="{x-9}" y="{y-9}" width="{w+18}" height="{h+34}" fill="{OAK}" stroke="{INK}" stroke-width="2"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#5d4c33"/>'
    g += f'<path d="M{m-w*.17} {y+32} L{x+8} {y+h} H{x+w-8} L{m+w*.17} {y+32} Z" fill="#ffe9a8" opacity=".8"/><path d="M{m} {y} V{y+10}" stroke="{INK}" stroke-width="3"/><path d="M{m-w*.12} {y+9} H{m+w*.12} L{m+w*.22} {y+34} H{m-w*.22} Z" fill="#2f7a55" stroke="{INK}" stroke-width="2"/>'
    g += f'<rect x="{x}" y="{d}" width="{w}" height="14" fill="#8a6242"/>'
    g += f'<path d="M{x} {d-10} L{m-20} {d-7}" stroke="#8b8f94" stroke-width="19"/><circle cx="{m-15}" cy="{d-7}" r="9" fill="{SKIN}"/>'
    if stamp is None: g += f'<path d="M{x+w} {d-10} L{m+20} {d-7}" stroke="#8b8f94" stroke-width="19"/><circle cx="{m+15}" cy="{d-7}" r="9" fill="{SKIN}"/>'
    else:
        u = d-stamp; g += f'<path d="M{x+w} {d-22} L{m+45} {u-16}" stroke="#8b8f94" stroke-width="19"/><path d="M{m+24} {u} h34 v-10 h-12 v-24 h-10 v24 h-12 Z" fill="{RED}" stroke="{INK}" stroke-width="2"/><circle cx="{m+41}" cy="{u-20}" r="9" fill="{SKIN}"/>'
    g += ''.join(line(x+w*(k+1)/(bars+1), y, x+w*(k+1)/(bars+1), y+h, '#22262b', 4) for k in range(bars))+line(x, y+h*.5, x+w, y+h*.5, '#22262b', 4)
    return g+f'<rect x="{m-w*.32}" y="{y+h+7}" width="{w*.64}" height="9" rx="4" fill="#14161a"/>'


def closed(x, y, s=1.0, c='#3f5f8f'):
    """A closed umbrella that hangs from (x, y) by its handle, about 110 long."""
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-6 14 Q-10 0 0 0 Q9 0 9 12 V44" fill="none" stroke="{RAIL}" stroke-width="5" stroke-linecap="round"/><path d="M9 34 L18 44 L15 96 L9 104 L3 96 L0 44 Z" fill="{c}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M9 36 L8 98 M2 70 H16" stroke="{INK}" stroke-width="1.4"/><path d="M9 104 V112" stroke="{INK}" stroke-width="3" stroke-linecap="round"/></g>'


def opened(x, y, s=1.0, c='#9b2f3f'):
    """An open umbrella; (x, y) is the hand that holds it."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 6 V-62" stroke="{RAIL}" stroke-width="4" stroke-linecap="round"/><path d="M-46 -46 Q-40 -88 0 -92 Q40 -88 46 -46 Q35 -56 23 -46 Q12 -56 0 -46 Q-12 -56 -23 -46 Q-35 -56 -46 -46 Z" fill="{c}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M-23 -46 Q-20 -78 0 -92 Q20 -78 23 -46 M0 -92 V-99" fill="none" stroke="{INK}" stroke-width="1.6"/></g>'


def ticket(x, y, w, h, n, size): return f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="3" fill="#f3d9a0" stroke="{INK}" stroke-width="1.8"/>'+text(x, y+size*.35, n, size)


def lady(x, y, s, look, arm, c, hair, h=112):
    """A woman in a plain coat with buttons and a knot of hair."""
    g = person(('clara', dict(coat=c, hair=hair, h=h)), 0, 0, 1, 1, arm); a, z = 50-h, -h*.14-1
    g += f'<path d="M-1 {a} L12.6 {a} L15.6 {z+.6:.1f} L-6 {z+.6:.1f} Z" fill="{c}"/>'+''.join(f'<circle cx="8" cy="{a+6+i*14}" r="2" fill="{GOLD}" stroke="{INK}" stroke-width=".7"/>' for i in range(3))
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


if __name__ == '__main__':
    # ---- 1: neighbours
    b = [f'<rect width="760" height="390" fill="{WALL}"/><rect x="20" y="84" width="720" height="16" rx="4" fill="{RAIL}" stroke="{INK}" stroke-width="1.8"/>']
    for i in range(8):
        x, n = 66+i*90, i//2+1
        if i % 2 == 0: b.append(f'<rect x="{x-38}" y="112" width="168" height="200" rx="12" fill="{"#f7efdf" if n % 2 else "#dfe6dc"}" stroke="#c4b697" stroke-width="1.6"/>')
        b += [f'<rect x="{x-24}" y="34" width="48" height="38" rx="5" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>', text(x, 62, i+1, 26), hook(x-5, 98, INK, 2.0)]
        b.append(coat(x+3, 126, 1.45, COLS[n-1]) if i % 2 else closed(x-5, 122, 1.5, COLS[n-1]))
        if i % 2 == 0: b += [f'<path d="M{x-36} 322 V332 H{x+128} V322" fill="none" stroke="{INK}" stroke-width="2.4"/>', ticket(x+46, 358, 64, 40, n, 26)]
    save('1-neighbours.svg', 760, 390, b, 'Eight hooks with the numbers 1 to 8. On 1, 3, 5 and 7 hang umbrellas, on 2, 4, 6 and 8 hang coats. Hooks 1 and 2 belong to guest 1, 3 and 4 to guest 2, 5 and 6 to guest 3, 7 and 8 to guest 4')

    # ---- 2: ten past six
    b = [f'<rect width="760" height="430" fill="{WALL}"/><rect y="384" width="760" height="46" fill="{FLOOR}"/>', window(270, 176, 260, 160, 5)]
    b += [ticket(357, 280, 38, 30, 1, 21), ticket(443, 280, 38, 30, 9, 21)]+[f'<rect x="{x}" y="291" width="6" height="16" fill="#f3d9a0" stroke="{INK}" stroke-width="1.2"/>' for x in (494, 501, 508, 515)]+[f'<path d="M490 302 H525 V326 H490 Z" fill="#8a5a33" stroke="{INK}" stroke-width="1.8"/>']
    b += [f'<g transform="translate(246 160) rotate(-4)"><path d="M0 0 H262 V-84 H0 Z" fill="#b8651e" stroke="{INK}" stroke-width="2"/><rect x="16" y="-70" width="230" height="54" fill="none" stroke="#ffe9a8" stroke-width="3"/><path d="M50 -28 L58 -56 L72 -40 L86 -60 L100 -40 L114 -56 L122 -28 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><path d="M146 -50 H226 M146 -36 H212" stroke="#ffe9a8" stroke-width="5"/></g>']
    b += [f'<circle cx="82" cy="78" r="44" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>']+[f'<path d="M82 40 V46" transform="rotate({a} 82 78)" stroke="{INK}" stroke-width="3"/>' for a in range(0, 360, 30)]
    b += [f'<path d="M82 78 V54" transform="rotate(185 82 78)" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M82 78 V46" transform="rotate(60 82 78)" stroke="{RED}" stroke-width="3.4" stroke-linecap="round"/>']
    b += [fireman(196, 412, 1.96, 1, 60), person('oliver', 592, 412, 1.62, -1, 24), person('alice', 690, 412, 1.62, -1, 48), director(74, 412, 1.6, 1, -30)]
    b += [f'<path d="M644 262 l-10 -22" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>']
    save('2-window.svg', 760, 430, b, 'The officer of the fire brigade lifts a poster. Behind it is a small window with a grille and a green lampshade. Two hands in grey sleeves have laid the tickets 1 and 9 side by side. Oliver and Alice stand in front of it, and the clock says ten past six')

    # ---- 3: the third act from the wings
    b = ['<rect width="760" height="430" fill="#33343c"/><path d="M196 0 H760 V350 H196 Z" fill="#e9d3a0"/><path d="M196 350 H760 V430 H120 Z" fill="#b08a5b"/>', f'<path d="M196 350 H760" stroke="{INK}" stroke-width="2"/>']
    b += [f'<path d="M{x} 350 V150 Q{x+46} 96 {x+92} 150 V350 Z" fill="#f4e6c4" stroke="#c4a468" stroke-width="3"/>' for x in (230, 340)]
    # the box of the director, with the red chair
    b += [f'<rect x="548" y="22" width="196" height="164" rx="8" fill="#6f2230" stroke="{INK}" stroke-width="2"/><rect x="664" y="54" width="62" height="112" rx="16" fill="#c2413f" stroke="{INK}" stroke-width="2"/>']
    b += [f'<clipPath id="box"><rect x="480" y="0" width="280" height="166"/></clipPath><g clip-path="url(#box)"><g transform="rotate(-16 612 214)">{lady(616, 236, 1.42, -1, 24, "#8d9197", "#dcdcdc", 122)}<path d="M602 116 h26" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/></g></g>']
    b += [f'<path d="M530 166 H760 V214 H530 Z" fill="#9b2f3f" stroke="{INK}" stroke-width="2"/><path d="M526 158 H760 V172 H526 Z" fill="#c2413f" stroke="{INK}" stroke-width="2"/>']+[f'<circle cx="{x}" cy="193" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>' for x in (560, 610, 660, 710)]
    # the queen, the crate and the cups
    q = lady(470, 396, 1.72, -1, 58, '#2f6b5e', '#8a4a2b', 128)
    b += [q, f'<path d="M448 194 L452 168 L464 184 L474 162 L484 184 L496 168 L498 194 Z" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>']
    b += [f'<rect x="540" y="322" width="150" height="76" fill="#c99f66" stroke="{INK}" stroke-width="2.4"/><path d="M540 346 H690 M540 372 H690" stroke="#8f6b3c" stroke-width="3"/>']
    b += [cup(568, 306, 1.0, '#5b86c0'), cup(612, 306, 1.0, '#fffdf7', True), cup(656, 306, 1.0, '#5b86c0')]
    b += [f'<g transform="rotate(-38 330 176)">{cup(330, 176, 1.25, "#5b86c0")}</g><path d="M372 190 q14 6 22 18 M364 206 q14 6 20 16" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="5 5"/>']
    b += [f'<path d="{d}" fill="{c}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>' for d, c in (('M250 384 l16 -12 l10 14 Z', '#5b86c0'), ('M292 396 l14 -10 l8 16 l-14 4 Z', '#fffdf7'), ('M330 380 l18 -4 l-6 16 Z', '#5b86c0'), ('M238 408 l12 -6 l6 12 Z', '#fffdf7'), ('M370 404 l12 -12 l8 14 Z', '#fffdf7'))]
    # the wing, the iron door and the children
    b += ['<path d="M0 0 H176 L176 366 L112 430 H0 Z" fill="#4a4a55"/><rect x="6" y="66" width="56" height="330" fill="#6b7280" stroke="#14161c" stroke-width="3"/>']+[f'<circle cx="{x}" cy="{y}" r="3" fill="#14161c"/>' for x in (14, 54) for y in range(80, 390, 34)]
    b += [f'<path d="M176 0 V366" stroke="{RAIL}" stroke-width="9"/>', person('alice', 98, 420, 1.5, 1, 38), person('oliver', 150, 424, 1.5, 1, 20)]
    save('3-cups.svg', 760, 430, b, 'The stage, seen from the wings. The queen has thrown a blue cup, and more cups stand on a crate beside her. On the right a small woman in grey leans far out of a box with a red chair. Alice and Oliver look on beside the iron door')

    # ---- 4: the road at night
    b = ['<rect width="760" height="420" fill="#2b3040"/><path d="M0 214 Q190 170 380 206 T760 190 V420 H0 Z" fill="#363c50"/><path d="M0 330 H760 V420 H0 Z" fill="#4a4a55"/>']
    b += [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#4a5168"/><path d="M{x-6} {y} L{x+w/2} {y-22} L{x+w+6} {y} Z" fill="#5a3f3a"/><rect x="{x+w/2-6}" y="{y+12}" width="12" height="14" fill="#f1d58a"/>' for x, y, w, h in ((572, 152, 44, 52), (630, 140, 52, 60), (696, 150, 46, 50))]
    # the coach
    b += [f'<rect x="-20" y="86" width="322" height="238" rx="14" fill="#2f6b3e" stroke="#14161c" stroke-width="4"/><path d="M-20 74 H314 V92 H-20 Z" fill="#22262b"/><rect x="116" y="112" width="160" height="132" rx="6" fill="#ffe9a8" stroke="#14161c" stroke-width="4"/><rect x="8" y="112" width="84" height="200" rx="6" fill="#4d8a5e" stroke="#14161c" stroke-width="3"/><circle cx="80" cy="218" r="5" fill="{GOLD}"/>', f'<path d="M-20 268 H-2 M102 268 H302" stroke="{GOLD}" stroke-width="5"/>']
    b += [f'<circle cx="{x}" cy="328" r="24" fill="#14161c"/><circle cx="{x}" cy="328" r="9" fill="#6b7280"/>' for x in (60, 238)]+['<path d="M0 354 H760" stroke="#8b8f94" stroke-width="5"/>']
    b += [f'<path d="M124 128 H268" stroke="{RAIL}" stroke-width="7"/>', hook(150, 130, INK, 1.8), coat(157, 148, .86, '#7a4a3a', 5), '<path d="M167 194 h12 v11 h-12 Z" fill="none" stroke="#4d8a5e" stroke-width="3"/>']
    b += [f'<circle cx="228" cy="196" r="19" fill="{SKIN}" stroke="{INK}" stroke-width="1.6"/><path d="M208 198 C202 170 246 166 247 192 C236 194 222 188 216 184 Q214 194 208 198 Z" fill="#8a5a2b"/><circle cx="234" cy="196" r="2" fill="{INK}"/><circle cx="242" cy="196" r="2" fill="{INK}"/><path d="M206 243 Q208 218 228 217 Q250 218 252 243 Z" fill="#2f6f8f"/>']
    for x, c, u, badge in ((470, '#6b5b4a', '#9b2f3f', 'mill'), (598, '#4a5168', '#4d8a9e', 'anvil')):
        b += [lady(x, 404, 1.42, 1, 38, c, '#dcdcdc'), opened(x+57, 308, 1.12, u)]
        bx, by = x+12, 306
        if badge == 'mill': b.append(''.join(f'<path d="M{bx} {by} v-9" transform="rotate({a} {bx} {by})" stroke="#f4f1e8" stroke-width="3.4"/>' for a in range(0, 360, 45))+f'<circle cx="{bx}" cy="{by}" r="6" fill="none" stroke="#f4f1e8" stroke-width="2.6"/>')
        else: b.append(f'<path d="M{bx-10} {by-7} H{bx+10} Q{bx+8} {by} {bx+3} {by} V{by+4} H{bx+7} V{by+8} H{bx-6} V{by+4} H{bx-3} V{by} Q{bx-8} {by} {bx-10} {by-7} Z" fill="#f4f1e8" stroke="{INK}" stroke-width="1"/>')
    b += [f'<path d="M{x} {y} l-5 15" stroke="#9db4c4" stroke-width="1.8" opacity=".7"/>' for x, y in ((340, 40), (400, 96), (460, 30), (520, 70), (600, 34), (690, 60), (730, 110), (360, 160), (420, 220), (350, 270), (90, 30), (200, 44), (745, 250), (660, 90), (380, 390), (560, 120), (30, 50), (430, 160))]
    save('4-road.svg', 760, 420, b, 'A road beside the rails, at night, in the rain. Two old ladies walk exactly side by side under two umbrellas, one with a silver mill wheel and one with a silver anvil. In the lit window of the train beside them hangs a small brown coat, and Oliver looks out')

    # ---- the play, standing still
    b = [f'<rect width="420" height="236" fill="{WALL}"/>']
    for i in range(12):
        x, y = 40+i % 6*68, 24+i//6*112; n = {3: 6, 5: 2}.get(i)
        b += [f'<circle cx="{x}" cy="{y+18}" r="17" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>', text(x, y+25, i+1, 19), line(x, y+36, x, y+50, INK, 2)]
        b += [f'<rect x="{x-24}" y="{y+50}" width="48" height="38" rx="5" fill="{"#f3d9a0" if n else "#b9ab8d"}" stroke="{INK}" stroke-width="2"/>', text(x, y+77, n or '?', 22)]
    save('play-still.svg', 420, 236, b, 'Twelve guests with the numbers 1 to 12, and under each of them a plate. The plates of guest 4 and guest 6 are open and show the hooks 6 and 2, the others show a question mark')
