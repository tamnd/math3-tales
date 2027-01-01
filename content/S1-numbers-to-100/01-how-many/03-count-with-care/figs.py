"""Pictures of tale S1 1.3. Seven sheep walk about on the quay, and a small gate helps to count them."""
import kit
from landing import DARK, GOLD, INK, RUST, WOOD, boat, cloud, crate, duck
from sheet import Sheet, both

SHEEP = ['bell', 'horns', 'black', 'scarf', 'spot', 'hat', 'lamb']
FREE = dict(bell=(125, 262, 1), horns=(320, 268, -1), black=(500, 262, 1), scarf=(215, 358, -1), spot=(400, 364, 1), hat=(580, 356, -1), lamb=(75, 372, 1))
# Oliver counts from left to right. The sheep with the bell goes round behind his back, so it stands at both ends of his walk.
OLIVER = [('bell', 62, 352), ('scarf', 148, 332), ('horns', 234, 366), ('spot', 320, 334), ('lamb', 398, 366), ('hat', 474, 334), ('black', 556, 366), ('bell', 640, 332)]
# Alice stands still. The lamb stands behind the big sheep with the horns.
ALICE = dict(hat=(95, 250, 1), bell=(330, 242, -1), spot=(560, 250, -1), scarf=(150, 372, 1), horns=(345, 380, 1), black=(565, 376, -1))
LAMB_BEHIND = (345, 379, 1)
THREE = ['horns', 'spot', 'bell']                               # these went through the gate first
TOYS_HERE, IN_THE_HAND, TOYS_THERE = ['teddy', 'car', 'drum'], 'block', ['duck', 'boat', 'book', 'hat', 'cup']
assert len(SHEEP) == len(set(SHEEP)) == len(FREE) == 7
visited = [name for name, _, _ in OLIVER]
assert len(visited) == 8 and set(visited) == set(SHEEP) and [n for n in SHEEP if visited.count(n) == 2] == ['bell']
assert len(ALICE) == 6 and set(SHEEP) - set(ALICE) == {'lamb'}
assert len(SHEEP) - len(THREE) == 4
assert len({*TOYS_HERE, IN_THE_HAND, *TOYS_THERE}) == len(TOYS_HERE) + 1 + len(TOYS_THERE) == 9
SLOPE = .5                                                      # the line of the fence goes to the right as it comes nearer
LINE = f'stroke="{INK}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"'


def sheep(name, x, y, look=1, k=1.0, opacity=1.0):
    """A sheep whose feet stand at (x, y), about 86 k wide and 74 k high. Each sheep has a mark of its own."""
    k *= dict(lamb=.62, horns=1.14).get(name, 1)
    face = '#3d3833' if name == 'black' else '#f0d9bd'
    wool = '#fffdf6'
    g = f'<g transform="translate({x} {y}) scale({k * look} {k})" opacity="{opacity}">'
    g += f'<path d="M-20 -24 V-1 M-8 -22 V0 M10 -22 V0 M22 -24 V-1" stroke="{INK}" stroke-width="5.4" stroke-linecap="round"/>'
    bumps = [(-28, -36, 12), (-22, -50, 12), (-6, -57, 13), (12, -56, 13), (26, -46, 12), (27, -32, 11), (12, -25, 12), (-6, -24, 12), (-22, -27, 11)]
    g += ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{wool}" {LINE}/>' for a, b, r in bumps)
    g += f'<ellipse cx="0" cy="-40" rx="32" ry="20" fill="{wool}"/><path d="M-14 -42 q5 6 10 0 M4 -34 q5 6 10 0 M2 -50 q4 5 9 0" fill="none" stroke="#c9c2b2" stroke-width="2" stroke-linecap="round"/>'
    g += f'<circle cx="-40" cy="-40" r="5.5" fill="{wool}" {LINE}/>'
    if name == 'spot':
        g += '<path d="M-20 -40 Q-22 -54 -7 -53 Q8 -52 5 -40 Q2 -28 -9 -29 Q-19 -30 -20 -40 Z" fill="#9b6b3f"/>'
    g += f'<path d="M29 -58 L18 -52 L29 -49 Z" fill="{face}" {LINE}/>'
    g += f'<path d="M30 -64 Q42 -68 48 -58 L54 -44 Q54 -35 45 -36 Q33 -38 29 -50 Z" fill="{face}" {LINE}/><circle cx="41" cy="-53" r="2.4" fill="{"#fff" if name == "black" else INK}"/>'
    g += f'<circle cx="33" cy="-63" r="7" fill="{wool}" {LINE}/>'
    if name == 'horns':
        g += f'<path d="M34 -64 C18 -76 6 -58 18 -50 C26 -46 30 -54 24 -58" fill="none" stroke="{DARK}" stroke-width="7.5" stroke-linecap="round"/><path d="M34 -64 C18 -76 6 -58 18 -50 C26 -46 30 -54 24 -58" fill="none" stroke="#dcbb8c" stroke-width="4" stroke-linecap="round"/>'
    if name == 'bell':
        g += f'<path d="M28 -46 Q32 -36 42 -36" fill="none" stroke="#cf4a3c" stroke-width="5" stroke-linecap="round"/><path d="M27 -22 Q28 -36 35 -37 Q42 -36 43 -22 Z" fill="{GOLD}" {LINE}/><circle cx="35" cy="-20" r="3.4" fill="{INK}"/>'
    if name == 'scarf':
        g += f'<path d="M25 -48 Q30 -32 46 -33 L45 -25 Q24 -24 18 -43 Z" fill="#8161ab" {LINE}/><path d="M26 -32 l-4 17 l9 2 l4 -15 Z" fill="#8161ab" {LINE}/>'
    if name == 'hat':
        g += f'<path d="M25 -66 Q28 -84 39 -82 Q50 -80 49 -66 Z" fill="#edc03e" {LINE}/><path d="M16 -65 L60 -66" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><path d="M16 -65 L60 -66" stroke="#edc03e" stroke-width="3.6" stroke-linecap="round"/>'
    return g + '</g>'


def quay(s, grass=None):
    """The quay of stone with the sea behind it. grass: from this x on, the ground is grass."""
    s.rect(0, 0, s.w, 130, '#dff0f4')
    s.add(cloud(170, 40), cloud(520, 52, .7))
    s.rect(0, 92, s.w, 50, '#9dcbd8')
    s.path('M40 116 q8 -6 16 0 t16 0 M300 110 q8 -6 16 0 t16 0 M590 118 q8 -6 16 0 t16 0', stroke='#fff', width=2.2, opacity=0)
    s.rect(0, 136, s.w, s.h - 136, '#e3d9c6')
    s.rect(0, 130, s.w, 9, '#b9ad97')
    for i, y in enumerate(range(184, s.h, 52)):
        s.line(0, y, s.w, y, '#d2c6b0', 2)
        for x in range(50 + 60 * (i % 2), s.w, 120):
            s.line(x, y, x, min(y + 52, s.h), '#d2c6b0', 2)
    if grass is not None:
        s.path(f'M{grass} 130 H{s.w} V{s.h} H{grass + (s.h - 130) * SLOPE:.0f} Z', fill='#b5d197')
        for x, y in ((470, 190), (600, 170), (560, 262), (660, 300), (490, 352), (640, 380), (430, 262)):
            if y < s.h - 4:
                s.path(f'M{x} {y} l-4 -10 M{x} {y} v-12 M{x} {y} l4 -10', stroke='#7fa864', width=2.2, opacity=0, extra='stroke-linecap="round"')


def barrel(x, y, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.5"><path d="M-24 -66 Q-34 -33 -24 0 H24 Q34 -33 24 -66 Z" fill="{WOOD}"/><ellipse cy="-66" rx="24" ry="7" fill="#d6b384"/>'
            '<path d="M-29 -48 H29 M-29 -16 H29" stroke-width="4"/></g>')


def abel(x, y, asleep):
    """Professor Abel sits behind a crate, at the left end of the quay in each picture."""
    g = kit.person('abel', x, y, 1, 1, arm=-62)
    if asleep:
        for a in (3.4, 11.6):
            g += f'<circle cx="{x + a}" cy="{y - 130}" r="3.4" fill="{kit.SKIN}"/><path d="M{x + a - 3} {y - 130} q3 2.6 6 0" fill="none" stroke="{INK}" stroke-width="1.5"/>'
        g = f'<g transform="rotate(-7 {x} {y})">{g}</g>'
        g += ''.join(f'<text x="{x + 20 + a}" y="{y - 146 - b}" font-size="{c}" font-weight="600" fill="{INK}">z</text>' for a, b, c in ((0, 0, 18), (14, 14, 22)))
    return g + crate(x - 32, y + 6, 1.2)


def post(x, y, gate=False):
    """A post of the fence. The two posts of the gate are higher and have a red ball on the top."""
    h = 72 if gate else 52
    ball = f'<circle cx="{x}" cy="{y - h - 6}" r="8" fill="#cf4a3c" stroke="{DARK}" stroke-width="2.2"/>' if gate else ''
    return f'{ball}<rect x="{x - 7}" y="{y - h}" width="14" height="{h + 2}" rx="3" fill="{WOOD}" stroke="{DARK}" stroke-width="2.2"/>'


def fence(s, x0, gap=(206, 318)):
    """A fence from the back to the front, with a gate between the two y of gap. It leans to the right as it comes nearer."""
    at = lambda y: x0 + (y - 130) * SLOPE
    for run in ([146, gap[0]], [gap[1], s.h + 60]):
        for d in (38, 18):
            s.line(at(run[0]), run[0] - d, at(run[1]), run[1] - d, DARK, 9)
            s.line(at(run[0]), run[0] - d, at(run[1]), run[1] - d, '#d6b384', 5.5)
    a, b = at(gap[0]), gap[0]                                   # the open gate, folded back along the far part of the grass
    for d in (50, 32, 14):
        s.line(a, b - d, a + 84, b - d - 6, DARK, 8)
        s.line(a, b - d, a + 84, b - d - 6, '#e7cb9a', 4.8)
    s.line(a + 82, b - 60, a + 82, b - 16, DARK, 7)
    s.add(*(post(at(y), y, y in gap) for y in (146, 176, *gap, gap[1] + 42, gap[1] + 84)))
    return at


def walk(s, points):
    """The jumps of a finger from sheep to sheep."""
    d = f'M{points[0][0]} {points[0][1]}' + ''.join(f' Q{(a + c) / 2:.0f} {min(b, e) - 46} {c} {e}' for (a, b), (c, e) in zip(points, points[1:], strict=False))
    s.path(d, stroke='#fff', width=9, opacity=0, extra='stroke-linecap="round"')
    s.path(d, stroke=RUST, width=4, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 8"')
    for x, y in points:
        s.dot(x, y, '#fff', 8)
        s.dot(x, y, RUST, 5.5)


def toy(name, x, y):
    if name == 'duck': return duck(x, y + 26, .95)
    if name == 'boat': return boat('red', x, y + 16, 0, .72)
    if name == 'block': return crate(x - 24, y + 24, 1.05, '#7fb069')
    g = f'<g transform="translate({x} {y})">'
    if name == 'teddy':
        c = f'fill="#c08a52" {LINE}'
        g += f'<circle cx="-15" cy="-34" r="7" {c}/><circle cx="15" cy="-34" r="7" {c}/><ellipse cx="-22" cy="4" rx="7" ry="13" {c}/><ellipse cx="22" cy="4" rx="7" ry="13" {c}/><ellipse cy="8" rx="19" ry="21" {c}/><ellipse cx="-13" cy="28" rx="10" ry="8" {c}/><ellipse cx="13" cy="28" rx="10" ry="8" {c}/>'
        g += f'<circle cy="-22" r="18" {c}/><ellipse cy="-16" rx="8" ry="6" fill="#f0d9bd"/><circle cx="-7" cy="-26" r="2.3" fill="{INK}"/><circle cx="7" cy="-26" r="2.3" fill="{INK}"/><circle cy="-18" r="2.8" fill="{INK}"/>'
    if name == 'car':
        g += f'<path d="M-40 14 V-4 H-22 L-12 -22 H16 L26 -4 H40 V14 Z" fill="#3f78b5" {LINE}/><path d="M-15 -4 L-8 -16 H1 V-4 Z M7 -16 H13 L19 -4 H7 Z" fill="#dff0f4"/><circle cx="-22" cy="15" r="9.5" fill="{INK}"/><circle cx="22" cy="15" r="9.5" fill="{INK}"/><circle cx="-22" cy="15" r="3.5" fill="#fff"/><circle cx="22" cy="15" r="3.5" fill="#fff"/>'
    if name == 'drum':
        g += f'<path d="M-28 -14 V18 Q0 32 28 18 V-14 Z" fill="#cf4a3c" {LINE}/><path d="M-28 -8 L-14 24 L0 -3 L14 24 L28 -8" fill="none" stroke="#fff" stroke-width="2.5"/><ellipse cy="-14" rx="28" ry="9" fill="#fffaf0" {LINE}/>'
    if name == 'book':
        g += f'<path d="M-30 -16 L26 -22 L32 14 L-24 22 Z" fill="#8161ab" {LINE}/><path d="M-24 22 L32 14 L33 20 L-22 29 Z" fill="#fff" {LINE}/><path d="M-14 -6 L14 -9" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'
    if name == 'hat':
        g += f'<path d="M-24 14 C-24 -24 24 -24 24 14 Z" fill="#5f9e78" {LINE}/><rect x="-29" y="10" width="58" height="13" rx="6" fill="#fffaf0" {LINE}/><circle cy="-20" r="8" fill="#fffaf0" {LINE}/>'
    if name == 'cup':
        g += f'<path d="M20 -8 Q40 -10 38 6 Q36 18 18 15" fill="none" stroke="{INK}" stroke-width="5"/><path d="M-22 -20 H22 L18 24 H-18 Z" fill="{GOLD}" {LINE}/><ellipse cy="-20" rx="22" ry="6" fill="#fff6d8" {LINE}/>'
    return g + '</g>'


TEXT = {
    'en': dict(free='Sheep walk about on the quay beside a barrel, and Professor Abel sits behind a crate', oliver='The sheep in a row, and the jumps of Oliver from one to the next. One sheep has walked behind his back to the other end',
               alice='What Alice sees: the sheep on the quay, and one of them has more than four feet', gate='A fence with an open gate. Some sheep are on the stones and some on the grass',
               lamb='A lamb stands in the gate with its head on the grass and its tail on the stones. The other sheep are on the grass', empty='All sheep are on the grass. On the stones Professor Abel sleeps', toys='Two towels with toys. A hand carries a green block from the blue towel to the red one'),
    'vi': dict(free='Đàn cừu đi lại trên bến cạnh một cái thùng, giáo sư Abel ngồi sau thùng gỗ', oliver='Đàn cừu đứng thành dãy, Oliver đếm từ con này sang con kia. Một con đã đi vòng sau lưng cậu sang đầu bên kia',
               alice='Những gì Alice nhìn thấy: đàn cừu trên bến, có một con mà nhiều hơn bốn chân', gate='Hàng rào có cổng mở. Mấy con cừu đứng trên nền đá, mấy con đứng trên cỏ',
               lamb='Cừu con đứng giữa cổng, đầu ở bên cỏ, đuôi ở bên đá. Mấy con khác đã ở trên cỏ', empty='Cả đàn cừu đã sang bên cỏ. Bên nền đá giáo sư Abel đang ngủ', toys='Hai chiếc khăn có đồ chơi. Một bàn tay đang chuyển khối gỗ xanh từ khăn xanh sang khăn đỏ'),
}


def draw(lang, t, num):
    s = Sheet(700, 400)
    quay(s)
    s.add(abel(55, 190, False), barrel(135, 182, .8), kit.person('oliver', 220, 180), kit.person('alice', 420, 180))
    for name in sorted(SHEEP, key=lambda n: FREE[n][1]):
        s.add(sheep(name, *FREE[name]))
    s.save('01', lang, t['free'])

    s = Sheet(700, 430)
    quay(s)
    s.add(abel(55, 190, True), barrel(135, 182, .8))
    s.path('M66 286 C72 206 150 212 350 212 S604 212 628 268', stroke=DARK, width=5, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 13"')
    s.poly([(633, 282), (614, 270), (636, 260)], fill=DARK)
    s.add(kit.person('oliver', 500, 252, 1, 1, arm=-28))
    for i, (name, x, y) in enumerate(OLIVER):
        s.add(sheep(name, x, y + 24, 1, .84, .38 if i == 0 else 1))
    walk(s, [(x + 4, y + (-36 if name != 'lamb' else -12)) for name, x, y in OLIVER])
    s.save('02', lang, t['oliver'])

    s = Sheet(700, 420)
    quay(s)
    s.add(barrel(225, 186, .8))
    for name in sorted(ALICE, key=lambda n: ALICE[n][1]):
        if name == 'horns':
            s.add(sheep('lamb', *LAMB_BEHIND, .9))
        s.add(sheep(name, *ALICE[name], 1.38 if name == 'horns' else 1.12))
    s.save('03', lang, t['alice'])

    s = Sheet(700, 400)
    quay(s, 290)
    s.add(abel(55, 190, True), barrel(135, 182, .8))
    s.add(kit.person('alice', 520, 186, look=-1, arm=-10), kit.person('oliver', 262, 222, arm=-15))
    fence(s, 290)
    for name, x, y, look in (('black', 165, 268, 1), ('hat', 275, 318, 1), ('scarf', 165, 374, 1), ('lamb', 60, 300, 1), ('bell', 465, 296, -1), ('horns', 620, 276, 1), ('spot', 580, 378, 1)):
        s.add(sheep(name, x, y, look))
    s.save('04', lang, t['gate'])

    s = Sheet(700, 440)
    quay(s, 170)
    at = fence(s, 170, (228, 392))
    for name, x, y, look, k in (('horns', 420, 214, 1, .8), ('spot', 540, 206, -1, .8), ('bell', 640, 228, -1, .8), ('black', 505, 292, 1, .9), ('hat', 625, 322, -1, .9), ('scarf', 610, 418, -1, 1)):
        s.add(sheep(name, x, y, look, k))
    s.add(kit.person('oliver', 110, 330, 1.35, arm=-25), sheep('lamb', at(300) - 2, 322, 1, 1.45), kit.person('alice', 478, 426, 1.35, -1, arm=14))
    for a in range(0, 360, 30):
        s.add(f'<ellipse cx="402" cy="284" rx="4" ry="12" fill="{GOLD}" transform="rotate({a} 402 284)"/>')
    s.add('<circle cx="402" cy="284" r="5" fill="#d99a1c"/><path d="M404 296 Q412 312 424 330" fill="none" stroke="#5f8f5b" stroke-width="4" stroke-linecap="round"/>')
    s.save('05', lang, t['lamb'])

    s = Sheet(700, 400)
    quay(s, 200)
    s.add(abel(55, 190, True), barrel(135, 182, .8))
    fence(s, 200)
    s.add(kit.person('oliver', 190, 345, arm=-30), kit.person('alice', 490, 162, arm=-50))
    for name, x, y, look in (('black', 410, 234, 1), ('hat', 522, 240, 1), ('scarf', 636, 236, -1), ('lamb', 400, 314, 1), ('bell', 500, 316, -1), ('horns', 626, 318, 1), ('spot', 540, 388, 1)):
        s.add(sheep(name, x, y, look, .84))
    s.save('06', lang, t['empty'])

    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#faf3e3')
    for x, c, stripe in ((12, '#dcebf2', '#9fc3d6'), (400, '#f6e0d5', '#e0a78d')):
        s.rect(x, 40, 288, 280, c, INK, 2, r=8)
        for y in (56, 68, 292, 304):
            s.line(x + 8, y, x + 280, y, stripe, 5)
    for name, (x, y) in zip(TOYS_HERE, ((85, 134), (210, 124), (110, 240)), strict=True):
        s.add(toy(name, x, y))
    for name, (x, y) in zip(TOYS_THERE, ((540, 122), (636, 130), (450, 240), (546, 238), (632, 238)), strict=True):
        s.add(toy(name, x, y))
    s.path('M214 232 Q240 74 340 62 Q404 58 428 96', stroke=RUST, width=6, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 12"')      # the way of the toy in the hand
    s.poly([(440, 116), (414, 102), (437, 86)], fill=RUST)
    s.line(350, 372, 350, 206, INK, 40)
    s.line(350, 372, 350, 206, '#2f6f8f', 35)
    for y in (222, 248, 274, 300, 326, 352):
        s.line(335, y, 365, y, '#fff', 5)
    s.add(toy(IN_THE_HAND, 350, 136))
    s.add(f'<g transform="translate(0 -40)" fill="{kit.SKIN}" {LINE}><path d="M330 232 Q322 200 330 190 L340 190 L342 204 L372 204 Q380 212 370 232 Z"/><path d="M344 204 h28 M345 213 h28 M345 222 h26" fill="none"/></g>')
    s.save('07', lang, t['toys'])


both(draw, TEXT)
