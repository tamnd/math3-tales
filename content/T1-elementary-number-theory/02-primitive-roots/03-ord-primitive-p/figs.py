"""The pictures of T1 2.3: the swept yard, the two fields of divisors, doubling the beats, the step clock, the first sweepers."""
import runpy
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import FIRST, way

Dial = runpy.run_path(str(Path(__file__).parent.parent / 'dial.py'))['Dial']
LEAF = '#b98a4a'

TEXT = {
    'en': dict(dancer='dancer', clean='{} stones swept', dirty='{} stones dirty', beat='beat', stone='stone', twenty='home at beat 20', eight='home at beat 8', only='in neither field',
               sweeps='sweeps everything', double='beats times 2',
               self='stone times itself', five='5 hours at a time', three='3 hours at a time', all='dancer 6: all 12', four='dancer 8: only 4',
               first='first sweeper', dials='dials', none='none', join='16 + 4 = 20',
               t1='Two dials with thirteen stones. After dancer 3 three stones are swept, after dancer 2 all twelve', t2='The divisors of 40 in two rows, with the field of beat 20 and the field of beat 8',
               t3='The stones 6, 36, 25, 10, 18 at the beats 1, 2, 4, 8, 16, and stone 40 at beat 20', t4='The step clock of dancer 2 twice, with jumps of five hours and with jumps of three hours',
               t5='The primes from 3 to 97 piled up by their least primitive root 2, 3, 5, 6 or 7', t6='The road of the tale in six boxes',
               road_=[('The broom', 'who meets each stone?'), ('Primitive root', 'order = φ(n)'), ('Two looks', 'beats 40:2 and 40:5'), ('Doubling', 'from s to s · s'),
                      ('Good jumps', 'one gives the others'), ('The first one', 'no formula is known')]),
    'vi': dict(dancer='vũ công số', clean='{} phiến đã quét', dirty='{} phiến còn bẩn', beat='nhịp', stone='phiến', twenty='ở nhà vào nhịp 20', eight='ở nhà vào nhịp 8', only='nằm ngoài cả hai vùng',
               sweeps='quét hết sân', double='số nhịp gấp đôi',
               self='phiến nhân với chính nó', five='mỗi nhịp 5 giờ', three='mỗi nhịp 3 giờ', all='vũ công số 6: đủ 12', four='vũ công số 8: chỉ có 4',
               first='người đầu tiên', dials='mặt số', none='không có', join='16 + 4 = 20',
               t1='Hai mặt số mười ba phiến đá. Vũ công số 3 quét được ba phiến, vũ công số 2 quét được cả mười hai', t2='Các ước của 40 xếp hai hàng, với vùng của nhịp 20 và vùng của nhịp 8',
               t3='Các phiến 6, 36, 25, 10, 18 ở nhịp 1, 2, 4, 8, 16, và phiến 40 ở nhịp 20', t4='Đồng hồ đếm bước của vũ công số 2 vẽ hai lần, nhảy năm giờ một và nhảy ba giờ một',
               t5='Các số nguyên tố từ 3 đến 97 xếp chồng theo căn nguyên thủy nhỏ nhất 2, 3, 5, 6 hoặc 7', t6='Con đường của câu chuyện trong sáu ô',
               road_=[('Cây chổi', 'ai đến đủ mọi phiến?'), ('Căn nguyên thủy', 'cấp = φ(n)'), ('Hai lần ngó', 'nhịp 40:2 và nhịp 40:5'), ('Gấp đôi', 'từ s sang s · s'),
                      ('Kiểu nhảy tốt', 'biết một, biết cả'), ('Người đầu tiên', 'chưa có công thức')]),
}


def first(t, num):
    s = Sheet(700, 412)
    for x, a in ((180, 3), (520, 2)):
        ring = way(a, 13)
        d = Dial(s, x, 212, 128, 13)
        d.stones(dict.fromkeys(ring, BLUE) | {k: PALE for k in range(1, 13) if k not in ring})
        for k in range(1, 13):
            if k not in ring:
                px, py = d.at(k, 158)
                for i in range(3):
                    s.add(f'<ellipse cx="{px - 9 + 9 * i:.1f}" cy="{py + 5 * (i % 2) - 2:.1f}" rx="5" ry="2.8" fill="{LEAF}" transform="rotate({40 * i - 30} {px - 9 + 9 * i:.1f} {py:.1f})"/>')
        d.way(ring + [1], BLUE, 2)
        s.text(x, 24, f'{t["dancer"]} {a}', bold=True)
        s.text(x, 402, t['clean'].format(len(ring)) + (', ' + t['dirty'].format(12 - len(ring)) if len(ring) < 12 else ''), size=15)
    return s


def second(t, num):
    s = Sheet(700, 300)
    s.rect(60, 60, 330, 180, BLUE, BLUE, 2, 20, .13)
    s.rect(40, 42, 484, 100, ORANGE, ORANGE, 2, 20, .13)
    for i, k in enumerate((1, 2, 4, 8)):
        for j, m in enumerate((1, 5)):
            x, y = 115 + 110 * i + (25 if i == 3 else 0), 101 + 90 * j
            top = k * m == 40
            s.add(f'<circle cx="{x}" cy="{y}" r="27" fill="{INK if top else "#fff"}" stroke="{INK}" stroke-width="2"/>')
            s.text(x, y + 7, k * m, '#fff' if top else INK, size=19, bold=True)
    s.text(225, 264, t['twenty'], BLUE, bold=True)
    s.text(282, 30, t['eight'], ORANGE, bold=True)
    s.text(510, 189, t['only'], at='start', bold=True)
    s.text(510, 210, t['sweeps'], at='start')
    return s


def third(t, num):
    s = Sheet(700, 250)
    stones = {1: 6, 2: 36, 4: 25, 8: 10, 16: 18}
    for i, (beat, stone) in enumerate(stones.items()):
        x = 65 + 118 * i
        used = beat in (4, 16)
        s.add(f'<circle cx="{x}" cy="90" r="29" fill="{BLUE if used else "#fff"}" stroke="{BLUE}" stroke-width="2.5"/>')
        s.text(x, 97, stone, '#fff' if used else INK, size=19, bold=True)
        s.text(x, 40, f'{t["beat"]} {beat}', size=15)
        if i < 4:
            s.arrow(x + 33, 90, x + 118 - 33, 90, INK)
    s.add(f'<circle cx="620" cy="190" r="31" fill="{ORANGE}"/>')
    s.text(620, 197, 40, '#fff', size=19, bold=True)
    s.text(620, 146, f'{t["beat"]} 20', size=15, bold=True)
    s.line(301, 122, 301, 190, BLUE, 2.5)
    s.line(537, 122, 537, 190, BLUE, 2.5)
    s.line(301, 190, 575, 190, BLUE, 2.5)
    s.arrow(560, 190, 586, 190, BLUE)
    s.text(420, 180, t['join'], bold=True)
    s.text(420, 215, '25 · 18 = 450 = 10 · 41 + 40', size=15)
    s.arrow(35, 172, 65, 172, INK)
    s.text(75, 177, t['double'], at='start', size=15)
    s.text(75, 199, t['self'], at='start', size=15)
    return s


def fourth(t, num):
    s = Sheet(700, 385)
    ring = way(2, 13)
    for x, jump, key, end in ((180, 5, 'five', 'all'), (520, 3, 'three', 'four')):
        d = Dial(s, x, 195, 110, 12)
        places = [jump * k % 12 for k in range(12 if jump == 5 else 4)]
        d.stones({p: (ORANGE if p == 0 else BLUE) for p in places}, names=ring, sleeper=False)
        for k in range(12):
            px, py = d.at(k, 140)
            s.text(px, py + 5, k, GREY, size=15)
        d.way(places + [0], BLUE, 2)
        s.text(x, 26, t[key], bold=True)
        s.text(x, 372, t[end])
    return s


def fifth(t, num):
    s = Sheet(700, 392)
    for i, g in enumerate((2, 3, 4, 5, 6, 7)):
        x = 175 + 90 * i
        for k, p in enumerate(FIRST.get(g, [])):
            s.cell(x - 27, 306 - 26 * k, 54, 23, '', BLUE, .25)
            s.text(x, 323 - 26 * k, p, size=15)
        s.text(x, 362, g, ORANGE if g == 4 else INK, size=20, bold=True)
        if g == 4:
            s.text(x, 322, t['none'], ORANGE, bold=True, size=15)
    s.line(20, 336, 680, 336, INK, 2)
    s.text(20, 362, t['first'], at='start', size=15)
    s.text(20, 180, t['dials'], at='start', size=15)
    s.line(96, 40, 96, 326, GREY, 1.5)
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
