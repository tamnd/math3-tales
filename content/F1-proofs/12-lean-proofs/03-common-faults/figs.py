"""The eight pictures of F1 12.3: the bridge, the wrong bank, stones, a circle, the missing case, heads and hats, a cancelled 0, six bridges."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import HEADS

GRASS, WATER, WOOD, GOOD = '#cfe3c4', '#d6e8f2', '#b9a27e', '#398d76'
TEXT = {
    'en': dict(
        given='given', claim='claim', g='n² is even', c='n is even', planks=['n odd: n² odd', 'so n is not odd', 'so n is even'], rev=['n = 2k', 'n² = 4k²', 'n² is even'], start='begun here', row1='Oliver: squares', row2='n² + n + 41', bad='1681 = 41 · 41', cm='cm',
        p1='n² even, so n even', p2='n · n even only if n even', because='because', before='before', after='squared', hats='hats', heads='heads', left='6 · 0', right='3 · 0', cancel='cancel the 0?', no='6 is not 3',
        six=['converse', 'examples', 'circle', 'missing case', 'swapped order', 'division by 0'], each='for each: one', one='one for all?',
        titles=['A footbridge of three planks from the bank given to the bank claim, with Oliver, Alice and the cat', 'Planks that are fixed to the far bank and end in the air before Oliver',
                'Two rows of stones: the squares 4, 16, 36, 64 up to 6400 with Oliver on the last one and water behind it, and the numbers 0, 1, 2, 3 up to 39 with a broken stone for 40', 'Two planks in the middle of the ditch, each lying on the other, joined by two arrows',
                'Two number lines: 0, 1, 2 keep their order when squared, and -3 goes to 9, beyond 1', 'Four heads and four hats of the same sizes; three hats do not fit on the head 61',
                'A pair of scales in balance with 6 times 0 and 3 times 0, and below it 6 and 3 out of balance', 'Six small bridges, each broken in its own way']),
    'vi': dict(
        given='điều đã cho', claim='khẳng định', g='n² chẵn', c='n chẵn', planks=['n lẻ thì n² lẻ', 'vậy n không lẻ', 'vậy n chẵn'], rev=['n = 2k', 'n² = 4k²', 'n² chẵn'], start='bắt đầu ở đây', row1='Oliver: bình phương', row2='n² + n + 41', bad='1681 = 41 · 41', cm='cm',
        p1='n² chẵn thì n chẵn', p2='n · n chỉ chẵn khi n chẵn', because='vì', before='trước', after='bình phương', hats='mũ', heads='đầu', left='6 · 0', right='3 · 0', cancel='giản ước số 0?', no='6 khác 3',
        six=['mệnh đề đảo', 'ví dụ', 'vòng tròn', 'sót trường hợp', 'đổi thứ tự', 'chia cho 0'], each='mỗi đầu một mũ', one='một mũ cho tất cả?',
        titles=['Chiếc cầu ba tấm ván từ bờ điều đã cho sang bờ khẳng định, có Oliver, Alice và con mèo', 'Những tấm ván đóng vào bờ bên kia và lơ lửng trước mặt Oliver',
                'Hai hàng đá: các bình phương 4, 16, 36, 64 đến 6400, Oliver đứng trên hòn cuối và phía sau là nước; các số 0, 1, 2, 3 đến 39 và hòn 40 bị vỡ', 'Hai tấm ván giữa mương gác lên nhau, nối bằng hai mũi tên',
                'Hai trục số: 0, 1, 2 giữ thứ tự khi bình phương, còn -3 đi tới 9, quá chỗ của 1', 'Bốn cái đầu và bốn chiếc mũ cùng cỡ; ba chiếc mũ không vừa cái đầu cỡ 61',
                'Cái cân thăng bằng với 6 nhân 0 và 3 nhân 0, bên dưới là 6 và 3 lệch nhau', 'Sáu chiếc cầu nhỏ, mỗi chiếc gãy một kiểu']),
}


def ditch(s, y, bottom, left=150, right=550):
    """Two banks and the water between them."""
    s.rect(left, y + 60, right - left, bottom - y - 60, WATER)
    s.poly([(0, y), (left, y), (left + 24, bottom), (0, bottom)], GRASS)
    s.poly([(700, y), (right, y), (right - 24, bottom), (700, bottom)], GRASS)
    s.line(0, y, left, y, INK, 2.5)
    s.line(right, y, 700, y, INK, 2.5)


def plank(s, x1, y1, x2, y2, words, colour=WOOD, size=14):
    s.line(x1, y1, x2, y2, INK, 26)
    s.line(x1, y1, x2, y2, colour, 23)
    if words:
        s.text((x1 + x2) / 2, (y1 + y2) / 2 + 5, words, size=size, bold=True)


def banks(s, t, y, bottom):
    ditch(s, y, bottom)
    for x, a, b in ((75, t['given'], t['g']), (625, t['claim'], t['c'])):
        s.text(x, y + 34, a, GREY, size=15)
        s.text(x, y + 56, b, bold=True, size=17)


def bridge(t, num):
    s = Sheet(700, 250)
    banks(s, t, 150, 240)
    for i, words in enumerate(t['planks']):
        plank(s, 126 + i * 148, 140 - i * 9 if i < 2 else 131, 288 + i * 148, 140 - i * 9 if i < 2 else 131, words)
    s.add(kit.person('oliver', 44, 150, .95), kit.person('alice', 616, 150, .95, look=-1), kit.cat(666, 150, .65, look=-1))
    return s


def wrong(t, num):
    s = Sheet(700, 250)
    banks(s, t, 150, 240)
    for i, words in enumerate(t['rev']):
        x = 574 - i * 124
        plank(s, x, 139 - 13 * i, x - 136, 139 - 13 * i, words)
    s.dot(562, 139, INK, 4)
    s.arrow(540, 40, 230, 40, ORANGE, 3)
    s.text(610, 45, t['start'], ORANGE, size=15, bold=True)
    s.add(kit.person('oliver', 104, 150, .95))
    return s


def stones(t, num):
    s = Sheet(700, 344)
    for y, words, row in ((76, t['row1'], (4, 16, 36, 64, 6400)), (236, t['row2'], (0, 1, 2, 3, 39))):
        s.rect(0, y + 14, 700, 84, WATER)
        s.poly([(0, y), (52, y), (66, y + 98), (0, y + 98)], GRASS)
        s.text(12, y - 22, words, at='start', size=16, bold=True)
        for x, number in zip((104, 172, 240, 308, 446), row, strict=True):
            s.add(f'<ellipse cx="{x}" cy="{y + 32}" rx="30" ry="18" fill="#a9a59c" stroke="{INK}" stroke-width="1.5"/>')
            s.text(x, y + 38, number, '#fff', bold=True)
        for i in range(3):
            s.dot(359 + i * 18, y + 32, GREY, 4)
    s.text(590, 116, '?', ORANGE, bold=True, size=26)
    s.add(kit.person('oliver', 446, 96, .68))
    s.add('<g transform="translate(52 164)">')
    s.path('M460 104C458 84 478 82 486 88L480 100L488 110L480 122C468 122 460 116 460 104Z', '#a9a59c', INK, 1.5)
    s.path('M496 86C512 84 520 94 518 106C516 118 504 124 492 120L498 110L490 99Z', '#a9a59c', INK, 1.5)
    s.add('</g>')
    s.text(541, 232, 40, ORANGE, bold=True, size=18)
    s.text(541, 318, t['bad'], ORANGE, bold=True)
    return s


def circle(t, num):
    s = Sheet(700, 260)
    ditch(s, 160, 250)
    plank(s, 196, 120, 428, 152, '')
    plank(s, 272, 152, 504, 120, '')
    s.text(196, 98, t['p1'], bold=True, at='middle', size=15)
    s.text(510, 98, t['p2'], bold=True, at='middle', size=15)
    s.path('M236 76C290 30 400 30 460 76', stroke=ORANGE, width=2.6)
    s.poly([(466, 82), (452, 78), (462, 68)], ORANGE, ORANGE)
    s.text(350, 34, t['because'], ORANGE, bold=True, size=16)
    s.path('M480 172C430 226 270 226 214 172', stroke=ORANGE, width=2.6)
    s.poly([(208, 165), (222, 171), (211, 181)], ORANGE, ORANGE)
    s.text(350, 234, t['because'], ORANGE, bold=True, size=16)
    s.text(75, 194, t['given'], GREY, size=15)
    s.text(625, 194, t['claim'], GREY, size=15)
    return s


def missing(t, num):
    s = Sheet(700, 250)

    def at(v):
        return 270 + v * 42
    for y, words, lo, hi in ((70, t['before'], -4, 3), (180, t['after'], -1, 10)):
        s.line(at(lo), y, at(hi), y, INK, 2)
        for v in range(lo + 1, hi):
            s.line(at(v), y - 5, at(v), y + 5, INK, 1.4)
            if v in ((-3, 0, 1, 2) if y == 70 else (0, 1, 4, 9)):
                s.text(at(v), y - 14 if y == 70 else y + 28, v if v >= 0 else f'−{-v}', ORANGE if abs(v) in (3, 9) else INK, bold=True, size=17)
        s.text(24, y + 5, words, GREY, at='start', size=15)
    for v, colour in ((0, BLUE), (1, BLUE), (2, BLUE), (-3, ORANGE)):
        s.arrow(at(v), 79, at(v * v), 169, colour, 2.5)
        s.dot(at(v), 70, colour, 5)
    return s


def hat(s, x, y, w, colour):
    s.path(f'M{x - w} {y}H{x + w}V{y - 7}H{x + w * .6}L{x + w * .52} {y - 38}H{x - w * .52}L{x - w * .6} {y - 7}H{x - w}Z', colour, INK, 1.5)


def hats(t, num):
    s = Sheet(700, 280)
    s.text(164, 28, t['each'], GOOD, bold=True)
    s.text(530, 28, t['one'], ORANGE, bold=True)
    for i, size in enumerate(HEADS):
        x, r = 46 + i * 80, 14 + i * 4
        s.path(f'M{x - r} {220 - r}a{r} {r} 0 1 1 {2 * r} 0a{r} {r} 0 1 1 {-2 * r} 0', '#f0d9c0', INK, 2)
        s.dot(x - 5, 218 - r, INK, 2)
        s.dot(x + 5, 218 - r, INK, 2)
        s.text(x, 246, f"{size} {t['cm']}", bold=True, size=16)
        hat(s, x, 100, r * 1.5, GOOD)
        s.arrow(x, 106, x, 216 - 2 * r, GOOD, 2.4)
        x = 396 + i * 86
        s.path(f'M{x - r} {220 - r}a{r} {r} 0 1 1 {2 * r} 0a{r} {r} 0 1 1 {-2 * r} 0', '#f0d9c0', INK, 2)
        s.dot(x - 5, 218 - r, INK, 2)
        s.dot(x + 5, 218 - r, INK, 2)
        s.text(x, 246, f"{size} {t['cm']}", bold=True, size=16)
        a, b = 525, 104
        s.line(a, b, x, 212 - 2 * r, GOOD if i == 1 else ORANGE, 2.4, '' if i == 1 else '6 5')
    hat(s, 525, 98, 27, ORANGE)
    s.line(354, 20, 354, 256, GREY, 1.5)
    return s


def zero(t, num):
    s = Sheet(700, 260)
    for cx, tilt, a, b, colour in ((175, 0, t['left'], t['right'], GOOD), (525, 24, '6', '3', ORANGE)):
        s.line(cx, 230, cx, 70, WOOD, 7)
        s.rect(cx - 40, 224, 80, 9, WOOD, r=3)
        s.line(cx - 100, 74 + tilt, cx + 100, 74 - tilt, INK, 5)
        s.dot(cx, 74, colour, 7)
        for x, y, words in ((cx - 100, 74 + tilt, a), (cx + 100, 74 - tilt, b)):
            s.line(x, y, x - 38, y + 76, GREY, 1.4)
            s.line(x, y, x + 38, y + 76, GREY, 1.4)
            s.path(f'M{x - 44} {y + 76}H{x + 44}C{x + 34} {y + 94} {x - 34} {y + 94} {x - 44} {y + 76}Z', WOOD, INK, 1.4)
            s.text(x, y + 68, words, bold=True, size=18)
    s.arrow(306, 74, 394, 74, ORANGE, 3)
    s.text(350, 44, t['cancel'], ORANGE, bold=True, size=16)
    s.text(525, 254, t['no'], ORANGE, bold=True, size=16)
    s.text(175, 254, '0 = 0', GOOD, bold=True, size=16)
    return s


def gallery(t, num):
    s = Sheet(700, 330)
    for n, words in enumerate(t['six']):
        x, y = 14 + n % 3 * 232, 14 + n // 3 * 160
        s.rect(x, y, 208, 146, '#fff', GREY, 1.4, r=8)
        s.rect(x + 40, y + 78, 128, 28, WATER)
        s.poly([(x + 6, y + 66), (x + 40, y + 66), (x + 46, y + 106), (x + 6, y + 106)], GRASS, INK, 1.2)
        s.poly([(x + 202, y + 66), (x + 168, y + 66), (x + 162, y + 106), (x + 202, y + 106)], GRASS, INK, 1.2)
        s.text(x + 104, y + 132, f'{n + 1}  {words}', bold=True, size=16)
        c, w = WOOD, 8
        if n == 0:
            s.line(x + 180, y + 61, x + 118, y + 55, c, w)
            s.line(x + 130, y + 50, x + 62, y + 44, c, w)
            s.arrow(x + 176, y + 28, x + 70, y + 28, ORANGE, 2.4)
        elif n == 1:
            for i in range(3):
                s.add(f'<ellipse cx="{x + 60 + i * 24}" cy="{y + 82}" rx="9" ry="6" fill="#a9a59c" stroke="{INK}"/>')
            s.text(x + 143, y + 72, '?', ORANGE, bold=True, size=20)
        elif n == 2:
            s.line(x + 60, y + 54, x + 124, y + 66, c, w)
            s.line(x + 84, y + 66, x + 148, y + 54, c, w)
            s.path(f'M{x + 70} {y + 40}C{x + 90} {y + 20} {x + 118} {y + 20} {x + 138} {y + 40}', stroke=ORANGE, width=2.4)
            s.poly([(x + 142, y + 45), (x + 131, y + 41), (x + 139, y + 33)], ORANGE, ORANGE)
        elif n == 3:
            for i, sign in enumerate('+0−'):
                s.text(x + 26, y + 24 + i * 20, sign, bold=True, size=16)
                s.line(x + 40, y + 18 + i * 20, x + 172, y + 18 + i * 20, ORANGE if i == 2 else c, 3 if i == 2 else w, '7 6' if i == 2 else '')
        elif n == 4:
            for i in range(3):
                hat(s, x + 66 + i * 38, y + 60, 13, ORANGE if i == 1 else c)
        else:
            s.line(x + 30, y + 61, x + 88, y + 61, c, w)
            s.line(x + 120, y + 61, x + 178, y + 61, c, w)
            s.text(x + 104, y + 69, '0', ORANGE, bold=True, size=24)
    return s


def draw(lang, t, num):
    pictures = (bridge, wrong, stones, circle, missing, hats, zero, gallery)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
