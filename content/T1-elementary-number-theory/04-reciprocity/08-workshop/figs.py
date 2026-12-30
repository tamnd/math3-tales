"""The four pictures of the workshop of T1 Chapter 4: the kitchen table, the field of beans, the plate, the straws."""
from math import cos, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import field, walks

HE, SHE = ('bernard', dict(coat='#5d7a3a')), ('nell', dict(coat='#a9772a', hair='#c9c5bd'))
STONE, WOOD, THREAD, MUD, POT = '#efece4', '#c99a5f', '#8c2f39', '#8a6a45', '#5b5f63'
TEXT = {
    'en': dict(
        morning='Good morning!', low='below: 9', high='above: 9', to='to the point (13, 7)', mud='mud', dry='dry', glass='a tap on the glass', walk='walk {}',
        ruler='22.4 cm', straw='10 cm each', silent='five straws: back at the start', arch='four straws, 2 and 3 reversed',
        titles=['A kitchen table with a plate with crumbs, a glass, a spoon, a bag of beans, straws, a half circle for angles and squared paper. Quennadom and Pirrakarr stand on both sides and say Good morning to each other. A pot stands on a stove at the back',
                'A field of six columns and three rows of beans. The thread from the corner leaves nine blue beans below it and nine orange beans above it',
                'A plate with thirteen places. The first four walks stop at 3, 6, 9 and 12, the last two at 2 and 5. The places 9 and 12 lie in the brown half',
                'On the left five straws make a closed pentagon. On the right four straws make an arch over a ruler that shows 22.4 centimetres']),
    'vi': dict(
        morning='Chào buổi sáng!', low='phía dưới: 9', high='phía trên: 9', to='tới điểm (13, 7)', mud='bùn', dry='khô', glass='một tiếng gõ cốc', walk='chuyến {}',
        ruler='22,4 cm', straw='mỗi ống 10 cm', silent='năm ống hút: về chỗ cũ', arch='bốn ống hút, ống 2 và 3 bị đảo ngược',
        titles=['Cái bàn bếp có đĩa với vụn bánh, cốc, thìa, túi đậu, ống hút, thước đo góc và giấy kẻ ô. Bà Quennadom và ông Pirrakarr đứng hai bên, chào nhau buổi sáng. Phía sau có nồi đặt trên bếp',
                'Thửa ruộng sáu cột ba hàng đậu. Sợi chỉ từ góc để lại chín hạt màu xanh phía dưới và chín hạt màu cam phía trên',
                'Cái đĩa có mười ba vị trí. Bốn chuyến đầu dừng ở 3, 6, 9 và 12, hai chuyến cuối dừng ở 2 và 5. Vị trí 9 và 12 nằm trong nửa màu nâu',
                'Bên trái, năm ống hút khép thành ngũ giác. Bên phải, bốn ống hút xếp thành vòm cong trên cái thước chỉ 22,4 xentimét']),
}


def at(x, y, r, k, n):
    a = radians(360 * k / n)
    return x + r * sin(a), y - r * cos(a)


def bean(s, x, y, fill):
    s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="8" ry="5.6" fill="{fill}" stroke="{INK}" stroke-width="1.4"/>')


def table(t, num):
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 300, '#f4ecd9', 'none')
    s.rect(0, 300, 700, 50, '#d9c7a0', 'none')
    s.rect(300, 110, 100, 196, POT, INK, 2, 5)
    s.rect(316, 128, 68, 50, '#2f3133', INK, 1.5, 4)
    s.rect(316, 66, 68, 42, '#8c2f39', INK, 2, 8)
    s.line(306, 78, 316, 78, INK, 5)
    s.line(384, 78, 394, 78, INK, 5)
    for x in (334, 350, 366):
        s.path(f'M{x} 56Q{x - 8} 44 {x} 34Q{x + 8} 24 {x} 14', stroke='#a9b4b8', width=2.5)
    s.add(kit.person(SHE, 92, 326, 1.02, 1, 10))
    s.add(kit.person(HE, 608, 326, 1.02, -1, 10))
    for x, (a, b) in ((92, (100, 118)), (608, (600, 582))):
        s.rect(x - 80, 22, 160, 44, '#fff', INK, 1.6, 12)
        s.poly([(a, 66), (b, 66), (x, 86)], '#fff', INK, 1.4)
        s.text(x, 50, t['morning'], size=16, bold=True)
    s.poly([(170, 226), (530, 226), (556, 258), (144, 258)], '#c08f5a', INK, 2)
    for x in (162, 526):
        s.rect(x, 258, 12, 72, '#a77b4c', INK, 1.4)
    s.poly([(188, 252), (200, 232), (272, 232), (268, 252)], '#fff', GREY, 1.2)
    for k in range(1, 6):
        s.line(200 + 12 * k, 232, 188 + 13.3 * k, 252, '#b8c4cc', 1)
    for y in (238, 245):
        s.line(197 - (y - 238) * .6, y, 271, y, '#b8c4cc', 1)
    s.ring(326, 240, 38, 10, INK, 1.6, '')
    s.add('<ellipse cx="326" cy="239" rx="36" ry="9" fill="#fff"/><ellipse cx="326" cy="240" rx="24" ry="5" fill="none" stroke="#aebac0" stroke-width="1.4"/>')
    for k in range(13):
        cx, cy = at(0, 0, 1, k, 13)
        s.add(f'<circle cx="{326 + 30 * cx:.1f}" cy="{239.5 + 7 * cy:.1f}" r="1.7" fill="#a8713a"/>')
    s.path('M262 254A17 14 0 0 1 296 254Z', '#f0d58a', INK, 1.4)
    s.path('M272 254A7 6 0 0 1 286 254', stroke=INK, width=1)
    s.path('M380 206H406L402 244H384Z', '#d6e8ef', INK, 1.5, .85)
    for k, colour in enumerate((ORANGE, BLUE, '#6b8e3d')):
        s.line(214 + 9 * k, 226 - 3 * k, 282 + 9 * k, 222 - 3 * k, colour, 4)
    s.rect(410, 212, 16, 20, THREAD, INK, 1.2, 2)
    s.line(406, 211, 430, 211, WOOD, 4)
    s.line(406, 233, 430, 233, WOOD, 4)
    s.line(424, 249, 446, 238, '#7d868b', 3.5)
    s.add('<ellipse cx="452" cy="235" rx="9" ry="5" fill="#aeb8bd" stroke="#3b3a36" stroke-width="1.2" transform="rotate(-26 452 235)"/>')
    s.path('M470 250C462 232 466 214 474 208L470 200H500L496 208C506 216 508 234 500 250Z', '#cbb58d', INK, 1.5)
    for x, y in ((508, 250), (520, 246), (514, 238)):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3.6" fill="#fff" stroke="{INK}" stroke-width="1"/>')
    s.add(kit.cat(350, 336, .85))
    return s


def beans(t, num):
    s = Sheet(700, 350)
    x0, y0, u = 90, 300, 76
    for x in range(1, 7):
        s.line(x0 + u * x, y0, x0 + u * x, y0 - 3.5 * u, '#c9c2b0', 1.5)
        s.text(x0 + u * x, y0 + 26, x)
    for y in range(1, 4):
        s.line(x0, y0 - u * y, x0 + 6.5 * u, y0 - u * y, '#c9c2b0', 1.5)
        s.text(x0 - 20, y0 - u * y + 6, y)
    s.path(f'M{x0} {y0 - 3.6 * u}V{y0}H{x0 + 6.7 * u}', stroke=INK, width=2)
    seen = [0, 0]
    for x in range(1, 7):
        for y in range(1, 4):
            low = 7 * x > 13 * y
            seen[low] += 1
            bean(s, x0 + u * x, y0 - u * y, BLUE if low else ORANGE)
    assert (seen[1], 0, seen[0]) == field(13, 7)
    s.line(x0, y0, x0 + 6.6 * u, y0 - 6.6 * u * 7 / 13, THREAD, 2.8)
    s.dot(x0, y0, THREAD, 5)
    s.text(x0 + 6.6 * u - 8, y0 - 6.6 * u * 7 / 13 - 12, t['to'], THREAD, size=15, italic=True)
    s.text(636, y0 - .5 * u, t['low'], BLUE, size=16, bold=True)
    s.text(38 + u, 22, t['high'], '#b5521b', size=16, bold=True)
    return s


def plate(t, num):
    s = Sheet(700, 350)
    x, y, r = 240, 175, 118
    s.add(f'<circle cx="{x}" cy="{y}" r="{r + 38}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    a, b = at(x, y, r + 34, 6.5, 13), at(x, y, r + 34, 12.5, 13)
    s.path(f'M{a[0]:.1f} {a[1]:.1f}A{r + 34} {r + 34} 0 0 1 {b[0]:.1f} {b[1]:.1f}L{x} {y}Z', '#e2d3bb')
    s.add(f'<circle cx="{x}" cy="{y}" r="{r - 36}" fill="#fff" stroke="{GREY}" stroke-width="1.4"/>')
    ends = {stop: k for k, _, stop in walks(3, 13)}
    for k in range(13):
        cx, cy = at(x, y, r, k, 13)
        fill = '#fff' if k not in ends else MUD if k > 6 else BLUE
        s.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="17" fill="{fill}" stroke="{INK}" stroke-width="1.4"/>')
        s.text(cx, cy + 6, k, '#fff' if k in ends else INK, bold=True)
    s.text(x - 34, y + 6, t['mud'], MUD, size=17, bold=True)
    s.text(x + 34, y + 6, t['dry'], BLUE, size=17, bold=True)
    for k, n, stop in walks(3, 13):
        yy = 66 + 42 * k
        s.text(452, yy, t['walk'].format(k), at='start', size=16)
        s.dot(566, yy - 6, MUD if stop > 6 else BLUE, 14)
        s.text(566, yy, stop, '#fff', size=16, bold=True)
        for j in range(n):
            s.path(f'M{606 + 26 * j} {yy - 18}h18l-3 24h-12Z', '#d6e8ef', INK, 1.4)
    s.path('M428 34h18l-3 24h-12Z', '#d6e8ef', INK, 1.4)
    s.text(456, 54, t['glass'], at='start', size=16)
    return s


def straws(t, num):
    s = Sheet(700, 290)

    def lay(x, y, u, angles, colours):
        for a, colour in zip(angles, colours, strict=True):
            nx, ny = x + u * cos(radians(a)), y - u * sin(radians(a))
            s.arrow(x, y, nx, ny, colour, 5, head=11)
            x, y = nx, ny
        return x, y
    x, y = lay(84, 216, 112, (0, 72, 144, 216, 288), ('#7d868b',) * 5)
    assert abs(x - 84) + abs(y - 216) < 1e-6
    s.dot(84, 216, INK, 5)
    s.text(140, 276, t['silent'], size=16)
    x, y = lay(376, 212, 112, (72, 36, -36, -72), (BLUE, ORANGE, ORANGE, BLUE))
    assert abs((x - 376) / 112 - 5 ** .5) < 1e-6
    s.rect(376, 218, x - 376, 24, '#f0d58a', INK, 1.4)
    for k in range(1, 23):
        s.line(376 + 11.2 * k, 218, 376 + 11.2 * k, 230 if k % 5 == 0 else 225, INK, 1)
    s.text((376 + x) / 2, 206, t['ruler'], size=18, bold=True)
    s.text((376 + x) / 2, 150, t['straw'], size=15, italic=True)
    s.text((376 + x) / 2, 276, t['arch'], size=16)
    for (px, py), w in zip(((364, 156), (424, 58), (578, 58), (640, 156)), (1, 3, 2, 4), strict=True):
        s.text(px, py, w, BLUE if w in (1, 4) else '#b5521b', size=18, bold=True)
    return s


def draw(lang, t, num):
    for k, make in enumerate((table, beans, plate, straws)):
        make(t, num).save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
