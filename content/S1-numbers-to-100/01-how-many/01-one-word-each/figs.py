"""Pictures of tale S1 1.1. Five frogs jump from a beam, and eight words are too many."""
import kit
from landing import DARK, INK, WOOD, cloud, crate, foam, harbour
from sheet import Sheet, both

FROGS = ['hat', 'stripe', 'spots', 'scarf', 'small']            # from left to right on the beam, and in this order they jump
GREEN = dict(hat='#7fb069', stripe='#a3b84a', spots='#5f9e78', scarf='#8ec07c', small='#b7cf6a')
WORDS = dict(en='one two three four five six seven eight'.split(), vi='một hai ba bốn năm sáu bảy tám'.split())
POTATOES = [(372, 262, 0), (438, 300, 20), (510, 258, -15), (560, 312, 10), (628, 268, 30)]     # on the table, and one more falls into the pot
PLACE = [80 + 78 * i for i in range(8)]                         # the eight words of Oliver stand over the water
SEAT = [110 + 120 * i for i in range(5)]
assert len(FROGS) == len(set(FROGS)) == 5
assert all(len(w) == 8 for w in WORDS.values())
assert len(WORDS['en']) - len(FROGS) == 3
assert len(POTATOES) + 1 == 6


def frog(name, x, y, k=1.0, water=False):
    """A frog that sits with its base at (x, y). water: one sees only what is above the water line y."""
    k *= .68 if name == 'small' else 1
    c, line = GREEN[name], f'stroke="{INK}" stroke-width="2" stroke-linejoin="round"'
    g = f'<g transform="translate({x} {y}) scale({k})">'
    if not water:
        g += f'<ellipse cx="-22" cy="-11" rx="14" ry="11" fill="{c}" {line}/><ellipse cx="22" cy="-11" rx="14" ry="11" fill="{c}" {line}/>'
        g += f'<path d="M-24 -6 C-28 -32 -20 -44 0 -44 C20 -44 28 -32 24 -6 Q0 4 -24 -6 Z" fill="{c}" {line}/>'
        g += f'<ellipse cy="-13" rx="13" ry="10" fill="#f3f0d2"/><path d="M-16 -1 h-10 M16 -1 h10 M-11 -1 v-9 M11 -1 v-9" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>'
        top = -44
    else:
        g += f'<path d="M-25 0 C-25 -18 -14 -24 0 -24 C14 -24 25 -18 25 0 Z" fill="{c}" {line}/>'
        top = -24
    if name == 'stripe':
        g += f'<path d="M-7 {top + 1} V{top + 12} M0 {top} V{top + 13} M7 {top + 1} V{top + 12}" stroke="#5b6b1e" stroke-width="3.4" stroke-linecap="round"/>'
    if name == 'spots':
        g += ''.join(f'<circle cx="{a}" cy="{top + b}" r="{r}" fill="#2f5f48"/>' for a, b, r in ((-5, 5, 3), (4, 8, 2.6), (-19, 16, 3.4), (20, 15, 3.4), *(() if water else ((-20, 27, 3.2), (20, 27, 3.2)))))
    for a in (-13, 13):
        g += f'<circle cx="{a}" cy="{top - 4}" r="9" fill="{c}" {line}/><circle cx="{a}" cy="{top - 5}" r="6" fill="#fff"/><circle cx="{a + 1}" cy="{top - 5}" r="3" fill="{INK}"/>'
    g += f'<path d="M-11 {top + 14} Q0 {top + 21} 11 {top + 14}" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
    if name == 'hat':
        g += f'<path d="M-11 {top - 12} V{top - 30} Q0 {top - 35} 11 {top - 30} V{top - 12} Z" fill="#cf4a3c" {line}/><path d="M-19 {top - 11} H19" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    if name == 'scarf':
        y0 = -18 if not water else -4
        g += f'<path d="M-24 {y0 - 4} Q0 {y0 + 6} 24 {y0 - 4} V{y0 + 4} Q0 {y0 + 14} -24 {y0 + 4} Z" fill="#8161ab" {line}/>'
        if not water:
            g += f'<path d="M12 {y0 + 7} l5 15 l8 -3 l-4 -15 Z" fill="#8161ab" {line}/>'
    return g + '</g>'


def limb(d, c, toes, width=8):
    """A leg along the path d with a webbed foot; toes are the three tips and the heel of the foot."""
    (a, b), *tips = toes
    foot = f'M{a} {b} ' + ' '.join(f'L{u} {v}' for u, v in tips) + ' Z'
    round_ = 'stroke-linecap="round" stroke-linejoin="round"'
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{width + 4}" {round_}/><path d="{foot}" fill="{INK}" stroke="{INK}" stroke-width="{width - 1}" {round_}/>'
            f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{width}" {round_}/><path d="{foot}" fill="{c}" stroke="{c}" stroke-width="{width - 5}" {round_}/>')


def flying(name, x, y, k=1.0, turn=0):
    """A frog in the air, with its arms up and its legs out."""
    c = GREEN[name]
    g = ''
    for d in (-1, 1):
        g += f'<g transform="scale({d} 1)">' + limb('M14 -14 Q40 -16 36 4 Q33 14 44 24', c, ((43, 22), (41, 36), (51, 37), (58, 29)), 9)
        g += limb('M18 -32 Q34 -36 40 -50', c, ((40, -49), (33, -59), (42, -62), (50, -57)), 7) + '</g>'
    whole = frog(name, 0, 0)
    body = whole[whole.index('<path d="M-24 -6'):]                 # the sitting frog without its haunches and feet
    feet = body.index('<path d="M-16 -1')
    body = body[:feet] + body[body.index('/>', feet) + 2:-len('</g>')]
    return f'<g transform="translate({x} {y}) scale({k}) rotate({turn})">{g}{body}</g>'


def rings(s, x, y, k=1.0):
    """The rings that a splash leaves on the water."""
    for rx in (26, 40):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx * k:.0f}" ry="{rx * .3 * k:.1f}" fill="none" stroke="#fff" stroke-width="3"/>')


def swimmer(s, name, x, y, k=1.0):
    rings(s, x, y, k)
    s.add(frog(name, x, y, k, water=True), foam(x, y, 24 * k * (.68 if name == 'small' else 1)))


def beam(s, y=300):
    for x in (60, 640):
        s.rect(x - 8, y - 4, 16, s.h - y + 4, DARK)
    s.rect(40, y, 620, 15, WOOD, DARK, 2, r=5)


def bubble(s, x, y, word, down=0):
    """One word that came out of a mouth. down: a dotted line of this length goes from the word to its frog."""
    if down:
        s.path(f'M{x} {y + 24} v{down}', stroke='#fff', width=5, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 10"')
    s.rect(x - 34, y - 19, 68, 38, '#fff', INK, 2, r=17)
    s.text(x, y + 7, word, size=21, bold=True)


def open_mouth(x, y, s=1.0):
    return f'<ellipse cx="{x + 8 * s}" cy="{y - 94 * s}" rx="{4.5 * s}" ry="{5.5 * s}" fill="#7a2a22" stroke="{INK}" stroke-width="1.4"/>'


TEXT = {
    'en': dict(beam='Frogs on a beam over the water. Oliver and Alice stand on the landing and look', fast='Rings on the water and above them the words that Oliver said',
               look='Oliver looks behind a crate, and the frogs in the water watch him', air='The frog with the hat is in the air, over the water. Two frogs on the beam watch', turn='Some frogs are in the water, and the others still sit on the beam',
               wait='The small frog sits at the end of the beam, and Oliver stands beside it with round cheeks', match='Frogs in the water, and over each one a word', pot='A pot and potatoes on a table, and one potato falls into the pot'),
    'vi': dict(beam='Mấy con ếch ngồi trên thanh gỗ giữa mặt nước. Oliver và Alice đứng trên bến nhìn', fast='Những vòng sóng trên mặt nước, phía trên là các số Oliver đã đếm',
               look='Oliver ngó ra sau thùng gỗ, mấy con ếch dưới nước nhìn theo', air='Ếch đội mũ đang ở trên không, phía trên mặt nước. Hai con ếch trên thanh gỗ nhìn theo', turn='Mấy con ếch đã ở dưới nước, mấy con còn ngồi trên thanh gỗ',
               wait='Con ếch nhỏ ngồi ở đầu thanh gỗ, Oliver đứng bên cạnh, má phồng lên', match='Mấy con ếch dưới nước, trên đầu mỗi con có một số', pot='Chiếc nồi và khoai tây trên bàn, một củ đang rơi vào nồi'),
}


def draw(lang, t, num):
    words = WORDS[lang]

    s = Sheet(700, 400)
    harbour(s)
    s.add(kit.person('oliver', 150, 172, arm=-20), kit.person('alice', 205, 172, arm=-30), kit.cat(470, 172, .8, '#26241f', -1))
    beam(s, 318)
    for x, name in zip(SEAT, FROGS, strict=True):
        s.add(frog(name, x, 318))
    s.save('01', lang, t['beam'])

    s = Sheet(700, 430)
    harbour(s)
    s.add(kit.person('oliver', 104, 172, arm=-70), open_mouth(104, 172), kit.person('alice', 560, 172, look=-1), kit.cat(470, 172, .8, '#26241f', -1))
    beam(s)
    for a, b, r in ((130, 88, 4), (150, 108, 5), (160, 134, 6), (146, 160, 6.5), (114, 198, 7)):
        s.add(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
    for x, word in zip(PLACE, words, strict=True):
        bubble(s, x, 232, word)
    for x in PLACE[:len(FROGS)]:
        rings(s, x, 380, .88)
    s.save('02', lang, t['fast'])

    s = Sheet(700, 430)
    harbour(s)
    beam(s, 250)
    s.add(crate(300, 172), crate(346, 172), crate(322, 126), kit.person('oliver', 262, 172, arm=12), kit.cat(470, 172, .8, '#26241f', -1), kit.person('alice', 130, 172))
    for (x, y), name in zip(((112, 340), (220, 394), (345, 336), (465, 398), (575, 344)), FROGS, strict=True):
        swimmer(s, name, x, y, 1.1)
    s.save('03', lang, t['look'])

    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#dff0f4')
    s.add(cloud(560, 70, 1.3))
    s.rect(0, 210, 700, 190, '#9dcbd8')
    s.rect(0, 300, 700, 100, '#8cc0d0')
    s.rect(-10, 236, 300, 20, WOOD, DARK, 2, r=6)
    s.rect(40, 256, 18, 144, DARK)
    s.add(frog('spots', 62, 236, 1.5), frog('stripe', 170, 236, 1.5))
    s.path('M262 222 Q320 70 420 92', stroke='#fff', width=6, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 14"')
    s.add('<ellipse cx="490" cy="366" rx="62" ry="12" fill="#5f9fb3" opacity=".6"/>', flying('hat', 490, 226, 1.75, 8))
    s.add(foam(330, 372, 40), foam(630, 330, 40), foam(200, 330, 40))
    s.save('04', lang, t['air'])

    s = Sheet(700, 430)
    harbour(s)
    s.add(kit.person('oliver', 110, 172, arm=-50), open_mouth(110, 172), kit.person('alice', 580, 172, look=-1, arm=70), kit.cat(470, 172, .8, '#26241f', -1))
    beam(s)
    for x, name in list(zip(SEAT, FROGS, strict=True))[3:]:
        s.add(frog(name, x, 300))
    for i in range(3):
        swimmer(s, FROGS[i], SEAT[i], 392)
        bubble(s, SEAT[i], 226, words[i])
    s.save('05', lang, t['turn'])

    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#dff0f4')
    s.rect(0, 210, 700, 190, '#9dcbd8')
    s.rect(0, 300, 700, 100, '#8cc0d0')
    s.rect(0, 318, 250, 20, WOOD, DARK, 2)
    s.rect(60, 338, 16, 62, DARK)
    k = 2.2
    s.add(kit.cat(44, 318, 1.6, '#26241f'), kit.person('oliver', 150, 318, k, arm=-80))
    x, y = 150 + 7 * k, 318 - 93 * k                            # the middle of a mouth with round cheeks on both sides
    s.add(f'<ellipse cx="{x}" cy="{y + 2}" rx="{16 * k}" ry="{10.5 * k}" fill="{kit.SKIN}"/>')
    for d in (-1, 1):
        s.add(f'<circle cx="{x + d * 10.2 * k}" cy="{y + 1}" r="{6.6 * k}" fill="#f2b196"/><circle cx="{x + d * 10.2 * k}" cy="{y + 1}" r="{4 * k}" fill="#ea9680"/>')
    s.add(f'<path d="M{x - 6} {y + 2} q6 5 12 0" fill="none" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/>')
    for a in (3, 11):
        s.add(f'<circle cx="{150 + a * k}" cy="{318 - 104 * k}" r="{2 * k}" fill="{INK}"/>')
    s.rect(420, 262, 280, 20, WOOD, DARK, 2, r=6)
    s.rect(630, 282, 18, 118, DARK)
    s.add(frog('small', 470, 262, 2.3), limb('M446 246 Q414 244 412 274 Q411 288 402 298', GREEN['small'], ((402, 297), (380, 306), (388, 318), (404, 318)), 11))
    s.add(foam(402, 350, 26), foam(560, 372, 40), foam(300, 380, 40))
    s.save('06', lang, t['wait'])

    s = Sheet(700, 430)
    harbour(s)
    beam(s)
    s.add(kit.person('oliver', 320, 172, arm=60), kit.person('alice', 380, 172, look=-1, arm=60))
    for x, name, word, down in zip(SEAT, FROGS, words, (60, 86, 86, 86, 100), strict=False):
        swimmer(s, name, x, 392, 1.15)
        bubble(s, x, 242, word, down=down)
    s.save('07', lang, t['match'])

    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#faf3e3')
    s.add('<ellipse cx="350" cy="262" rx="345" ry="96" fill="#dcb888"/><ellipse cx="350" cy="252" rx="345" ry="94" fill="#ead0a5"/>')
    s.add(f'<g stroke="{INK}" stroke-width="3"><path d="M90 160 V270 Q90 292 112 292 H258 Q280 292 280 270 V160 Z" fill="#7f9db5"/><ellipse cx="185" cy="160" rx="95" ry="24" fill="#4d6273"/>'
          '<path d="M90 190 h-20 v22 h20 M280 190 h20 v22 h-20" fill="none" stroke-width="7" stroke-linejoin="round"/></g>')
    s.add(potato(185, 84, -20))
    s.path('M150 36 V62 M185 22 V48 M220 36 V62', stroke='#a88b5c', width=4, opacity=0, extra='stroke-linecap="round"')
    for x, y, turn in POTATOES:
        s.add(potato(x, y, turn))
    s.save('08', lang, t['pot'])


def potato(x, y, turn=0):
    return (f'<g transform="translate({x} {y}) rotate({turn})"><path d="M-36 2 C-38 -20 -14 -27 4 -25 C26 -27 40 -12 36 6 C34 24 12 27 -6 25 C-24 26 -34 18 -36 2 Z" fill="#b98f5e" stroke="{INK}" stroke-width="2.5"/>'
            f'<path d="M-17 -8 h6 M5 -13 h5 M15 5 h6 M-7 11 h6" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/></g>')


both(draw, TEXT)
