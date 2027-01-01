"""The six pictures of A2 13.2, drawn from the plate 1/2 8 over 0 1/2 in sums.py."""
import re

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import echo, root, totals

COAT = ('clara', dict(coat='#5b6f7a', hair='#8d8d8d'))
TEXT = {
    'en': dict(
        plate='the plate', wall='the far wall', answer='the answer', again='it comes back as the next push', door='door',
        beat='beat', cross='crosses', half='halved', gives='gives', all='together', first='first dial', beats='beats',
        per='factor per beat', rho='spectral radius', knocks='knocks so far', goal='the end value', names=['1', '2', '3'],
        road=[('One beat', 'the norm promises'), ('Many beats', 'powers of the plate'), ('Spectral radius', 'the largest |λ|'),
              ('Another unit', 'each beat shrinks'), ('Roots of norms', 'they sink to ρ'), ('All echoes added', 'the inverse of I − A')],
        titles=['A brass plate on the left and a wall on the right. One arrow goes from the plate to the wall, another comes back',
                'Three rows of three boxes. In each row one box says times 8 and two say times one half. Each row gives 2',
                'Bars for beats 0 to 12: 0, 8, 8, 6, 4, 2.5, 1.5 and then smaller and smaller',
                'Points that fall from 8.5 towards the dashed line at one half',
                'Points that climb from 0 to 30 after seven knocks and come near to the dashed line at 32',
                'Six steps: one beat, many beats, spectral radius, another unit, roots of norms, all echoes added']),
    'vi': dict(
        plate='tấm biển', wall='tường cuối phòng', answer='câu trả lời', again='quay về thành cú đẩy tiếp theo', door='cửa',
        beat='nhịp', cross='nhảy sang', half='chia đôi', gives='được', all='cộng lại', first='mặt số thứ nhất', beats='số nhịp',
        per='hệ số của mỗi nhịp', rho='bán kính phổ', knocks='số lần đã gõ', goal='số cuối cùng', names=['1', '2', '3'],
        road=[('Một nhịp', 'chuẩn đưa ra lời hứa'), ('Nhiều nhịp', 'lũy thừa của tấm biển'), ('Bán kính phổ', '|λ| lớn nhất'),
              ('Đổi đơn vị', 'nhịp nào cũng nhỏ đi'), ('Căn của chuẩn', 'hạ dần về ρ'), ('Cộng mọi tiếng vọng', 'nghịch đảo của I − A')],
        titles=['Tấm biển đồng bên trái, bức tường bên phải. Một mũi tên đi từ tấm biển tới tường, một mũi tên quay về',
                'Ba hàng, mỗi hàng ba ô. Mỗi hàng có một ô nhân 8 và hai ô nhân một phần hai. Hàng nào cũng được 2',
                'Các cột cho nhịp 0 đến 12: 0; 8; 8; 6; 4; 2,5; 1,5 rồi nhỏ dần',
                'Các điểm hạ dần từ 8,5 về đường gạch ở một phần hai',
                'Các điểm leo từ 0 lên 30 sau bảy lần gõ và tới gần đường gạch ở 32',
                'Sáu bước: một nhịp, nhiều nhịp, bán kính phổ, đổi đơn vị, căn của chuẩn, cộng mọi tiếng vọng']),
}


def asleep(who, *at):
    """A person with shut eyes: two small arcs in the place of the two dots."""
    return re.sub(r'<circle cx="(4|11)" cy="([-\d.]+)" r="1.7" fill="[^"]+"/>', r'<path d="M\1 \2 m-3 0 q3 3 6 0" fill="none" stroke="#222" stroke-width="1.6"/>', kit.person(who, *at))


def seated(who, x, y, size):
    """A person on a chair, looking to the left: the two legs of the kit are replaced by legs that are bent at the knee."""
    g = re.sub(r'(<path d="M-?[67] [^>]*stroke-width="7"[^>]*/>){2}', '', kit.person(who, 0, 0, 1, -1))
    hip = {'oliver': -40, 'alice': -35}[who]
    legs = {'oliver': '#4a4a55', 'alice': '#7a4a2b'}[who]
    chair = f'<path d="M20 {hip + 9} L20 {hip - 42} M20 {hip + 9} L-16 {hip + 9} M20 {hip + 9} L20 0 M-12 {hip + 9} L-12 0" fill="none" stroke="#8a6a42" stroke-width="5" stroke-linecap="round"/>'
    bent = f'<path d="M2 {hip} L-25 {hip + 1} L-25 -3 L-32 -3" fill="none" stroke="{legs}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<g transform="translate({x} {y}) scale({size})">{chair}{g}{bent}</g>'


def hall(t, num):
    s = Sheet(700, 330)
    s.rect(20, 16, 660, 284, '#eef0f2', r=6)
    s.rect(20, 270, 660, 30, '#d8d3c7')
    s.rect(640, 16, 40, 284, '#b9bec4', INK, 1.5)
    s.text(626, 40, t['wall'], at='end', size=15)
    s.rect(74, 66, 162, 118, '#e3c982', INK, 2, 6)
    s.matrix(95, 82, [['½', '8'], ['0', '½']], 56, 38, lambda i, j: ('#fff', .75))
    s.text(155, 52, t['plate'], bold=True)
    s.path('M246 104 C 390 62, 500 66, 622 104', stroke=ORANGE, width=4)
    s.arrow(612, 100, 634, 109, ORANGE, 4, head=15)
    s.path('M634 160 C 500 196, 390 196, 264 158', stroke=BLUE, width=4)
    s.arrow(272, 161, 246, 151, BLUE, 4, head=15)
    s.text(436, 96, t['answer'], size=16)
    s.text(436, 158, t['again'], size=16)
    s.add(asleep(COAT, 290, 294, .74), kit.person('abel', 375, 294, .72), seated('alice', 480, 294, .74), seated('oliver', 575, 294, .74))
    return s


def stories(t, num):
    s, x0, w = Sheet(700, 290), 150, 118
    for c in range(3):
        s.text(x0 + c * (w + 12) + w / 2, 30, f"{t['beat']} {c + 1}", size=15)
    for r in range(3):
        y = 46 + r * 62
        s.dot(105, y + 24, INK, 13, str(r + 1))
        for c in range(3):
            x = x0 + c * (w + 12)
            hot = c == r
            s.rect(x, y, w, 48, ORANGE if hot else BLUE, r=6, opacity=.3 if hot else .13)
            s.text(x + w / 2, y + 21, '× 8' if hot else '× ½', bold=True)
            s.text(x + w / 2, y + 40, t['cross'] if hot else t['half'], size=14)
        s.arrow(x0 + 3 * w + 32, y + 24, x0 + 3 * w + 62, y + 24, INK, 2)
        s.text(x0 + 3 * w + 84, y + 30, num(2), size=20, bold=True)
    s.line(x0 + 3 * w + 62, 230, x0 + 3 * w + 106, 230, INK, 2)
    s.text(x0 + 3 * w + 84, 260, num(6), size=20, bold=True)
    s.text(x0 + 3 * w + 50, 258, t['all'], at='end', size=15)
    return s


def hump(t, num):
    s, x0, y0, v, w = Sheet(700, 310), 70, 250, 24, 46
    for y in range(0, 9, 2):
        s.line(x0, y0 - y * v, x0 + 13 * w, y0 - y * v, PALE if y else GREY, 1)
        s.text(x0 - 10, y0 - y * v + 5, num(y), GREY, 'end', 14)
    for k, (a, _) in enumerate(echo(12)):
        a, x = float(a), x0 + k * w + 8
        if a:
            s.rect(x, y0 - a * v, w - 16, a * v, BLUE, r=2, opacity=.85)
        s.text(x + 15, y0 - a * v - 7, num(a, None if k < 7 else 2), size=14)
        s.text(x + 15, y0 + 20, num(k), GREY, size=14)
    s.text(24, 24, t['first'], at='start', size=15)
    s.text(x0 + 6.5 * w, y0 + 46, t['beats'], size=15)
    return s


def roots(t, num):
    s, x0, y0, u, v = Sheet(700, 330), 70, 270, 14.6, 26
    for y in range(0, 9, 2):
        s.line(x0, y0 - y * v, x0 + 41 * u, y0 - y * v, PALE if y else GREY, 1)
        s.text(x0 - 10, y0 - y * v + 5, num(y), GREY, 'end', 14)
    s.line(x0, y0 - .5 * v, x0 + 41 * u, y0 - .5 * v, ORANGE, 2, '7 5')
    s.curve([(x0 + k * u, y0 - root(k) * v) for k in range(1, 41)], BLUE, 1.5)
    for k in range(1, 41):
        s.dot(x0 + k * u, y0 - root(k) * v, BLUE, 4)
    for k in (1, 5, 10, 20, 30, 40):
        s.text(x0 + k * u, y0 + 20, num(k), GREY, size=14)
    s.text(x0 + u + 12, y0 - root(1) * v + 5, num(8.5), at='start', size=15)
    s.text(x0 + 2 * u + 12, y0 - root(2) * v - 2, num(root(2), 2), at='start', size=15)
    s.text(x0 + 41 * u, y0 - 2 * v - 8, f"{t['rho']} {num(.5)}", at='end', size=15, bold=True)
    s.arrow(x0 + 37 * u, y0 - 2 * v - 2, x0 + 37 * u, y0 - .5 * v - 12, INK, 1.5, head=8)
    s.text(24, 24, t['per'], at='start', size=15)
    s.text(x0 + 20 * u, y0 + 46, t['beats'], size=15)
    return s


def pile(t, num):
    s, x0, y0, u, v = Sheet(700, 330), 70, 270, 40, 6.4
    for y in range(0, 33, 8):
        s.line(x0, y0 - y * v, x0 + 14.6 * u, y0 - y * v, PALE if y else GREY, 1)
        s.text(x0 - 10, y0 - y * v + 5, num(y), GREY, 'end', 14)
    s.line(x0, y0 - 32 * v, x0 + 14.6 * u, y0 - 32 * v, ORANGE, 2.5, '7 5')
    a = [float(x) for x, _ in totals(14)]
    s.curve([(x0 + k * u, y0 - x * v) for k, x in enumerate(a)], BLUE, 1.5)
    for k, x in enumerate(a):
        s.dot(x0 + k * u, y0 - x * v, BLUE, 5)
        s.text(x0 + k * u, y0 + 20, num(k), GREY, size=14)
        if 1 < k < 8:
            s.text(x0 + k * u + 12, y0 - x * v + 16, num(x), at='start', size=15)
    s.text(x0 + 2 * u, y0 - 32 * v - 9, f"{t['goal']}: {num(32)}", size=15, bold=True)
    s.text(24, 24, t['first'], at='start', size=15)
    s.text(x0 + 7 * u, y0 + 46, t['knocks'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (hall, stories, hump, roots, pile, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
