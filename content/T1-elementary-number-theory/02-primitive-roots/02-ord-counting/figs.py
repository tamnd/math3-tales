"""The pictures of T1 2.2: the cake with its flags, the towers, three jumps on one ring, the hooks and the coats."""
import runpy
from math import cos, gcd, pi, sin
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import COATS, FLAGS

HERE = runpy.run_path(str(Path(__file__).parent.parent / 'dial.py'))
Dial, LENNADOM = HERE['Dial'], HERE['LENNADOM']
HAT = {1: '#7a5195', 2: '#2a6fbb', 3: '#2f8f5b', 4: '#d9730d', 6: '#b5344a', 12: '#4a4a4a', 8: '#2a6fbb'}

TEXT = {
    'en': dict(oliver='"Only one"', eaten='gone', low='lower number', step='step', steps='steps', count='flags', jump='{} step at a time', jumps='{} steps at a time',
               all='all four stones', half='only two stones', dancer='dancer', full='12 hooks, 12 coats: one for each', empty='board "4 steps" empty: 10 hooks, 12 coats', over='no hook!',
               eight='the dial with eight stones', three='three coats on one hook', free='two empty hooks',
               t1='A cake with twelve slices and a flag in each, with the fractions in lowest terms. Three slices are missing',
               t2='The twelve flags in six towers by the lower number: 1, 1, 2, 2, 2 and 4 flags', t3='The ring 1, 5, 12, 8 three times, with jumps of one, two and three steps',
               t4='Six boards with twelve hooks and the coats of the twelve dancers, and below the case of an empty board', t5='The boards of the dial with eight stones: three coats on one hook and two empty hooks',
               t6='The road of the tale in six boxes',
               road_=[('The flags', 'φ(d) with d below'), ('First count', '1+1+2+2+2+4 = 12'), ('One ring', 'at most d solutions'), ('Jumps', 'φ(d) dancers or none'),
                      ('Second count', 'twelve coats'), ('No empty hook', 'somebody needs 12')]),
    'vi': dict(oliver='"Có một thôi"', eaten='đã ăn', low='số ở dưới', step='bước', steps='bước', count='lá cờ', jump='mỗi nhịp {} bước', jumps='mỗi nhịp {} bước',
               all='đủ bốn phiến', half='chỉ có hai phiến', dancer='vũ công số', full='12 móc, 12 áo: mỗi móc một áo', empty='giá "4 bước" bỏ trống: 10 móc, 12 áo', over='hết móc!',
               eight='mặt số tám phiến đá', three='ba áo một móc', free='hai móc bỏ không',
               t1='Chiếc bánh mười hai miếng, miếng nào cũng cắm cờ ghi phân số đã rút gọn. Ba miếng đã mất',
               t2='Mười hai lá cờ xếp thành sáu chồng theo số ở dưới: 1, 1, 2, 2, 2 và 4 lá', t3='Vòng 1, 5, 12, 8 vẽ ba lần, mỗi nhịp đi một, hai hoặc ba bước',
               t4='Sáu giá treo có mười hai móc với áo của mười hai vũ công, và phía dưới là trường hợp một giá bỏ trống', t5='Các giá treo của mặt số tám phiến đá: ba áo một móc và hai móc bỏ không',
               t6='Con đường của câu chuyện trong sáu ô',
               road_=[('Những lá cờ', 'có φ(d) lá mang số d'), ('Đếm lần một', '1+1+2+2+2+4 = 12'), ('Chỉ một vòng', 'nhiều nhất d nghiệm'), ('Kiểu nhảy', 'có φ(d) người hoặc 0'),
                      ('Đếm lần hai', 'mười hai chiếc áo'), ('Không móc nào trống', 'có người cần 12 bước')]),
}


def fraction(s, x, y, a, b, colour=INK, size=15):
    s.text(x, y - 5, a, colour, size=size, bold=True)
    s.line(x - 10, y, x + 10, y, colour, 1.6)
    s.text(x, y + 15, b, colour, size=size, bold=True)


def first(t, num):
    s = Sheet(700, 400)
    cx, cy, r = 215, 205, 112
    s.add(f'<ellipse cx="{cx}" cy="{cy + 6}" rx="{r + 22}" ry="{r + 22}" fill="#fff" stroke="{GREY}" stroke-width="2"/>')
    for k in range(1, 13):
        a, b = 2 * pi * (k - 1) / 12, 2 * pi * k / 12
        points = [(cx, cy)] + [(cx + r * sin(a + (b - a) * i / 6), cy - r * cos(a + (b - a) * i / 6)) for i in range(7)]
        gone = k <= 3
        s.add(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="{"#fff" if gone else "#f3d9b1"}" stroke="{GREY if gone else "#a8743a"}" '
              f'stroke-width="1.8"{" stroke-dasharray=" + chr(34) + "4 4" + chr(34) if gone else ""}/>')
        m = (a + b) / 2
        d = gcd(k, 12)
        x, y = cx + 168 * sin(m), cy - 168 * cos(m)
        s.add(f'<rect x="{x - 18:.1f}" y="{y - 20:.1f}" width="36" height="42" rx="3" fill="#fff" stroke="{HAT[12 // d]}" stroke-width="2.6"/>')
        s.line(cx + 90 * sin(m), cy - 90 * cos(m), cx + 143 * sin(m), cy - 143 * cos(m), GREY, 1.5)
        fraction(s, x, y, k // d, 12 // d, HAT[12 // d])
    s.rect(cx + 24, cy - 52, 46, 19, '#fff')
    s.text(cx + 47, cy - 38, t['eaten'], GREY, size=15)
    s.add(person('oliver', 475, 370, .95), person('abel', 610, 370, .95, look=-1))
    s.text(475, 205, t['oliver'], bold=True)
    fraction(s, 582, 152, 3, 12, GREY, 16)
    s.arrow(604, 152, 634, 152, GREY, 2.5)
    fraction(s, 656, 152, 1, 4, ORANGE, 16)
    return s


def second(t, num):
    s = Sheet(700, 330)
    for i, (d, js) in enumerate(FLAGS.items()):
        x = 145 + 98 * i
        for k, j in enumerate(js):
            y = 230 - 52 * k
            s.add(f'<rect x="{x - 26}" y="{y - 42}" width="52" height="46" rx="4" fill="#fff" stroke="{HAT[d]}" stroke-width="3"/>')
            fraction(s, x, y - 20, j, d, HAT[d], 16)
        s.text(x, 268, d, HAT[d], size=20, bold=True)
        s.text(x, 306, len(js), size=19, bold=True)
    s.line(20, 244, 680, 244, INK, 2)
    s.line(20, 282, 680, 282, GREY, 1)
    s.text(20, 268, t['low'], at='start', size=15)
    s.text(20, 306, t['count'], at='start', size=15)
    return s


def third(t, num):
    s = Sheet(700, 300)
    ring = [1, 5, 12, 8]
    for i, k in enumerate((1, 2, 3)):
        x = 120 + 230 * i
        d = Dial(s, x, 150, 68, 4, 20)
        places = [k * m % 4 for m in range(4)]
        seen = set(places)
        d.stones({p: (ORANGE if p == 0 else BLUE) for p in seen}, names=ring, sleeper=False, face=18)
        if k == 2:
            (x1, y1), (x2, y2) = d.at(0), d.at(2)
            s.arrow(x1 + 6, y1 + 24, x2 + 6, y2 - 24, BLUE, 3)
            s.arrow(x2 - 6, y2 - 24, x1 - 6, y1 + 24, BLUE, 3)
        else:
            d.way(places + [0], BLUE, 3)
        s.text(x, 34, t['jump' if k == 1 else 'jumps'].format(k), bold=True)
        s.text(x, 262, f'{t["dancer"]} {ring[k]}')
        s.text(x, 284, t['half' if k == 2 else 'all'], size=15)
    return s


def coat(s, x, y, name, colour, w=30):
    """A coat that hangs at (x, y) with the number of its dancer."""
    s.poly([(x - 6, y), (x + 6, y), (x + w / 2, y + 10), (x + w / 2 + 5, y + 34), (x + w / 2 - 4, y + 36), (x + w / 2 - 5, y + 50), (x - w / 2 + 5, y + 50), (x - w / 2 + 4, y + 36),
            (x - w / 2 - 5, y + 34), (x - w / 2, y + 10)], colour)
    s.text(x, y + 31, name, '#fff', bold=True, size=15)


def hook(s, x, y):
    s.add(f'<path d="M{x} {y - 14}V{y}a5 5 0 0 1 -10 0" fill="none" stroke="{INK}" stroke-width="2.6"/>')


def boards(s, t, y, plan, hang, left=20, gap=12, unit=42):
    """One board for each number of steps, with its hooks. hang: {d: coats}."""
    x = left
    for d, hooks in plan.items():
        w = max(unit * hooks, 62)
        s.rect(x, y - 24, w, 24, SAND, INK, 1.4, 4)
        s.text(x + w / 2, y - 7, f'{d} {t["step" if d == 1 else "steps"]}', size=14, bold=True)
        for k in range(hooks):
            hx = x + w / 2 + unit * (k - (hooks - 1) / 2)
            hook(s, hx, y + 14)
            if k < len(hang.get(d, [])):
                coat(s, hx - 4, y + 18, hang[d][k], HAT[d])
        x += w + gap


def fourth(t, num):
    s = Sheet(700, 370)
    plan = {d: len(a) for d, a in FLAGS.items()}
    s.text(350, 26, t['full'], bold=True)
    boards(s, t, 66, plan, COATS)
    s.line(20, 172, 680, 172, GREY, 1)
    s.text(20, 202, t['empty'], at='start', bold=True)
    boards(s, t, 242, plan, {d: a for d, a in COATS.items() if d != 4})
    for x, a in zip((272, 318), COATS[4], strict=True):
        coat(s, x, 304, a, HAT[4])
    s.text(352, 338, t['over'], at='start', bold=True)
    s.add(person(LENNADOM, 655, 362, .5, look=-1))
    return s


def fifth(t, num):
    s = Sheet(700, 270)
    s.text(350, 28, t['eight'], bold=True)
    hooks = {1: (120, 1), 2: (320, 1), 4: (540, 2)}
    for d, (x, many) in hooks.items():
        s.rect(x - 62, 52, 124, 26, SAND, INK, 1.4, 4)
        s.text(x, 71, f'{d} {t["step" if d == 1 else "steps"]}', size=15, bold=True)
        for k in range(many):
            hook(s, x + 52 * (k - (many - 1) / 2), 92)
    coat(s, 116, 96, 1, HAT[1])
    for k, a in enumerate((3, 5, 7)):
        s.line(315, 94, 270 + 46 * k, 112 + 6 * (k == 1), INK, 1.5)
        coat(s, 270 + 46 * k, 112 + 6 * (k == 1), a, HAT[2])
    s.text(320, 200, t['three'], ORANGE, bold=True)
    s.text(540, 200, t['free'], ORANGE, bold=True)
    for x, words in zip((130, 350, 570), ('3² = 9 = 8 + 1', '5² = 25 = 3 · 8 + 1', '7² = 49 = 6 · 8 + 1'), strict=True):
        s.text(x, 246, words, size=15)
    return s


def sixth(t, num):
    s = Sheet(700, 214)
    s.road(t['road_'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((first, second, third, fourth, fifth, sixth), 1):
        picture(t, num).save(f'{i:02d}', lang, t[f't{i}'])


if __name__ == '__main__':
    both(draw, TEXT)
